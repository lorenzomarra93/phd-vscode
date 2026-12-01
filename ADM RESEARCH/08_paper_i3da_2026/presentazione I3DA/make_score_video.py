"""make_score_video.py -- video unico per il talk: posizioni in alto, partitura in basso.

In alto l'animazione di make_position_video.py (vista dall'alto + vista frontale, rampa di
250 ms che finisce su ogni attacco, da src/cre/glide.py). In basso la partitura di Dorico
(figures/01 - Partitura completa - Quartetto archi.pdf) con un cursore che segue la timeline:
battuta b (4/4, ♩ = 60) = [4(b-1), 4b] s.

Due versioni:
  A  "scorrimento": le 25 battute in una riga che scorre sotto un cursore fisso;
  B  "pagina":      due sistemi affiancati e fermi (bb. 1-13, poi 14-25), il cursore
                    attraversa le battute, la battuta corrente è evidenziata.

I pentagrammi del PDF sono ritagliati uno per uno e rimessi a distanza uniforme
(le due pagine hanno spaziature diverse). Le etichette degli strumenti hanno i colori
dei segni dell'animazione.

Uso:
    python make_score_video.py --version A            # video completo, muto
    python make_score_video.py --version B --preview  # solo 0-24 s, per scegliere
    python make_score_video.py --version A --audio render_binaurale.wav
    python make_score_video.py --stills               # un fotogramma per versione
"""

from __future__ import annotations

import argparse
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

import make_position_video as mpv

HERE = Path(__file__).resolve().parent
PDF = HERE.parent / "figures" / "01 - Partitura completa - Quartetto archi.pdf"
OUT = HERE / "figure_slide"
CACHE = HERE / "figure_slide" / "_score_cache"

W, H = 1920, 1080
TOP_H = 680                     # animazione
SCORE_H = H - TOP_H             # partitura
BAR_S = 4.0                     # 4/4 a ♩ = 60
N_BARS = 25
DPI = 300

VOICES = mpv.VOICES
LABEL = mpv.LABEL
COLOR = mpv.COLOR
FONT = "/System/Library/Fonts/Supplemental/Arial Unicode.ttf"


# ---------------------------------------------------------------------------
# Lettura della partitura: sistemi, pentagrammi, stanghette
# ---------------------------------------------------------------------------

def render_pages():
    CACHE.mkdir(parents=True, exist_ok=True)
    pages = []
    for pg in (1, 2):
        f = CACHE / f"p-{pg}.png"
        if not f.exists():
            subprocess.run(["pdftoppm", "-r", str(DPI), "-png", "-f", str(pg), "-l", str(pg),
                            "-singlefile", str(PDF), str(CACHE / f"p-{pg}")], check=True)
        pages.append(Image.open(f).convert("L"))
    return pages


def analyse(pages):
    """Per ogni sistema: pagina, pentagrammi (y alto, y basso), confini di battuta, inizio musica."""
    systems = []
    for pg, img in enumerate(pages):
        im = np.array(img) < 128
        Wp = im.shape[1]
        staff_rows = np.where(im.sum(1) > Wp * 0.5)[0]
        lines = np.split(staff_rows, np.where(np.diff(staff_rows) > 2)[0] + 1)
        ly = [int(g.mean()) for g in lines]
        staves = [(ly[i], ly[i + 4]) for i in range(0, len(ly), 5)]
        for s in range(0, len(staves), 4):
            st = staves[s:s + 4]
            y0, y1 = st[0][0], st[-1][1]
            col = im[y0:y1 + 1].sum(0) / (y1 - y0 + 1)
            bl = np.where(col > 0.97)[0]
            segs = np.split(bl, np.where(np.diff(bl) > 3)[0] + 1)
            xs = [(int(a[0]), int(a[-1])) for a in segs]
            # xs[0], xs[1] = inizio del sistema (graffa + linea); poi una stanghetta per battuta;
            # la doppia finale può dare due segmenti vicini.
            bounds = [xs[1][1]] + [a for a, _ in xs[2:]]
            if len(bounds) > 2 and bounds[-1] - bounds[-2] < 40:
                bounds = bounds[:-1]
            # fine di chiave/armatura/tempo nella prima battuta: ultimo gruppo prima del contenuto
            L, R = bounds[0] + 1, bounds[1]
            ink = np.zeros(R - L, bool)
            for a, b in st:
                band = im[a - 40:b + 40, L:R].copy()
                band[band.sum(1) > (R - L) * 0.5] = False
                ink |= band.sum(0) > 0
            idx = np.where(ink)[0]
            cl = [c for c in np.split(idx, np.where(np.diff(idx) > 10)[0] + 1) if len(c) > 3]
            music_start = int(cl[-2][-1]) + L + 20 if len(cl) >= 2 else L
            systems.append(dict(page=pg, staves=st, bounds=bounds, music_start=music_start,
                                clef_start=bounds[0] + 1))
    n = sum(len(s["bounds"]) - 1 for s in systems)
    assert n == N_BARS, f"trovate {n} battute invece di {N_BARS}"
    return systems


