"""plot_paper_figures.py -- supplementary figures for the I3DA 2026 paper.

Reads the paper timeline(s) produced by run_paper_pipeline.py and the chord
descriptor table, and renders:

  fig_descriptors_timeseries.png -- the three score descriptors that drive the
      pipeline (harmonic tension t, mean velocity v_bar, mean pitch p_bar)
      against time.
  fig_3d_scatter.png            -- a single 3D scatter of every voice position
      across the whole excerpt, coloured by time (the per-object timeline that
      Fig. 3 shows event by event).
  fig_calibration_balance.png   -- before/after of the scene's horizontal
      centroid across the 13 events, demonstrating the x-balance calibration.

Usage:
    python scripts/plot_paper_figures.py
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401  (registers 3D projection)

VOICE_ORDER = ["violin_1", "violin_2", "viola", "cello"]
VOICE_LABEL = {"violin_1": "Vln1", "violin_2": "Vln2", "viola": "Vla", "cello": "Vc"}
VOICE_COLOR = {
    "violin_1": "#1f77b4",
    "violin_2": "#2ca02c",
    "viola":    "#ff7f0e",
    "cello":    "#d62728",
}


# ---------------------------------------------------------------------------
# #2  --  Score descriptors over time  (t, v_bar, p_bar)
# ---------------------------------------------------------------------------

def plot_descriptors_timeseries(desc: pd.DataFrame, out_path: Path) -> None:
    t = desc["time_s"]
    fig, (ax_t, ax_v, ax_p) = plt.subplots(3, 1, figsize=(7.2, 6.0), sharex=True)

    ax_t.plot(t, desc["tension_t"], "o-", color="#b2182b", lw=1.5, ms=5)
    ax_t.set_ylabel("harmonic\ntension $t$")
    ax_t.set_ylim(0, 1.0)
    ax_t.grid(alpha=0.3)
    ax_t.set_title("Score descriptors driving the pipeline (R1, R2, R3)")

    ax_v.plot(t, desc["mean_velocity"], "s-", color="#2166ac", lw=1.5, ms=5)
    ax_v.set_ylabel(r"mean dynamics $\bar{v}$")
    ax_v.set_ylim(0, 1.0)
    ax_v.axhline(0.5, color="gray", lw=0.5, ls="--")
    ax_v.grid(alpha=0.3)

    ax_p.plot(t, desc["mean_pitch"], "^-", color="#1b7837", lw=1.5, ms=5)
    ax_p.set_ylabel(r"mean pitch $\bar{p}$ (MIDI)")
    ax_p.set_xlabel("time (s)")
    ax_p.grid(alpha=0.3)

    # annotate bar numbers along the top axis
    for _, r in desc.iterrows():
        ax_t.annotate(f"b.{int(r['measure'])}", (r["time_s"], desc["tension_t"].max()),
                      fontsize=5, ha="center", va="bottom", color="black", alpha=0.5)

    plt.tight_layout()
    fig.savefig(out_path, dpi=180, bbox_inches="tight")
    print(f"Saved: {out_path}")
    plt.close(fig)


# ---------------------------------------------------------------------------
# #1  --  3D scatter of the whole excerpt
# ---------------------------------------------------------------------------

def plot_3d_scatter(timeline: pd.DataFrame, out_path: Path) -> None:
    fig = plt.figure(figsize=(7.2, 6.0))
    ax = fig.add_subplot(111, projection="3d")

    for voice in VOICE_ORDER:
        sub = timeline[timeline["object_id"] == voice].sort_values("timestamp_s")
        if sub.empty:
            continue
        ax.plot(sub["x"], sub["y"], sub["z"], "-",
                color=VOICE_COLOR[voice], alpha=0.25, linewidth=0.8)
        ax.scatter(sub["x"], sub["y"], sub["z"],
                   c=sub["timestamp_s"], cmap="viridis",
                   edgecolors=VOICE_COLOR[voice], linewidths=1.2,
                   s=42, label=VOICE_LABEL[voice], depthshade=True)

    ax.scatter(0, 0, 0, s=30, c="black", marker="x")
    ax.set_xlim(-1.1, 1.1)
    ax.set_ylim(-1.1, 1.1)
    ax.set_zlim(-1.1, 1.1)
    ax.set_xlabel("x  (left $-$ right)")
    ax.set_ylabel("y  (rear $-$ front)")
    ax.set_zlabel("z  (low $-$ high)")
    ax.set_title("Per-object 3D positions across the excerpt (colour = time)")
    ax.legend(loc="upper left", fontsize=8)
    ax.view_init(elev=22, azim=-55)

    plt.tight_layout()
    fig.savefig(out_path, dpi=180, bbox_inches="tight")
    print(f"Saved: {out_path}")
    plt.close(fig)


# ---------------------------------------------------------------------------
# #4  --  Calibration: horizontal centroid before / after
# ---------------------------------------------------------------------------

def _event_centroid(timeline: pd.DataFrame) -> pd.DataFrame:
    """Per-event scene centroid of x (mean over the active voices)."""
    g = (timeline.groupby("timestamp_s")
                 .agg(measure=("measure", "first"), cx=("x", "mean"))
                 .reset_index()
                 .sort_values("timestamp_s"))
    return g


def _time_weighted_mean(timeline: pd.DataFrame, col: str = "x") -> float:
    ts = np.sort(timeline["timestamp_s"].unique())
    gaps = np.diff(ts)
    dur = {t: g for t, g in zip(ts[:-1], gaps)}
    dur[ts[-1]] = float(np.median(gaps)) if len(gaps) else 1.0
    w = timeline["timestamp_s"].map(dur)
    return float((timeline[col] * w).sum() / w.sum())


def plot_calibration_balance(raw: pd.DataFrame, cal: pd.DataFrame,
                             out_path: Path) -> None:
    cr = _event_centroid(raw)
    cc = _event_centroid(cal)
    ev = np.arange(1, len(cr) + 1)

    mean_raw = _time_weighted_mean(raw, "x")
    mean_cal = _time_weighted_mean(cal, "x")

    fig, ax = plt.subplots(figsize=(7.2, 3.6))

    ax.plot(ev, cr["cx"], "o-", color="#b2182b", lw=1.4, ms=5,
            label="uncalibrated")
    ax.plot(ev, cc["cx"], "s-", color="#2166ac", lw=1.4, ms=5,
            label="calibrated")

    ax.axhline(mean_raw, color="#b2182b", lw=1.0, ls="--",
               label=f"mean (uncal.) = {mean_raw:+.2f}")
    ax.axhline(mean_cal, color="#2166ac", lw=1.0, ls="--",
               label=f"mean (cal.) = {mean_cal:+.2f}")
    ax.axhline(0, color="gray", lw=0.6, ls=":")

    ax.set_xlabel("chord event")
    ax.set_ylabel("scene centroid $x$\n(left $-$ right)")
    ax.set_xticks(ev)
    ax.set_ylim(-1.0, 1.0)
    ax.grid(alpha=0.3)
    ax.legend(loc="lower right", fontsize=8, ncol=2)
    ax.set_title("Horizontal balance calibration: scene centroid per event")

    plt.tight_layout()
    fig.savefig(out_path, dpi=180, bbox_inches="tight")
    print(f"Saved: {out_path}  (mean x: {mean_raw:+.4f} -> {mean_cal:+.4f})")
    plt.close(fig)


def plot_calibration_front(raw: pd.DataFrame, cal: pd.DataFrame,
                           out_path: Path, stage_deg: float = 30.0) -> None:
    """Positions seen from above, before and after calibration, at column width."""
    grid, ink, muted = "#d8d7d2", "#0b0b0b", "#52514e"
    angle = np.degrees(np.arctan2(raw["x"], raw["y"])).to_numpy()
    extremes = [int(np.argmin(angle)), int(np.argmax(angle))]
    fig, axs = plt.subplots(1, 2, figsize=(3.5, 2.2))
    for ax, tl, color, marker, name in ((axs[0], raw, "#b2182b", "o", "uncalibrated"),
                                        (axs[1], cal, "#2166ac", "s", "calibrated")):
        ax.set_aspect("equal")
        ax.set_xlim(-1.3, 1.3)
        ax.set_ylim(-1.14, 1.3)
        ax.axis("off")
        ax.add_patch(plt.Circle((0, 0), 1, fill=False, color=grid, lw=.7))
        ax.plot([-1.12, 1.12], [0, 0], color=grid, lw=.5, zorder=0)
        half = np.radians(stage_deg)
        ax.fill([0, -1.29 * np.sin(half), 1.29 * np.sin(half)],
                [0, 1.29 * np.cos(half), 1.29 * np.cos(half)],
                color=grid, alpha=.5, lw=0, zorder=0)
        ax.scatter(tl["x"], tl["y"], s=7, marker=marker, color=color,
                   edgecolor="white", lw=.2, zorder=3)
        ax.scatter(tl["x"].to_numpy()[extremes], tl["y"].to_numpy()[extremes], s=30,
                   facecolor="none", edgecolor=ink, lw=.7, zorder=4)
        ax.scatter([0], [0], s=6, color=ink, zorder=5)
        ax.text(-1.16, 0, "L", ha="right", va="center", color=muted, fontsize=7)
        ax.text(1.16, 0, "R", ha="left", va="center", color=muted, fontsize=7)
        share = 100 * float(np.mean(np.abs(np.degrees(np.arctan2(tl["x"], tl["y"]))) <= stage_deg))
        ax.set_title(f"{name}\n{share:.0f}% within \N{PLUS-MINUS SIGN}{stage_deg:.0f}\N{DEGREE SIGN}",
                     fontsize=8, color=ink, pad=1)
    fig.subplots_adjust(left=.01, right=.99, top=.86, bottom=.0, wspace=.02)
    fig.savefig(out_path, dpi=400, facecolor="white")
    print(f"Saved: {out_path}")
    plt.close(fig)


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main() -> None:
    root = Path(__file__).resolve().parents[1]
    p = argparse.ArgumentParser()
    p.add_argument("--timeline", type=Path,
                   default=root / "outputs" / "quartetto_i3da_timeline.csv")
    p.add_argument("--timeline-calibrated", type=Path,
                   default=root / "outputs" / "quartetto_i3da_timeline_calibrated.csv")
    p.add_argument("--descriptors", type=Path,
                   default=root.parent / "08_paper_i3da_2026" / "Partiture"
                   / "quartetto_descriptor_table.csv")
    p.add_argument("--out-dir", type=Path, default=root / "outputs")
    args = p.parse_args()

    args.out_dir.mkdir(parents=True, exist_ok=True)
    timeline = pd.read_csv(args.timeline)
    desc = pd.read_csv(args.descriptors)

    plot_descriptors_timeseries(desc, args.out_dir / "fig_descriptors_timeseries.png")
    plot_3d_scatter(timeline, args.out_dir / "fig_3d_scatter.png")

    if args.timeline_calibrated.exists():
        cal = pd.read_csv(args.timeline_calibrated)
        plot_calibration_balance(timeline, cal,
                                 args.out_dir / "fig_calibration_balance.png")
        plot_calibration_front(timeline, cal,
                               args.out_dir / "fig_calibration_front.png")
    else:
        print(f"(skipped calibration figure: {args.timeline_calibrated} not found)")


if __name__ == "__main__":
    main()
