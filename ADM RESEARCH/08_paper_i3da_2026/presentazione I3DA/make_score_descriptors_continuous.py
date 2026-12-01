"""make_score_descriptors_continuous.py -- immagine della slide 10 con la dinamica continua.

18 nov 2026, su richiesta di Lorenzo. Come fig_score_descriptors_test2 di make_slide_figures.py
(partitura del test 2 + tensione, dinamica, altezza media battuta per battuta), ma la curva
della dinamica segue le forcelle in modo continuo (../test 2 accordi/dinamica_continua.py),
come il video della slide 11. Tensione e altezza media restano a gradini: cambiano solo
sugli attacchi. L'immagine vecchia non viene toccata.

Uso:  ../../.venv/bin/python make_score_descriptors_continuous.py
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import make_slide_figures as msf

sys.path.insert(0, str(msf.HERE.parent / "test 2 accordi"))
import dinamica_continua as dc  # noqa: E402

NAME = "score_descriptors_test2_continuous.png"
DESKTOP = Path("/Users/lorenzomarra/Desktop/i3da conference ")


def main() -> Path:
    dc.check()
    png = msf.HERE.parents[2] / "i3da Conference" / "figure" / "test2_score_one_line.png"
    img, bounds = msf._score_barlines(png)
    W, H = img.size
    d = pd.read_csv(msf.HERE.parent / "test 2 accordi" / "test2_44_descriptors.csv")
    allp = [int(p) for s in d["pitches"] for p in str(s).split(",")]
    p_mid = (min(allp) + max(allp)) / 2.0
    left = [bounds[0] + 0.45 * (bounds[1] - bounds[0])] + bounds[1:12]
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
        ("tension_t", "tension t", msf.RED, "o", (0, 1.0), [0, 0.5, 1.0], None, None),
        ("mean_velocity", "dynamics", msf.BLUE, "s", (0.15, 0.95), [0.25, 0.5, 0.875],
         ["pp", "mp", "ff"], 0.5),
        ("mean_pitch", "mean pitch", msf.GREEN, "^", (44, 96), [50, 70, 90], None, p_mid),
    ]
    axs = []
    for i, (col, lab, c, mk, ylim, yt, ytl, ref) in enumerate(specs):
        a = fig.add_subplot(gs[i + 1])
        axs.append(a)
        if col == "mean_velocity":
            # curva continua: dentro la battuta k il tempo va da 4k a 4k + 4 s
            xs, ys = [], []
            for k in range(12):
                tt = np.linspace(k * dc.BAR_S, (k + 1) * dc.BAR_S - 1e-6, 81)
                xs += list(left[k] + (tt - k * dc.BAR_S) / dc.BAR_S * (right[k] - left[k]))
                ys += [dc.velocity(t) for t in tt]
            a.plot(xs, ys, color=c, lw=2.0, zorder=3)
            v_mid = [dc.velocity((k + 0.5) * dc.BAR_S) for k in range(12)]
            a.plot(centre, v_mid, mk, color=c, ms=7, mec=msf.INK, mew=0.5, zorder=4)
        else:
            v = d[col].to_numpy()
            for k in range(12):
                a.plot([left[k], right[k]], [v[k], v[k]], color=c, lw=2.0, zorder=3)
                if k:
                    a.plot([left[k], left[k]], [v[k - 1], v[k]], color=c, lw=2.0, zorder=3)
            a.plot(centre, v, mk, color=c, ms=7, mec=msf.INK, mew=0.5, zorder=4)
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
    out = msf.OUT / NAME
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)
    shutil.copy2(out, DESKTOP / NAME)
    return out


if __name__ == "__main__":
    print("scritto", main())
