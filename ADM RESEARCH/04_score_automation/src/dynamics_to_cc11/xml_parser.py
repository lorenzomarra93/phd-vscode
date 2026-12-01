"""xml_parser.py — Extract dynamics and hairpins from MusicXML via music21.

Produces a list of PartDynamicsData, one per part, each containing sorted
dynamic events ready for curve_engine.build_cc11_timeline().
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple

from music21 import converter, dynamics, note, stream, tempo

from .curve_engine import DEFAULT_DYNAMICS_MAP, HAIRPIN_DEFAULT_INCREMENT


@dataclass
class DynamicMark:
    """A single dynamic marking (pp, f, …) at a specific offset."""
    offset_quarters: float
    value: str            # e.g. "pp", "f"


@dataclass
class NoteEvent:
    """A single note with pitch, onset, duration, and velocity."""
    offset_quarters: float
    duration_quarters: float
    midi_pitch: int       # 0–127
    velocity: int         # 0–127


@dataclass
class Hairpin:
    """A crescendo or diminuendo wedge spanning a range."""
    start_quarters: float
    end_quarters: float
    hairpin_type: str     # "crescendo" or "diminuendo"


@dataclass
class PartDynamicsData:
    """All dynamics and note information for one part."""
    part_name: str
    part_index: int
    dynamics: List[DynamicMark] = field(default_factory=list)
    hairpins: List[Hairpin] = field(default_factory=list)
    notes: List[NoteEvent] = field(default_factory=list)
    total_quarters: float = 0.0


@dataclass
class ScoreData:
    """Parsed score metadata + per-part dynamics."""
    parts: List[PartDynamicsData]
    tempo_bpm: float
    ticks_per_beat: int
    total_quarters: float


def parse_musicxml(
    filepath: str,
    ticks_per_beat: int = 480,
) -> ScoreData:
    """Parse a MusicXML file and extract dynamics/hairpins for every part.

    Args:
        filepath:       Path to the .musicxml or .xml file.
        ticks_per_beat: MIDI resolution (PPQ) for tick calculations.

    Returns:
        ScoreData with one PartDynamicsData per instrument.
    """
    score = converter.parse(filepath)

    # ── Tempo ────────────────────────────────────────────────────────────
    bpm = 120.0  # default
    tempos = list(score.flatten().getElementsByClass(tempo.MetronomeMark))
    for t in tempos:
        if t.number is not None:
            bpm = float(t.number)
            break

    total_quarters = float(score.duration.quarterLength)

    # ── Per-part extraction ──────────────────────────────────────────────
    parts_data: List[PartDynamicsData] = []

    for idx, part in enumerate(score.parts):
        pdata = PartDynamicsData(
            part_name=part.partName or f"Part {idx + 1}",
            part_index=idx,
            total_quarters=total_quarters,
        )

        _extract_dynamics(part, pdata)
        _extract_hairpins(part, pdata)
        _extract_notes(part, pdata)

        # Sort by offset
        pdata.dynamics.sort(key=lambda d: d.offset_quarters)
        pdata.hairpins.sort(key=lambda h: h.start_quarters)
        pdata.notes.sort(key=lambda n: n.offset_quarters)

        parts_data.append(pdata)

    return ScoreData(
        parts=parts_data,
        tempo_bpm=bpm,
        ticks_per_beat=ticks_per_beat,
        total_quarters=total_quarters,
    )


def _extract_dynamics(part: stream.Part, pdata: PartDynamicsData) -> None:
    """Extract Dynamic markings with correct absolute offsets."""
    for el in part.recurse():
        if isinstance(el, dynamics.Dynamic):
            abs_offset = float(el.getOffsetInHierarchy(part))
            pdata.dynamics.append(DynamicMark(
                offset_quarters=abs_offset,
                value=el.value,
            ))


def _extract_notes(part: stream.Part, pdata: PartDynamicsData) -> None:
    """Extract all pitched notes with onset, duration, MIDI pitch, and velocity."""
    for el in part.recurse().getElementsByClass(note.Note):
        abs_offset = float(el.getOffsetInHierarchy(part))
        dur = float(el.duration.quarterLength)
        midi_pitch = int(el.pitch.midi)
        vel = int(el.volume.velocity) if el.volume.velocity is not None else 64
        vel = max(1, min(127, vel))
        pdata.notes.append(NoteEvent(
            offset_quarters=abs_offset,
            duration_quarters=dur,
            midi_pitch=midi_pitch,
            velocity=vel,
        ))


def _extract_hairpins(part: stream.Part, pdata: PartDynamicsData) -> None:
    """Extract crescendo/diminuendo wedges with correct spans.

    music21 spanners often report offset 0 for getOffsetInHierarchy,
    so we use the spanner's first element offset as the true start.
    """
    for el in part.recurse():
        if not isinstance(el, (dynamics.Crescendo, dynamics.Diminuendo)):
            continue

        hp_type = "crescendo" if isinstance(el, dynamics.Crescendo) else "diminuendo"

        # Get start offset from the spanner's first spanned element
        abs_offset = _get_wedge_start(el, part)
        dur = float(el.duration.quarterLength)

        # If duration is 0 (common in many exports), estimate it
        if dur <= 0:
            dur = _estimate_hairpin_duration(el, part, abs_offset)

        if dur > 0:
            pdata.hairpins.append(Hairpin(
                start_quarters=abs_offset,
                end_quarters=abs_offset + dur,
                hairpin_type=hp_type,
            ))


def _get_wedge_start(
    wedge: dynamics.DynamicWedge,
    part: stream.Part,
) -> float:
    """Get the true start offset of a wedge from its first spanned element."""
    try:
        first = wedge.getFirst()
        if first is not None:
            return float(first.getOffsetInHierarchy(part))
    except Exception:
        pass
    # Fallback to the wedge's own offset
    return float(wedge.getOffsetInHierarchy(part))


def _estimate_hairpin_duration(
    wedge: dynamics.DynamicWedge,
    part: stream.Part,
    start_offset: float,
) -> float:
    """Estimate duration for wedges reported with 0 duration.

    Scans dynamics for the next marking after start_offset.
    """
    # Try spanner last element
    try:
        last = wedge.getLast()
        if last is not None:
            o2 = float(last.getOffsetInHierarchy(part))
            if o2 > start_offset + 0.01:
                return o2 - start_offset
    except Exception:
        pass

    # Scan for next dynamic after start_offset
    for el in part.recurse():
        if isinstance(el, dynamics.Dynamic):
            el_offset = float(el.getOffsetInHierarchy(part))
            if el_offset > start_offset + 0.01:
                return el_offset - start_offset

    # Last resort: 4 quarter notes (1 measure of 4/4)
    return 4.0


def build_events_for_part(
    pdata: PartDynamicsData,
    dynamics_map: Dict[str, int],
    ticks_per_beat: int = 480,
) -> Tuple[List[Tuple[int, int, bool]], int]:
    """Convert parsed dynamics/hairpins into event tuples for curve_engine.

    Handles cases where a hairpin starts mid-interval between two dynamics
    by inserting a hold event at the hairpin start tick.

    Returns:
        (events, total_ticks) where events is
        [(tick, cc11_value, is_hairpin_transition), ...] sorted by tick.
    """
    total_ticks = int(pdata.total_quarters * ticks_per_beat)

    # Build hairpin intervals in ticks
    hairpin_intervals: List[Tuple[int, int, str]] = []
    for hp in pdata.hairpins:
        st = int(hp.start_quarters * ticks_per_beat)
        et = int(hp.end_quarters * ticks_per_beat)
        hairpin_intervals.append((st, et, hp.hairpin_type))

    # Build anchor points from dynamics
    anchors: List[Tuple[int, str]] = []
    for dm in pdata.dynamics:
        tick = int(dm.offset_quarters * ticks_per_beat)
        anchors.append((tick, dm.value))

    if not anchors:
        return [(0, dynamics_map.get("mp", 64), False)], total_ticks

    # Deduplicate anchors at the same tick (keep the last one)
    deduped: Dict[int, str] = {}
    for tick, val in anchors:
        deduped[tick] = val
    anchors = sorted(deduped.items())

    # Build events with proper hairpin handling
    events: List[Tuple[int, int, bool]] = []

    for i, (tick, dyn_val) in enumerate(anchors):
        cc_val = dynamics_map.get(dyn_val, 64)

        if i == 0:
            events.append((tick, cc_val, False))
            continue

        prev_tick = anchors[i - 1][0]
        prev_cc = dynamics_map.get(anchors[i - 1][1], 64)

        # Find hairpin that ends at (or near) this dynamic
        hp = _find_hairpin_ending_at(tick, hairpin_intervals)

        if hp is not None:
            hp_start, hp_end, _ = hp
            if hp_start > prev_tick + 10:
                # Hairpin starts AFTER the previous dynamic:
                # insert a hold event at hairpin start, then smooth curve
                events.append((hp_start, prev_cc, False))
            events.append((tick, cc_val, True))
        else:
            # No hairpin — step transition
            events.append((tick, cc_val, False))

    # Handle hairpins that extend beyond the last explicit dynamic
    if hairpin_intervals and anchors:
        last_anchor_tick = anchors[-1][0]
        last_anchor_cc = dynamics_map.get(anchors[-1][1], 64)

        for hp_start, hp_end, hp_type in hairpin_intervals:
            if hp_start >= last_anchor_tick and hp_end > last_anchor_tick:
                if hp_type == "crescendo":
                    target = min(127, last_anchor_cc + HAIRPIN_DEFAULT_INCREMENT)
                else:
                    target = max(0, last_anchor_cc - HAIRPIN_DEFAULT_INCREMENT)

                if hp_start > last_anchor_tick:
                    events.append((hp_start, last_anchor_cc, False))
                events.append((hp_end, target, True))

    events.sort(key=lambda e: e[0])
    return events, total_ticks


def _find_hairpin_ending_at(
    tick: int,
    intervals: List[Tuple[int, int, str]],
    tolerance: int = 20,
) -> Optional[Tuple[int, int, str]]:
    """Find a hairpin whose end tick is at or near the given tick."""
    for hp in intervals:
        hp_start, hp_end, hp_type = hp
        if abs(hp_end - tick) <= tolerance:
            return hp
    return None
