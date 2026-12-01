"""free_projection.py — CRE geometry v2: per-voice 3D spatial projection.

The harmonic figure becomes a 3D spatial figure. For each chord event and each
voice:
- R1 (x): CHROMA — pitch class projected linearly onto [-1, +1]:
          x_i = -1 + 2 * (p_i mod 12) / 11.
          Captures the HARMONIC CLASS of the voice, octave-invariant. Two
          voices an octave apart share the same x; voices on different pitch
          classes occupy different positions on a chromatic axis.
- R2 (y): DYNAMICS — y_i = -1 + 2 * velocity_i  (forte = +1 close, piano = -1 far).
- R3 (z): REGISTER — z_i = (p_i - p_min_piece) / (p_max_piece - p_min_piece).
          Low absolute pitch at z=0 (floor), high at z=1 (overhead).

R1 and R3 together decouple two musical dimensions that are intrinsically
independent — chroma (cyclic, octave-equivalent) and register (linear, octave-
sensitive) — onto two orthogonal spatial axes. The resulting 3D figure varies
non-redundantly in both axes: octave doublings sit vertically aligned;
chromatically distant voices spread horizontally; the chord's voicing produces
a true 3D scatter, not a diagonal ramp.

Resting voices hold their last x and z. Per-event mean(x) is not structurally
zero (depends on the chord's pitch-class distribution); over a piece with
balanced pitch-class usage, the global mean approaches zero statistically.
"""

from __future__ import annotations

import logging
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import numpy as np
import pandas as pd
from music21 import chord as m21_chord, converter, stream

from cre.rule_engine import (
    DynamicEvent,
    _build_part_to_object_map,
    _last_before,
    build_tempo_spans,
    extract_dynamic_events,
    offset_to_seconds,
)

LOGGER = logging.getLogger(__name__)


@dataclass
class VoicedChordEvent:
    """One snapshot of the score: per-voice active pitch at a given moment."""
    measure: int
    beat: float
    timestamp_s: float
    abs_offset: float
    voice_pitches: Dict[str, Optional[int]] = field(default_factory=dict)


def _collect_part_notes(
    score_obj: stream.Score,
    part_to_object: Dict[str, str],
) -> Dict[str, List[Tuple[float, float, Optional[int]]]]:
    """For each object_id, return a list of (start_offset, end_offset, midi_pitch).

    Rests are recorded with midi=None. Chords within a single part collapse to
    their top note (the "voice" per part is treated as monophonic).
    """
    part_notes: Dict[str, List[Tuple[float, float, Optional[int]]]] = {}
    for part in score_obj.parts:
        obj_id = part_to_object.get(part.partName or "", None)
        if obj_id is None:
            obj_id = part_to_object.get(
                part.partAbbreviation or "", f"part_{part.id}"
            )
        notes_list: List[Tuple[float, float, Optional[int]]] = []
        for n in part.recurse().notesAndRests:
            try:
                n_offset = float(n.getOffsetInHierarchy(score_obj))
            except Exception:
                n_offset = float(n.offset)
            n_dur = float(n.duration.quarterLength)
            if n.isRest:
                notes_list.append((n_offset, n_offset + n_dur, None))
                continue
            if hasattr(n, "pitch") and n.pitch is not None:
                midi: Optional[int] = int(n.pitch.midi)
            elif getattr(n, "pitches", None):
                midi = int(max(p.midi for p in n.pitches))
            else:
                continue
            notes_list.append((n_offset, n_offset + n_dur, midi))
        notes_list.sort(key=lambda x: x[0])
        part_notes[obj_id] = notes_list
    return part_notes


def _active_pitch_at(
    notes_list: List[Tuple[float, float, Optional[int]]],
    abs_offset: float,
) -> Optional[int]:
    """Return the MIDI pitch active at abs_offset, or None if resting / no note."""
    active: Optional[int] = None
    for start, end, midi in notes_list:
        if start > abs_offset + 1e-6:
            break
        if end > abs_offset + 1e-6:
            active = midi  # midi may be None if this slot is a rest
    return active


def extract_voiced_chord_events(score_obj: stream.Score) -> List[VoicedChordEvent]:
    """Walk through chordify events and record per-voice active pitch at each."""
    spans = build_tempo_spans(score_obj)
    part_to_object = _build_part_to_object_map(score_obj)
    part_notes = _collect_part_notes(score_obj, part_to_object)

    chords_stream = score_obj.chordify()
    events: List[VoicedChordEvent] = []
    for elem in chords_stream.recurse().getElementsByClass(m21_chord.Chord):
        if not elem.pitches:
            continue
        try:
            abs_offset = float(elem.getOffsetInHierarchy(chords_stream))
        except Exception:
            abs_offset = float(elem.offset)
        ts = offset_to_seconds(abs_offset, spans)

        voice_pitches: Dict[str, Optional[int]] = {}
        for obj_id, notes_list in part_notes.items():
            voice_pitches[obj_id] = _active_pitch_at(notes_list, abs_offset)

        events.append(VoicedChordEvent(
            measure=int(elem.measureNumber or 0),
            beat=float(elem.beat or 0.0),
            timestamp_s=ts,
            abs_offset=abs_offset,
            voice_pitches=voice_pitches,
        ))

    LOGGER.info("Extracted %d voiced chord events", len(events))
    return events


