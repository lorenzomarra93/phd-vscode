"""make_slide_figures.py -- figure per le slide del talk I3DA 2026 (20 nov).

Stessi dati delle figure del paper (`i3da edit 1 Novembre - materiali/dati_corretti/`),
ma impaginate per lo schermo: font sans grandi, proporzioni 16:9, sfondo bianco.
In più due schemi che il paper non ha: R1 a t = 0 / 0.39 / 1 e lo schema di R2 e R3.

Uso:
    python make_slide_figures.py      # scrive in figure_slide/
"""

from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.transforms
import numpy as np
import pandas as pd
from PIL import Image
from matplotlib import font_manager

# Arial non ha il bemolle (U+266D): si usa Arial Unicode, che ha lo stesso disegno
for f in ["/System/Library/Fonts/Supplemental/Arial Unicode.ttf"]:
    if Path(f).exists():
        font_manager.fontManager.addfont(f)

HERE = Path(__file__).resolve().parent
MAT = HERE.parent / "i3da edit 1 Novembre - materiali"
DATA = MAT / "dati_corretti"
OUT = HERE / "figure_slide"
OUT.mkdir(exist_ok=True)

INK = "#1C2230"
MUTED = "#6B7385"
RED, BLUE, GREEN = "#B2182B", "#2166AC", "#1B7837"

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial Unicode MS", "Arial", "DejaVu Sans"],
            "font.size": 13,
    "axes.labelsize": 13,
    "axes.titlesize": 14,
    "legend.fontsize": 11,
    "xtick.labelsize": 11.5,
    "ytick.labelsize": 11.5,
    "axes.linewidth": 0.8,
    "axes.edgecolor": "#3A4255",
    "axes.labelcolor": INK,
    "text.color": INK,
    "xtick.color": "#3A4255",
    "ytick.color": "#3A4255",
    "lines.linewidth": 1.8,
    "savefig.dpi": 220,
    "savefig.facecolor": "white",
})

VOICES = ["violin_1", "violin_2", "viola", "cello"]
LABEL = {"violin_1": "Vln I", "violin_2": "Vln II", "viola": "Vla", "cello": "Vc"}
COLOR = {"violin_1": "#1f77b4", "violin_2": "#2ca02c",
         "viola": "#e07b00", "cello": "#c0392b"}
MARK = {"violin_1": "o", "violin_2": "s", "viola": "D", "cello": "^"}
PC_NAME = ["C", "C♯", "D", "E♭", "E", "F", "F♯", "G", "A♭", "A", "B♭", "B"]

raw = pd.read_csv(DATA / "timeline_raw.csv")
cal = pd.read_csv(DATA / "timeline_calibrated.csv")
desc = pd.read_csv(DATA / "descriptors.csv")
BARS = desc["measure"].tolist()


def minus(s: str) -> str:
    return s.replace("-", "−")


def listener(ax, r=0.08):
    """Testa vista dall'alto, naso verso il fronte (+y)."""
    ax.add_patch(plt.Circle((0, 0), r, fc="white", ec=INK, lw=1.2, zorder=3))
    ax.add_patch(plt.Polygon([[-0.045, r * 0.9], [0.045, r * 0.9], [0, r + 0.08]],
                             fc=INK, ec=INK, lw=0.5, zorder=3))


def top_view_frame(ax, lim=1.3, ticks=True):
    th = np.linspace(0, 2 * np.pi, 361)
    ax.plot(np.cos(th), np.sin(th), color="0.6", lw=1.0, ls="--", zorder=1)
    ax.axhline(0, color="0.85", lw=0.8, zorder=0)
    ax.axvline(0, color="0.85", lw=0.8, zorder=0)
    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)
    ax.set_aspect("equal")
    if ticks:
        ax.set_xticks([-1, 0, 1])
        ax.set_yticks([-1, 0, 1])
    else:
        ax.set_xticks([])
        ax.set_yticks([])
    listener(ax)


# ---------------------------------------------------------------------------
# R1: la stessa scala di classi di altezza a tre livelli di tensione
# ---------------------------------------------------------------------------

def fig_r1_geometry(levels=((0.0, "t = 0   consonant"), (0.39, "t = 0.39   bar 19"),
                            (1.0, "t = 1   maximal")),
                    out=OUT / "r1_geometry.png", extra_out=()):
    fig, axs = plt.subplots(1, len(levels), figsize=(4.0 * len(levels), 4.1))
    pcs = np.arange(12)
    for ax, (t, title) in zip(axs, levels):
        ax.add_patch(plt.Rectangle((-1.5, -1.5), 3.0, 1.5, fc="#F3E3E5", ec="none", zorder=0))
        top_view_frame(ax, lim=1.5, ticks=False)
        th = (1 - t) * np.pi * pcs / 11 + t * 2 * np.pi * pcs / 12
        x, y = np.cos(th), np.sin(th)
        ax.scatter(x, y, s=70, color=RED, edgecolor=INK, lw=0.6, zorder=4)
        for i in pcs:
            r = 1.24
            ax.text(r * np.cos(th[i]), r * np.sin(th[i]), PC_NAME[i], ha="center",
                    va="center", fontsize=11.5, color=INK, zorder=5)
        ax.set_title(title, fontsize=15, pad=8, color=INK)
        for s in ax.spines.values():
            s.set_visible(False)
        ax.text(0, 1.47, "front", ha="center", va="top", fontsize=10.5, color=MUTED)
        ax.text(0, -1.47, "rear", ha="center", va="bottom", fontsize=10.5, color=RED)
    fig.tight_layout(w_pad=1.5)
    fig.savefig(out, bbox_inches="tight")
    for p in extra_out:
        fig.savefig(p, bbox_inches="tight")
    plt.close(fig)


def fig_r1_geometry_two():
    """Slide 8 del deck nuovo (13 nov): solo t = 0 e t = 1, nessuna battuta."""
    fig_r1_geometry(levels=((0.0, "t = 0   consonant"), (1.0, "t = 1   maximal")),
                    out=OUT / "r1_geometry_t0_t1.png",
                    extra_out=(HERE.parents[2] / "i3da Conference" / "figure"
                               / "r1_geometry_t0_t1.png",))


# ---------------------------------------------------------------------------
# R2 e R3: due schemi semplici
# ---------------------------------------------------------------------------

