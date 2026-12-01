"""calibration.py -- global spatial calibration stage (post-CRE).

The three rules R1->R2->R3 (paper_rules.py) are *local*: each acts on a single
chord event, in isolation. Some compositional constraints, however, are
*global* -- they can only be evaluated over the whole piece. Horizontal balance
is the canonical example: a composer may require that, across the entire work,
the spatial scene carry no net left/right bias, so that the image stays centred
regardless of which pitch classes the music happens to use.

This module implements that constraint as a calibration stage applied to the
*finished* timeline, after R1->R2->R3. Conceptually it belongs to the L1 layer
(the composer declares the constraint) and is executed at L3 over the global
timeline rather than per chord event. R1->R2->R3 are left untouched.

`attract_to_front` is the operation the paper uses: it keeps the widest positions of
the piece on each side and draws every other voice toward the front along an
exponential curve. It changes azimuth only, so distance and height stay as
R1->R2->R3 produced them, and the voices keep their side.

Two earlier stages stay available and are no longer in the paper. `rotate_into_stage`
rotates the scene until its centre of gravity lies within +-30 degrees of the front;
it keeps every relation between voices but does not favour the front. `recenter_axis`
shifts and compresses x to a mean of 0, which breaks the link between dynamics and
distance.
"""

from __future__ import annotations

from typing import Dict, Mapping, Tuple

import numpy as np
import pandas as pd


def event_durations(timestamps: np.ndarray) -> Dict[float, float]:
    """Map each chord-event timestamp to its sustained duration in seconds.

    A held position counts for as long as it is on screen, so calibration must
    weight each event by how long it lasts. The duration of an event is the gap
    to the next event; the final event is given the median gap as a sensible
    sustain.
    """
    ts = np.sort(np.unique(np.asarray(timestamps, dtype=float)))
    if len(ts) == 0:
        return {}
    if len(ts) == 1:
        return {float(ts[0]): 1.0}
    gaps = np.diff(ts)
    dur = {float(t): float(g) for t, g in zip(ts[:-1], gaps)}
    dur[float(ts[-1])] = float(np.median(gaps))
    return dur


def recenter_axis(
    timeline: pd.DataFrame,
    axis: str = "x",
    target_mean: float = 0.0,
) -> Tuple[pd.DataFrame, Dict[str, float]]:
    """Recenter ``axis`` so its time-weighted scene-wide mean equals ``target_mean``.

    Two steps:
      1. Rigid shift -- subtract the time-weighted mean so the new mean equals
         ``target_mean`` (0 = perfectly balanced left/right).
      2. Fit-to-bounds -- if the shift pushes any value past [-1, 1], scale the
         axis about ``target_mean`` to bring the peak back to 1. Scaling about
         the mean preserves the mean, so the balance guarantee survives and no
         clipping (which would reintroduce a bias) is needed.

    Only the requested axis is altered: y (front/back) and z (height) are left
    exactly as R1->R2->R3 produced them, so the consonance-in-front and
    register-to-height semantics are untouched.

    Returns the calibrated timeline (a copy) and a report dict with the mean
    before/after, the applied shift and scale -- ready for logging and for the
    paper's before/after numbers.
    """
    if axis not in timeline.columns:
        raise KeyError(f"axis {axis!r} not in timeline columns")

    df = timeline.copy()
    dur = event_durations(df["timestamp_s"].values)
    w = df["timestamp_s"].map(dur).to_numpy(dtype=float)
    values = df[axis].to_numpy(dtype=float)

    mean_before = float(np.average(values, weights=w))

    # Step 1 -- rigid shift to the target mean.
    shift = mean_before - target_mean
    centred = values - shift

    # Step 2 -- scale about the target mean only if we left the ADM cube.
    peak = float(np.max(np.abs(centred - target_mean))) if len(centred) else 0.0
    bound = 1.0 - abs(target_mean)
    scale = 1.0
    if peak > bound and peak > 0.0:
        scale = bound / peak
        centred = target_mean + (centred - target_mean) * scale

    df[axis] = centred
    mean_after = float(np.average(centred, weights=w))

    report = {
        "axis": axis,
        "target_mean": target_mean,
        "mean_before": mean_before,
        "mean_after": mean_after,
        "shift": shift,
        "scale": scale,
    }
    return df, report


def scene_direction(timeline: pd.DataFrame) -> float:
    """Direction of the scene's centre of gravity, in degrees from the front.

    Negative values lie on the left. Each position is weighted by how long it is held.
    """
    dur = event_durations(timeline["timestamp_s"].values)
    w = timeline["timestamp_s"].map(dur).to_numpy(dtype=float)
    mean_x = np.average(timeline["x"].to_numpy(dtype=float), weights=w)
    mean_y = np.average(timeline["y"].to_numpy(dtype=float), weights=w)
    return float(np.degrees(np.arctan2(mean_x, mean_y)))


def _rotated(timeline: pd.DataFrame, degrees: float) -> pd.DataFrame:
    """Rotate every position about the vertical axis. Positive angles turn the scene to the right."""
    a = np.radians(degrees)
    x = timeline["x"].to_numpy(dtype=float)
    y = timeline["y"].to_numpy(dtype=float)
    df = timeline.copy()
    df["x"] = x * np.cos(a) + y * np.sin(a)
    df["y"] = -x * np.sin(a) + y * np.cos(a)
    return df


