"""make_score_video_test2_continuous.py -- video della slide 11 con la dinamica continua.

18 nov 2026, su richiesta di Lorenzo. Stesso video di make_score_video_test2.py (versione 4/4,
grezza, con la vista 3D), con due differenze:
  1. il raggio di R2 segue v(t) dentro le forcelle (dinamica_continua.py), quindi gli oggetti
     si avvicinano e si allontanano gradualmente nei crescendo e nei diminuendo;
  2. la partitura mostra le cinque alterazioni che mancavano (il MusicXML ha <alter> ma non
     <accidental>, e Verovio disegna solo il secondo), come make_test2_score.py.
Il video vecchio e la sua cache non vengono toccati: uscita con il suffisso _continuous.

Uso (venv di ADM RESEARCH):
    DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib .venv/bin/python make_score_video_test2_continuous.py --stills
    DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib .venv/bin/python make_score_video_test2_continuous.py
"""
from __future__ import annotations

import argparse
import re

import numpy as np
import pandas as pd
from PIL import Image

import make_score_video_test2 as base
import dinamica_continua as dc

mpv = base.mpv


# ---------------------------------------------------------------------------
# partitura con le alterazioni
# ---------------------------------------------------------------------------

KEY = {"B": -1}                     # un bemolle in chiave
ACC = {1: "sharp", -1: "flat", 0: "natural"}


def _add_accidentals(x: str) -> str:
    def add(m):
        note = m.group(0)
        st = re.search(r"<step>(\w)</step>", note)
        if not st:
            return note
        a = re.search(r"<alter>(-?\d+)</alter>", note)
        alter = int(a.group(1)) if a else 0
        if alter == KEY.get(st.group(1), 0) or "<accidental>" in note:
            return note
        return re.sub(r"(</type>)", r"\1<accidental>%s</accidental>" % ACC[alter], note, count=1)
    return re.sub(r"<note>.*?</note>", add, x, flags=re.S)


def render_score() -> Image.Image:
    base.CACHE.mkdir(parents=True, exist_ok=True)
    png = base.CACHE / f"score_{base.PREFIX}_accidentals.png"
    if not png.exists():
        import cairosvg
        import verovio
        x = base.XML.read_text()
        x = re.sub(r'<direction placement="above"><direction-type><metronome>.*?</direction>', "", x)
        x = re.sub(r"<part-name>[^<]*</part-name>", "<part-name></part-name>", x)
        x = re.sub(r"<part-abbreviation>[^<]*</part-abbreviation>", "", x)
        x = _add_accidentals(x)
        print("alterazioni scritte:", x.count("<accidental>"))
        tk = verovio.toolkit()
        tk.setOptions({"pageWidth": 20000, "pageHeight": 2000, "adjustPageHeight": True,
                       "adjustPageWidth": True, "scale": 60, "breaks": "none", "header": "none",
                       "footer": "none", "pageMarginLeft": 20, "pageMarginRight": 20,
                       "pageMarginTop": 20, "pageMarginBottom": 20, "spacingStaff": 4,
                       "spacingSystem": 0, "spacingLinear": 0.45})
        tk.loadData(x)
        cairosvg.svg2png(bytestring=tk.renderToSVG(1).encode(), write_to=str(png),
                         output_width=3600, background_color="white")
    return Image.open(png).convert("L")


# ---------------------------------------------------------------------------
# posizioni con R2 continua
# ---------------------------------------------------------------------------

def install() -> None:
    raw = pd.read_csv(base.HERE / "test2_44_raw.csv")
    ct_clip = dc.ContinuousTimeline(raw, glide_s=mpv.GLIDE_S, clip=True)
    ct_free = dc.ContinuousTimeline(raw, glide_s=mpv.GLIDE_S, clip=False)
    mpv._gt = lambda: ct_clip
    mpv._gt_noclip = lambda: ct_free
    mpv.r2_scale = dc.scale

    def state_at(t_s: float):
        t_ev = max(e for e in mpv.EVENTS if e <= t_s + 1e-9)
        sent = pd.DataFrame([ct_clip.position(v, t_s) for v in mpv.VOICES], index=mpv.VOICES,
                            columns=["x", "y", "z"])
        # "dove le regole mettono la voce" adesso, prima del taglio di Atmos
        rows = pd.DataFrame([ct_free.target(v, t_s) for v in mpv.VOICES], index=mpv.VOICES,
                            columns=["x", "y", "z"])
        d = mpv.desc[mpv.desc["time_s"] == t_ev].iloc[0]
        return t_ev, rows, sent, d
    mpv.state_at = state_at
    base.render_score = render_score
    base.top_frame = top_frame


def top_frame(fig, t):
    mpv.draw(fig, t, show_progress=False, bottom=0.03, top=0.85, minimal=True)
    bar = int(min(base.N_BARS - 1, max(0, t // base.BAR_S))) + 1
    for txt in fig.texts:
        if txt.get_text().startswith("Bar "):
            txt.set_text(f"Bar {bar}")
        if txt.get_text().startswith("Tension"):
            d = mpv.desc.iloc[bar - 1]
            lab = base.LABELS[bar - 1]
            for (t0, t1, _, _), (kind, _, _) in zip(dc._HP, dc.g.HAIRPINS):
                if t0 <= t < t1:        # dentro la forcella, anche nella sua prima battuta
                    lab = "cresc." if kind == "crescendo" else "dim."
            txt.set_text(f"Tension  t = {d['tension_t']:.2f}        "
                         f"Dynamics  {lab}  (v̄ = {dc.velocity(t):.2f})")
    import matplotlib.pyplot as plt
    ax_front = fig.axes[1]
    ax_front.add_patch(plt.Rectangle((-1.25, base.Z_MIN), 2.5, -1.05 - base.Z_MIN,
                                     fc="#EEF1F5", ec="none", zorder=0))
    ax_front.set_ylim(base.Z_MIN, 1.25)
    if mpv.SHOW_3D:
        fig.axes[2].set_zlim(base.Z_MIN, 1.2)
    fig.canvas.draw()
    return Image.frombuffer("RGBA", fig.canvas.get_width_height(),
                            fig.canvas.buffer_rgba(), "raw", "RGBA", 0, 1).convert("RGB")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--stills", action="store_true")
    ap.add_argument("--fps", type=int, default=25)
    a = ap.parse_args()
    dc.check()
    base.configure("44")
    base.load_test2("raw")
    mpv.SHOW_3D = True
    install()
    if a.stills:
        fig, panel = base.make_fig(), base.ScorePanel()
        for t in (4.5, 8.0, 11.5, 14.0, 38.0):
            f = base.OUT / f"still_test2_44_continuous_t{t:g}.png"
            base.compose(fig, panel, t).save(f)
            print("scritto", f)
    else:
        base.render_video(a.fps, "_raw_3d_continuous", 1.0)
