"""make_paper_figures_test2.py -- figure del paper I3DA sul caso di studio dei 12 accordi.

Dati: test2_44_raw.csv, test2_44_calibrated.csv, test2_44_descriptors.csv (pipeline del
paper, versione in 4/4) e test2_44_score_one_line.png (partitura da make_test2_score.py).

Scrive nella cartella figures/ del paper, con i nomi che main.tex gia' usa:
    fig_descriptors_timeseries.png   partitura + tre descrittori, a tutta pagina (figure*)
    fig_score_to_objects.png         bb. 9 e 10, vista dall'alto e frontale, senza calibrazione
    fig_3d_scatter.png               le 48 posizioni in 3D, colore = tempo
    fig_calibration_front.png        prima e dopo la calibrazione, vista dall'alto

Uso:
    ../../.venv/bin/python make_paper_figures_test2.py [cartella_figures]
"""

from __future__ import annotations

import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib import font_manager
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401
from PIL import Image

HERE = Path(__file__).resolve().parent
DEFAULT_OUT = Path("/Users/lorenzomarra/Desktop/i3da conference /"
                   "Score_Driven_Spatial_Automation_A_Rule_Based_Pipeline_for_"
                   "Object_Based_Audio_Composition/figures")
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_OUT

for f in ["/System/Library/Fonts/Supplemental/Arial Unicode.ttf"]:
    if Path(f).exists():
        font_manager.fontManager.addfont(f)

INK, MUTED = "#1C2230", "#6B7385"
RED, BLUE, GREEN = "#B2182B", "#2166AC", "#1B7837"
REAR, BELOW, STAGE = "#F6EEEF", "#EEF1F5", "#E9E8E4"
VOICES = ["violin_1", "violin_2", "viola", "cello"]
LABEL = {"violin_1": "Vl. I", "violin_2": "Vl. II", "viola": "Vla.", "cello": "Vc."}
COLOR = {"violin_1": "#1f77b4", "violin_2": "#2ca02c", "viola": "#e07b00", "cello": "#c0392b"}
MARK = {"violin_1": "o", "violin_2": "s", "viola": "D", "cello": "^"}

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial Unicode MS", "Arial", "DejaVu Sans"],
    "font.size": 8,
    "axes.labelsize": 8,
    "axes.titlesize": 8.5,
    "xtick.labelsize": 7,
    "ytick.labelsize": 7,
    "axes.linewidth": 0.6,
    "axes.edgecolor": "#3A4255",
    "axes.labelcolor": INK,
    "text.color": INK,
    "xtick.color": "#3A4255",
    "ytick.color": "#3A4255",
    "savefig.dpi": 500,
    "savefig.facecolor": "white",
})

raw = pd.read_csv(HERE / "test2_44_raw.csv")
cal = pd.read_csv(HERE / "test2_44_calibrated.csv")
desc = pd.read_csv(HERE / "test2_44_descriptors.csv")
SCORE = HERE / "test2_44_score_one_line.png"


def listener(ax, r=0.08):
    ax.add_patch(plt.Circle((0, 0), r, fc="white", ec=INK, lw=0.8, zorder=3))
    ax.add_patch(plt.Polygon([[-0.045, r * 0.9], [0.045, r * 0.9], [0, r + 0.08]],
                             fc=INK, ec=INK, lw=0.4, zorder=3))


def barlines(png):
    img = Image.open(png).convert("RGB")
    g = np.array(img.convert("L")) < 128
    rows = np.where(g.sum(1) > g.shape[1] * 0.5)[0]
    lines = np.split(rows, np.where(np.diff(rows) > 2)[0] + 1)
    ly = [int(l.mean()) for l in lines]
    col = g[ly[0]:ly[4] + 1].sum(0) / (ly[4] - ly[0] + 1)
    bl = np.where(col > 0.97)[0]
    segs = np.split(bl, np.where(np.diff(bl) > 3)[0] + 1)
    bounds = [int(s.mean()) for s in segs]
    assert len(bounds) == 13, bounds
    return img, bounds


# ---------------------------------------------------------------------------
# Fig. descrittori: partitura + t, v, p allineati battuta per battuta (figure*)
# ---------------------------------------------------------------------------