def fig_r2():
    fig, ax = plt.subplots(figsize=(4.6, 4.0))
    top_view_frame(ax, lim=1.35, ticks=False)
    # accordo di b. 1 dopo R1 (senza R2): direzioni reali, raggio 1
    sub = raw[raw["measure"] == 1]
    for v in VOICES:
        row = sub[sub["object_id"] == v].iloc[0]
        r = np.hypot(row.x, row.y)
        ux, uy = row.x / r, row.y / r
        ax.plot(1.15 * ux, 1.15 * uy, MARK[v], color=COLOR[v], ms=10, mec=INK,
                mew=0.6, alpha=0.35, zorder=4)
        ax.plot(0.85 * ux, 0.85 * uy, MARK[v], color=COLOR[v], ms=10, mec=INK,
                mew=0.6, zorder=5)
        ax.annotate("", xy=(0.88 * ux, 0.88 * uy), xytext=(1.12 * ux, 1.12 * uy),
                    arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.6), zorder=6)
    ax.text(1.36, -1.08, "faded: softest  ×1.15\nsolid: loudest  ×0.85", ha="right",
            va="center", fontsize=14, color=INK)
    for s in ax.spines.values():
        s.set_visible(False)
    fig.tight_layout()
    fig.savefig(OUT / "r2_distance.png", bbox_inches="tight")
    plt.close(fig)