def restack(img: Image.Image, sysd, x0: int, x1: int, up=125, down=110, gap_cut=0.85):
    """Ritaglia i quattro pentagrammi di un sistema fra x0 e x1 e li rimette a distanza uniforme."""
    st = sysd["staves"]
    staff_h = max(b - a for a, b in st)
    cell = up + staff_h + down
    out = Image.new("L", (x1 - x0, cell * 4), 255)
    for i, (a, b) in enumerate(st):
        top = a - up if i == 0 else int(st[i - 1][1] + gap_cut * (a - st[i - 1][1]))
        bot = b + down if i == 3 else int(b + gap_cut * (st[i + 1][0] - b))
        bot = min(bot, b + down)
        top = max(top, a - up)
        crop = img.crop((x0, top, x1, bot))
        # nella zona di chiave e armatura tiene solo il proprio rigo: toglie le punte
        # delle chiavi dei righi vicini che entrano nella fascia
        cz = max(0, sysd["music_start"] - x0 - 20)
        if cz:
            dr = ImageDraw.Draw(crop)
            if i > 0:   # sopra il primo rigo ci sono solo tempo e numero di battuta: si tengono
                dr.rectangle((0, 0, cz, max(0, a - 55 - top)), fill=255)
            dr.rectangle((0, b + 55 - top, cz, crop.height), fill=255)
        out.paste(crop, (0, i * cell + (up - (a - top))))
    return out, cell, up, staff_h


# ---------------------------------------------------------------------------
# Versione A: una riga continua
# ---------------------------------------------------------------------------

def build_strip(pages, systems):
    """Riga unica: sistema 1 con chiave, poi i sistemi 2-4 senza chiave e armatura."""
    parts, bar_x, x = [], [], 0
    for i, s in enumerate(systems):
        img = pages[s["page"]]
        x0 = s["clef_start"] if i == 0 else s["music_start"] - 10
        x1 = s["bounds"][-1] + 4
        part, cell, up, staff_h = restack(img, s, x0, x1)
        parts.append(part)
        b = s["bounds"]
        for k in range(len(b) - 1):
            left = (s["music_start"] if k == 0 else b[k]) - x0 + x
            bar_x.append((left, b[k + 1] - x0 + x))
        x += part.width
    strip = Image.new("L", (x, parts[0].height), 255)
    xx = 0
    for p in parts:
        strip.paste(p, (xx, 0)); xx += p.width
    return strip, bar_x, cell, up, staff_h


