"""make_figures.py -- figure della versione "i3da edit 1 Novembre".

Legge i dati corretti (pipeline rieseguita con music21 forceSource=True, vedi
README.md) e scrive le quattro figure PNG nella cartella figures/ del paper:

  fig_descriptors.png     -- t, v_bar, p_bar per accordo (Fig. 3)
  fig_score_to_space.png  -- battute 1 e 19: partitura -> vista dall'alto (Fig. 4)
  fig_positions.png       -- tutte le posizioni: vista dall'alto + altezza (Fig. 5)
  fig_calibration.png     -- baricentro x per accordo, prima/dopo (Fig. 6)

Uso:
    python make_figures.py
"""

from __future__ import annotations

import math
from pathlib import Path

import matplotlib
import matplotlib.transforms
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from PIL import Image

HERE = Path(__file__).resolve().parent
DATA = HERE / "dati_corretti"
OUT = HERE.parent / "i3da edit 1 Novembre" / "figures"
OUT.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "Times", "DejaVu Serif"],
    "mathtext.fontset": "stix",
    "font.size": 8,
    "axes.labelsize": 8,
    "axes.titlesize": 8,
    "legend.fontsize": 7,
    "xtick.labelsize": 7,
    "ytick.labelsize": 7,
    "axes.linewidth": 0.6,
    "lines.linewidth": 1.0,
    "savefig.dpi": 300,
})

COL_W = 3.5  # IEEE column width, inches

VOICES = ["violin_1", "violin_2", "viola", "cello"]
LABEL = {"violin_1": "Vln I", "violin_2": "Vln II", "viola": "Vla", "cello": "Vc"}
COLOR = {"violin_1": "#1f77b4", "violin_2": "#2ca02c",
         "viola": "#e07b00", "cello": "#c0392b"}
MARK = {"violin_1": "o", "violin_2": "s", "viola": "D", "cello": "^"}

raw = pd.read_csv(DATA / "timeline_raw.csv")
cal = pd.read_csv(DATA / "timeline_calibrated.csv")
desc = pd.read_csv(DATA / "descriptors.csv")
BARS = desc["measure"].tolist()


def listener(ax, r=0.07):
    """Small head seen from above, nose toward the front (+y)."""
    ax.add_patch(plt.Circle((0, 0), r, fc="white", ec="black", lw=0.6, zorder=3))
    ax.add_patch(plt.Polygon([[-0.035, r * 0.9], [0.035, r * 0.9], [0, r + 0.06]],
                             fc="black", ec="black", lw=0.3, zorder=3))


def minus(s: str) -> str:
    return s.replace("-", "−")


def top_view_frame(ax, lim=1.25):
    th = np.linspace(0, 2 * np.pi, 361)
    ax.plot(np.cos(th), np.sin(th), color="0.6", lw=0.5, ls="--", zorder=1)
    ax.axhline(0, color="0.8", lw=0.4, zorder=0)
    ax.axvline(0, color="0.8", lw=0.4, zorder=0)
    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)
    ax.set_aspect("equal")
    ax.set_xticks([-1, 0, 1])
    ax.set_yticks([-1, 0, 1])
    listener(ax)


# ---------------------------------------------------------------------------
# Fig. 3 -- descriptors
# ---------------------------------------------------------------------------