def fig_descriptors():
    img, bounds = barlines(SCORE)
    W, H = img.size
    allp = [int(p) for s in desc["pitches"] for p in str(s).split(",")]
    p_mid = (min(allp) + max(allp)) / 2.0
    left = [bounds[0] + 0.45 * (bounds[1] - bounds[0])] + bounds[1:12]
    right = bounds[1:13]
    centre = [(a + b) / 2 for a, b in zip(left, right)]

    fw = 7.16
    sh = fw * 0.93 * H / W
    ph = 0.62
    fig = plt.figure(figsize=(fw, sh + 3 * ph + 0.25))
    gs = fig.add_gridspec(4, 1, height_ratios=[sh, ph, ph, ph], hspace=0.14,
                          left=0.07, right=0.998, top=0.998, bottom=0.02)
    ax = fig.add_subplot(gs[0])
    ax.imshow(img, extent=[0, W, H, 0], interpolation="lanczos")
    ax.set_xlim(0, W); ax.set_ylim(H, 0); ax.axis("off")

    specs = [
        ("tension_t", "tension $t$", RED, "o", (0, 1.0), [0, 0.5, 1.0], None, None),
        ("mean_velocity", "dynamics $\\bar{v}$", BLUE, "s", (0.15, 0.95), [0.25, 0.5, 0.875],
         ["pp", "mp", "ff"], 0.5),
        ("mean_pitch", "mean pitch $\\bar{p}$", GREEN, "^", (44, 96), [50, 70, 90], None, p_mid),
    ]
    axs = []
    for i, (col, lab, c, mk, ylim, yt, ytl, ref) in enumerate(specs):
        a = fig.add_subplot(gs[i + 1]); axs.append(a)
        v = desc[col].to_numpy()
        for k in range(12):
            a.plot([left[k], right[k]], [v[k], v[k]], color=c, lw=1.3, zorder=3)
            if k:
                a.plot([left[k], left[k]], [v[k - 1], v[k]], color=c, lw=1.3, zorder=3)
        a.plot(centre, v, mk, color=c, ms=4, mec=INK, mew=0.4, zorder=4)
        for x in bounds[1:12]:
            a.axvline(x, color="0.86", lw=0.5, zorder=0)
        if ref is not None:
            a.axhline(ref, color="0.6", lw=0.5, ls="--", zorder=1)
        a.set_xlim(0, W); a.set_ylim(*ylim); a.set_yticks(yt)
        if ytl:
            a.set_yticklabels(ytl, fontstyle="italic", fontweight="bold")
        a.set_xticks([]); a.set_ylabel(lab)
        for s in ("top", "right", "bottom"):
            a.spines[s].set_visible(False)
        a.spines["left"].set_bounds(*ylim)
    axs[2].text(left[0], p_mid + 1.5, "$p_{\\mathrm{mid}}$", fontsize=7, color="0.4",
                ha="left", va="bottom")
    fig.align_ylabels(axs)
    fig.savefig(OUT / "fig_descriptors_timeseries.png")
    plt.close(fig)


# ---------------------------------------------------------------------------
# Fig. dalla partitura allo spazio: bb. 9 e 10, senza calibrazione
# ---------------------------------------------------------------------------

def _top(ax, sub, s, lim=1.25, labels=True):
    th = np.linspace(0, 2 * np.pi, 361)
    ax.add_patch(plt.Rectangle((-lim, -lim), 2 * lim, lim, fc=REAR, ec="none", zorder=0))
    ax.axhline(0, color="0.88", lw=0.5, zorder=0); ax.axvline(0, color="0.88", lw=0.5, zorder=0)
    ax.plot(s * np.cos(th), s * np.sin(th), color="0.6", lw=0.7, ls="--", zorder=1)
    for v in VOICES:
        ax.plot(sub.loc[v, "x"], sub.loc[v, "y"], MARK[v], color=COLOR[v], ms=6.5,
                mec=INK, mew=0.5, zorder=5)
    listener(ax)
    ax.set_xlim(-lim, lim); ax.set_ylim(-lim, lim); ax.set_aspect("equal")
    ax.set_xticks([]); ax.set_yticks([])
    if labels:
        ax.text(0, lim - 0.05, "front", ha="center", va="top", fontsize=6.5, color=MUTED)
        ax.text(0, -lim + 0.05, "rear", ha="center", va="bottom", fontsize=6.5, color=RED)


