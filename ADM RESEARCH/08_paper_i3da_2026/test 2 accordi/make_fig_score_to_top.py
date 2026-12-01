"""make_fig_score_to_top.py -- Fig. 4 del paper I3DA (23 nov 2026).

Bb. 9 e 10: la battuta in partitura -> freccia -> vista dall'alto, prima della calibrazione.
Sostituisce fig_score_to_objects.png (vista dall'alto + frontale) con un'immagine che parte
dalla partitura, sul modello della vecchia figura delle bb. 1 e 19.

Partitura: Verovio sulla versione 4/4, con le alterazioni aggiunte come in
i3da Conference/figure/make_test2_score.py (il MusicXML ha <alter> ma non <accidental>).

Uso:
    DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib ../../.venv/bin/python make_fig_score_to_top.py [cartella_figures]
"""
from __future__ import annotations

import io
import re
import sys
from pathlib import Path

import cairosvg
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import verovio
from matplotlib.patches import FancyArrowPatch
from PIL import Image

import make_paper_figures_test2 as base  # stile, colori, dati, vista dall'alto

HERE = Path(__file__).resolve().parent
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(
    "/Users/lorenzomarra/Desktop/PHD - VScode/ADM RESEARCH/08_paper_i3da_2026/"
    "I3da_paper_12_accordi (15 nov)/figures")
SRC = HERE / "test2_44_12_accordi.musicxml"
NAME = {9: "B♭ major", 10: "G♯–A–B♭–B"}


def musicxml() -> str:
    x = SRC.read_text()
    x = re.sub(r'<direction placement="above"><direction-type><metronome>.*?</direction>', "", x)
    for k, v in {"Violin 1": "Vl. I", "Violin 2": "Vl. II", "Viola": "Vla.",
                 "Violoncello": "Vc."}.items():
        x = x.replace(f"<part-name>{k}</part-name>", f"<part-name>{v}</part-name>")
    x = re.sub(r"<part-abbreviation>[^<]*</part-abbreviation>", "", x)
    key = {"B": -1}
    acc = {1: "sharp", -1: "flat", 0: "natural"}

    def add(m):
        n = m.group(0)
        step = re.search(r"<step>(\w)</step>", n).group(1)
        a = re.search(r"<alter>(-?\d+)</alter>", n)
        alt = int(a.group(1)) if a else 0
        if alt == key.get(step, 0):
            return n
        return re.sub(r"(</type>)", r"\1<accidental>%s</accidental>" % acc[alt], n, count=1)

    return re.sub(r"<note>.*?</note>", add, x, flags=re.S)


def render_bar(xml: str, bar: int) -> Image.Image:
    tk = verovio.toolkit()
    tk.setOptions({"pageWidth": 2000, "pageHeight": 4000, "adjustPageHeight": True,
                   "adjustPageWidth": True, "scale": 60, "breaks": "none",
                   "header": "none", "footer": "none", "mnumInterval": 0,
                   "pageMarginLeft": 10, "pageMarginRight": 10, "pageMarginTop": 10,
                   "pageMarginBottom": 10, "spacingStaff": 6, "spacingLinear": 0.45})
    # niente cambi di chiave di cortesia: tolte le chiavi della battuta seguente
    nxt = re.search(r'<measure number="%d"[^>]*>.*?</measure>' % (bar + 1), xml, flags=re.S)
    xml_b = xml
    for m in re.finditer(r'<measure number="%d"[^>]*>.*?</measure>' % (bar + 1), xml, flags=re.S):
        xml_b = xml_b.replace(m.group(0), re.sub(r"<clef[^>]*>.*?</clef>", "", m.group(0),
                                                 flags=re.S))
    tk.loadData(xml_b)
    tk.select({"measureRange": f"{bar}-{bar}"})
    tk.redoLayout()
    svg = tk.renderToSVG(1)
    # niente numero di battuta (lo dice il titolo della riga)
    svg = re.sub(r'<g [^>]*class="mNum[^"]*"[^>]*>\s*<text.*?</text>\s*</g>', "", svg,
                 flags=re.S)
    png = cairosvg.svg2png(bytestring=svg.encode(), output_width=1400, background_color="white")
    img = Image.open(io.BytesIO(png)).convert("RGB")
    g = np.array(img.convert("L")) < 200
    ys, xs = np.where(g)
    return img.crop((xs.min() - 4, ys.min() - 4, xs.max() + 5, ys.max() + 5))


def staff_centres(img: Image.Image) -> list[float]:
    g = np.array(img.convert("L")) < 128
    rows = np.where(g.sum(1) > g.shape[1] * 0.4)[0]
    lines = np.split(rows, np.where(np.diff(rows) > 2)[0] + 1)
    ly = [l.mean() for l in lines]
    assert len(ly) == 20, len(ly)
    return [float(np.mean(ly[5 * i:5 * i + 5])) for i in range(4)]


def main():
    xml = musicxml()
    fig = plt.figure(figsize=(3.5, 3.9))
    rows = [(0.535, 0.92), (0.075, 0.46)]          # (bottom, top) di ogni riga
    imgs = {bar: render_bar(xml, bar) for bar in (9, 10)}
    x_arrow = 0.02 + max((b1 - b0) * im.size[0] / im.size[1] * 3.9 / 3.5
                         for (b0, b1), im in zip(rows, imgs.values())) + 0.075
    for (b0, b1), bar in zip(rows, (9, 10)):
        img = imgs[bar]
        W, H = img.size
        h = b1 - b0
        aw = h * (W / H) * (3.9 / 3.5)            # larghezza dell'asse partitura in frazione
        asc = fig.add_axes([0.02, b0, aw, h])
        asc.imshow(img, extent=(0, W, H, 0)); asc.axis("off")
        for v, yc in zip(base.VOICES, staff_centres(img)):
            asc.plot(W + 0.09 * W, yc, base.MARK[v], color=base.COLOR[v], ms=5,
                     mec=base.INK, mew=0.5, clip_on=False)
        atop = fig.add_axes([0.57, b0, 0.42, h])
        sub = base.raw[base.raw["measure"] == bar].set_index("object_id").loc[base.VOICES]
        d = base.desc[base.desc["measure"] == bar].iloc[0]
        s = 1 + 0.3 * (0.5 - d["mean_velocity"])
        base._top(atop, sub, s)
        x0 = x_arrow
        fig.add_artist(FancyArrowPatch((x0, b0 + h / 2), (0.585, b0 + h / 2),
                                       transform=fig.transFigure, arrowstyle="-|>",
                                       mutation_scale=9, lw=0.9, color=base.INK))
        fig.text(0.02, b1 + 0.018,
                 f"Bar {bar}:  {NAME[bar]},  $t$ = {d['tension_t']:.2f},  "
                 f"$\\bar{{v}}$ = {d['mean_velocity']:.2f},  $\\bar{{p}}$ = {d['mean_pitch']:.1f}",
                 fontsize=8, fontweight="bold", ha="left", va="bottom")
    handles = [plt.Line2D([], [], marker=base.MARK[v], color=base.COLOR[v], mec=base.INK,
                          mew=0.5, ms=5.5, ls="none", label=base.LABEL[v]) for v in base.VOICES]
    fig.legend(handles=handles, loc="lower center", ncol=4, frameon=False, fontsize=7.5,
               handletextpad=0.2, columnspacing=1.4, bbox_to_anchor=(0.5, -0.005))
    OUT.mkdir(parents=True, exist_ok=True)
    out = OUT / "fig_score_to_top.png"
    fig.savefig(out)
    print("scritta", out)


if __name__ == "__main__":
    main()
