"""cc11_curve_reshaper.py — Reshapes CC11 automation curves in MIDI files.

Reads a MIDI file exported from Dorico, detects crescendo/diminuendo segments
(monotonic runs of CC11 values), and replaces their linear interpolation with
a logarithmic curve — matching natural human loudness perception.

Curve shapes:
    crescendo  (val rising)  → logarithmic:  fast rise early, then flattens
    diminuendo (val falling) → mirror image: slow fall early, then steepens

The logarithmic mapping used is:
    t_log = log(1 + t * (BASE - 1)) / log(BASE)
    where t ∈ [0, 1] is the linear position along the segment,
    and BASE controls the curve steepness (default: 10).

Usage:
    python src/cc11_curve_reshaper.py --input data/midi/quartetdebussy.mid
    python src/cc11_curve_reshaper.py --input data/midi/quartetdebussy.mid --base 20 --min-points 8
"""

from __future__ import annotations

import argparse
import logging
import math
from pathlib import Path
from typing import List, Tuple

import mido

LOGGER = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")

# ──────────────────────────────────────────────
# CURVE MATH
# ──────────────────────────────────────────────

def log_curve(t: float, base: float = 10.0) -> float:
    """Map t ∈ [0,1] → [0,1] with a logarithmic curve.

    t=0 → 0, t=1 → 1.
    For base > 1: fast rise at the start, then flattens.
    This is the natural shape for a crescendo (perceived loudness).
    """
    return math.log(1.0 + t * (base - 1.0)) / math.log(base)


def mirror_log_curve(t: float, base: float = 10.0) -> float:
    """Mirror of log_curve: slow fall at start, steepens toward end.

    Used for diminuendo: t=0 → 1, t=1 → 0.
    """
    return 1.0 - log_curve(1.0 - t, base)


def reshape_segment(
    values: List[int],
    direction: int,   # +1 = crescendo, -1 = diminuendo
    base: float = 10.0,
) -> List[int]:
    """Reshape a list of CC11 values from linear to logarithmic.

    Preserves the exact start and end values; only the intermediate
    points are recalculated.

    Args:
        values:    List of CC11 integer values [0–127] for the segment.
        direction: +1 for crescendo (rising), -1 for diminuendo (falling).
        base:      Logarithm base controlling curve steepness.

    Returns:
        New list of CC11 values with logarithmic interpolation.
    """
    n = len(values)
    if n < 2:
        return values

    v_start = values[0]
    v_end   = values[-1]

    reshaped = []
    for i, _ in enumerate(values):
        t_linear = i / (n - 1)  # 0.0 … 1.0

        if direction > 0:
            # crescendo: logarithmic
            t_shaped = log_curve(t_linear, base)
        else:
            # diminuendo: mirror logarithmic
            t_shaped = mirror_log_curve(t_linear, base)

        val = v_start + (v_end - v_start) * t_shaped
        reshaped.append(int(round(max(0, min(127, val)))))

    return reshaped


# ──────────────────────────────────────────────
# SEGMENT DETECTION
# ──────────────────────────────────────────────

def detect_hairpin_segments(
    cc11_timeline: List[Tuple[int, int]],   # [(abs_tick, value), ...]
    min_points: int = 6,
) -> List[Tuple[int, int, int]]:
    """Detect monotonic crescendo/diminuendo runs in a CC11 timeline.

    A segment is a consecutive sequence of CC11 events where all
    value changes share the same sign (all rising or all falling),
    with at least `min_points` events.

    Args:
        cc11_timeline: List of (absolute_tick, cc11_value) tuples, sorted by tick.
        min_points:    Minimum number of CC11 events to consider a segment.

    Returns:
        List of (start_index, end_index, direction) tuples.
        direction: +1 = crescendo, -1 = diminuendo.
    """
    segments = []
    n = len(cc11_timeline)
    i = 0

    while i < n - 1:
        # Determine direction from first non-zero delta
        direction = 0
        j = i
        while j < n - 1:
            delta = cc11_timeline[j + 1][1] - cc11_timeline[j][1]
            if delta > 0:
                direction = +1
                break
            elif delta < 0:
                direction = -1
                break
            j += 1

        if direction == 0:
            break

        # Extend the run while direction is maintained
        k = j
        while k < n - 1:
            delta = cc11_timeline[k + 1][1] - cc11_timeline[k][1]
            # Allow delta == 0 (plateau) only if next step continues the direction
            if direction > 0 and delta < 0:
                break
            if direction < 0 and delta > 0:
                break
            k += 1

        run_length = k - j + 1
        if run_length >= min_points:
            segments.append((j, k, direction))
            i = k + 1
        else:
            i = j + 1

    return segments


# ──────────────────────────────────────────────
# MIDI PROCESSING
# ──────────────────────────────────────────────