def time_to_x(t, bar_x):
    b = int(min(N_BARS - 1, max(0, t // BAR_S)))
    l, r = bar_x[b]
    a = min(1.0, max(0.0, (t - b * BAR_S) / BAR_S))
    return l + a * (r - l), b


# ---------------------------------------------------------------------------
# Composizione dei fotogrammi
# ---------------------------------------------------------------------------

class ScorePanel:
    LABEL_W = 150

    def __init__(self, version: str):
        self.version = version
        pages = render_pages()
        self.systems = analyse(pages)
        self.pages = pages
        self.font = ImageFont.truetype(FONT, 22)
        self.font_small = ImageFont.truetype(FONT, 17)
        if version == "A":
            strip, self.bar_x, cell, up, staff_h = build_strip(pages, self.systems)
            self.scale = (SCORE_H - 20) / strip.height
            self.img = strip.resize((int(strip.width * self.scale), SCORE_H - 20), Image.LANCZOS).convert("RGB")
            self.bar_x = [(l * self.scale, r * self.scale) for l, r in self.bar_x]
            self.cell, self.up, self.staff_h = cell * self.scale, up * self.scale, staff_h * self.scale
        else:
            self.page_imgs, self.page_bars = [], []   # due "pagine": sistemi (1,2) e (3,4)
            for pair in ((0, 1), (2, 3)):
                ims, bars, x = [], [], 0
                for si in pair:
                    s = self.systems[si]
                    x0, x1 = s["clef_start"], s["bounds"][-1] + 4
                    part, cell, up, staff_h = restack(pages[s["page"]], s, x0, x1)
                    b = s["bounds"]
                    for k in range(len(b) - 1):
                        left = (s["music_start"] if k == 0 else b[k]) - x0 + x
                        bars.append((left, b[k + 1] - x0 + x))
                    ims.append(part)
                    x += part.width + 120
                page = Image.new("L", (x - 120, ims[0].height), 255)
                xx = 0
                for p in ims:
                    page.paste(p, (xx, 0)); xx += p.width + 120
                self.page_imgs.append(page); self.page_bars.append(bars)
            avail_w = W - self.LABEL_W - 30
            self.scale = min((SCORE_H - 20) / self.page_imgs[0].height,
                             avail_w / max(p.width for p in self.page_imgs))
            self.page_imgs = [p.resize((int(p.width * self.scale), int(p.height * self.scale)),
                                       Image.LANCZOS).convert("RGB") for p in self.page_imgs]
            self.page_bars = [[(l * self.scale, r * self.scale) for l, r in bars]
                              for bars in self.page_bars]
            self.cell, self.up, self.staff_h = cell * self.scale, up * self.scale, staff_h * self.scale
            self.bar_page = [0] * 13 + [1] * 12

    def labels(self, d: ImageDraw.ImageDraw, y_off: float):
        for i, v in enumerate(VOICES):
            yc = y_off + i * self.cell + self.up + self.staff_h / 2
            d.text((18, yc), LABEL[v], fill=COLOR[v], font=self.font, anchor="lm")
            d.rectangle((8, yc - 14, 12, yc + 14), fill=COLOR[v])

    def frame(self, t: float) -> Image.Image:
        panel = Image.new("RGB", (W, SCORE_H), "white")
        d = ImageDraw.Draw(panel)
        y_off = 10
        if self.version == "A":
            play_x = 0.38 * W
            x, b = time_to_x(t, self.bar_x)
            l, r = self.bar_x[b]
            shift = int(round(play_x - x))
            panel.paste(self.img, (shift, y_off))
            ov = Image.new("RGBA", (W, SCORE_H), (0, 0, 0, 0))
            od = ImageDraw.Draw(ov)
            od.rectangle((l + shift, y_off, r + shift, SCORE_H - 10), fill=(33, 102, 172, 28))
            panel.paste(ov, (0, 0), ov)
            d = ImageDraw.Draw(panel)
            # fascia bianca per le etichette fisse
            d.rectangle((0, 0, self.LABEL_W, SCORE_H), fill="white")
            d.line((self.LABEL_W, 8, self.LABEL_W, SCORE_H - 8), fill=(210, 214, 222), width=1)
            d.line((play_x, 4, play_x, SCORE_H - 4), fill=(178, 24, 43), width=3)
        else:
            b = int(min(N_BARS - 1, max(0, t // BAR_S)))
            pg = self.bar_page[b]
            img, bars = self.page_imgs[pg], self.page_bars[pg]
            x0 = self.LABEL_W + (W - self.LABEL_W - img.width) // 2
            panel.paste(img, (x0, y_off))
            first = 0 if pg == 0 else 13
            l, r = bars[b - first]
            a = min(1.0, max(0.0, (t - b * BAR_S) / BAR_S))
            x = x0 + l + a * (r - l)
            ov = Image.new("RGBA", (W, SCORE_H), (0, 0, 0, 0))
            ImageDraw.Draw(ov).rectangle((x0 + l, y_off, x0 + r, SCORE_H - 10), fill=(33, 102, 172, 34))
            panel.paste(ov, (0, 0), ov)
            d = ImageDraw.Draw(panel)
            d.line((x, 4, x, SCORE_H - 4), fill=(178, 24, 43), width=3)
        self.labels(d, y_off)
        return panel


def top_frame(fig, t):
    mpv.draw(fig, t, show_progress=False, bottom=0.03, top=0.86, minimal=True)
    fig.canvas.draw()
    return Image.frombuffer("RGBA", fig.canvas.get_width_height(),
                            fig.canvas.buffer_rgba(), "raw", "RGBA", 0, 1).convert("RGB")


def compose(fig, panel: ScorePanel, t):
    frame = Image.new("RGB", (W, H), "white")
    frame.paste(top_frame(fig, t), (0, 0))
    frame.paste(panel.frame(t), (0, TOP_H))
    ImageDraw.Draw(frame).line((40, TOP_H, W - 40, TOP_H), fill=(210, 214, 222), width=1)
    return frame


def make_fig():
    import matplotlib.pyplot as plt
    return plt.figure(figsize=(W / 100, TOP_H / 100), dpi=100)


def render_video(version, fps, t_end, audio, suffix="", speed=1.0):
    panel = ScorePanel(version)
    fig = make_fig()
    silent = OUT / f"score_video_{version}{suffix}_silent.mp4"
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", str(silent)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    # speed > 1: il tempo musicale corre più veloce del video (senza audio si può)
    for i in range(int(round(t_end / speed * fps))):
        proc.stdin.write(compose(fig, panel, i / fps * speed).tobytes())
    proc.stdin.close(); proc.wait()
    print("scritto", silent)
    if audio:
        out = OUT / f"score_video_{version}{suffix}.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(silent), "-i", str(audio),
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest", str(out)],
                       check=True)
        print("scritto", out)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--version", choices=["A", "B"], default="B")
    ap.add_argument("--fps", type=int, default=25)
    ap.add_argument("--preview", action="store_true", help="solo 0-24 s")
    ap.add_argument("--audio", type=Path, default=None)
    ap.add_argument("--stills", action="store_true")
    ap.add_argument("--timeline", choices=["raw", "calibrated"], default="calibrated",
                    help="raw = solo regole R1-R3 (video 1); calibrated = con calibrazione (video 2)")
    ap.add_argument("--calib-chart", action="store_true",
                    help="grafico del centro della scena prima/dopo la calibrazione")
    ap.add_argument("--view3d", action="store_true", help="aggiunge la vista 3D (terza colonna)")
    ap.add_argument("--speed", type=float, default=1.0,
                    help="velocità rispetto al tempo reale (es. 2 = 51 s), solo senza audio")
    a = ap.parse_args()
    mpv.use_timeline(a.timeline)
    mpv.SHOW_CALIB_CHART = a.calib_chart
    mpv.SHOW_3D = a.view3d
    if a.stills:
        fig = make_fig()
        for v in ("A", "B"):
            p = ScorePanel(v)
            for t in (9.0, 58.0):
                f = OUT / f"score_video_{v}_t{int(t)}.png"
                compose(fig, p, t).save(f)
                print("scritto", f)
    else:
        suffix = ("_raw" if a.timeline == "raw" else "_cal") + ("_3d" if a.view3d else "") \
            + ("_preview" if a.preview else "") \
            + (f"_x{a.speed:g}" if a.speed != 1 else "")
        render_video(a.version, a.fps, 24.0 if a.preview else mpv.END_S, a.audio, suffix,
                     speed=a.speed)
