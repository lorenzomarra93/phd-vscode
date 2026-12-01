"""midi_writer.py — Write multi-track MIDI files with notes + CC11 automation.

Produces a Type-1 MIDI file with:
    Track 0: tempo track
    Tracks 1–N: one per part, each on its own MIDI channel,
                with note events (note_on/note_off) and CC11 automation.

Compatible with Nuendo MIDI import for automation lanes.
"""

from __future__ import annotations

from pathlib import Path
from typing import Dict, List, Optional, Tuple

import mido

from bisect import bisect_right

from .xml_parser import NoteEvent


def _cc11_at_tick(timeline: List[Tuple[int, int]], tick: int) -> int:
    """Look up the CC11 value at a given tick via the timeline.

    Uses the most recent CC11 event at or before `tick`.
    """
    if not timeline:
        return 64
    # timeline is sorted by tick; find the rightmost entry <= tick
    idx = bisect_right(timeline, (tick, 999)) - 1
    if idx < 0:
        return timeline[0][1]
    return timeline[idx][1]


def write_midi(
    timelines: Dict[str, List[Tuple[int, int]]],
    ticks_per_beat: int,
    tempo_bpm: float,
    output_path: str,
    notes: Optional[Dict[str, List[NoteEvent]]] = None,
) -> None:
    """Write a multi-track MIDI file with notes and CC11 automation.

    Args:
        timelines:      {part_name: [(tick, cc11_value), ...]} sorted by tick.
        ticks_per_beat:  MIDI PPQ resolution.
        tempo_bpm:       Tempo in beats per minute.
        output_path:     Destination file path.
        notes:           {part_name: [NoteEvent, ...]} optional note data.
    """
    mid = mido.MidiFile(type=1, ticks_per_beat=ticks_per_beat)

    # ── Track 0: Tempo ───────────────────────────────────────────────────
    tempo_track = mido.MidiTrack()
    tempo_track.name = "Tempo"
    tempo_val = mido.bpm2tempo(tempo_bpm)
    tempo_track.append(mido.MetaMessage("set_tempo", tempo=tempo_val, time=0))
    tempo_track.append(mido.MetaMessage("end_of_track", time=0))
    mid.tracks.append(tempo_track)

    # ── Tracks 1–N: notes + CC11 per part ────────────────────────────────
    for ch, (part_name, timeline) in enumerate(timelines.items()):
        track = mido.MidiTrack()
        track.name = part_name
        channel = min(ch, 15)

        # Build a merged list of all MIDI events as (abs_tick, message)
        abs_events: List[Tuple[int, mido.Message]] = []

        # CC11 events
        for abs_tick, cc_val in timeline:
            abs_events.append((abs_tick, mido.Message(
                "control_change",
                control=11,
                value=max(0, min(127, cc_val)),
                channel=channel,
                time=0,
            )))

        # Note events — velocity follows the CC11 curve
        if notes and part_name in notes:
            tpb = ticks_per_beat
            for ne in notes[part_name]:
                on_tick = int(ne.offset_quarters * tpb)
                off_tick = on_tick + max(1, int(ne.duration_quarters * tpb))
                vel = max(1, min(127, _cc11_at_tick(timeline, on_tick)))
                pitch = max(0, min(127, ne.midi_pitch))

                abs_events.append((on_tick, mido.Message(
                    "note_on",
                    note=pitch,
                    velocity=vel,
                    channel=channel,
                    time=0,
                )))
                abs_events.append((off_tick, mido.Message(
                    "note_off",
                    note=pitch,
                    velocity=0,
                    channel=channel,
                    time=0,
                )))

        # Sort by tick (note_off before note_on at same tick for clean gating)
        def _sort_key(item: Tuple[int, mido.Message]) -> Tuple[int, int]:
            tick, msg = item
            # note_off = 0, cc = 1, note_on = 2
            if msg.type == "note_off":
                priority = 0
            elif msg.type == "control_change":
                priority = 1
            else:
                priority = 2
            return (tick, priority)

        abs_events.sort(key=_sort_key)

        # Convert to delta times
        prev_tick = 0
        for abs_tick, msg in abs_events:
            delta = max(0, abs_tick - prev_tick)
            msg.time = delta
            track.append(msg)
            prev_tick = abs_tick

        track.append(mido.MetaMessage("end_of_track", time=0))
        mid.tracks.append(track)

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    mid.save(output_path)
