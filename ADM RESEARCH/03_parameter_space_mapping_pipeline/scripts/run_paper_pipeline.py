"""I3DA 2026 paper pipeline orchestrator.

Single-entry CLI that runs the full pipeline described in Marra (2026)
"Score-Driven Spatial Automation: A Rule-Based Pipeline for Object-Based
Audio Composition":

    MusicXML score
        -> Score Analyser   (music21: chord events + per-voice intervals
                             + dynamics, via cre.rule_engine helpers)
        -> CRE              (paper_rules.apply_pipeline: R1 -> R2 -> R3)
        -> Voice-rest       (voice_state.VoiceStateTracker, latent state)
        -> CSV timeline     (timestamp_s, object_index, x, y, z, spread, ...)
        -> [optional] OSC   (cre.rule_engine + scripts.send_adm_osc)

Usage:
    python scripts/run_paper_pipeline.py SCORE.musicxml \
        [--output OUT.csv] [--osc-live] [--host HOST] [--port PORT] [--dry-run]

The CSV produced has the columns expected by scripts/send_adm_osc.py, so the
live OSC dispatch can be invoked either inline (--osc-live) or as a separate
step.
"""

from __future__ import annotations

import argparse
import logging
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import pandas as pd
from music21 import chord as m21_chord, converter, stream

# Make ../src and ../scripts importable when invoked as a script.
PIPELINE_ROOT = Path(__file__).resolve().parents[1]
if str(PIPELINE_ROOT) not in sys.path:
    sys.path.insert(0, str(PIPELINE_ROOT))

from src.cre.paper_rules import Voice, Position3D, apply_pipeline  # noqa: E402
from src.cre.voice_state import VoiceStateTracker                  # noqa: E402
from src.cre.calibration import (                                  # noqa: E402
    attract_to_front,
    recenter_axis,
    rotate_into_stage,
)
from src.cre.rule_engine import (                                  # noqa: E402
    DynamicEvent,
    OBJECT_INDEX,
    _build_part_to_object_map,
    build_tempo_spans,
    extract_chord_events,
    extract_dynamic_events,
    offset_to_seconds,
)

LOGGER = logging.getLogger("paper_pipeline")
logging.basicConfig(level=logging.INFO,
                    format="%(asctime)s [%(levelname)s] %(message)s")

DEFAULT_VELOCITY = 0.5  # used when a part has no dynamic marking yet


# ---------------------------------------------------------------------------
# SCORE ANALYSER -- per-voice note intervals
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class VoiceInterval:
    """One sounding note in a single voice, expressed in seconds."""
    start_s: float
    end_s: float
    pitch_midi: int
    all_pitches: Tuple[int, ...] = ()  # every pitch of a double stop, ascending


def build_voice_intervals(part: stream.Part, score: stream.Score,
                          spans) -> List[VoiceInterval]:
    """Return all sounding notes of ``part`` as VoiceInterval objects.

    Polyphonic parts (double stops) keep the top pitch as the voice's
    representative pitch -- consistent with the paper's assumption of one
    voice per ADM object. All pitches are kept in ``all_pitches`` for the
    optional double-stop analysis.
    """
    intervals: List[VoiceInterval] = []
    for n in part.flatten().notes:
        if isinstance(n, m21_chord.Chord):
            all_pitches = tuple(sorted(p.midi for p in n.pitches))
        else:
            all_pitches = (n.pitch.midi,)
        pitch_midi = all_pitches[-1]
        try:
            abs_offset = float(n.getOffsetInHierarchy(score))
        except Exception:
            abs_offset = float(n.offset)
        start_s = offset_to_seconds(abs_offset, spans)
        end_s = offset_to_seconds(abs_offset + float(n.quarterLength), spans)
        intervals.append(VoiceInterval(start_s, end_s, pitch_midi, all_pitches))
    intervals.sort(key=lambda iv: iv.start_s)
    return intervals


def interval_at(intervals: List[VoiceInterval], t: float,
                eps: float = 1e-6) -> Optional[VoiceInterval]:
    """Note sounding at instant ``t``, or None if the voice is resting."""
    for iv in intervals:
        if iv.start_s - eps <= t < iv.end_s - eps:
            return iv
    return None