def pitch_to_chroma_x(pitch: Optional[int]) -> Optional[float]:
    """Linear chroma mapping: pitch class → x ∈ [-1, +1].

        PC=0  (C)  → -1.0
        PC=6  (F#) → +0.091
        PC=11 (B)  → +1.0

    Octave-invariant: two voices an octave apart share the same x.
    """
    if pitch is None:
        return None
    pc = int(pitch) % 12
    return -1.0 + 2.0 * pc / 11.0


def compute_chroma_x_timeline(
    voiced_events: List[VoicedChordEvent],
) -> Dict[float, Dict[str, float]]:
    """For each event timestamp, compute per-voice x via chroma mapping.

    Resting voices hold their last x. Single-active and zero-active events
    leave x untouched for inactive voices.
    """
    result: Dict[float, Dict[str, float]] = {}
    last_x: Dict[str, float] = {}

    for ev in voiced_events:
        new_state = dict(last_x)
        for obj_id, pitch in ev.voice_pitches.items():
            x = pitch_to_chroma_x(pitch)
            if x is not None:
                new_state[obj_id] = x
                last_x[obj_id] = x
            # else: voice is resting; new_state already inherits last_x value
        result[ev.timestamp_s] = new_state

    return result


def dynamics_to_y(velocity: float) -> float:
    """forte = +1 (close to listener, front), piano = -1 (far, rear)."""
    return float(np.clip(-1.0 + 2.0 * velocity, -1.0, 1.0))


def compute_piece_pitch_range(voiced_events: List[VoicedChordEvent]) -> Tuple[int, int]:
    """Return (p_min, p_max) over all active voice pitches in the piece.

    These define the global register span used by R3 to compute z (height):
    the lowest pitch in the piece lands at z=0 (floor), the highest at z=1
    (overhead). All other voices interpolate linearly.
    """
    all_pitches: List[int] = []
    for ev in voiced_events:
        for p in ev.voice_pitches.values():
            if p is not None:
                all_pitches.append(p)
    if not all_pitches:
        return 0, 0
    return min(all_pitches), max(all_pitches)


def pitch_to_z(pitch: Optional[int], p_min: int, p_max: int) -> Optional[float]:
    """Global register projection: low pitch → z=0 (floor), high → z=1 (overhead)."""
    if pitch is None or p_max == p_min:
        return None
    return float(np.clip((pitch - p_min) / (p_max - p_min), 0.0, 1.0))


def build_free_projection_timeline(
    voiced_events: List[VoicedChordEvent],
    dynamic_events: List[DynamicEvent],
) -> Tuple[pd.DataFrame, float]:
    """Produce the per-object spatial timeline DataFrame.

    R1 (x): chroma — pitch class linearly mapped to [-1, +1].
    R2 (y): dynamics — forte=close=+1, piano=far=-1.
    R3 (z): register — lowest pitch of piece=0, highest=1; resting voices hold
            their last z value.
    """
    p_min, p_max = compute_piece_pitch_range(voiced_events)
    LOGGER.info(
        "R1 (x) = chroma:  PC=0 → x=-1,  PC=11 → x=+1  (linear, octave-invariant)"
    )
    LOGGER.info(
        "R3 (z) = register:  pitch %d → z=0 (floor),  pitch %d → z=1 (overhead)",
        p_min, p_max,
    )

    x_timeline = compute_chroma_x_timeline(voiced_events)
    alpha = 0.0  # legacy return value, no longer used

    dyn_by_object: Dict[str, List[DynamicEvent]] = {}
    for de in sorted(dynamic_events, key=lambda d: d.timestamp_s):
        dyn_by_object.setdefault(de.object_id, []).append(de)

    last_z: Dict[str, float] = {}
    rows: List[Dict] = []
    for ev in voiced_events:
        x_state = x_timeline[ev.timestamp_s]
        for obj_id, pitch in ev.voice_pitches.items():
            x = x_state.get(obj_id, 0.0)
            active_dyn = _last_before(dyn_by_object.get(obj_id, []), ev.timestamp_s)
            velocity = active_dyn.velocity if active_dyn else 0.5
            dyn_sym = active_dyn.dynamic_symbol if active_dyn else "mp"
            y = dynamics_to_y(velocity)
            z_active = pitch_to_z(pitch, p_min, p_max)
            if z_active is not None:
                z = z_active
                last_z[obj_id] = z
            else:
                z = last_z.get(obj_id, 0.5)  # default: listener plane / mid-height
            rows.append({
                "timestamp_s":    round(ev.timestamp_s, 4),
                "measure":        ev.measure,
                "beat":           round(ev.beat, 4),
                "object_id":      obj_id,
                "pitch_midi":     pitch if pitch is not None else "",
                "is_active":      pitch is not None,
                "velocity":       round(velocity, 4),
                "dynamic_symbol": dyn_sym,
                "x":              round(x, 4),
                "y":              round(y, 4),
                "z":              round(z, 4),
            })

    df = pd.DataFrame(rows)
    return df, alpha


def run_pipeline(score_path: Path, output_csv: Optional[Path] = None) -> Tuple[pd.DataFrame, float]:
    """Convenience entry point: parse score, build timeline, optionally save CSV."""
    score_obj = converter.parse(score_path)
    voiced = extract_voiced_chord_events(score_obj)
    dyn = extract_dynamic_events(score_obj)
    df, alpha = build_free_projection_timeline(voiced, dyn)
    if output_csv is not None:
        output_csv.parent.mkdir(parents=True, exist_ok=True)
        df.to_csv(output_csv, index=False)
        LOGGER.info("Saved timeline → %s  (%d rows)", output_csv, len(df))
    return df, alpha