def rotate_into_stage(
    timeline: pd.DataFrame,
    tension: Mapping[float, float],
    limit_deg: float = 30.0,
    consonant_t: float = 0.2,
) -> Tuple[pd.DataFrame, Dict[str, float]]:
    """Rotate the scene so its centre of gravity lies within +-``limit_deg`` of the front.

    A scene already inside the limit stays as it is. Otherwise the rotation brings the
    direction exactly to the limit. It is reduced only if it would put more voices of
    consonant chords (t < ``consonant_t``) behind the listener, or take every voice of
    the tension peak out of the rear; only the rotation applied counts, not the angles
    in between.

    ``tension`` maps each event time, rounded to 2 decimals, to its harmonic tension.
    Returns the calibrated timeline (a copy) and a report for the log and the paper.
    """
    direction = scene_direction(timeline)
    needed = 0.0
    if abs(direction) > limit_deg:
        needed = -np.sign(direction) * (abs(direction) - limit_deg)

    t = timeline["timestamp_s"].round(2).map(tension).to_numpy(dtype=float)
    consonant = t < consonant_t
    peak = t >= np.nanmax(t) - 1e-9

    def rear_counts(df: pd.DataFrame) -> Tuple[int, int]:
        rear = df["y"].to_numpy(dtype=float) < -1e-9
        return int((rear & consonant).sum()), int((rear & peak).sum())

    consonant_before, peak_before = rear_counts(timeline)

    def acceptable(degrees: float) -> bool:
        consonant_after, peak_after = rear_counts(_rotated(timeline, degrees))
        return consonant_after <= consonant_before and (peak_before == 0 or peak_after > 0)

    applied = needed
    while abs(applied) > 0 and not acceptable(applied):
        applied = float(np.sign(applied) * max(abs(applied) - 0.1, 0.0))

    df = _rotated(timeline, applied)
    report = {
        "limit_deg": limit_deg,
        "direction_before": direction,
        "direction_after": scene_direction(df),
        "needed_deg": float(needed),
        "applied_deg": float(applied),
    }
    return df, report


def _angle_from_front(timeline: pd.DataFrame) -> np.ndarray:
    """Azimuth of each position in degrees: 0 at the front, positive to the right."""
    return np.degrees(np.arctan2(timeline["x"].to_numpy(dtype=float),
                                 timeline["y"].to_numpy(dtype=float)))


def _attracted(timeline: pd.DataFrame, k: float) -> pd.DataFrame:
    """Apply the exponential attraction with strength ``k``; radius and z do not change."""
    psi = _angle_from_front(timeline)
    x = timeline["x"].to_numpy(dtype=float)
    y = timeline["y"].to_numpy(dtype=float)
    radius = np.hypot(x, y)
    left = -psi.min() if (psi < 0).any() else 1.0
    right = psi.max() if (psi > 0).any() else 1.0
    extreme = np.where(psi < 0, left, right)
    if k > 0:
        pulled = extreme * np.expm1(k * np.abs(psi) / extreme) / np.expm1(k)
    else:
        pulled = np.abs(psi)
    angle = np.radians(np.sign(psi) * pulled)
    df = timeline.copy()
    df["x"] = radius * np.sin(angle)
    df["y"] = radius * np.cos(angle)
    return df


def attract_to_front(
    timeline: pd.DataFrame,
    tension: Mapping[float, float],
    k: float = 1.5,
    stage_deg: float = 30.0,
) -> Tuple[pd.DataFrame, Dict[str, float]]:
    """Draw every voice toward the front and keep the extremes of the piece in place.

    On each side, E is the largest angle from the front that the whole piece reaches:

        |psi| <- E * (exp(k * |psi| / E) - 1) / (exp(k) - 1)

    ``k`` is an L1 constant. It is lowered only if a voice of the tension peak would
    leave the rear; the attraction itself never carries a voice behind the listener.

    ``tension`` maps each event time, rounded to 2 decimals, to its harmonic tension.
    ``stage_deg`` only sets the sector reported in the log.
    Returns the calibrated timeline (a copy) and a report for the log and the paper.
    """
    t = timeline["timestamp_s"].round(2).map(tension).to_numpy(dtype=float)
    peak = t >= np.nanmax(t) - 1e-9
    rear_peak = (timeline["y"].to_numpy(dtype=float) < -1e-9) & peak

    def keeps_rear(strength: float) -> bool:
        y = _attracted(timeline, strength)["y"].to_numpy(dtype=float)
        return bool((y[rear_peak] < -1e-9).all())

    applied = float(k)
    while applied > 0 and not keeps_rear(applied):
        applied = max(applied - 0.01, 0.0)

    df = _attracted(timeline, applied)
    psi_before = _angle_from_front(timeline)
    report = {
        "k_requested": float(k),
        "k_applied": applied,
        "extreme_left": float(-psi_before.min()),
        "extreme_right": float(psi_before.max()),
        "stage_share_before": float(np.mean(np.abs(psi_before) <= stage_deg)),
        "stage_share_after": float(np.mean(np.abs(_angle_from_front(df)) <= stage_deg)),
    }
    return df, report