def pitch_at(intervals: List[VoiceInterval], t: float,
             eps: float = 1e-6) -> Optional[int]:
    """Active MIDI pitch at instant ``t``, or None if the voice is resting."""
    iv = interval_at(intervals, t, eps)
    return iv.pitch_midi if iv else None


def velocity_at(dyn_events: List[DynamicEvent], object_id: str, t: float,
                default: float = DEFAULT_VELOCITY) -> float:
    """Latest velocity for ``object_id`` at instant ``t`` (last marking <= t)."""
    pre = [e for e in dyn_events
           if e.object_id == object_id and e.timestamp_s <= t + 1e-6]
    return pre[-1].velocity if pre else default


def compute_piece_register(part_intervals: Dict[str, List[VoiceInterval]],
                           double_stops: bool = False):
    """Piece-global p_mid and p_range from every sounding pitch."""
    if double_stops:
        all_pitches = [p for ivs in part_intervals.values()
                       for iv in ivs for p in iv.all_pitches]
    else:
        all_pitches = [iv.pitch_midi
                       for ivs in part_intervals.values() for iv in ivs]
    if not all_pitches:
        return 60.0, 48.0  # safe fallback: A3 centre, 4-octave window
    p_lo, p_hi = min(all_pitches), max(all_pitches)
    p_mid = (p_lo + p_hi) / 2.0
    p_range = max(p_hi - p_lo, 1.0)
    return p_mid, p_range


# ---------------------------------------------------------------------------
# PIPELINE
# ---------------------------------------------------------------------------