def process_track(
    track: mido.MidiTrack,
    min_points: int = 6,
    base: float = 10.0,
) -> Tuple[mido.MidiTrack, int]:
    """Process a single MIDI track: detect and reshape CC11 hairpin segments.

    Args:
        track:      Input mido MidiTrack.
        min_points: Minimum CC11 events to qualify as a hairpin segment.
        base:       Logarithm base for curve shaping.

    Returns:
        (new_track, n_reshaped) — new track with reshaped curves, and count
        of segments reshaped.
    """
    # ── 1. Build absolute-tick index of all CC11 messages ─────────────────
    abs_tick = 0
    cc11_indices: List[int] = []       # index into track message list
    cc11_timeline: List[Tuple[int, int]] = []  # (abs_tick, value)
    msg_abs_ticks: List[int] = []      # abs tick for every message

    for idx, msg in enumerate(track):
        abs_tick += msg.time
        msg_abs_ticks.append(abs_tick)
        if not msg.is_meta and hasattr(msg, 'control') and msg.control == 11:
            cc11_indices.append(idx)
            cc11_timeline.append((abs_tick, msg.value))

    if len(cc11_timeline) < min_points:
        return track, 0

    # ── 2. Detect hairpin segments ─────────────────────────────────────────
    segments = detect_hairpin_segments(cc11_timeline, min_points)
    if not segments:
        return track, 0

    # ── 3. Build a mutable copy of CC11 values indexed by cc11_indices ──
    new_cc11_values = {idx: track[idx].value for idx in cc11_indices}

    # ── 4. Reshape each segment ────────────────────────────────────────────
    n_reshaped = 0
    for seg_start, seg_end, direction in segments:
        # Map segment positions back to track message indices
        msg_indices = cc11_indices[seg_start: seg_end + 1]
        original_values = [track[mi].value for mi in msg_indices]

        reshaped_values = reshape_segment(original_values, direction, base)

        label = "crescendo" if direction > 0 else "diminuendo"
        LOGGER.info(
            "  %s: %d pts, val %d→%d  (log base=%.0f)",
            label, len(original_values),
            original_values[0], original_values[-1], base,
        )

        for mi, new_val in zip(msg_indices, reshaped_values):
            new_cc11_values[mi] = new_val

        n_reshaped += 1

    # ── 5. Rebuild the track with updated CC11 values ──────────────────────
    new_track = mido.MidiTrack()
    new_track.name = track.name

    # Recompute delta times from scratch using the original structure
    prev_abs = 0
    for idx, msg in enumerate(track):
        abs_t = msg_abs_ticks[idx]
        delta = abs_t - prev_abs

        if idx in new_cc11_values:
            new_msg = msg.copy(value=new_cc11_values[idx], time=delta)
        else:
            new_msg = msg.copy(time=delta)

        new_track.append(new_msg)
        prev_abs = abs_t

    return new_track, n_reshaped


def process_midi_file(
    input_path: Path,
    output_path: Path,
    min_points: int = 6,
    base: float = 10.0,
) -> None:
    """Load a MIDI file, reshape all CC11 hairpin curves, and save.

    Args:
        input_path:  Path to the original MIDI file (Dorico export).
        output_path: Path for the reshaped output MIDI file.
        min_points:  Minimum CC11 events to qualify as a hairpin segment.
        base:        Logarithm base for curve shaping (higher = sharper knee).
    """
    LOGGER.info("Loading: %s", input_path)
    mid = mido.MidiFile(input_path)

    new_tracks = []
    total_reshaped = 0

    for i, track in enumerate(mid.tracks):
        if track.name:
            LOGGER.info("Track %d: \"%s\"", i, track.name)
        segments_in_track = 0

        new_track, n = process_track(track, min_points=min_points, base=base)
        new_tracks.append(new_track)
        segments_in_track += n
        total_reshaped += n

        if track.name and segments_in_track > 0:
            LOGGER.info("  → %d segments reshaped", segments_in_track)

    # Build output MIDI preserving type and ticks_per_beat
    out_mid = mido.MidiFile(type=mid.type, ticks_per_beat=mid.ticks_per_beat)
    for t in new_tracks:
        out_mid.tracks.append(t)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    out_mid.save(str(output_path))

    LOGGER.info("Done — %d segments reshaped total", total_reshaped)
    LOGGER.info("Saved: %s", output_path)


# ──────────────────────────────────────────────
# CLI
# ──────────────────────────────────────────────

def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description="Reshape CC11 hairpin curves in MIDI files from linear to logarithmic.",
        formatter_class=argparse.RawTextHelpFormatter,
    )
    p.add_argument(
        "--input", "-i", required=True,
        help="Input MIDI file (Dorico export)",
    )
    p.add_argument(
        "--output", "-o", default=None,
        help="Output MIDI file (default: <input>_log.mid)",
    )
    p.add_argument(
        "--base", type=float, default=10.0,
        help="Logarithm base for curve shaping (default: 10). Higher = sharper knee.",
    )
    p.add_argument(
        "--min-points", type=int, default=6,
        help="Minimum CC11 events to qualify as a hairpin (default: 6).",
    )
    return p.parse_args()


def main() -> None:
    args = parse_args()

    input_path = Path(args.input).expanduser().resolve()
    if not input_path.exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    if args.output:
        output_path = Path(args.output).expanduser().resolve()
    else:
        output_path = input_path.parent / (input_path.stem + "_log.mid")

    process_midi_file(
        input_path  = input_path,
        output_path = output_path,
        min_points  = args.min_points,
        base        = args.base,
    )


if __name__ == "__main__":
    main()
