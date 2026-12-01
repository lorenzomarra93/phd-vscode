"""curve_engine.py — Curve math and CC11 timeline generation.

Provides 7 curve types for interpolating between dynamic levels:
    - Linear
    - Exponential  soft / medium / hard  (convex: slow start, fast finish)
    - Logarithmic  soft / medium / hard  (concave: fast start, slow finish)
"""

from __future__ import annotations

import math
from enum import Enum
from typing import Dict, List, Tuple


class CurveType(Enum):
    LINEAR = "Linear"
    EXP_SOFT = "Exp Soft"
    EXP_MEDIUM = "Exp Medium"
    EXP_HARD = "Exp Hard"
    LOG_SOFT = "Log Soft"
    LOG_MEDIUM = "Log Medium"
    LOG_HARD = "Log Hard"


# Exponent values for power curves (convex: t^n, slow start)
_EXP_POWERS = {
    CurveType.EXP_SOFT: 1.5,
    CurveType.EXP_MEDIUM: 2.5,
    CurveType.EXP_HARD: 4.0,
}

# Logarithm bases for concave curves (fast start)
_LOG_BASES = {
    CurveType.LOG_SOFT: 3.0,
    CurveType.LOG_MEDIUM: 10.0,
    CurveType.LOG_HARD: 50.0,
}


def apply_curve(t: float, curve_type: CurveType) -> float:
    """Map t in [0,1] -> [0,1] using the specified curve shape.

    For crescendo (start < end): the curve shape directly determines
    the acceleration profile of the rise.
    For diminuendo (start > end): the caller handles the sign;
    this function always maps [0,1] -> [0,1].
    """
    t = max(0.0, min(1.0, t))

    if curve_type == CurveType.LINEAR:
        return t

    if curve_type in _EXP_POWERS:
        return t ** _EXP_POWERS[curve_type]

    if curve_type in _LOG_BASES:
        base = _LOG_BASES[curve_type]
        return math.log(1.0 + t * (base - 1.0)) / math.log(base)

    return t


# ── Default dynamics → CC11 mapping ──────────────────────────────────────

DEFAULT_DYNAMICS_MAP: Dict[str, int] = {
    "pppp": 8,
    "ppp": 16,
    "pp": 33,
    "p": 49,
    "mp": 64,
    "mf": 80,
    "f": 96,
    "ff": 112,
    "fff": 127,
    "ffff": 127,
}

# How much CC11 to add/subtract when a hairpin has no explicit target
HAIRPIN_DEFAULT_INCREMENT = 30


def interpolate_cc11(
    start_val: int,
    end_val: int,
    num_ticks: int,
    curve_type: CurveType,
) -> List[int]:
    """Generate CC11 values for a transition segment (1 value per tick).

    Args:
        start_val:  CC11 at the beginning of the transition.
        end_val:    CC11 at the end of the transition.
        num_ticks:  Number of ticks in the transition (>= 1).
        curve_type: Shape of the interpolation curve.

    Returns:
        List of CC11 values (length = num_ticks), each clamped to [0, 127].
    """
    if num_ticks <= 0:
        return []
    if num_ticks == 1:
        return [max(0, min(127, end_val))]

    result: List[int] = []
    for i in range(num_ticks):
        t = i / (num_ticks - 1)          # linear progress 0..1
        shaped = apply_curve(t, curve_type)
        val = start_val + (end_val - start_val) * shaped
        result.append(max(0, min(127, int(round(val)))))
    return result


def build_cc11_timeline(
    events: List[Tuple[int, int, bool]],
    total_ticks: int,
    curve_type: CurveType,
    step_transition_ticks: int = 48,
) -> List[Tuple[int, int]]:
    """Build a complete CC11 timeline from parsed dynamic events.

    Args:
        events: Sorted list of (tick, cc11_value, is_hairpin_transition).
            - When is_hairpin_transition is True, the segment FROM the
              previous event TO this event is a smooth curve.
            - When False, a brief step transition is used.
        total_ticks: Total duration of the piece in ticks.
        curve_type:  Curve shape for smooth transitions.
        step_transition_ticks: Duration of the brief step for sudden
            dynamic changes (no hairpin).

    Returns:
        List of (tick, cc11_value) suitable for MIDI writing.
        Only emits events when the value changes (plus endpoints).
    """
    if not events:
        return []

    timeline: List[Tuple[int, int]] = []
    prev_tick = 0
    prev_val = events[0][1]

    # Emit starting value
    timeline.append((events[0][0], prev_val))
    prev_tick = events[0][0]

    for idx in range(1, len(events)):
        tick, cc_val, is_hairpin = events[idx]

        if is_hairpin:
            # Smooth transition from prev to current
            num = max(1, tick - prev_tick)
            curve = interpolate_cc11(prev_val, cc_val, num, curve_type)
            _append_curve(timeline, prev_tick, curve)
        else:
            # Hold prev value until just before the new dynamic
            transition_start = max(prev_tick, tick - step_transition_ticks)
            num = max(1, tick - transition_start)
            curve = interpolate_cc11(prev_val, cc_val, num, CurveType.LINEAR)
            _append_curve(timeline, transition_start, curve)

        prev_tick = tick
        prev_val = cc_val

    # Hold final value to the end
    if prev_tick < total_ticks:
        timeline.append((total_ticks, prev_val))

    return timeline


def _append_curve(
    timeline: List[Tuple[int, int]],
    start_tick: int,
    values: List[int],
) -> None:
    """Append curve values to timeline, skipping duplicates."""
    last_val = timeline[-1][1] if timeline else -1
    for i, val in enumerate(values):
        if val != last_val:
            timeline.append((start_tick + i, val))
            last_val = val