def run_pipeline(score_path: Path, output_csv: Path,
                 descriptors_csv: Optional[Path] = None,
                 calibrate_x: bool = False,
                 hold_common_tones: bool = False,
                 double_stops: bool = False,
                 stage_limit_deg: Optional[float] = None,
                 front_k: Optional[float] = None) -> pd.DataFrame:
    """Run the full Score -> CRE -> Voice-rest -> CSV pipeline.

    Writes the per-voice spatial timeline to ``output_csv`` and, in addition,
    the per-event chord descriptor table (event, measure, beat, time_s,
    pitches, pcs, tension_t, mean_velocity, mean_pitch) to ``descriptors_csv``.
    The descriptor table is the table that annotates Fig. 3 of the paper; it is
    now produced by the pipeline itself, so the figure is fully reproducible
    from the score. If ``descriptors_csv`` is None it defaults to
    ``<output_stem>_descriptors.csv`` alongside the timeline.

    Two options extend the paper pipeline; both are off by default, so the
    paper's output is unchanged:
        hold_common_tones -- a voice whose pitch (or double stop) is the same
            as at its previous sounding event keeps its position: pedals and
            common tones stay put while the other voices move. The voice still
            counts in the chord descriptors.
        double_stops -- every pitch of a double stop counts in t, p_bar and
            the piece register; the object's position still comes from the
            top pitch.
    """
    if descriptors_csv is None:
        descriptors_csv = output_csv.with_name(
            f"{output_csv.stem}_descriptors.csv")
    LOGGER.info("Loading score: %s", score_path)
    # forceSource=True: always parse the MusicXML afresh. A cached parse
    # (music21 pickle) misplaced a hairpin after chordify and altered the
    # dynamics of five chords of the paper excerpt.
    score = converter.parse(str(score_path), forceSource=True)

    spans = build_tempo_spans(score)
    # Read every offset before chordify: its temporary streams stay alive until the
    # garbage collector runs, and through them getOffsetInHierarchy can return 0 for
    # an element of the last bar, which moves a dynamic written there to the start.
    dyn_events = extract_dynamic_events(score)

    # Map each part to a stable object_id and collect its sounding intervals.
    part_to_obj = _build_part_to_object_map(score)
    part_intervals: Dict[str, List[VoiceInterval]] = {}
    for part in score.parts:
        obj_id = part_to_obj.get(part.partName or "", f"part_{part.id}")
        part_intervals[obj_id] = build_voice_intervals(part, score, spans)
    LOGGER.info("Built voice intervals for %d parts: %s",
                len(part_intervals), sorted(part_intervals.keys()))

    chord_events = extract_chord_events(score)
    if not chord_events:
        raise RuntimeError(f"No chord events extracted from {score_path}")

    p_mid, p_range = compute_piece_register(part_intervals, double_stops)
    LOGGER.info("Piece register: p_mid=%.2f  p_range=%.2f", p_mid, p_range)

    tracker = VoiceStateTracker()
    rows: List[dict] = []
    desc_rows: List[dict] = []
    all_obj_ids = sorted(part_intervals.keys())
    last_sounding: Dict[str, Tuple[int, ...]] = {}  # for hold_common_tones

    for ev in chord_events:
        t = ev.timestamp_s

        # Identify active voices at this chord event.
        active: Dict[str, Voice] = {}
        sounding: Dict[str, Tuple[int, ...]] = {}
        for obj_id in all_obj_ids:
            iv = interval_at(part_intervals[obj_id], t)
            if iv is None:
                continue
            vel = velocity_at(dyn_events, obj_id, t)
            active[obj_id] = Voice(pitch=iv.pitch_midi, velocity=vel)
            sounding[obj_id] = iv.all_pitches

        # Apply CRE only to active voices; inactive ones inherit held state.
        if active:
            active_objs = list(active.keys())
            analysis_voices = None
            if double_stops:
                analysis_voices = [Voice(pitch=p, velocity=active[o].velocity)
                                   for o in active_objs for p in sounding[o]]
            positions, desc = apply_pipeline(
                [active[o] for o in active_objs], p_mid, p_range,
                analysis_voices=analysis_voices,
                # fixed per-instrument index k (paper Eq. 2): a rest in one
                # voice no longer re-indexes the others
                phase_indices=[all_obj_ids.index(o) for o in active_objs],
            )
            for obj_id, pos in zip(active_objs, positions):
                held = (hold_common_tones and tracker.has_sounded(obj_id)
                        and last_sounding.get(obj_id) == sounding[obj_id])
                if not held:
                    tracker.update(obj_id, pos)
                last_sounding[obj_id] = sounding[obj_id]

            # Record the chord-level descriptors that drive Fig. 3.
            if analysis_voices:
                active_pitches = [v.pitch for v in analysis_voices]
            else:
                active_pitches = [active[o].pitch for o in active_objs]
            pcs = sorted({p % 12 for p in active_pitches})
            desc_rows.append({
                "event": len(desc_rows) + 1,
                "measure": ev.measure,
                "beat": ev.beat,
                "time_s": round(t, 2),
                "pitches": ",".join(str(p) for p in active_pitches),
                "pcs": ",".join(str(pc) for pc in pcs),
                "tension_t": round(desc.tension, 3),
                "mean_velocity": round(desc.mean_velocity, 3),
                "mean_pitch": round(desc.mean_pitch, 1),
            })

        for obj_id in all_obj_ids:
            pos: Position3D = tracker.get(obj_id)
            rows.append({
                "timestamp_s": t,
                "measure": ev.measure,
                "beat": ev.beat,
                "object_id": obj_id,
                "object_index": OBJECT_INDEX.get(obj_id, 0),
                "active": obj_id in active,
                "x": pos.x,
                "y": pos.y,
                "z": pos.z,
                "spread": 0.0,  # paper R1-R3 do not drive spread
            })

    df = pd.DataFrame(rows).sort_values(["timestamp_s", "object_index"])

    # Global calibration stage (post-CRE): force the time-weighted, scene-wide
    # mean of x to 0, so the spatial image carries no net left/right bias.
    # R1->R2->R3 (per-chord, local) are untouched; only the finished timeline
    # is recentred. Declared at L1, executed at L3 over the global timeline.
    if calibrate_x:
        df, report = recenter_axis(df, axis="x", target_mean=0.0)
        LOGGER.info(
            "Calibration (x balance): mean %.4f -> %.4f  (shift=%.4f, scale=%.4f)",
            report["mean_before"], report["mean_after"],
            report["shift"], report["scale"],
        )

    # Global calibration stage of the paper (post-CRE): draw the voices toward the
    # front and keep the extremes of the piece in place.
    if front_k is not None:
        tension = {row["time_s"]: row["tension_t"] for row in desc_rows}
        df, report = attract_to_front(df, tension, k=front_k)
        LOGGER.info(
            "Calibration (front): k %.2f (asked %.2f), extremes left %.1f right %.1f deg, "
            "within the stage %.0f%% -> %.0f%%",
            report["k_applied"], report["k_requested"], report["extreme_left"],
            report["extreme_right"], 100 * report["stage_share_before"],
            100 * report["stage_share_after"],
        )

    # Earlier calibration: rotate the scene so that its centre of gravity lies within
    # the frontal stage.
    if stage_limit_deg is not None:
        tension = {row["time_s"]: row["tension_t"] for row in desc_rows}
        df, report = rotate_into_stage(df, tension, limit_deg=stage_limit_deg)
        LOGGER.info(
            "Calibration (frontal stage): direction %.1f -> %.1f deg  (rotation %.1f, needed %.1f)",
            report["direction_before"], report["direction_after"],
            report["applied_deg"], report["needed_deg"],
        )

    output_csv.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_csv, index=False)
    LOGGER.info("Wrote %d rows -> %s", len(df), output_csv)

    desc_df = pd.DataFrame(desc_rows)
    descriptors_csv.parent.mkdir(parents=True, exist_ok=True)
    desc_df.to_csv(descriptors_csv, index=False)
    LOGGER.info("Wrote %d descriptor rows -> %s", len(desc_df), descriptors_csv)
    return df


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="I3DA 2026 paper pipeline: MusicXML -> R1->R2->R3 -> CSV (+OSC).",
    )
    parser.add_argument("score", type=Path,
                        help="Input MusicXML score")
    parser.add_argument("--output", type=Path,
                        default=PIPELINE_ROOT / "outputs" / "paper_pipeline.csv",
                        help="Output CSV path (default: outputs/paper_pipeline.csv)")
    parser.add_argument("--descriptors", type=Path, default=None,
                        help="Chord descriptor table CSV (default: "
                             "<output_stem>_descriptors.csv beside --output)")
    parser.add_argument("--calibrate-x", action="store_true",
                        help="Earlier calibration, no longer in the paper: recentre "
                             "x so the time-weighted scene-wide mean is 0")
    parser.add_argument("--calibrate-front", nargs="?", type=float, const=1.5,
                        default=None, metavar="K",
                        help="Global calibration of the paper: draw the voices toward "
                             "the front with strength K (default 1.5) and keep the "
                             "extremes of the piece in place")
    parser.add_argument("--calibrate-stage", nargs="?", type=float, const=30.0,
                        default=None, metavar="DEGREES",
                        help="Earlier calibration, no longer in the paper: rotate the "
                             "scene so its centre of gravity lies within +-DEGREES of "
                             "the front (default 30)")
    parser.add_argument("--hold-common-tones", action="store_true",
                        help="A voice that keeps the same pitch (pedal, "
                             "common tone, repeated note) keeps its position")
    parser.add_argument("--double-stops", action="store_true",
                        help="Count every pitch of a double stop in tension, "
                             "mean pitch and piece register")
    parser.add_argument("--osc-live", action="store_true",
                        help="After writing the CSV, dispatch it over OSC")
    parser.add_argument("--host", default="127.0.0.1", help="OSC host")
    parser.add_argument("--port", type=int, default=8000, help="OSC port")
    parser.add_argument("--dry-run", action="store_true",
                        help="With --osc-live: log messages without sending")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    run_pipeline(args.score, args.output, args.descriptors, args.calibrate_x,
                 args.hold_common_tones, args.double_stops, args.calibrate_stage,
                 args.calibrate_front)

    if args.osc_live:
        # Lazy import so the CSV-only path does not require pythonosc/Nuendo wiring.
        scripts_dir = PIPELINE_ROOT / "scripts"
        if str(scripts_dir) not in sys.path:
            sys.path.insert(0, str(scripts_dir))
        from send_adm_osc import send_messages  # type: ignore
        send_messages(
            timeline_path=args.output,
            host=args.host,
            port=args.port,
            wait_for_nuendo=False,
            dry_run=args.dry_run,
        )


if __name__ == "__main__":
    main()