def _front(ax, sub, lim=1.25, zmin=-1.0, zmax=1.5):
    ax.add_patch(plt.Rectangle((-lim, zmin), 2 * lim, -zmin, fc=BELOW, ec="none", zorder=0))
    ax.axhline(0, color=INK, lw=0.9, zorder=2)
    for v in VOICES:
        x, z = sub.loc[v, "x"], sub.loc[v, "z"]
        ax.plot([x, x], [0, z], color=COLOR[v], lw=0.7, zorder=3)
        ax.plot(x, z, MARK[v], color=COLOR[v], ms=6.5, mec=INK, mew=0.5, zorder=5)
    ax.add_patch(plt.Circle((0, 0), 0.05, fc="white", ec=INK, lw=0.7, zorder=4))
    ax.set_xlim(-lim, lim); ax.set_ylim(zmin, zmax); ax.set_aspect("equal")
    ax.set_xticks([]); ax.set_yticks([-1, 0, 1])
    ax.tick_params(length=2, pad=1.5)
    ax.text(lim - 0.05, zmin + 0.05, "below the plane", ha="right", va="bottom", fontsize=6.5,
            color=MUTED)


def fig_score_to_objects(bars=(9, 10)):
    names = {9: "B♭ major", 10: "G♯–A–B♭–B"}
    fig = plt.figure(figsize=(3.5, 3.95))
    gs = fig.add_gridspec(2, 2, wspace=0.16, hspace=0.36,
                          left=0.012, right=0.995, top=0.895, bottom=0.07)
    for r, b in enumerate(bars):
        sub = raw[raw["measure"] == b].set_index("object_id").loc[VOICES]
        d = desc[desc["measure"] == b].iloc[0]
        s = 1 + 0.3 * (0.5 - d["mean_velocity"])
        at = fig.add_subplot(gs[r, 0]); af = fig.add_subplot(gs[r, 1])
        _top(at, sub, s); _front(af, sub)
        if r == 0:
            at.set_title("Top view", pad=3); af.set_title("Front view", pad=3)
        y = at.get_position().y1 + (0.058 if r == 0 else 0.02)
        fig.text(0.012, y, f"Bar {b}:  {names[b]},  $t$ = {d['tension_t']:.2f},  "
                 f"$\\bar{{v}}$ = {d['mean_velocity']:.2f},  $\\bar{{p}}$ = {d['mean_pitch']:.1f}",
                 fontsize=8, fontweight="bold", ha="left", va="bottom")
    handles = [plt.Line2D([], [], marker=MARK[v], color=COLOR[v], mec=INK, mew=0.5, ms=5.5,
                          ls="none", label=LABEL[v]) for v in VOICES]
    fig.legend(handles=handles, loc="lower center", ncol=4, frameon=False, fontsize=7.5,
               handletextpad=0.2, columnspacing=1.4, bbox_to_anchor=(0.5, -0.005))
    fig.savefig(OUT / "fig_score_to_objects.png")
    plt.close(fig)


# ---------------------------------------------------------------------------
# Fig. 3D: tutte le posizioni, colore = tempo
# ---------------------------------------------------------------------------

