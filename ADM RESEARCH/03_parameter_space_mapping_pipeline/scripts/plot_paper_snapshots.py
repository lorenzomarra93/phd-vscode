"""plot_paper_snapshots.py — Generate Fig. 3 of the I3DA 2026 paper.

Reads the timeline CSV produced by run_paper_pipeline.py and renders one 3D
snapshot per chord event in a grid, annotated with the chord-level descriptors
(t, v_bar, p_bar). Each voice is a coloured sphere; the listener is at the
origin.
"""

from __future__ import annotations

import argparse
import math
from pathlib import Path

import matplotlib.pyplot as plt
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


def load_descriptors(desc_csv: Path) -> pd.DataFrame:
    df = pd.read_csv(desc_csv)
    df = df.set_index("event")
    return df


def plot_snapshot(ax, sub: pd.DataFrame, desc_row, event_idx: int) -> None:
    for _, row in sub.iterrows():
        obj = row["object_id"]
        ax.scatter(
            row["x"], row["y"], row["z"],
            s=110, c=VOICE_COLOR.get(obj, "#888"),
            edgecolors="black", linewidths=0.5, depthshade=True,
        )

    ax.scatter(0, 0, 0, s=20, c="black", marker="x")
    ax.set_xlim(-1.1, 1.1)
    ax.set_ylim(-1.1, 1.1)
    ax.set_zlim(-1.6, 1.6)
    ax.set_xticks([-1, 0, 1])
    ax.set_yticks([-1, 0, 1])
    ax.set_zticks([-1, 0, 1])
    ax.tick_params(axis="both", labelsize=6, pad=-2)
    ax.grid(True, alpha=0.25)

    t = desc_row["tension_t"]
    v = desc_row["mean_velocity"]
    p = desc_row["mean_pitch"]
    m = int(desc_row["measure"])
    title = (f"Evt {event_idx}  (b.{m})\n"
             f"t={t:.2f}  v̄={v:.2f}  p̄={p:.1f}")
    ax.set_title(title, fontsize=8)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--timeline", type=Path,
                        default=Path("outputs/quartetto_i3da_timeline.csv"))
    parser.add_argument("--descriptors", type=Path,
                        default=Path("../08_paper_i3da_2026/Partiture/"
                                     "quartetto_descriptor_table.csv"))
    parser.add_argument("--output", type=Path,
                        default=Path("outputs/fig3_per_chord_snapshots.png"))
    parser.add_argument("--cols", type=int, default=4)
    args = parser.parse_args()

    timeline = pd.read_csv(args.timeline)
    descriptors = load_descriptors(args.descriptors)

    events = sorted(timeline["timestamp_s"].unique())
    n = len(events)
    cols = args.cols
    rows = math.ceil(n / cols)

    fig = plt.figure(figsize=(cols * 3.2, rows * 3.0))

    for idx, t_event in enumerate(events, start=1):
        sub = timeline[timeline["timestamp_s"] == t_event]
        ax = fig.add_subplot(rows, cols, idx, projection="3d")
        plot_snapshot(ax, sub, descriptors.loc[idx], idx)
        ax.view_init(elev=22, azim=-55)

    handles = [plt.Line2D([0], [0], marker="o", linestyle="",
                          markerfacecolor=VOICE_COLOR[v],
                          markeredgecolor="black", markersize=8,
                          label=VOICE_LABEL[v]) for v in VOICE_ORDER]
    fig.legend(handles=handles, loc="lower center", ncol=4,
               bbox_to_anchor=(0.5, -0.01), frameon=False, fontsize=10)

    fig.suptitle("Per-chord 3D spatial configurations  (R1 → R2 → R3)",
                 fontsize=12)
    fig.tight_layout(rect=[0, 0.02, 1, 0.97])
    args.output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(args.output, dpi=180, bbox_inches="tight")
    print(f"Saved {n} snapshots -> {args.output}")


if __name__ == "__main__":
    main()
