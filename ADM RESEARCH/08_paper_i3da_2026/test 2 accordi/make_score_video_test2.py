"""make_score_video_test2.py -- video "partitura + viste" per i dodici accordi del test 2.

Stesso video della slide 12 del talk I3DA (`presentazione I3DA/make_score_video.py`, versione B
con vista 3D), ma con le timeline del test 2 (accordi di 4/2 a semiminima = 60, quindi 8 s per
accordo, 12 battute, 96 s + 2 s di coda).

In alto: le funzioni di disegno di `make_position_video.py` (vista dall'alto, frontale, 3D),
con dati, eventi e durata sostituiti da quelli del test 2.
In basso: la partitura impaginata da Verovio dal MusicXML del test 2 (nomi degli strumenti e
indicazione di tempo tolti: Verovio 6.4 disegna male "semiminima = 60"; il tempo è riscritto a mano),
con la battuta corrente evidenziata e un cursore che la attraversa in 8 s.

Richiede verovio e cairosvg nel venv principale; cairosvg trova la libreria cairo di Homebrew
con DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib.

Uso:
    DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib "/Users/lorenzomarra/Desktop/PHD - VScode/.venv/bin/python" make_score_video_test2.py --stills
    ... make_score_video_test2.py                       # raw + 3D, tempo reale (98 s)
    ... make_score_video_test2.py --speed 2             # raw + 3D, doppia velocità (49 s)
    ... make_score_video_test2.py --timeline calibrated # con la calibrazione verso il fronte
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
DECK = HERE.parent / "presentazione I3DA"
sys.path.insert(0, str(DECK))
import make_position_video as mpv  # noqa: E402

# due versioni del test 2: "42" = 4/2, 8 s per accordo (6 nov); "44" = 4/4, 4 s per accordo,
# meno dinamiche e tre forcelle (genera_test2_44.py, 10 nov). configure() le sceglie.
PREFIX = "test2"
XML = HERE / "test2_12_accordi.musicxml"
LABELS = None              # etichette di dinamica per accordo (solo 44)
OUT = HERE / "video"
CACHE = OUT / "_cache"

W, H = 1920, 1080
TOP_H = 580
SCORE_H = H - TOP_H
BAR_S = 8.0
N_BARS = 12
Z_MIN = -1.4                    # z più bassa del test 2: -1.29
FONT = "/System/Library/Fonts/Supplemental/Arial Unicode.ttf"


# ---------------------------------------------------------------------------
# dati del test 2 al posto di quelli del caso di studio
# ---------------------------------------------------------------------------

def configure(score: str) -> None:
    global PREFIX, XML, BAR_S, LABELS
    if score == "44":
        import genera_test2_44 as g
        PREFIX, XML, BAR_S, LABELS = "test2_44", HERE / "test2_44_12_accordi.musicxml", 4.0, g.dynamic_labels()
    else:
        PREFIX, XML, BAR_S, LABELS = "test2", HERE / "test2_12_accordi.musicxml", 8.0, None


def load_test2(kind: str) -> None:
    mpv.desc = pd.read_csv(HERE / f"{PREFIX}_descriptors.csv")
    mpv._raw = pd.read_csv(HERE / f"{PREFIX}_raw.csv").sort_values(["timestamp_s", "object_index"])
    mpv.TIMELINE = HERE / f"{PREFIX}_calibrated.csv"
    mpv._cal = pd.read_csv(mpv.TIMELINE).sort_values(["timestamp_s", "object_index"])
    mpv.tl = pd.read_csv(mpv.TIMELINE)
    mpv.EVENTS = sorted(mpv.tl["timestamp_s"].unique())
    mpv.S_R2 = np.array([1 + mpv.KAPPA * (0.5 - mpv.desc.loc[mpv.desc["time_s"] == e,
                                                               "mean_velocity"].iloc[0])
                         for e in mpv.EVENTS])
    mpv.END_S = mpv.EVENTS[-1] + BAR_S + 2.0
    mpv.DYNAMIC[0.625] = "mf"
    for c in (mpv._GT, mpv._GT_NOCLIP, mpv._CHART):
        c.clear()
    mpv.use_timeline(kind)


# ---------------------------------------------------------------------------
# partitura
# ---------------------------------------------------------------------------

def render_score() -> Image.Image:
    CACHE.mkdir(parents=True, exist_ok=True)
    png = CACHE / f"score_{PREFIX}.png"
    if not png.exists():
        import cairosvg
        import verovio
        x = XML.read_text()
        x = re.sub(r'<direction placement="above"><direction-type><metronome>.*?</direction>', "", x)
        x = re.sub(r"<part-name>[^<]*</part-name>", "<part-name></part-name>", x)
        x = re.sub(r"<part-abbreviation>[^<]*</part-abbreviation>", "", x)
        tk = verovio.toolkit()
        tk.setOptions({"pageWidth": 5000, "pageHeight": 2000, "adjustPageHeight": True,
                       "scale": 60, "breaks": "none", "header": "none", "footer": "none",
                       "pageMarginLeft": 20, "pageMarginRight": 20, "pageMarginTop": 20,
                       "pageMarginBottom": 20, "spacingStaff": 4, "spacingSystem": 0,
                       # 4/4: le semibrevi stanno strette; più spazio lineare porta la partitura
                       # alla proporzione del pannello (larghezza/altezza ~3,6)
                       **({"spacingLinear": 0.45, "pageWidth": 20000, "adjustPageWidth": True}
                          if PREFIX == "test2_44" else {})})
        tk.loadData(x)
        cairosvg.svg2png(bytestring=tk.renderToSVG(1).encode(), write_to=str(png),
                         output_width=3600, background_color="white")
    return Image.open(png).convert("L")


class ScorePanel:
    LABEL_W = 150

    def __init__(self):
        img = render_score()
        im = np.array(img) < 128
        Wp = im.shape[1]
        rows = np.where(im.sum(1) > Wp * 0.5)[0]
        lines = np.split(rows, np.where(np.diff(rows) > 2)[0] + 1)
        ly = [int(g.mean()) for g in lines]
        assert len(ly) == 20, f"trovate {len(ly)} linee di rigo invece di 20"
        staves = [(ly[i], ly[i + 4]) for i in range(0, 20, 5)]
        a, b = staves[0]
        col = im[a:b + 1].sum(0) / (b - a + 1)
        bl = np.where(col > 0.97)[0]
        segs = np.split(bl, np.where(np.diff(bl) > 3)[0] + 1)
        bounds = [int(s[0]) for s in segs]
        assert len(bounds) == N_BARS + 1, f"trovate {len(bounds) - 1} battute invece di {N_BARS}"
        wb = float(np.median(np.diff(bounds[1:])))
        x0, x1 = bounds[0] - 8, bounds[-1] + 8
        crop = img.crop((x0, 0, x1, img.height))
        self.scale = min((SCORE_H - 24) / crop.height, (W - self.LABEL_W - 40) / crop.width)
        self.img = crop.resize((int(crop.width * self.scale), int(crop.height * self.scale)),
                               Image.LANCZOS).convert("RGB")
        k = self.scale
        lefts = [bounds[1] - 0.9 * wb] + bounds[1:-1]
        self.bars = [((l - x0) * k, (r - x0) * k) for l, r in zip(lefts, bounds[1:])]
        self.staff_c = [((s0 + s1) / 2) * k for s0, s1 in staves]
        self.x_img = self.LABEL_W + (W - self.LABEL_W - self.img.width) // 2
        self.y_img = 12
        self.font = ImageFont.truetype(FONT, 22)
        self.font_tempo = ImageFont.truetype(FONT, 20)

    def frame(self, t: float) -> Image.Image:
        panel = Image.new("RGB", (W, SCORE_H), "white")
        panel.paste(self.img, (self.x_img, self.y_img))
        b = int(min(N_BARS - 1, max(0, t // BAR_S)))
        l, r = self.bars[b]
        a = min(1.0, max(0.0, (t - b * BAR_S) / BAR_S))
        ov = Image.new("RGBA", (W, SCORE_H), (0, 0, 0, 0))
        ImageDraw.Draw(ov).rectangle((self.x_img + l, self.y_img, self.x_img + r, SCORE_H - 8),
                                     fill=(33, 102, 172, 34))
        panel.paste(ov, (0, 0), ov)
        d = ImageDraw.Draw(panel)
        x = self.x_img + l + a * (r - l)
        d.line((x, 4, x, SCORE_H - 4), fill=(178, 24, 43), width=3)
        d.text((self.x_img + self.bars[0][0], self.y_img + 4), "♩ = 60", fill=(28, 34, 48),
               font=self.font_tempo)
        for v, yc in zip(mpv.VOICES, self.staff_c):
            y = self.y_img + yc
            d.text((18, y), mpv.LABEL[v], fill=mpv.COLOR[v], font=self.font, anchor="lm")
            d.rectangle((8, y - 14, 12, y + 14), fill=mpv.COLOR[v])
        return panel


# ---------------------------------------------------------------------------
# fotogrammi e video
# ---------------------------------------------------------------------------

def make_fig():
    import matplotlib.pyplot as plt
    return plt.figure(figsize=(W / 100, TOP_H / 100), dpi=100)


def top_frame(fig, t):
    mpv.draw(fig, t, show_progress=False, bottom=0.03, top=0.85, minimal=True)
    bar = int(min(N_BARS - 1, max(0, t // BAR_S))) + 1
    for txt in fig.texts:           # mpv conta battute di 4 s: si corregge per il 4/2
        if txt.get_text().startswith("Bar "):
            txt.set_text(f"Bar {bar}")
        if LABELS and txt.get_text().startswith("Tension"):
            d = mpv.desc.iloc[bar - 1]   # dinamica come in partitura: cresc./dim. nelle forcelle
            txt.set_text(f"Tension  t = {d['tension_t']:.2f}        "
                         f"Dynamics  {LABELS[bar - 1]}  (v̄ = {d['mean_velocity']:.2f})")
    # nel test 2 z va da -1.29 a 1.16: le viste di mpv tagliano sotto -1.05
    import matplotlib.pyplot as plt
    ax_front = fig.axes[1]
    ax_front.add_patch(plt.Rectangle((-1.25, Z_MIN), 2.5, -1.05 - Z_MIN, fc="#EEF1F5", ec="none",
                                     zorder=0))
    ax_front.set_ylim(Z_MIN, 1.25)
    if mpv.SHOW_3D:
        fig.axes[2].set_zlim(Z_MIN, 1.2)
    fig.canvas.draw()
    return Image.frombuffer("RGBA", fig.canvas.get_width_height(),
                            fig.canvas.buffer_rgba(), "raw", "RGBA", 0, 1).convert("RGB")


def compose(fig, panel, t):
    frame = Image.new("RGB", (W, H), "white")
    frame.paste(top_frame(fig, t), (0, 0))
    frame.paste(panel.frame(t), (0, TOP_H))
    ImageDraw.Draw(frame).line((40, TOP_H, W - 40, TOP_H), fill=(210, 214, 222), width=1)
    return frame


def render_video(fps, suffix, speed):
    panel = ScorePanel()
    fig = make_fig()
    OUT.mkdir(parents=True, exist_ok=True)
    out = OUT / f"score_video_{PREFIX}{suffix}_silent.mp4"
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", str(out)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(int(round(mpv.END_S / speed * fps))):
        proc.stdin.write(compose(fig, panel, i / fps * speed).tobytes())
    proc.stdin.close()
    proc.wait()
    print("scritto", out)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--score", choices=["42", "44"], default="44",
                    help="42 = 4/2, 8 s per accordo; 44 = 4/4, 4 s per accordo, con forcelle")
    ap.add_argument("--timeline", choices=["raw", "calibrated"], default="raw")
    ap.add_argument("--no3d", action="store_true")
    ap.add_argument("--speed", type=float, default=1.0)
    ap.add_argument("--fps", type=int, default=25)
    ap.add_argument("--stills", action="store_true")
    a = ap.parse_args()
    configure(a.score)
    load_test2(a.timeline)
    mpv.SHOW_3D = not a.no3d
    if a.stills:
        OUT.mkdir(parents=True, exist_ok=True)
        fig, panel = make_fig(), ScorePanel()
        for t in ((4.0, 30.0, 76.0) if a.score == "42" else (2.0, 10.0, 38.0)):
            f = OUT / f"still_{PREFIX}_{a.timeline}_t{int(t)}.png"
            compose(fig, panel, t).save(f)
            print("scritto", f)
    else:
        suffix = f"_{a.timeline}" + ("" if a.no3d else "_3d") + (f"_x{a.speed:g}" if a.speed != 1 else "")
        render_video(a.fps, suffix, a.speed)