def fig_3d():
    fig = plt.figure(figsize=(3.5, 2.8))
    ax = fig.add_axes([-0.05, -0.04, 0.88, 1.13], projection="3d")
    for v in VOICES:
        sub = raw[raw["object_id"] == v].sort_values("timestamp_s")
        ax.plot(sub["x"], sub["y"], sub["z"], "-", color=COLOR[v], alpha=0.3, lw=0.6)
        sc = ax.scatter(sub["x"], sub["y"], sub["z"], c=sub["measure"], cmap="viridis",
                        vmin=1, vmax=12, marker=MARK[v], edgecolors=COLOR[v], linewidths=0.9,
                        s=24, depthshade=False, label=LABEL[v])
    ax.scatter(0, 0, 0, s=22, c="black", marker="x", linewidths=1.0)
    lim = 1.3
    ax.set_xlim(-lim, lim); ax.set_ylim(-lim, lim); ax.set_zlim(-lim, lim)
    ax.set_xticks([-1, 0, 1]); ax.set_yticks([-1, 0, 1]); ax.set_zticks([-1, 0, 1])
    ax.set_xlabel("$x$  (left – right)", labelpad=-8)
    ax.set_ylabel("$y$  (rear – front)", labelpad=-8)
    ax.set_zlabel("$z$  (low – high)", labelpad=-10)
    ax.tick_params(pad=-3)
    ax.view_init(elev=20, azim=-58)
    ax.set_box_aspect((1, 1, 1), zoom=0.95)
    ax.legend(loc="upper left", bbox_to_anchor=(0.06, 0.93), fontsize=7, frameon=False,
              handletextpad=0.1, labelspacing=0.25)
    cax = fig.add_axes([0.865, 0.27, 0.018, 0.46])
    cb = fig.colorbar(sc, cax=cax, ticks=[1, 4, 8, 12])
    cb.set_label("bar", labelpad=2); cb.outline.set_linewidth(0.4)
    cb.ax.tick_params(length=2, pad=1.5)
    fig.savefig(OUT / "fig_3d_scatter.png")
    plt.close(fig)


# ---------------------------------------------------------------------------
# Fig. calibrazione: prima e dopo, vista dall'alto
# ---------------------------------------------------------------------------

def fig_calibration(stage=30.0):
    ang = np.degrees(np.arctan2(raw["x"], raw["y"])).to_numpy()
    ext = [int(np.argmin(ang)), int(np.argmax(ang))]
    fig, axs = plt.subplots(1, 2, figsize=(3.5, 2.05))
    lim = 1.25
    for ax, tl, name in ((axs[0], raw, "uncalibrated"), (axs[1], cal, "calibrated")):
        ax.add_patch(plt.Rectangle((-lim, -lim), 2 * lim, lim, fc=REAR, ec="none", zorder=0))
        h = np.radians(stage)
        ax.fill([0, -2 * np.sin(h), 2 * np.sin(h)], [0, 2 * np.cos(h), 2 * np.cos(h)],
                color=STAGE, lw=0, zorder=0)
        ax.axhline(0, color="0.88", lw=0.5, zorder=0)
        th = np.linspace(0, 2 * np.pi, 361)
        ax.plot(np.cos(th), np.sin(th), color="0.6", lw=0.6, ls="--", zorder=1)
        for v in VOICES:
            sub = tl[tl["object_id"] == v]
            ax.plot(sub["x"], sub["y"], MARK[v], color=COLOR[v], ms=3.6, mec=INK, mew=0.3,
                    ls="none", zorder=4)
        ax.scatter(tl["x"].to_numpy()[ext], tl["y"].to_numpy()[ext], s=58, facecolor="none",
                   edgecolor=INK, lw=0.8, zorder=5)
        listener(ax, r=0.07)
        ax.set_xlim(-lim, lim); ax.set_ylim(-lim, lim); ax.set_aspect("equal")
        ax.set_xticks([]); ax.set_yticks([])
        share = 100 * np.mean(np.abs(np.degrees(np.arctan2(tl["x"], tl["y"]))) <= stage)
        ax.set_title(f"{name}\n{share:.0f}% within ±{stage:.0f}°", pad=3)
        ax.text(0, -lim + 0.05, "rear", ha="center", va="bottom", fontsize=6.5, color=RED)
        ax.text(-lim + 0.05, 0.04, "L", fontsize=6.5, color=MUTED, va="bottom")
        ax.text(lim - 0.05, 0.04, "R", fontsize=6.5, color=MUTED, va="bottom", ha="right")
    fig.subplots_adjust(left=0.01, right=0.99, top=0.84, bottom=0.01, wspace=0.05)
    fig.savefig(OUT / "fig_calibration_front.png")
    plt.close(fig)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    fig_descriptors()
    fig_score_to_objects()
    fig_3d()
    fig_calibration()
    print("scritte in", OUT)
