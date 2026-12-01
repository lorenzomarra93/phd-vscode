"""plot_free_projection.py — Visualize the spatial timeline produced by R1/R2.

Generates two figures:
  1. Time-series: x(t) and y(t) for each voice (4-panel)
  2. Spatial scatter: (x, y) snapshots colored by time
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

_PIPELINE_ROOT = Path(__file__).resolve().parent.parent

VOICE_ORDER = ["violin_1", "violin_2", "viola", "cello"]
VOICE_COLOR = {
    "violin_1": "#1f77b4",
    "violin_2": "#2ca02c",
    "viola":    "#ff7f0e",
    "cello":    "#d62728",
}


def plot_time_series(df: pd.DataFrame, out_path: Path) -> None:
    fig, (ax_x, ax_y, ax_z) = plt.subplots(3, 1, figsize=(10, 8), sharex=True)

    for voice in VOICE_ORDER:
        sub = df[df["object_id"] == voice].sort_values("timestamp_s")
        if sub.empty:
            continue
        ax_x.plot(sub["timestamp_s"], sub["x"], "o-",
                  color=VOICE_COLOR[voice], label=voice, markersize=3, linewidth=1.2)
        ax_y.plot(sub["timestamp_s"], sub["y"], "o-",
                  color=VOICE_COLOR[voice], label=voice, markersize=3, linewidth=1.2)
        ax_z.plot(sub["timestamp_s"], sub["z"], "o-",
                  color=VOICE_COLOR[voice], label=voice, markersize=3, linewidth=1.2)

    ax_x.set_ylabel("x  (left -1 … +1 right)")
    ax_x.set_ylim(-1.1, 1.1)
    ax_x.axhline(0, color="gray", lw=0.5, ls="--")
    ax_x.grid(alpha=0.3)
    ax_x.legend(loc="upper right", ncol=4, fontsize=8)
    ax_x.set_title("R1: x — chroma (pitch class, linear, octave-invariant)")

    ax_y.set_ylabel("y  (far -1 … +1 close)")
    ax_y.set_ylim(-1.1, 1.1)
    ax_y.axhline(0, color="gray", lw=0.5, ls="--")
    ax_y.grid(alpha=0.3)
    ax_y.set_title("R2: y — dynamics (forte = close)")

    ax_z.set_ylabel("z  (floor 0 … 1 overhead)")
    ax_z.set_ylim(-0.05, 1.05)
    ax_z.axhline(0.5, color="gray", lw=0.5, ls="--")
    ax_z.grid(alpha=0.3)
    ax_z.set_xlabel("time (s)")
    ax_z.set_title("R3: z — global register (high pitch = high in space)")

    plt.tight_layout()
    fig.savefig(out_path, dpi=150, bbox_inches="tight")
    print(f"Saved: {out_path}")
    plt.close(fig)


def plot_xy_trajectory(df: pd.DataFrame, out_path: Path) -> None:
    fig, ax = plt.subplots(figsize=(7, 7))

    for voice in VOICE_ORDER:
        sub = df[df["object_id"] == voice].sort_values("timestamp_s")
        if sub.empty:
            continue
        ax.plot(sub["x"], sub["y"], "-",
                color=VOICE_COLOR[voice], alpha=0.4, linewidth=1)
        ax.scatter(sub["x"], sub["y"],
                   c=sub["timestamp_s"], cmap="viridis",
                   edgecolors=VOICE_COLOR[voice], linewidths=1.2,
                   s=50, label=voice, zorder=3)

    ax.axhline(0, color="gray", lw=0.5, ls="--")
    ax.axvline(0, color="gray", lw=0.5, ls="--")
    ax.set_xlim(-1.1, 1.1)
    ax.set_ylim(-1.1, 1.1)
    ax.set_xlabel("x  (left … right)")
    ax.set_ylabel("y  (far … close)")
    ax.set_aspect("equal")
    ax.grid(alpha=0.3)
    ax.legend(loc="upper right", fontsize=9)
    ax.set_title("Spatial trajectory in the (x, y) plane — color = time")

    plt.tight_layout()
    fig.savefig(out_path, dpi=150, bbox_inches="tight")
    print(f"Saved: {out_path}")
    plt.close(fig)


def plot_chord_snapshot(df: pd.DataFrame, out_path: Path) -> None:
    """For each event, plot the spatial figure of the voices side by side.

    Two-panel per event: (x, z) on top (harmonic geometry), (x, y) on bottom
    (harmonic geometry × dynamics).
    """
    events = sorted(df["timestamp_s"].unique())
    n_events = len(events)
    n_cols = min(6, n_events)
    n_rows = (n_events + n_cols - 1) // n_cols
    fig, axes = plt.subplots(n_rows, n_cols, figsize=(2.5 * n_cols, 2.5 * n_rows))
    axes = np.atleast_2d(axes)

    for i, ts in enumerate(events):
        ax = axes[i // n_cols, i % n_cols]
        ev = df[df["timestamp_s"] == ts]
        for _, row in ev.iterrows():
            voice = row["object_id"]
            marker = "o" if row["is_active"] else "x"
            ax.plot(row["x"], row["z"], marker,
                    color=VOICE_COLOR.get(voice, "black"), markersize=10)
        ax.axhline(0.5, color="gray", lw=0.3, ls="--")
        ax.axvline(0, color="gray", lw=0.3, ls="--")
        ax.set_xlim(-1.1, 1.1)
        ax.set_ylim(-0.05, 1.05)
        ax.set_title(f"t={ts:.1f}s  m{int(ev['measure'].iloc[0])}", fontsize=8)
        ax.tick_params(labelsize=6)
        if i % n_cols == 0:
            ax.set_ylabel("z (register)", fontsize=7)
        if i // n_cols == n_rows - 1:
            ax.set_xlabel("x (chroma)", fontsize=7)

    for j in range(n_events, n_rows * n_cols):
        axes[j // n_cols, j % n_cols].axis("off")

    plt.suptitle("Harmonic figure per chord event — (x, z) plane (× = resting, held)", y=1.0)
    plt.tight_layout()
    fig.savefig(out_path, dpi=150, bbox_inches="tight")
    print(f"Saved: {out_path}")
    plt.close(fig)


def plot_3d_scatter(df: pd.DataFrame, out_path: Path) -> None:
    """3D scatter of all voice positions across the piece, color = time."""
    from mpl_toolkits.mplot3d import Axes3D  # noqa: F401 (registers projection)

    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection="3d")

    for voice in VOICE_ORDER:
        sub = df[(df["object_id"] == voice) & (df["is_active"])].sort_values("timestamp_s")
        if sub.empty:
            continue
        ax.plot(sub["x"], sub["y"], sub["z"], "-",
                color=VOICE_COLOR[voice], alpha=0.3, linewidth=0.8)
        ax.scatter(sub["x"], sub["y"], sub["z"],
                   c=sub["timestamp_s"], cmap="viridis",
                   edgecolors=VOICE_COLOR[voice], linewidths=1.2,
                   s=40, label=voice, depthshade=True)

    ax.set_xlim(-1.1, 1.1)
    ax.set_ylim(-1.1, 1.1)
    ax.set_zlim(-0.05, 1.05)
    ax.set_xlabel("x (chroma)")
    ax.set_ylabel("y (dynamics)")
    ax.set_zlabel("z (register)")
    ax.set_title("3D spatial trajectory — color = time")
    ax.legend(loc="upper left", fontsize=8)

    plt.tight_layout()
    fig.savefig(out_path, dpi=150, bbox_inches="tight")
    print(f"Saved: {out_path}")
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--csv", required=True, help="Path to free projection timeline CSV.")
    parser.add_argument("--out-dir", default=None, help="Output dir for figures.")
    args = parser.parse_args()

    csv_path = Path(args.csv).expanduser().resolve()
    out_dir = Path(args.out_dir).expanduser().resolve() if args.out_dir \
        else _PIPELINE_ROOT / "outputs" / "figures"
    out_dir.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(csv_path)
    plot_time_series(df, out_dir / "01_time_series.png")
    plot_xy_trajectory(df, out_dir / "02_xy_trajectory.png")
    plot_chord_snapshot(df, out_dir / "03_chord_snapshots.png")
    plot_3d_scatter(df, out_dir / "04_3d_scatter.png")


if __name__ == "__main__":
    main()