def fig_r3():
    fig, ax = plt.subplots(figsize=(4.6, 3.1))
    ax.axhline(0, color="0.6", lw=1.0, ls="--")
    ax.text(1.6, -0.05, "ear level", ha="right", va="top", fontsize=13.5, color=MUTED)
    ax.add_patch(plt.Circle((0, 0), 0.09, fc="white", ec=INK, lw=1.2, zorder=3))
    # lo stesso accordo in due registri medi: R3 lo trasla in blocco
    shape = np.array([[-0.9, 0.12], [-0.3, -0.10], [0.35, 0.18], [0.95, -0.05]])
    for dz, lab, ly in [(-0.55, "low register", -0.82), (0.38, "high register", 0.72)]:
        pts = shape + np.array([0.0, dz])
        ax.plot(pts[:, 0], pts[:, 1], "-", color=GREEN, lw=1.0, alpha=0.6)
        ax.scatter(pts[:, 0], pts[:, 1], s=80, color=GREEN, edgecolor=INK, lw=0.6, zorder=4)
        ax.text(0.0, ly, lab, ha="center", va="center", fontsize=14, color=GREEN)
    ax.annotate("", xy=(-1.4, 0.40), xytext=(-1.4, -0.50),
                arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=1.8))
    ax.set_xlim(-1.65, 1.65)
    ax.set_ylim(-1.0, 0.95)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlabel("side view", color=MUTED, fontsize=13.5)
    for sp in ax.spines.values():
        sp.set_visible(False)
    fig.tight_layout()
    fig.savefig(OUT / "r3_height.png", bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------------------------
# Descrittori
# ---------------------------------------------------------------------------

def fig_descriptors():
    x = np.arange(len(desc))
    fig, axs = plt.subplots(3, 1, figsize=(7.4, 5.2), sharex=True)

    ax = axs[0]
    ax.step(x, desc["tension_t"], where="post", color=RED)
    ax.plot(x, desc["tension_t"], "o", color=RED, ms=6)
    ax.set_ylim(0, 0.5)
    ax.set_yticks([0, 0.25, 0.5])
    ax.set_ylabel("tension t")
    i19 = BARS.index(19)
    ax.annotate("A–B♭  t = 0.39", (i19, desc["tension_t"][i19]),
                xytext=(i19 - 5.6, 0.40), fontsize=11.5,
                arrowprops=dict(arrowstyle="-", lw=0.8, color="0.3"))

    ax = axs[1]
    ax.step(x, desc["mean_velocity"], where="post", color=BLUE)
    ax.plot(x, desc["mean_velocity"], "s", color=BLUE, ms=6)
    ax.set_ylim(0.15, 0.95)
    ax.set_yticks([0.25, 0.5, 0.875])
    ax.set_yticklabels(["pp", "mp", "ff"], fontstyle="italic", fontweight="bold")
    ax.axhline(0.5, color="0.6", lw=0.8, ls="--")
    ax.set_ylabel("dynamics")

    ax = axs[2]
    ax.step(x, desc["mean_pitch"], where="post", color=GREEN)
    ax.plot(x, desc["mean_pitch"], "^", color=GREEN, ms=7)
    ax.axhline(64.5, color="0.6", lw=0.8, ls="--")
    ax.text(0, 65.0, "midpoint", fontsize=10.5, color="0.4", ha="left", va="bottom")
    ax.set_ylim(54, 70)
    ax.set_yticks([55, 60, 65, 70])
    ax.set_ylabel("mean pitch")
    ax.set_xticks(x)
    ax.set_xticklabels([str(b) for b in BARS])
    ax.set_xlabel("bar")

    for a in axs:
        a.grid(alpha=0.3, lw=0.6)
        a.set_xlim(-0.4, len(desc) - 0.6)
        a.spines["top"].set_visible(False)
        a.spines["right"].set_visible(False)
    fig.align_ylabels(axs)
    fig.tight_layout(h_pad=0.5)
    fig.savefig(OUT / "descriptors.png", bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------------------------
# Dalla partitura allo spazio, b. 1 e b. 19
# ---------------------------------------------------------------------------

def score_crops():
    s = 2380 / 1413.0
    p1 = Image.open(MAT / "page1.png").convert("L")
    p2 = Image.open(MAT / "page2.png").convert("L")
    b1 = p1.crop((int(85 * s), int(318 * s), int(505 * s), int(1018 * s)))
    hdr = p2.crop((int(85 * s), int(200 * s), int(290 * s), int(700 * s)))
    hdr.paste(255, (0, 0, hdr.width, int(26 * s)))
    bar = p2.crop((int(1136 * s), int(200 * s), int(1313 * s), int(700 * s)))
    b19 = Image.new("L", (hdr.width + bar.width, max(hdr.height, bar.height)), 255)
    b19.paste(hdr, (0, 0))
    b19.paste(bar, (hdr.width, 0))
    return b1, b19


def fig_score_to_space():
    b1, b19 = score_crops()
    fig = plt.figure(figsize=(12.4, 4.3))
    gs = fig.add_gridspec(1, 4, width_ratios=[0.60, 1.0, 0.78, 1.0], wspace=0.16)
    panels = [(1, b1, "Bar 1   G–B♭–D–F   t = 0.23   pp"),
              (19, b19, "Bar 19   A–A–F–B♭   t = 0.39   p")]
    anchors = {
        1: {"violin_1": (-0.05, 0.80, "center"), "cello": (-0.62, 0.50, "left"),
            "violin_2": (0.84, 0.36, "center"), "viola": (-0.82, -0.27, "left")},
        19: {"violin_1": (-0.33, 0.70, "center"), "viola": (-0.80, -0.14, "left"),
             "cello": (-0.80, -0.38, "left"), "violin_2": (-0.64, -0.72, "left")},
    }
    for c, (bar, img, title) in enumerate(panels):
        axs = fig.add_subplot(gs[0, 2 * c])
        axs.imshow(img, cmap="gray", vmin=0, vmax=255, interpolation="lanczos")
        axs.axis("off")
        axp = fig.add_subplot(gs[0, 2 * c + 1])
        axp.add_patch(plt.Rectangle((-1.4, -1.4), 2.8, 1.4, fc="#F6ECEE", ec="none", zorder=0))
        top_view_frame(axp, lim=1.4)
        sub = raw[raw["measure"] == bar]
        for v in VOICES:
            row = sub[sub["object_id"] == v].iloc[0]
            axp.plot(row.x, row.y, MARK[v], color=COLOR[v], ms=12, mec=INK,
                     mew=0.7, zorder=4)
            lx, ly, ha = anchors[bar][v]
            axp.text(lx, ly, minus(f"{LABEL[v]}  {row.z:+.2f}"), fontsize=11.5,
                     ha=ha, va="center", color=COLOR[v], zorder=5, fontweight="bold")
        axp.set_title(title, fontsize=13.5, pad=6)
        axp.tick_params(length=3, pad=2)
        axp.text(1.36, -1.33, "rear", ha="right", va="bottom", fontsize=10.5, color=RED)
        axp.text(1.36, 1.33, "front", ha="right", va="top", fontsize=10.5, color=MUTED)
    fig.savefig(OUT / "score_to_space.png", bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------------------------
# Tutte le posizioni
# ---------------------------------------------------------------------------

def fig_positions():
    fig, (axa, axb) = plt.subplots(1, 2, figsize=(9.6, 4.4),
                                   gridspec_kw={"width_ratios": [1.0, 1.35], "wspace": 0.28})
    axa.add_patch(plt.Rectangle((-1.35, -1.35), 2.7, 1.35, fc="#F6ECEE", ec="none", zorder=0))
    top_view_frame(axa, lim=1.35)
    for v in VOICES:
        sub = raw[raw["object_id"] == v].sort_values("timestamp_s")
        axa.plot(sub.x, sub.y, MARK[v], color=COLOR[v], ms=8, mec=INK,
                 mew=0.5, alpha=0.95, zorder=4, label=LABEL[v])
    axa.legend(loc="lower right", fontsize=10.5, handletextpad=0.2,
               borderpad=0.3, labelspacing=0.25, frameon=True, framealpha=0.95)
    axa.set_xlabel("x  (left – right)")
    axa.set_ylabel("y  (rear – front)")
    axa.set_title("top view, 52 positions", fontsize=13.5, pad=6)

    x = np.arange(len(desc))
    axb.axhspan(-1.05, 0, color="0.93", zorder=0)
    axb.text(len(desc) - 0.7, -1.0, "below ear level", fontsize=10.5,
             color="0.4", ha="right", va="bottom")
    for v in VOICES:
        sub = raw[raw["object_id"] == v].sort_values("timestamp_s")
        axb.plot(x, sub.z, "-", color=COLOR[v], lw=1.2, alpha=0.7)
        axb.plot(x, sub.z, MARK[v], color=COLOR[v], ms=7, mec=INK, mew=0.5)
    axb.set_xticks(x[::2])
    axb.set_xticklabels([str(b) for b in BARS[::2]])
    axb.set_xlim(-0.5, len(desc) - 0.5)
    axb.set_ylim(-1.05, 0.75)
    axb.set_xlabel("bar")
    axb.set_ylabel("z  (low – high)")
    axb.grid(alpha=0.3, lw=0.6)
    axb.spines["top"].set_visible(False)
    axb.spines["right"].set_visible(False)
    axb.set_title("height per chord", fontsize=13.5, pad=6)
    fig.savefig(OUT / "positions.png", bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------------------------
# Calibrazione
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
    fig, ax = plt.subplots(figsize=(7.6, 3.9))
    ax.plot(x, cr, "o-", color=RED, ms=7, label="before calibration")
    ax.plot(x, cc, "s-", color=BLUE, ms=7, label="after calibration")
    ax.axhline(m_raw, color=RED, lw=1.0, ls="--")
    ax.axhline(m_cal, color=BLUE, lw=1.0, ls="--")
    trans = matplotlib.transforms.blended_transform_factory(ax.transAxes, ax.transData)
    ax.text(1.01, m_raw, minus(f"mean\n{m_raw:.2f}"), color=RED, fontsize=11.5,
            ha="left", va="center", transform=trans, linespacing=0.95, fontweight="bold")
    ax.text(1.01, m_cal, minus(f"mean\n{m_cal:.2f}"), color=BLUE, fontsize=11.5,
            ha="left", va="center", transform=trans, linespacing=0.95, fontweight="bold")
    ax.set_xticks(x)
    ax.set_xticklabels([str(b) for b in BARS])
    ax.set_xlim(-0.4, len(cr) - 0.6)
    ax.set_ylim(-0.95, 0.55)
    ax.set_xlabel("bar")
    ax.set_ylabel("mean x of the chord  (left – right)")
    ax.grid(alpha=0.3, lw=0.6)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="lower left", fontsize=11, ncol=2, frameon=True, framealpha=0.95)
    fig.tight_layout()
    fig.savefig(OUT / "calibration.png", bbox_inches="tight")
    plt.close(fig)
    return m_raw, m_cal


if __name__ == "__main__":
    fig_r1_geometry()
    fig_r2()
    fig_r3()
    fig_descriptors()
    fig_score_to_space()
    fig_positions()
    print("calibration means:", fig_calibration())
    print("written to", OUT)


# ---------------------------------------------------------------------------
# Slide 8 del deck nuovo (15 nov): R1 su due accordi della slide 7
# ---------------------------------------------------------------------------

def _paper_rules():
    import importlib.util
    import sys
    f = HERE.parents[1] / "03_parameter_space_mapping_pipeline" / "src" / "cre" / "paper_rules.py"
    spec = importlib.util.spec_from_file_location("paper_rules", f)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["paper_rules"] = mod
    spec.loader.exec_module(mod)
    return mod


def fig_r1_two_chords(chords=(("C – E – G", [60, 64, 67], ["C", "E", "G"]),
                              ("C – C♯ – D", [60, 61, 62], ["C", "C♯", "D"])),
                      name="r1_chords_CEG_CCsD.png"):
    """Per ogni accordo: vista dall'alto (angolo) e vista frontale x–z (altezza).

    Posizioni calcolate con paper_rules.r1_voicing_geometry (solo R1, niente R2/R3).
    In grigio le dodici direzioni possibili allo stesso t.
    """
    pr = _paper_rules()
    fig = plt.figure(figsize=(13.0, 4.3))
    gs = fig.add_gridspec(1, 5, width_ratios=[1, 0.82, 0.18, 1, 0.82], wspace=0.08)
    cols = [(fig.add_subplot(gs[0]), fig.add_subplot(gs[1])),
            (fig.add_subplot(gs[3]), fig.add_subplot(gs[4]))]
    for (ax, axz), (label, pitches, names) in zip(cols, chords):
        t = pr.compute_harmonic_tension(pitches)
        pos = pr.r1_voicing_geometry([pr.Voice(p, 0.5) for p in pitches], t)
        x = np.array([q.x for q in pos]); y = np.array([q.y for q in pos])
        z = np.array([q.z for q in pos])

        # vista dall'alto
        ax.add_patch(plt.Rectangle((-1.5, -1.5), 3.0, 1.5, fc="#F3E3E5", ec="none", zorder=0))
        top_view_frame(ax, lim=1.5, ticks=False)
        pcs = np.arange(12)
        th = (1 - t) * np.pi * pcs / 11 + t * 2 * np.pi * pcs / 12
        ax.scatter(np.cos(th), np.sin(th), s=16, color="0.72", zorder=2)
        ax.scatter(x, y, s=110, color=RED, edgecolor=INK, lw=0.7, zorder=4)
        for xi, yi, n in zip(x, y, names):
            a = np.arctan2(yi, xi)
            ax.text(1.27 * np.cos(a), 1.27 * np.sin(a), n, ha="center", va="center",
                    fontsize=14, color=INK, zorder=5)
        ax.text(0, 1.47, "front", ha="center", va="top", fontsize=10.5, color=MUTED)
        ax.text(0, -1.47, "rear", ha="center", va="bottom", fontsize=10.5, color=RED)
        for s in ax.spines.values():
            s.set_visible(False)
        ax.set_title(f"{label}    t = {t:.2f}".replace(".", ".", 1), fontsize=15, pad=8,
                     loc="left", x=0.0)

        # vista frontale: x orizzontale, z verticale
        axz.axhline(0, color="0.6", lw=1.0, ls="--", zorder=1)
        axz.axvline(0, color="0.85", lw=0.8, zorder=0)
        for xi, zi in zip(x, z):
            axz.plot([xi, xi], [0, zi], color=RED, lw=1.4, zorder=2)
        axz.scatter(x, z, s=110, color=RED, edgecolor=INK, lw=0.7, zorder=4)
        for xi, zi, n in zip(x, z, names):
            dy = 0.17 if zi >= 0 else -0.17
            axz.text(xi, zi + dy, n, ha="center", va="center", fontsize=14, color=INK, zorder=5)
        axz.add_patch(plt.Circle((0, 0), 0.08, fc="white", ec=INK, lw=1.2, zorder=3))
        axz.set_xlim(-1.3, 1.3)
        axz.set_ylim(-1.5, 1.5)
        axz.set_aspect("equal")
        axz.set_xticks([]); axz.set_yticks([])
        for s in axz.spines.values():
            s.set_visible(False)
        axz.text(-1.25, 1.47, "up", ha="left", va="top", fontsize=10.5, color=MUTED)
        axz.set_title("height, seen from the front", fontsize=12, pad=8, color=MUTED)
    fig.savefig(OUT / name, bbox_inches="tight")
    fig.savefig(HERE.parents[2] / "i3da Conference" / "figure" / name, bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------------------------
# Slide R2/R3 del deck nuovo (15 nov): stile del video della slide 12
# (make_position_video.py, versione minimal: riquadro, "Top view"/"Front view")
# ---------------------------------------------------------------------------

V_FRAME = "#3A4255"
V_REAR = "#F6EEEF"
V_BELOW = "#EEF1F5"
TEST2 = HERE.parent / "test 2 accordi" / "test2_44_raw.csv"
DYN_FONT = dict(family="Times New Roman", style="italic", weight="bold")


def _video_frame(ax):
    for s in ax.spines.values():
        s.set_visible(True)
        s.set_color(V_FRAME)
        s.set_linewidth(0.8)


def fig_r2_video_style(bar=6, name="r2_top_view.png"):
    """R2: lo stesso accordo a pp (s = 1,075) e a ff (s = 0,8875), solo simboli.

    Direzioni = quelle dell'accordo della battuta `bar` del test 2 (slide 12).
    s = 1 + 0,3 (0,5 − v̄): pp v̄ = 0,25, ff v̄ = 0,875, come nel codice.
    """
    df = pd.read_csv(TEST2)
    sub = df[df["measure"] == bar].set_index("object_id").loc[VOICES]
    s_pp, s_ff = 1 + 0.3 * (0.5 - 0.25), 1 + 0.3 * (0.5 - 0.875)
    lim = 1.3
    fig, ax = plt.subplots(figsize=(5.2, 5.5))
    th = np.linspace(0, 2 * np.pi, 361)
    ax.add_patch(plt.Rectangle((-lim, -lim), 2 * lim, lim, fc=V_REAR, ec="none", zorder=0))
    ax.axhline(0, color="0.88", lw=0.8, zorder=0)
    ax.axvline(0, color="0.88", lw=0.8, zorder=0)
    ax.plot(s_pp * np.cos(th), s_pp * np.sin(th), color="0.72", lw=1.0, ls="--", zorder=1)
    ax.plot(s_ff * np.cos(th), s_ff * np.sin(th), color="0.45", lw=1.1, ls="--", zorder=1)
    for v in VOICES:
        a = np.arctan2(sub.loc[v, "y"], sub.loc[v, "x"])
        ux, uy = np.cos(a), np.sin(a)
        ax.plot(s_pp * ux, s_pp * uy, MARK[v], color=COLOR[v], ms=15, mec=INK, mew=0.8,
                alpha=0.3, zorder=4)
        ax.plot(s_ff * ux, s_ff * uy, MARK[v], color=COLOR[v], ms=15, mec=INK, mew=0.8,
                alpha=0.9, zorder=5)
    # dinamiche sugli anelli, in una zona senza voci (dietro a destra)
    b = np.deg2rad(-62)
    ax.annotate("", xy=(s_ff * np.cos(b), s_ff * np.sin(b)),
                xytext=(s_pp * np.cos(b), s_pp * np.sin(b)),
                arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=2.0, mutation_scale=16,
                                shrinkA=0, shrinkB=0), zorder=6)
    a = np.deg2rad(-46)
    ax.text((s_pp + 0.11) * np.cos(a), (s_pp + 0.11) * np.sin(a), "pp", ha="center",
            va="center", fontsize=21, color=INK, **DYN_FONT)
    ax.text((s_ff - 0.15) * np.cos(a), (s_ff - 0.15) * np.sin(a), "ff", ha="center",
            va="center", fontsize=21, color=INK, **DYN_FONT)
    listener(ax)
    ax.set_xlim(-lim, lim); ax.set_ylim(-lim, lim); ax.set_aspect("equal")
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_title("Top view", fontsize=17, pad=8)
    ax.text(0, lim - 0.04, "front", ha="center", va="top", fontsize=12, color=MUTED)
    ax.text(0, -lim + 0.04, "rear", ha="center", va="bottom", fontsize=12, color=RED)
    ax.text(-lim + 0.04, 0.03, "L", fontsize=12, color=MUTED, va="bottom")
    ax.text(lim - 0.04, 0.03, "R", fontsize=12, color=MUTED, va="bottom", ha="right")
    _video_frame(ax)
    fig.savefig(OUT / name, bbox_inches="tight")
    fig.savefig(HERE.parents[2] / "i3da Conference" / "figure" / name, bbox_inches="tight")
    plt.close(fig)


def fig_r3_video_style(name="r3_front_view.png"):
    """R3: lo stesso accordo in due registri, traslato in blocco lungo z (vista frontale)."""
    lim, zmin, zmax = 1.3, -1.3, 1.3
    fig, ax = plt.subplots(figsize=(5.2, 5.5))
    ax.add_patch(plt.Rectangle((-lim, zmin), 2 * lim, -zmin, fc=V_BELOW, ec="none", zorder=0))
    ax.axhline(0, color=INK, lw=1.4, zorder=2)
    ax.add_patch(plt.Circle((0, 0), 0.06, fc="white", ec=INK, lw=1.1, zorder=3))
    shape = np.array([[-0.75, 0.12], [-0.25, -0.10], [0.3, 0.18], [0.85, -0.05]])
    for dz, lab, ly in [(-0.6, "low register", -0.98), (0.55, "high register", 0.95)]:
        pts = shape + np.array([0.0, dz])
        ax.plot(pts[:, 0], pts[:, 1], "-", color=GREEN, lw=1.0, alpha=0.6, zorder=3)
        ax.scatter(pts[:, 0], pts[:, 1], s=110, color=GREEN, edgecolor=INK, lw=0.7, zorder=4)
        ax.text(0.05, ly, lab, ha="center", va="center", fontsize=15, color=GREEN)
    ax.annotate("", xy=(-1.08, 0.55), xytext=(-1.08, -0.6),
                arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=1.8))
    ax.set_xlim(-lim, lim); ax.set_ylim(zmin, zmax); ax.set_aspect("equal")
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_title("Front view", fontsize=17, pad=8)
    _video_frame(ax)
    fig.savefig(OUT / name, bbox_inches="tight")
    fig.savefig(HERE.parents[2] / "i3da Conference" / "figure" / name, bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------------------------
# Slide Calibration del deck nuovo (15 nov): attrazione verso il fronte, k = 1,5
# Dati: timeline corrette del paper (outputs/i3da_final_raw.csv e _calibrated.csv)
# ---------------------------------------------------------------------------

PURPLE = "#762A83"
STAGE = "#E6E1EC"


def fig_calibration_slide(name="calibration_front.png", k=1.5, stage=30.0):
    outd = HERE.parents[1] / "03_parameter_space_mapping_pipeline" / "outputs"
    raw_f = pd.read_csv(outd / "i3da_final_raw.csv")
    cal_f = pd.read_csv(outd / "i3da_final_calibrated.csv")
    for d in (raw_f, cal_f):
        if "active" in d:
            d.drop(d[d["active"] != True].index, inplace=True)  # noqa: E712
    key = ["timestamp_s", "object_id"]
    raw_f = raw_f.drop_duplicates(key).reset_index(drop=True)
    cal_f = cal_f.drop_duplicates(key).reset_index(drop=True)
    psi_raw = np.degrees(np.arctan2(raw_f["x"], raw_f["y"]))
    ext = [int(np.argmin(psi_raw)), int(np.argmax(psi_raw))]
    E_left = -psi_raw.min()

    fig = plt.figure(figsize=(13.6, 4.9))
    gs = fig.add_gridspec(1, 3, width_ratios=[1, 1, 1.05], wspace=0.30)
    lim = 1.3
    for i, (df, title) in enumerate(((raw_f, "Rules only"), (cal_f, "Calibrated"))):
        ax = fig.add_subplot(gs[i])
        ax.add_patch(plt.Rectangle((-lim, -lim), 2 * lim, lim, fc=V_REAR, ec="none", zorder=0))
        h = np.radians(stage)
        ax.fill([0, -2 * np.sin(h), 2 * np.sin(h)], [0, 2 * np.cos(h), 2 * np.cos(h)],
                color=STAGE, lw=0, zorder=0)
        for a in (-h, h):
            ax.plot([0, 2 * np.sin(a)], [0, 2 * np.cos(a)], color="#B9AEC6", lw=0.8, zorder=0)
        ax.axhline(0, color="0.88", lw=0.8, zorder=0)
        th = np.linspace(0, 2 * np.pi, 361)
        ax.plot(np.cos(th), np.sin(th), color="0.6", lw=1.0, ls="--", zorder=1)
        for v in VOICES:
            sub = df[df["object_id"] == v]
            ax.plot(sub["x"], sub["y"], MARK[v], color=COLOR[v], ms=9, mec=INK, mew=0.5,
                    alpha=0.85, ls="none", zorder=4)
        ax.scatter(df["x"].to_numpy()[ext], df["y"].to_numpy()[ext], s=260, facecolor="none",
                   edgecolor=INK, lw=1.3, zorder=5)
        listener(ax)
        ax.set_xlim(-lim, lim); ax.set_ylim(-lim, lim); ax.set_aspect("equal")
        ax.set_xticks([]); ax.set_yticks([])
        share = 100 * np.mean(np.abs(np.degrees(np.arctan2(df["x"], df["y"]))) <= stage)
        ax.set_title(title, fontsize=17, pad=26)
        ax.text(0.5, 1.02, f"{share:.0f}% within ±{stage:.0f}°", transform=ax.transAxes,
                ha="center", va="bottom", fontsize=14,
                color=PURPLE if i else MUTED, fontweight="bold" if i else "normal")
        ax.text(0, -lim + 0.04, "rear", ha="center", va="bottom", fontsize=12, color=RED)
        ax.text(-lim + 0.04, 0.03, "L", fontsize=12, color=MUTED, va="bottom")
        ax.text(lim - 0.04, 0.03, "R", fontsize=12, color=MUTED, va="bottom", ha="right")
        _video_frame(ax)

    # curva dell'attrazione, lato sinistro (E = 127°)
    ax = fig.add_subplot(gs[2])
    E = E_left
    p = np.linspace(0, E, 300)
    pulled = E * np.expm1(k * p / E) / np.expm1(k)
    ax.axhspan(0, stage, color=STAGE, lw=0, zorder=0)
    ax.plot([0, E], [0, E], color="0.6", lw=1.1, ls="--", zorder=1)
    ax.plot(p, pulled, color=PURPLE, lw=2.6, zorder=3)
    x0 = 60.0
    y0 = E * np.expm1(k * x0 / E) / np.expm1(k)
    ax.annotate("", xy=(x0, y0 + 1.5), xytext=(x0, x0 - 1.5),
                arrowprops=dict(arrowstyle="-|>", color=PURPLE, lw=1.6, mutation_scale=14,
                                shrinkA=0, shrinkB=0), zorder=4)
    ax.scatter([0, E], [0, E], s=180, facecolor="none", edgecolor=INK, lw=1.3, zorder=5)
    ax.scatter([0, E], [0, E], s=30, color=INK, zorder=5)
    ax.set_xlim(-4, E + 8); ax.set_ylim(-4, E + 8); ax.set_aspect("equal")
    ticks = [0, 30, 60, 90, round(E)]
    ax.set_xticks(ticks); ax.set_yticks(ticks)
    ax.set_xticklabels([f"{t}°" for t in ticks]); ax.set_yticklabels([f"{t}°" for t in ticks])
    ax.set_xlabel("angle from the front, rules", fontsize=13)
    ax.set_ylabel("after calibration", fontsize=13)
    ax.set_title("Attraction toward the front", fontsize=17, pad=26)
    ax.text(0.5, 1.02, f"k = {k:g}, extremes fixed", transform=ax.transAxes, ha="center",
            va="bottom", fontsize=14, color=PURPLE)
    ax.text(E - 2, stage - 4, "frontal stage", ha="right", va="top", fontsize=11,
            color="#7E6F92")
    _video_frame(ax)
    fig.savefig(OUT / name, bbox_inches="tight")
    fig.savefig(HERE.parents[2] / "i3da Conference" / "figure" / name, bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------------------------
# Descrittori del test 2 (12 accordi, 4/4), per la slide del caso di studio (15 nov)
# ---------------------------------------------------------------------------

def fig_descriptors_test2(name="descriptors_test2.png"):
    d = pd.read_csv(HERE.parent / "test 2 accordi" / "test2_44_descriptors.csv")
    bars = d["measure"].tolist()
    allp = [int(p) for s in d["pitches"] for p in str(s).split(",")]
    p_mid = (min(allp) + max(allp)) / 2.0          # come run_paper_pipeline: 68
    x = np.arange(len(d))
    fig, axs = plt.subplots(3, 1, figsize=(7.4, 5.2), sharex=True)

    ax = axs[0]
    ax.step(x, d["tension_t"], where="post", color=RED)
    ax.plot(x, d["tension_t"], "o", color=RED, ms=6)
    ax.set_ylim(0, 1.0)
    ax.set_yticks([0, 0.5, 1.0])
    ax.set_ylabel("tension t")
    ip = int(d["tension_t"].idxmax())
    ax.annotate(f"G♯–A–B♭–B  t = {d['tension_t'][ip]:.2f}", (ip, d["tension_t"][ip]),
                xytext=(ip - 6.2, 0.80), fontsize=11.5,
                arrowprops=dict(arrowstyle="-", lw=0.8, color="0.3"))

    ax = axs[1]
    ax.step(x, d["mean_velocity"], where="post", color=BLUE)
    ax.plot(x, d["mean_velocity"], "s", color=BLUE, ms=6)
    ax.set_ylim(0.15, 0.95)
    ax.set_yticks([0.25, 0.5, 0.875])
    ax.set_yticklabels(["pp", "mp", "ff"], fontstyle="italic", fontweight="bold")
    ax.axhline(0.5, color="0.6", lw=0.8, ls="--")
    ax.set_ylabel("dynamics")

    ax = axs[2]
    ax.step(x, d["mean_pitch"], where="post", color=GREEN)
    ax.plot(x, d["mean_pitch"], "^", color=GREEN, ms=7)
    ax.axhline(p_mid, color="0.6", lw=0.8, ls="--")
    ax.text(0, p_mid + 1.0, "midpoint", fontsize=10.5, color="0.4", ha="left", va="bottom")
    ax.set_ylim(46, 94)
    ax.set_yticks([50, 60, 70, 80, 90])
    ax.set_ylabel("mean pitch")
    ax.set_xticks(x)
    ax.set_xticklabels([str(b) for b in bars])
    ax.set_xlabel("bar")

    for a in axs:
        a.grid(alpha=0.3, lw=0.6)
        a.set_xlim(-0.4, len(d) - 0.6)
        a.spines["top"].set_visible(False)
        a.spines["right"].set_visible(False)
    fig.align_ylabels(axs)
    fig.tight_layout(h_pad=0.5)
    fig.savefig(OUT / name, bbox_inches="tight")
    fig.savefig(HERE.parents[2] / "i3da Conference" / "figure" / name, bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------------------------
# Partitura del test 2 + descrittori allineati battuta per battuta (15 nov)
# ---------------------------------------------------------------------------

def _score_barlines(png):
    """Stanghette (x in pixel) della partitura su una riga, come make_test2_score.py."""
    img = Image.open(png).convert("RGB")
    g = np.array(img.convert("L")) < 128
    W = g.shape[1]
    rows = np.where(g.sum(1) > W * 0.5)[0]
    lines = np.split(rows, np.where(np.diff(rows) > 2)[0] + 1)
    ly = [int(l.mean()) for l in lines]
    a, b = ly[0], ly[4]
    col = g[a:b + 1].sum(0) / (b - a + 1)
    bl = np.where(col > 0.97)[0]
    segs = np.split(bl, np.where(np.diff(bl) > 3)[0] + 1)
    bounds = [int(sg.mean()) for sg in segs]
    assert len(bounds) == 13, bounds
    return img, bounds


def fig_score_descriptors_test2(name="score_descriptors_test2.png"):
    png = HERE.parents[2] / "i3da Conference" / "figure" / "test2_score_one_line.png"
    img, bounds = _score_barlines(png)
    W, H = img.size
    d = pd.read_csv(HERE.parent / "test 2 accordi" / "test2_44_descriptors.csv")
    allp = [int(p) for s in d["pitches"] for p in str(s).split(",")]
    p_mid = (min(allp) + max(allp)) / 2.0
    left = [bounds[0] + 0.45 * (bounds[1] - bounds[0])] + bounds[1:12]   # inizio musica
    right = bounds[1:13]
    centre = [(l + r) / 2 for l, r in zip(left, right)]

    fig_w = 13.0
    score_h = fig_w * H / W
    plot_h = 1.05
    fig = plt.figure(figsize=(fig_w, score_h + 3 * plot_h + 0.55))
    gs = fig.add_gridspec(4, 1, height_ratios=[score_h, plot_h, plot_h, plot_h], hspace=0.12,
                          left=0.075, right=0.995, top=0.995, bottom=0.03)
    ax = fig.add_subplot(gs[0])
    ax.imshow(img, extent=[0, W, H, 0])
    ax.set_xlim(0, W); ax.set_ylim(H, 0)
    ax.axis("off")

    specs = [
        ("tension_t", "tension t", RED, "o", (0, 1.0), [0, 0.5, 1.0], None, None),
        ("mean_velocity", "dynamics", BLUE, "s", (0.15, 0.95), [0.25, 0.5, 0.875],
         ["pp", "mp", "ff"], 0.5),
        ("mean_pitch", "mean pitch", GREEN, "^", (44, 96), [50, 70, 90], None, p_mid),
    ]
    axs = []
    for i, (col, lab, c, mk, ylim, yt, ytl, ref) in enumerate(specs):
        a = fig.add_subplot(gs[i + 1])
        axs.append(a)
        v = d[col].to_numpy()
        for k in range(12):
            a.plot([left[k], right[k]], [v[k], v[k]], color=c, lw=2.0, zorder=3)
            if k:
                a.plot([left[k], left[k]], [v[k - 1], v[k]], color=c, lw=2.0, zorder=3)
        a.plot(centre, v, mk, color=c, ms=7, mec=INK, mew=0.5, zorder=4)
        for x in bounds[1:12]:
            a.axvline(x, color="0.86", lw=0.8, zorder=0)
        if ref is not None:
            a.axhline(ref, color="0.6", lw=0.8, ls="--", zorder=1)
        a.set_xlim(0, W); a.set_ylim(*ylim)
        a.set_yticks(yt)
        if ytl:
            a.set_yticklabels(ytl, fontstyle="italic", fontweight="bold")
        a.set_xticks([])
        a.set_ylabel(lab, fontsize=13)
        for s in ("top", "right", "bottom"):
            a.spines[s].set_visible(False)
        a.spines["left"].set_bounds(*ylim)
    axs[2].text(left[0], p_mid + 1.5, "midpoint", fontsize=10.5, color="0.4",
                ha="left", va="bottom")
    fig.align_ylabels(axs)
    fig.savefig(OUT / name, bbox_inches="tight")
    fig.savefig(HERE.parents[2] / "i3da Conference" / "figure" / name, bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------------------------
# Modello a tre livelli L1 / L2 / L3, in orizzontale (15 nov)
# ---------------------------------------------------------------------------

def fig_three_levels(name="three_levels.png"):
    from matplotlib.patches import FancyBboxPatch
    FW, FH = 13.0, 4.7
    fig = plt.figure(figsize=(FW, FH))
    base = fig.add_axes([0, 0, 1, 1])
    base.set_xlim(0, FW); base.set_ylim(0, FH); base.axis("off")

    bw, bh, by = 3.5, 2.75, 0.85          # larghezza, altezza, base dei riquadri
    xs = [0.35, 4.55, 9.15]               # L1, L2, L3
    heads = [("L1", "Patch design"), ("L2", "Score writing"), ("L3", "Rule execution")]
    subs = ["which descriptor drives which axis",
            "notes, dynamics, structure",
            "applies L1 to L2, chord by chord"]
    fills = ["white", "white", "#EEF1F5"]
    for x, (lv, nm), sub, fc in zip(xs, heads, subs, fills):
        base.add_patch(FancyBboxPatch((x, by), bw, bh, boxstyle="round,pad=0,rounding_size=0.12",
                                      fc=fc, ec=INK, lw=1.2))
        base.text(x + 0.2, by + bh - 0.28, lv, fontsize=19, fontweight="bold", va="center")
        base.text(x + 0.78, by + bh - 0.28, nm, fontsize=17, va="center")
        base.text(x + bw / 2, by + bh - 0.68, sub, fontsize=12, color=MUTED, ha="center",
                  va="center")

    # chi agisce: compositore sopra L1 + L2, motore sopra L3
    ytop = by + bh + 0.32
    for x0, x1, lab in [(xs[0], xs[1] + bw, "composer"), (xs[2], xs[2] + bw, "engine")]:
        base.plot([x0, x0, x1, x1], [ytop - 0.1, ytop, ytop, ytop - 0.1], color=MUTED, lw=1.1)
        base.text((x0 + x1) / 2, ytop + 0.1, lab, fontsize=14, color=MUTED, ha="center",
                  va="bottom")

    # segni fra i riquadri: L1 + L2 -> L3
    base.text((xs[0] + bw + xs[1]) / 2, by + bh / 2, "+", fontsize=30, color=INK,
              ha="center", va="center")
    base.annotate("", xy=(xs[2] - 0.08, by + bh / 2), xytext=(xs[1] + bw + 0.08, by + bh / 2),
                  arrowprops=dict(arrowstyle="-|>", color=INK, lw=2.0, mutation_scale=20))

    # L1: le tre regole del caso di studio
    for i, (a, b, c) in enumerate([("t", "angle", RED), ("v̄", "distance", BLUE),
                                   ("p̄", "height", GREEN)]):
        yy = by + 1.55 - i * 0.48
        base.text(xs[0] + 1.25, yy, a, fontsize=17, ha="right", va="center", color=c,
                  fontweight="bold")
        base.text(xs[0] + 1.45, yy, "→", fontsize=17, ha="left", va="center", color=c)
        base.text(xs[0] + 1.9, yy, b, fontsize=16, ha="left", va="center", color=c)

    # L2: le prime quattro battute della partitura del test 2
    png = HERE.parents[2] / "i3da Conference" / "figure" / "test2_score_one_line.png"
    img, bounds = _score_barlines(png)
    crop = img.crop((0, 95, bounds[4] + 4, img.height))
    ch = bh - 1.05
    cw = ch * crop.width / crop.height
    axs = fig.add_axes([(xs[1] + (bw - cw) / 2) / FW, (by + 0.12) / FH, cw / FW, ch / FH])
    axs.imshow(crop); axs.axis("off")

    # L3: posizioni dell'accordo di b. 6 del test 2, vista dall'alto
    df = pd.read_csv(TEST2)
    sub = df[df["measure"] == 6].set_index("object_id").loc[VOICES]
    s = 1.75
    axt = fig.add_axes([(xs[2] + (bw - s) / 2) / FW, (by + 0.1) / FH, s / FW, s / FH])
    lim = 1.3
    axt.add_patch(plt.Rectangle((-lim, -lim), 2 * lim, lim, fc=V_REAR, ec="none", zorder=0))
    th = np.linspace(0, 2 * np.pi, 361)
    axt.plot(np.cos(th), np.sin(th), color="0.6", lw=0.9, ls="--", zorder=1)
    for v in VOICES:
        axt.plot(sub.loc[v, "x"], sub.loc[v, "y"], MARK[v], color=COLOR[v], ms=10, mec=INK,
                 mew=0.6, zorder=4)
    listener(axt, r=0.1)
    axt.set_xlim(-lim, lim); axt.set_ylim(-lim, lim); axt.set_aspect("equal")
    axt.set_xticks([]); axt.set_yticks([])
    _video_frame(axt)

    # Pärt, tintinnabuli: lo stesso schema
    for x, txt in zip(xs, ["the triadic rule", "the melody", "the tintinnabuli voice"]):
        base.text(x + bw / 2, by - 0.35, f"Pärt:  {txt}", fontsize=13, color=MUTED,
                  ha="center", va="center", style="italic")
    fig.savefig(OUT / name, bbox_inches="tight")
    fig.savefig(HERE.parents[2] / "i3da Conference" / "figure" / name, bbox_inches="tight")
    plt.close(fig)


def fig_three_levels_minimal(name="three_levels_minimal.png"):
    """Versione sobria, stile della figura LaTeX dei tre paradigmi: serif, solo testo."""
    from matplotlib.patches import FancyBboxPatch
    serif = {"family": "Times New Roman"}
    FW, FH = 13.0, 4.3
    fig = plt.figure(figsize=(FW, FH))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, FW); ax.set_ylim(0, FH); ax.axis("off")
    bw, bh, by = 3.55, 2.75, 1.05
    xs = [0.3, 4.6, 9.15]
    boxes = [
        ("L1", "Patch design",
         "choosing which\nmusical descriptors\nconnect to which\nspatial axes"),
        ("L2", "Score writing",
         "the composer writes\nnotes, dynamics\nand structure"),
        ("L3", "Rule execution",
         "the engine applies\nL1 to L2 deterministically,\nproducing the per-voice\nspatial timeline"),
    ]
    for i, (x, (lv, nm, body)) in enumerate(zip(xs, boxes)):
        ax.add_patch(FancyBboxPatch((x, by), bw, bh, boxstyle="round,pad=0,rounding_size=0.12",
                                    fc="#F2F2F2" if i == 2 else "white", ec="black",
                                    lw=1.3))
        ax.text(x + bw / 2, by + bh - 0.42, f"{lv}  {nm}", fontsize=24, fontweight="bold",
                ha="center", va="center", color="black", fontdict=serif)
        ax.text(x + bw / 2, by + (bh - 0.75) / 2, body, fontsize=19, ha="center",
                va="center", color="black", linespacing=1.25, fontdict=serif)
    ax.text((xs[0] + bw + xs[1]) / 2, by + bh / 2, "+", fontsize=30, ha="center",
            va="center", color="black", fontdict=serif)
    ax.annotate("", xy=(xs[2] - 0.1, by + bh / 2), xytext=(xs[1] + bw + 0.1, by + bh / 2),
                arrowprops=dict(arrowstyle="-|>", color="black", lw=2.2, mutation_scale=24))
    # chi agisce, in grigio sotto, come gli assi della figura LaTeX
    yl = by - 0.3
    for x0, x1, lab in [(xs[0], xs[1] + bw, "composer"), (xs[2], xs[2] + bw, "engine")]:
        ax.plot([x0, x1], [yl, yl], color="black", lw=1.6)
        ax.text((x0 + x1) / 2, yl - 0.32, lab, fontsize=20, color="0.45", ha="center",
                va="center", fontdict=serif)
    fig.savefig(OUT / name, bbox_inches="tight", pad_inches=0.15)
    fig.savefig(HERE.parents[2] / "i3da Conference" / "figure" / name, bbox_inches="tight",
                pad_inches=0.15)
    plt.close(fig)


def fig_lineage_conclusion(name="lineage_conclusion.png"):
    """Chiusura: la fila della slide 4 con il quarto riquadro (this work), stile LaTeX."""
    from matplotlib.patches import FancyBboxPatch
    serif = {"family": "Times New Roman"}
    FW, FH = 13.6, 3.4
    fig = plt.figure(figsize=(FW, FH))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, FW); ax.set_ylim(0, FH); ax.axis("off")
    bw, bh, by = 2.95, 2.3, 0.6
    gap = 0.45
    xs = [0.3 + i * (bw + gap) for i in range(4)]
    boxes = [
        ("Counterpoint", "1725", "harmony derived\nfrom melody", False),
        ("Polyrhythm", "1930", "rhythm derived\nfrom harmonic ratios", False),
        ("Spectralism", "1975", "harmony derived\nfrom a sound spectrum", False),
        ("This work", "2026", "space derived\nfrom the score", True),
    ]
    for x, (nm, yr, body, hot) in zip(xs, boxes):
        ax.add_patch(FancyBboxPatch((x, by), bw, bh, boxstyle="round,pad=0,rounding_size=0.14",
                                    fc="#F2F2F2" if hot else "white", ec="black",
                                    lw=3.0 if hot else 1.3))
        ax.text(x + bw / 2, by + bh - 0.42, nm, fontsize=22, fontweight="bold",
                ha="center", va="center", color="black", fontdict=serif)
        ax.text(x + bw / 2, by + bh - 0.80, yr, fontsize=15, ha="center", va="center",
                color="0.45", style="italic", fontdict=serif)
        ax.text(x + bw / 2, by + 0.62, body, fontsize=18, ha="center", va="center",
                color="black", linespacing=1.3, fontdict=serif)
    for x0, x1 in zip(xs[:-1], xs[1:]):
        ax.annotate("", xy=(x1 - 0.06, by + bh / 2), xytext=(x0 + bw + 0.06, by + bh / 2),
                    arrowprops=dict(arrowstyle="-|>", color="0.55", lw=1.4, mutation_scale=16))
    fig.savefig(OUT / name, bbox_inches="tight", pad_inches=0.15)
    fig.savefig(HERE.parents[2] / "i3da Conference" / "figure" / name, bbox_inches="tight",
                pad_inches=0.15)
    plt.close(fig)