def fig_descriptors():
    x = np.arange(len(desc))
    fig, axs = plt.subplots(3, 1, figsize=(COL_W, 3.15), sharex=True)

    ax = axs[0]
    ax.step(x, desc["tension_t"], where="post", color="#b2182b", lw=0.9)
    ax.plot(x, desc["tension_t"], "o", color="#b2182b", ms=3)
    ax.set_ylim(0, 0.5)
    ax.set_yticks([0, 0.25, 0.5])
    ax.set_ylabel("tension $t$")
    i19 = BARS.index(19)
    ax.annotate("A–B$\\flat$, $t$ = 0.39", (i19, desc["tension_t"][i19]),
                xytext=(i19 - 4.2, 0.43), fontsize=6.5,
                arrowprops=dict(arrowstyle="-", lw=0.5, color="0.3"))

    ax = axs[1]
    ax.step(x, desc["mean_velocity"], where="post", color="#2166ac", lw=0.9)
    ax.plot(x, desc["mean_velocity"], "s", color="#2166ac", ms=3)
    ax.set_ylim(0.15, 0.95)
    ax.set_yticks([0.25, 0.375, 0.5, 0.75, 0.875])
    ax.set_yticklabels(["$pp$", "$p$", "$mp$", "$f$", "$ff$"])
    ax.axhline(0.5, color="0.6", lw=0.4, ls="--")
    ax.set_ylabel(r"dynamics $\bar v$")

    ax = axs[2]
    ax.step(x, desc["mean_pitch"], where="post", color="#1b7837", lw=0.9)
    ax.plot(x, desc["mean_pitch"], "^", color="#1b7837", ms=3)
    ax.axhline(64.5, color="0.6", lw=0.4, ls="--")
    ax.text(len(desc) - 0.6, 64.9, "midpoint 64.5", fontsize=6, color="0.4",
            ha="right", va="bottom")
    ax.set_ylim(54, 70)
    ax.set_ylabel(r"mean pitch $\bar p$")
    ax.set_xticks(x)
    ax.set_xticklabels([str(b) for b in BARS])
    ax.set_xlabel("bar (chord onset)")

    for a in axs:
        a.grid(alpha=0.25, lw=0.4)
        a.set_xlim(-0.4, len(desc) - 0.6)
    fig.align_ylabels(axs)
    fig.tight_layout(h_pad=0.4)
    fig.savefig(OUT / "fig_descriptors.png", bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------------------------
# Fig. 4 -- score to space at bars 1 and 19
# ---------------------------------------------------------------------------

def score_crops():
    s = 2380 / 1413.0  # page render (4x) per displayed unit
    p1 = Image.open(HERE / "page1.png").convert("L")
    p2 = Image.open(HERE / "page2.png").convert("L")
    b1 = p1.crop((int(85 * s), int(318 * s), int(505 * s), int(1018 * s)))
    hdr = p2.crop((int(85 * s), int(200 * s), int(290 * s), int(700 * s)))
    # white-out the system's bar number ("14"), which belongs to another bar
    hdr.paste(255, (0, 0, hdr.width, int(26 * s)))
    bar = p2.crop((int(1136 * s), int(200 * s), int(1313 * s), int(700 * s)))
    b19 = Image.new("L", (hdr.width + bar.width, max(hdr.height, bar.height)), 255)
    b19.paste(hdr, (0, 0))
    b19.paste(bar, (hdr.width, 0))
    return b1, b19


def fig_score_to_space():
    """Two-column figure: [score b.1 | top view b.1 | score b.19 | top view b.19]."""
    b1, b19 = score_crops()
    fig = plt.figure(figsize=(7.16, 2.25))
    gs = fig.add_gridspec(1, 4, width_ratios=[0.62, 1.0, 0.80, 1.0], wspace=0.22)
    panels = [(1, b1, "Bar 1:  G–B$\\flat$–D–F,  $t$ = 0.23,  $pp$"),
              (19, b19, "Bar 19:  A–A–F–B$\\flat$,  $t$ = 0.39,  $p$")]
    # label anchor (x, y, ha) per bar and voice, inside the circle; text = name + height z
    anchors = {
        1: {"violin_1": (-0.13, 0.80, "center"), "cello": (-0.60, 0.50, "left"),
            "violin_2": (0.84, 0.40, "center"), "viola": (-0.80, -0.27, "left")},
        19: {"violin_1": (-0.33, 0.72, "center"), "viola": (-0.78, -0.19, "left"),
             "cello": (-0.78, -0.35, "left"), "violin_2": (-0.62, -0.66, "left")},
    }
    for c, (bar, img, title) in enumerate(panels):
        axs = fig.add_subplot(gs[0, 2 * c])
        axs.imshow(img, cmap="gray", vmin=0, vmax=255, interpolation="lanczos")
        axs.axis("off")
        axp = fig.add_subplot(gs[0, 2 * c + 1])
        top_view_frame(axp, lim=1.3)
        sub = raw[raw["measure"] == bar]
        for v in VOICES:
            row = sub[sub["object_id"] == v].iloc[0]
            axp.plot(row.x, row.y, MARK[v], color=COLOR[v], ms=5.5, mec="black",
                     mew=0.4, zorder=4)
            lx, ly, ha = anchors[bar][v]
            axp.text(lx, ly, minus(f"{LABEL[v]} {row.z:+.2f}"), fontsize=6,
                     ha=ha, va="center", color=COLOR[v], zorder=5)
        axp.set_title(title, fontsize=7, pad=3)
        axp.tick_params(length=2, pad=1)
        axp.set_xlabel("$x$", labelpad=1)
        axp.set_ylabel("$y$", labelpad=0)
    fig.savefig(OUT / "fig_score_to_space.png", bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------------------------
# Fig. 5 -- all positions: top view and height per chord
# ---------------------------------------------------------------------------

def fig_positions():
    fig, (axa, axb) = plt.subplots(1, 2, figsize=(COL_W, 1.95),
                                   gridspec_kw={"width_ratios": [1.0, 1.25], "wspace": 0.42})
    top_view_frame(axa, lim=1.3)
    for v in VOICES:
        sub = raw[raw["object_id"] == v].sort_values("timestamp_s")
        axa.plot(sub.x, sub.y, MARK[v], color=COLOR[v], ms=3.2, mec="black",
                 mew=0.3, alpha=0.9, zorder=4, label=LABEL[v])
    # the five positions behind the listener (y < 0), labelled by bar
    arrow = dict(arrowstyle="-", lw=0.4, color="0.35")
    for txt, xy, xyt in [("b.1, b.19", (-1.0, -0.27), (-0.55, -0.12)),
                         ("b.21", (-0.94, -0.45), (-0.55, -0.42)),
                         ("b.19", (-0.83, -0.63), (-0.55, -0.72))]:
        axa.annotate(txt, xy, xytext=xyt, fontsize=5.5, color="0.2",
                     va="center", arrowprops=arrow, zorder=6)
    axa.legend(loc="lower right", fontsize=5.5, handletextpad=0.1,
               borderpad=0.25, labelspacing=0.2, frameon=True, framealpha=0.9)
    axa.set_xlabel("$x$ (left – right)", labelpad=1)
    axa.set_ylabel("$y$ (rear – front)", labelpad=0)
    axa.tick_params(length=2, pad=1)
    axa.set_title("(a) top view, 52 positions", fontsize=7, pad=3)

    x = np.arange(len(desc))
    axb.axhspan(-1.05, 0, color="0.92", zorder=0)
    axb.text(len(desc) - 0.7, -1.0, "below ear level", fontsize=5.5,
             color="0.4", ha="right", va="bottom")
    for v in VOICES:
        sub = raw[raw["object_id"] == v].sort_values("timestamp_s")
        axb.plot(x, sub.z, "-", color=COLOR[v], lw=0.6, alpha=0.7)
        axb.plot(x, sub.z, MARK[v], color=COLOR[v], ms=3.0, mec="black", mew=0.3,
                 label=LABEL[v])
    axb.set_xticks(x[::2])
    axb.set_xticklabels([str(b) for b in BARS[::2]])
    axb.set_xlim(-0.5, len(desc) - 0.5)
    axb.set_ylim(-1.05, 0.75)
    axb.set_xlabel("bar", labelpad=1)
    axb.set_ylabel("$z$ (low – high)", labelpad=0)
    axb.tick_params(length=2, pad=1)
    axb.grid(alpha=0.25, lw=0.4)
    axb.set_title("(b) height per chord", fontsize=7, pad=3)
    fig.savefig(OUT / "fig_positions.png", bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------------------------
# Fig. 6 -- calibration
# ---------------------------------------------------------------------------

def tw_mean(df):
    ts = np.sort(df["timestamp_s"].unique())
    gaps = np.diff(ts)
    dur = {t: g for t, g in zip(ts[:-1], gaps)}
    dur[ts[-1]] = float(np.median(gaps))
    w = df["timestamp_s"].map(dur)
    return float((df["x"] * w).sum() / w.sum())


def fig_calibration():
    cr = raw.groupby("timestamp_s")["x"].mean().values
    cc = cal.groupby("timestamp_s")["x"].mean().values
    m_raw, m_cal = tw_mean(raw), tw_mean(cal)
    m_cal = 0.0 if abs(m_cal) < 5e-4 else m_cal
    x = np.arange(len(cr))
    fig, ax = plt.subplots(figsize=(COL_W, 1.75))
    ax.axhline(0, color="0.6", lw=0.5, ls=":")
    ax.plot(x, cr, "o-", color="#b2182b", ms=3, lw=0.9, label="before calibration")
    ax.plot(x, cc, "s-", color="#2166ac", ms=3, lw=0.9, label="after calibration")
    ax.axhline(m_raw, color="#b2182b", lw=0.6, ls="--")
    ax.axhline(m_cal, color="#2166ac", lw=0.6, ls="--")
    trans = matplotlib.transforms.blended_transform_factory(ax.transAxes, ax.transData)
    ax.text(1.01, m_raw, minus(f"mean\n{m_raw:.2f}"), color="#b2182b", fontsize=6,
            ha="left", va="center", transform=trans, linespacing=0.9)
    ax.text(1.01, m_cal, minus(f"mean\n{m_cal:.2f}"), color="#2166ac", fontsize=6,
            ha="left", va="center", transform=trans, linespacing=0.9)
    ax.set_xticks(x)
    ax.set_xticklabels([str(b) for b in BARS])
    ax.set_xlim(-0.4, len(cr) - 0.6)
    ax.set_ylim(-0.95, 0.55)
    ax.set_xlabel("bar (chord onset)", labelpad=1)
    ax.set_ylabel("centroid $x$", labelpad=1)
    ax.grid(alpha=0.25, lw=0.4)
    ax.legend(loc="lower left", fontsize=6, ncol=2, frameon=True, framealpha=0.9)
    fig.tight_layout()
    fig.savefig(OUT / "fig_calibration.png", bbox_inches="tight")
    plt.close(fig)
    return m_raw, m_cal


if __name__ == "__main__":
    fig_descriptors()
    fig_score_to_space()
    fig_positions()
    print("calibration means:", fig_calibration())
    print("written to", OUT)
