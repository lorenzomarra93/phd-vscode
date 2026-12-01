"""build_deck.py -- slide del talk I3DA 2026 (paper #16, S11, ven 20 nov 2026, 9:30).

Scrive `I3DA2026_Marra_ScoreDrivenSpatialAutomation.pptx` (16:9) con python-pptx.
Numeri e figure vengono dalla versione "i3da edit 1 Novembre" del paper (dati corretti).
Base: il modello ufficiale I3DA 2026 (`template/I3DA2026_Presentation_Template.pptx`, dal sito
della conferenza): slide del titolo con i loghi, layout bianco con il piè di pagina della
conferenza. Font Arial, come chiede il modello. Note del relatore in inglese, con i tempi.

Attenzione: Keynote 12 rifiuta le note create sul modello vuoto di python-pptx (notes master
generato da python-pptx); costruendo sul modello I3DA, fatto con PowerPoint, il file si apre.

Uso:
    python make_slide_figures.py   # prima le figure
    python build_deck.py
"""

from __future__ import annotations

import copy
from pathlib import Path

import pandas as pd
from lxml import etree
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.dml import MSO_LINE_DASH_STYLE
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt

HERE = Path(__file__).resolve().parent
FIG = HERE / "figure_slide"
DATA = HERE.parent / "i3da edit 1 Novembre - materiali" / "dati_corretti"
OUT = HERE / "I3DA2026_Marra_ScoreDrivenSpatialAutomation.pptx"

# --- palette: i colori delle regole sono quelli delle figure del paper -------------
INK = "1C2230"
INK2 = "3A4255"
MUTED = "6B7385"
SOFT = "C9D1E0"      # testo secondario su fondo scuro
LIGHT = "F1F3F6"     # riempimento delle schede
LINE = "D5D9E0"
WHITE = "FFFFFF"
RED = "B2182B"       # R1, tensione
BLUE = "2166AC"      # R2, dinamica
GREEN = "1B7837"     # R3, registro
VIOLET = "6A4C93"    # calibrazione globale
RED_TINT = "F6E3E5"
VOICE = {"violin_1": "1F77B4", "violin_2": "2CA02C", "viola": "E07B00", "cello": "C0392B"}

HEAD = "Arial"   # il modello I3DA chiede gli stessi font (Arial)
BODY = "Arial"

W, H = 13.333, 7.5
MX = 0.64            # margine laterale

TEMPLATE = HERE / "template" / "I3DA2026_Presentation_Template.pptx"
prs = Presentation(TEMPLATE)
prs.core_properties.title = "Score-Driven Spatial Automation"
prs.core_properties.author = "Lorenzo Marra"
prs.core_properties.subject = "I3DA 2026, Venice, Session S11, 20 November 2026"

# layout 2 del modello: fondo bianco, niente fascia dei loghi,
# piè di pagina "I3DA Conference · 19-22 November, 2026"
LAYOUT_CONTENT = prs.slide_layouts[2]
SLIDES: list = []


# =============================================================================
# aiuti
# =============================================================================

def rgb(hexstr):
    return RGBColor.from_string(hexstr)


def drop_style(shape):
    """Toglie lo stile di tema (ombra, contorno) che python-pptx mette alle forme."""
    st = shape._element.find(qn("p:style"))
    if st is not None:
        shape._element.remove(st)


def new_slide(dark=False, number=True):
    s = prs.slides.add_slide(LAYOUT_CONTENT)
    bg = s.background.fill
    bg.solid()
    bg.fore_color.rgb = rgb(INK if dark else WHITE)
    s.element.set("showMasterSp", "0")
    SLIDES.append(s)
    text(s, W - MX - 6.0, 7.02, 6.0, 0.25, "I3DA Conference · 19-22 November 2026", size=11,
         color="8A93A6" if dark else "9AA1AF", align=PP_ALIGN.RIGHT, name="Footer")
    if number:
        add_footer(s, dark)
    return s


def text(slide, x, y, w, h, paras, size=16, color=INK, font=BODY, bold=False,
         italic=False, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, spacing=None,
         after=0, line=None, name=None):
    """paras: stringa, oppure lista di paragrafi; ogni paragrafo è stringa o lista di run
    (testo, {opzioni}). Opzioni dei run: size, color, bold, italic, font, spc."""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        tb.name = name
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = 0
    tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    if isinstance(paras, str):
        paras = [paras]
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        if after:
            p.space_after = Pt(after)
        if line:
            p.line_spacing = line
        runs = [(para, {})] if isinstance(para, str) else para
        for txt, opt in runs:
            r = p.add_run()
            r.text = txt
            f = r.font
            f.name = opt.get("font", font)
            f.size = Pt(opt.get("size", size))
            f.bold = opt.get("bold", bold)
            f.italic = opt.get("italic", italic)
            f.color.rgb = rgb(opt.get("color", color))
            spc = opt.get("spc", spacing)
            if spc:
                r.font._rPr.set("spc", str(int(spc * 100)))
    return tb


def title(slide, txt, kicker=None, kcolor=MUTED, dark=False):
    """Titolo in alto a sinistra, stessa posizione su tutte le slide di contenuto, + occhiello."""
    text(slide, MX, 0.72, W - 2 * MX, 0.8, txt, size=32, font=HEAD,
         color=WHITE if dark else INK, name="Title")
    if kicker:
        text(slide, MX, 0.38, 10, 0.3, kicker, size=12, color=kcolor, bold=True, spacing=1.5)


def box(slide, x, y, w, h, fill=LIGHT, line=None, radius=0.08, shape=MSO_SHAPE.ROUNDED_RECTANGLE,
        lw=1.0, name=None):
    s = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    drop_style(s)
    if name:
        s.name = name
    if fill:
        s.fill.solid()
        s.fill.fore_color.rgb = rgb(fill)
    else:
        s.fill.background()
    if line:
        s.line.color.rgb = rgb(line)
        s.line.width = Pt(lw)
    else:
        s.line.fill.background()
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        s.adjustments[0] = radius
    return s


def pill(slide, x, y, label, fill, w=0.62, h=0.36, size=13):
    s = box(slide, x, y, w, h, fill=fill, radius=0.5)
    tf = s.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = label
    r.font.name = BODY
    r.font.size = Pt(size)
    r.font.bold = True
    r.font.color.rgb = rgb(WHITE)
    return s


def arrow_line(slide, x1, y1, x2, y2, color=MUTED, width=1.5, head=True, tail=False, dash=False):
    c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1),
                                   Inches(x2), Inches(y2))
    drop_style(c)
    c.line.color.rgb = rgb(color)
    c.line.width = Pt(width)
    ln = c.line._get_or_add_ln()
    if dash:
        etree.SubElement(ln, qn("a:prstDash"), val="dash")
    if tail:
        etree.SubElement(ln, qn("a:headEnd"), type="triangle", w="med", len="med")
    if head:
        etree.SubElement(ln, qn("a:tailEnd"), type="triangle", w="med", len="med")
    return c


def picture(slide, path, x, y, w=None, h=None, alt=""):
    img = Image.open(path)
    ar = img.height / img.width
    if w is not None and h is None:
        h = w * ar
    elif h is not None and w is None:
        w = h / ar
    pic = slide.shapes.add_picture(str(path), Inches(x), Inches(y), Inches(w), Inches(h))
    pic._element.nvPicPr.cNvPr.set("descr", alt)
    return pic, w, h


def add_footer(slide, dark=False):
    """Numero di slide in alto a destra, dove lo mette il modello I3DA."""
    col = "8A93A6" if dark else "9AA1AF"
    tb = slide.shapes.add_textbox(Inches(W - MX - 1.0), Inches(0.38), Inches(1.0), Inches(0.3))
    tb.name = "Slide number"
    tf = tb.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.RIGHT
    fld = etree.SubElement(p._p, qn("a:fld"), id="{B6F15528-21DE-4FAA-801E-634DDDAF4B2B}",
                           type="slidenum")
    rpr = etree.SubElement(fld, qn("a:rPr"), lang="en-US", sz="1200")
    fill = etree.SubElement(rpr, qn("a:solidFill"))
    etree.SubElement(fill, qn("a:srgbClr"), val=col)
    etree.SubElement(rpr, qn("a:latin"), typeface=BODY)
    t = etree.SubElement(fld, qn("a:t"))
    t.text = str(len(SLIDES))


def notes(slide, txt):
    slide.notes_slide.notes_text_frame.text = txt.strip()


def listener_motif(slide, cx, cy, R, points, ring=MUTED, head=WHITE, marker=0.30, face=INK):
    """Vista dall'alto: cerchio unitario tratteggiato, ascoltatore al centro, voci (x, y)."""
    ring_s = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(cx - R), Inches(cy - R),
                                    Inches(2 * R), Inches(2 * R))
    drop_style(ring_s)
    ring_s.fill.background()
    ring_s.line.color.rgb = rgb(ring)
    ring_s.line.width = Pt(1.25)
    ring_s.line.dash_style = MSO_LINE_DASH_STYLE.DASH
    r0 = 0.13
    nose = box(slide, cx - 0.07, cy - r0 - 0.13, 0.14, 0.14, fill=head,
               shape=MSO_SHAPE.ISOSCELES_TRIANGLE)
    nose.name = "listener nose"
    h_ = box(slide, cx - r0, cy - r0, 2 * r0, 2 * r0, fill=face, line=head,
             shape=MSO_SHAPE.OVAL, lw=1.75)
    h_.name = "listener"
    shapes = {"violin_1": MSO_SHAPE.OVAL, "violin_2": MSO_SHAPE.RECTANGLE,
              "viola": MSO_SHAPE.DIAMOND, "cello": MSO_SHAPE.ISOSCELES_TRIANGLE}
    for v, (x, y), dx in points:
        m = marker * (1.15 if v == "viola" else 1.0)
        px, py = cx + x * R + dx, cy - y * R
        s = box(slide, px - m / 2, py - m / 2, m, m, fill=VOICE[v], line=INK if head == INK else None,
                shape=shapes[v], lw=0.75)
        s.name = f"voice {v}"


# =============================================================================
# slide
# =============================================================================

raw = pd.read_csv(DATA / "timeline_raw.csv")


def bar_points(bar):
    sub = raw[raw["measure"] == bar]
    out = []
    for v in ["viola", "cello", "violin_2", "violin_1"]:
        row = sub[sub["object_id"] == v].iloc[0]
        dx = 0.0
        if bar == 19 and v == "cello":
            dx = 0.12  # stessa direzione della viola: la differenza è solo in altezza
        out.append((v, (row.x, row.y), dx))
    return out


# ---------------------------------------------------------------------------
# 1  titolo: la slide 1 del modello (logo I3DA 2026, fascia degli sponsor)
# ---------------------------------------------------------------------------
# via la slide d'esempio 2 del modello
sld_ids = prs.slides._sldIdLst
ex = list(sld_ids)[1]
prs.part.drop_rel(ex.rId)
sld_ids.remove(ex)

# il logo d'esempio (Università di Bologna, Dip. di Architettura) è il posto del logo
# dell'istituzione di chi presenta: lo tolgo, il logo del Conservatorio va messo a mano
for shp in list(prs.slide_master.shapes):
    if shp.name == "Universita di Bologna, Department of Architecture":
        shp._element.getparent().remove(shp._element)

s = prs.slides[0]
SLIDES.append(s)
for shp in list(s.shapes):
    shp._element.getparent().remove(shp._element)
text(s, 0.9, 2.05, 8.3, 1.3, [
    [("Score-Driven Spatial Automation", {"size": 36, "color": INK})],
    [("A rule-based pipeline for object-based audio composition", {"size": 20, "color": INK2})],
], after=6, name="Title")
text(s, 0.9, 3.75, 8.3, 1.4, [
    [("Lorenzo Marra", {"bold": True, "size": 20, "color": INK})],
    "Conservatorio di Musica “Arrigo Pedrollo”, Vicenza, Italy",
    "lorenzomarra93@gmail.com",
], size=16, color=INK2, after=4)
text(s, 0.9, 5.55, 8.3, 0.35, "Session S11 · Creative Practice & Immersive Media · 20 November 2026",
     size=13, color=MUTED)
listener_motif(s, 10.95, 4.25, 1.3, bar_points(19), ring="9AA1AF", head=INK, marker=0.27, face=WHITE)
text(s, 9.45, 5.75, 3.0, 0.6, "Bar 19 seen from above: three of four voices behind the listener",
     size=11, color=MUTED, align=PP_ALIGN.CENTER)
notes(s, """
[0:00 to 0:20]
Good morning. I am Lorenzo Marra, composer and PhD researcher at the Conservatorio of Vicenza.
One question drives this talk: can a score place its own voices in space?
The figure on the right is bar 19 of my case study, seen from above. We will come back to it.
""")

# ---------------------------------------------------------------------------
# 2  il problema
# ---------------------------------------------------------------------------
s = new_slide()
title(s, "Space usually arrives at the mix", "THE PROBLEM")
steps = [("Compose", "pitch, rhythm, dynamics\nwritten in the score", LIGHT, INK),
         ("Perform, record", "stems, one per instrument", LIGHT, INK),
         ("Mix", "positions are drawn here,\nby hand, apart from the score", RED_TINT, RED)]
bw, gap = 3.55, 0.7
x0 = (W - (3 * bw + 2 * gap)) / 2
for i, (head, sub, fill, col) in enumerate(steps):
    x = x0 + i * (bw + gap)
    box(s, x, 1.95, bw, 1.55, fill=fill)
    text(s, x + 0.3, 2.15, bw - 0.6, 0.45, head, size=22, font=HEAD, color=col)
    text(s, x + 0.3, 2.68, bw - 0.6, 0.75, sub, size=14, color=INK2)
    if i < 2:
        arrow_line(s, x + bw + 0.12, 2.72, x + bw + gap - 0.12, 2.72, color=MUTED, width=2)
box(s, x0, 4.15, 5.75, 2.25, fill=None, line=LINE)
text(s, x0 + 0.35, 4.15, 5.1, 2.25, [
    [("Dobos (2024): spatial audio tools are still used ", {}),
     ("“with an overwhelmingly wide margin”", {"bold": True}),
     (" in recording, mixing and mastering, not in composition.", {})],
    [("Object-based formats make per-object automation easy. The score plays no part in it.",
      {"color": INK2})],
], size=15, color=INK, after=10, anchor=MSO_ANCHOR.MIDDLE)
text(s, x0 + 6.25, 4.35, 12.69 - (x0 + 6.25), 2.1,
     "Can the features already written in a score place its voices in space?",
     size=26, font=HEAD, italic=True, color=INK, anchor=MSO_ANCHOR.MIDDLE)
notes(s, """
[0:20 to 1:15]
In most immersive music, space arrives late. We compose, we record, and only at the mix do we decide where the sounds go.
Object-based formats like ADM make per-object automation easy, but the score plays no part in it.
Dobos says it plainly: spatial tools are used "with an overwhelmingly wide margin" in recording, mixing and mastering, not in composition.
So my question: can the features already written in a score (harmony, dynamics, register) place its voices in space?
""")

# ---------------------------------------------------------------------------
# 3  formule compositive
# ---------------------------------------------------------------------------
s = new_slide()
title(s, "One dimension derived from another", "COMPOSITIONAL FORMULAS")
nodes = [("1725", "Fux", "counterpoint from a cantus firmus"),
         ("1963", "Xenakis", "composition as mathematics"),
         ("1970", "Stockhausen", "one formula across a whole work"),
         ("1975", "Grisey, Murail", "harmony from a sound’s spectrum"),
         ("1976", "Pärt", "a second voice from the first"),
         ("2026", "This work", "space from the score")]
ly = 3.35
xs = [MX + 1.0 + i * (W - 2 * MX - 2.0) / 5 for i in range(6)]
arrow_line(s, MX + 0.2, ly, W - MX - 0.1, ly, color=LINE, width=2.5, head=False)
for i, (yr, who, what) in enumerate(nodes):
    cx = xs[i]
    last = i == len(nodes) - 1
    d = 0.34 if last else 0.24
    box(s, cx - d / 2, ly - d / 2, d, d, fill=RED if last else INK2, shape=MSO_SHAPE.OVAL)
    text(s, cx - 1.0, 2.35, 2.0, 0.5, yr, size=24, font=HEAD, color=RED if last else INK,
         align=PP_ALIGN.CENTER)
    text(s, cx - 1.0, 3.85, 2.0, 1.4, [
        [(who, {"bold": True, "size": 16, "color": RED if last else INK})],
        [(what, {"size": 14, "color": INK2})],
    ], align=PP_ALIGN.CENTER, after=4)
box(s, MX, 5.55, W - 2 * MX, 1.05, fill=LIGHT)
text(s, MX + 0.35, 5.55, W - 2 * MX - 0.7, 1.05,
     [[("Styles differ, the move is shared: one musical dimension follows from another "
        "through an explicit formula. ", {}),
       ("This work extends the move to space.", {"bold": True})]],
     size=17, color=INK, anchor=MSO_ANCHOR.MIDDLE)
notes(s, """
[1:15 to 2:00]  (can be cut to 20 seconds: say only the last two sentences)
Composers have done this for centuries with other parameters.
Fux derived whole voices from a cantus firmus. Xenakis recast composition as mathematics. Stockhausen projected one formula across a whole work. The spectral composers derived harmony from the analysis of a sound. Pärt derives a second voice from the first.
Styles differ, but the move is shared: one musical dimension follows from another through an explicit formula.
I extend that move to space.
""")

# ---------------------------------------------------------------------------
# 4  tre paradigmi
# ---------------------------------------------------------------------------
s = new_slide()
title(s, "Three ways to control space", "PARADIGMS")
cards = [("Manual", None, "Draw every gesture by hand.",
          [("+", "full control"), ("−", "cost grows with every object and every bar")]),
         ("Rule-based", "this work", "Design the mapping once; the system applies it to the whole score.",
          [("+", "control and scale"), ("+", "every position traces back to a rule")]),
         ("Generative", None, "An algorithm decides the trajectories.",
          [("+", "scales"), ("−", "hard to trace back to a compositional decision")])]
cw, cg = 3.8, 0.38
cx0 = (W - (3 * cw + 2 * cg)) / 2
for i, (head, tag, how, pros) in enumerate(cards):
    x = cx0 + i * (cw + cg)
    hl = tag is not None
    box(s, x, 1.9, cw, 3.55, fill=INK if hl else LIGHT)
    fg, fg2 = (WHITE, SOFT) if hl else (INK, INK2)
    text(s, x + 0.35, 2.12, cw - 0.7, 0.5, head, size=26, font=HEAD, color=fg)
    if hl:
        text(s, x + 0.35, 2.68, cw - 0.7, 0.3, tag.upper(), size=11, bold=True, color="E8A3AC",
             spacing=1.5)
    text(s, x + 0.35, 3.05, cw - 0.7, 0.9, how, size=15, color=fg)
    paras = [[(f"{sign}  ", {"bold": True, "color": ("7FD49B" if hl else GREEN) if sign == "+" else
                              ("E8A3AC" if hl else RED)}), (txt, {})] for sign, txt in pros]
    text(s, x + 0.35, 4.05, cw - 0.7, 1.3, paras, size=14, color=fg2, after=6)
arrow_line(s, cx0 + 0.1, 5.95, W - cx0 - 0.1, 5.95, color=MUTED, width=1.5, head=True, tail=True)
text(s, cx0, 6.1, 5, 0.35, "compositional transparency", size=13, color=MUTED, italic=True)
text(s, W - cx0 - 5, 6.1, 5, 0.35, "automation and scale", size=13, color=MUTED, italic=True,
     align=PP_ALIGN.RIGHT)
notes(s, """
[2:00 to 2:45]
There are roughly three ways to control space today.
Manual: you draw every gesture. Full control, but the cost grows with every object and every bar.
Generative: an algorithm decides. It scales, but you cannot trace a position back to a compositional decision.
Rule-based sits between the two: you design the mapping once, the system applies it to the whole score, and every position traces back to a rule you wrote.
""")

# ---------------------------------------------------------------------------
# 5  tre livelli
# ---------------------------------------------------------------------------
s = new_slide()
title(s, "Designing the rule is part of composing", "THREE LEVELS")
levels = [("L1", "Patch design", "which descriptor drives which spatial axis, through which formula",
           "composer", RED),
          ("L2", "Score writing", "notes, dynamics, structure, saved as MusicXML", "composer", INK2),
          ("L3", "Rule execution", "the engine applies L1 to L2: one deterministic timeline per voice",
           "engine", MUTED)]
for i, (lv, head, desc, who, col) in enumerate(levels):
    y = 1.9 + i * 1.5
    box(s, MX, y, 7.3, 1.25, fill=LIGHT)
    text(s, MX + 0.3, y, 0.9, 1.25, lv, size=32, font=HEAD, color=col, anchor=MSO_ANCHOR.MIDDLE)
    text(s, MX + 1.35, y + 0.2, 4.4, 0.4, head, size=18, bold=True, color=INK)
    text(s, MX + 1.35, y + 0.6, 4.5, 0.6, desc, size=14, color=INK2)
    pill(s, MX + 7.3 - 1.45, y + 0.44, who, fill=INK if who == "composer" else MUTED, w=1.2,
         h=0.36, size=12)
rx = MX + 7.75
box(s, rx, 1.9, W - MX - rx, 4.25, fill=None, line=LINE)
text(s, rx + 0.35, 2.1, W - MX - rx - 0.7, 0.9, "Pärt’s tintinnabuli fits the model",
     size=20, font=HEAD, color=INK)
text(s, rx + 0.35, 2.95, W - MX - rx - 0.7, 1.6, [
    [("L2  ", {"bold": True, "color": INK2}), ("the composer writes the melody", {})],
    [("L1  ", {"bold": True, "color": RED}), ("and the triadic rule", {})],
    [("L3  ", {"bold": True, "color": MUTED}), ("the second voice follows", {})],
], size=15, color=INK, after=8)
text(s, rx + 0.35, 4.55, W - MX - rx - 0.7, 1.3,
     "Here L1 is fixed: the three rules were designed once, and the case study acts at L2 only.",
     size=14, color=MUTED, italic=True)
notes(s, """
[2:45 to 3:35]
To say who does what, I separate three levels.
L1, patch design: choosing which descriptor drives which spatial axis, and through which formula. I treat this as composing, like choosing intervals or dynamics.
L2: writing the score.
L3: the engine applies L1 to L2, deterministically.
Pärt's tintinnabuli fits closely: he writes the melody and the rule, and the second voice follows.
In this paper L1 is fixed. I designed three rules once, and the case study acts only at L2.
""")

# ---------------------------------------------------------------------------
# 6  pipeline
# ---------------------------------------------------------------------------
s = new_slide()
title(s, "One input: a plain MusicXML score", "PIPELINE")
stages = [("MusicXML score", "plain notation, no spatial symbols"),
          ("Score analyser", "music21: pitch class and pitch per voice; tension, dynamics, mean pitch per chord"),
          ("Rule engine", None),
          ("Global calibration", "optional: one constraint over the whole piece"),
          ("ADM-OSC", "/adm/obj/n/xyz at each chord onset, to the DAW panners and the renderer")]
sw, sg = 2.12, 0.4
sx0 = (W - (5 * sw + 4 * sg)) / 2
for i, (head, sub) in enumerate(stages):
    x = sx0 + i * (sw + sg)
    fill = INK if head == "Rule engine" else LIGHT
    box(s, x, 1.95, sw, 2.45, fill=fill)
    text(s, x + 0.2, 2.12, sw - 0.4, 0.75, head, size=18, font=HEAD,
         color=WHITE if fill == INK else (VIOLET if "calibration" in head else INK))
    if sub:
        text(s, x + 0.2, 2.9, sw - 0.4, 1.45, sub, size=13, color=INK2)
    else:
        for j, (lab, col, act) in enumerate([("R1", RED, "shape"), ("R2", BLUE, "size"),
                                              ("R3", GREEN, "height")]):
            yy = 2.9 + j * 0.47
            pill(s, x + 0.2, yy, lab, col, w=0.58, h=0.34, size=12)
            text(s, x + 0.92, yy, 1.0, 0.34, act, size=14, color=SOFT, anchor=MSO_ANCHOR.MIDDLE)
    if i < 4:
        arrow_line(s, x + sw + 0.07, 3.17, x + sw + sg - 0.07, 3.17, color=MUTED, width=2)
facts = [("One object per voice.", " Four strings, four ADM objects."),
         ("Step function.", " Each position holds until the next chord: the scene changes when the harmony changes."),
         ("Renderer-agnostic", " up to the dispatcher. Here: Nuendo and its Dolby Atmos renderer, recording the stream as object automation.")]
fw = (W - 2 * MX - 2 * 0.4) / 3
for i, (lead, rest) in enumerate(facts):
    x = MX + i * (fw + 0.4)
    text(s, x, 4.9, fw, 1.8, [[(lead, {"bold": True, "color": INK}), (rest, {})]], size=15,
         color=INK2)
notes(s, """
[3:35 to 4:25]
The pipeline has one input: a plain MusicXML score, with no spatial symbols.
music21 extracts descriptors for each voice and for each chord.
The rule engine applies three rules in series: R1 sets the shape of the chord, R2 its size, R3 its height.
An optional stage enforces one constraint over the whole piece.
A dispatcher sends ADM-OSC, one object per voice, at each chord onset. The position holds until the next chord.
Here the target was Nuendo with the Dolby Atmos renderer, which records the stream as object automation. Up to the dispatcher, nothing depends on the renderer.
""")

# ---------------------------------------------------------------------------
# 7  tensione armonica
# ---------------------------------------------------------------------------
s = new_slide()
title(s, "Harmonic tension: one number per chord", "SCORE ANALYSER", kcolor=RED)
weights = [("m2 / M7", 1.00), ("tritone", 0.85), ("M2 / m7", 0.70),
           ("m3 / M6", 0.20), ("M3 / m6", 0.15), ("P4 / P5", 0.05)]
text(s, MX, 1.95, 6.4, 0.35, "Dissonance weight per interval class", size=15, color=INK2)
bx0, bmax = MX + 1.45, 4.3
for i, (lab, wgt) in enumerate(weights):
    y = 2.55 + i * 0.68
    text(s, MX, y, 1.25, 0.46, lab, size=15, color=INK, align=PP_ALIGN.RIGHT,
         anchor=MSO_ANCHOR.MIDDLE)
    box(s, bx0, y + 0.03, max(bmax * wgt, 0.04), 0.40, fill=RED, shape=MSO_SHAPE.RECTANGLE,
        name=f"bar {lab}")
    text(s, bx0 + bmax * wgt + 0.12, y, 0.8, 0.46, f"{wgt:.2f}", size=15, bold=True, color=INK,
         anchor=MSO_ANCHOR.MIDDLE)
arrow_line(s, bx0, 2.5, bx0, 2.55 + 6 * 0.68 - 0.12, color=LINE, width=1.25, head=False)

rx = 7.75
text(s, rx, 1.95, W - MX - rx, 1.0, [
    [("t", {"italic": True, "bold": True}), (" = mean weight over all pairs of sounding voices", {})],
], size=19, font=HEAD, color=INK)
examples = [("C – E – G", "major triad", "0.13"), ("C – C♯ – D", "semitone cluster", "0.90")]
for i, (ch_, lab, val) in enumerate(examples):
    y = 3.0 + i * 1.35
    box(s, rx, y, W - MX - rx, 1.15, fill=LIGHT)
    text(s, rx + 0.3, y + 0.17, 2.6, 0.45, ch_, size=19, bold=True, color=INK)
    text(s, rx + 0.3, y + 0.62, 2.6, 0.35, lab, size=14, color=INK2)
    text(s, W - MX - 1.9, y, 1.6, 1.15, val, size=38, font=HEAD, color=RED,
         align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)
text(s, rx, 5.8, W - MX - rx, 0.95,
     "Transposing or revoicing a chord leaves t unchanged. The weights are a compositional "
     "choice (L1), ordered after Hindemith, not a perceptual measurement.",
     size=13.5, color=MUTED, italic=True)
notes(s, """
[4:25 to 5:25]
The central descriptor is harmonic tension: one number between 0 and 1 for each chord.
For every pair of sounding voices I take the interval class and look up a weight. The semitone is the sharpest, the fifth the softest.
Tension is the mean over all pairs. A C major triad gives 0.13. A semitone cluster gives 0.90.
Transposing or revoicing the chord does not change it.
And these weights are a compositional choice, ordered after Hindemith. They are not a perceptual measurement.
""")

# ---------------------------------------------------------------------------
# 8  R1
# ---------------------------------------------------------------------------
s = new_slide()
title(s, "R1: tension opens the chord toward the rear", "R1 · HARMONIC TENSION → ANGLE AND HEIGHT",
      kcolor=RED)
pic, pw, ph = picture(s, FIG / "r1_geometry.png", 0, 1.68, w=10.4,
                      alt="Top views of the twelve pitch classes at tension 0, 0.39 and 1: "
                          "a frontal arc that opens into a full circle.")
pic.left = Inches((W - pw) / 2)
colw = (W - 2 * MX - 0.5) / 2
text(s, MX, 5.5, colw, 1.35, [
    [("Angle. ", {"bold": True, "color": RED}),
     ("Each pitch class keeps its own direction. At t = 0 all twelve lie on the frontal arc, "
      "C right, B left; as t grows the arc opens into a full circle.", {})]], size=15, color=INK)
text(s, MX + colw + 0.5, 5.5, colw, 1.35, [
    [("Height. ", {"bold": True, "color": RED}),
     ("Dissonant chords leave the horizontal plane. Voices an octave apart share a direction "
      "and separate in height.", {})]], size=15, color=INK)
notes(s, """
[5:25 to 6:25]
R1 turns each voice's pitch class into a direction, and the chord's tension into the shape of the voicing.
At t = 0 the twelve pitch classes spread over the frontal arc: C at the right, B at the left. Every voice is in front.
As tension grows, the arc opens. At t = 1 it becomes a full circle, and pitch classes 7 to 11 sit behind the listener.
The middle panel is t = 0.39, the peak of the case study.
R1 also sets height: dissonant chords leave the horizontal plane, and two voices an octave apart, which share a direction, separate in height.
One consequence: each pitch class keeps its direction, so a modulation moves the scene.
""")

# ---------------------------------------------------------------------------
# 9  R2 e R3
# ---------------------------------------------------------------------------
s = new_slide()
title(s, "R2 and R3 move the whole chord", "R2 · DYNAMICS → DISTANCE     R3 · REGISTER → HEIGHT")
cols = [("R2", BLUE, ("Dynamics", "distance"), "s = 1 + 0.3 (½ − mean velocity)",
         FIG / "r2_distance.png", 3.1,
         "Louder chords come closer, softer ones recede, by at most 15%. Shape and directions stay.",
         "Top view of one chord scaled toward the listener as dynamics grow."),
        ("R3", GREEN, ("Register", "height"), "Δz = 2 (mean pitch − midpoint) / range",
         FIG / "r3_height.png", 2.6,
         "The mean pitch lifts or lowers the chord as a rigid block. Azimuths and distances stay.",
         "Side view of one chord shifted from a low to a high register.")]
colw = (W - 2 * MX - 0.6) / 2
for i, (lab, col, head, eq, img, ih, txt, alt) in enumerate(cols):
    x = MX + i * (colw + 0.6)
    pill(s, x, 1.95, lab, col)
    text(s, x + 0.8, 1.9, colw - 0.8, 0.45,
         [[(head[0], {}), ("  →  ", {"font": BODY, "size": 20, "color": col}), (head[1], {})]],
         size=22, font=HEAD, color=INK)
    text(s, x + 0.8, 2.4, colw - 0.8, 0.35, eq, size=14, color=MUTED)
    pic, pw, ph = picture(s, img, 0, 2.95, h=ih, alt=alt)
    pic.left = Inches(x + (colw - pw) / 2)
    pic.top = Inches(2.9 + (3.15 - ih) / 2)
    text(s, x, 6.15, colw, 0.65, txt, size=15, color=INK)
notes(s, """
[6:25 to 7:10]
The other two rules move the whole chord without changing its shape.
R2 reads the mean dynamics and scales the distance. Louder chords come closer, softer ones recede, by at most 15 percent.
R3 reads the mean pitch and moves the whole chord up or down.
Each rule owns one attribute: R1 the shape, R2 the size, R3 the height.
""")

# ---------------------------------------------------------------------------
# 10  caso di studio
# ---------------------------------------------------------------------------
s = new_slide()
title(s, "A 25-bar string quartet excerpt", "CASE STUDY")
text(s, MX, 1.95, 4.6, 4.8, [
    [("13 chords", {"bold": True}), (", one in every odd bar, 8 s apart (60 bpm, 100 s)", {})],
    [("4 ADM objects", {"bold": True}), (": violin I, violin II, viola, cello", {})],
    [("10 triads", {"bold": True}), (" at t ≈ 0.10 to 0.13", {})],
    [("3 sharper chords", {"bold": True}), (": bar 1 (0.23), bar 21 (0.31), bar 19 (0.39)", {})],
    [("Dynamics", {"bold": True}), (" pp → ff → p; ", {}), ("register", {"bold": True}),
     (" leaps at bar 13", {})],
    [("Sample-based mock-up", {"bold": True}), (" in Nuendo, Dolby Atmos renderer", {})],
], size=16, color=INK, after=14)
pic, pw, ph = picture(s, FIG / "descriptors.png", 5.7, 1.75, h=4.95,
                      alt="Tension, dynamics and mean pitch at each of the 13 chord onsets.")
pic.left = Inches(W - MX - pw)
notes(s, """
[7:10 to 7:50]
The case study is a 25-bar excerpt from a string quartet I wrote.
One chord in every odd bar: thirteen chords, eight seconds apart. Four voices, four ADM objects.
Ten chords are triads, with tension around 0.1. Three are sharper. The peak is A against B flat in bar 19, at 0.39.
Dynamics climb from pp to ff and fall back to p. The register leaps at bar 13.
So the excerpt covers only the lower part of the tension range.
""")

# ---------------------------------------------------------------------------
# 11  dalla partitura allo spazio
# ---------------------------------------------------------------------------
s = new_slide()
title(s, "From score to space: bars 1 and 19", "RESULTS")
pic, pw, ph = picture(s, FIG / "score_to_space.png", MX, 1.65, w=W - 2 * MX,
                      alt="Bars 1 and 19: the score next to a top view of the four voices.")
text(s, W - MX - 4.5, 1.65 + ph + 0.02, 4.5, 0.3, "Numbers next to each voice: height z",
     size=11, color=MUTED, align=PP_ALIGN.RIGHT)
colw = (W - 2 * MX - 0.5) / 2
yb = 1.65 + ph + 0.4
text(s, MX, yb, colw, 6.85 - yb, [
    [("Bar 1 · t = 0.23 · pp. ", {"bold": True}),
     ("Three voices in front, the viola just behind on the left. The low register puts the "
      "whole chord below ear level.", {})]], size=15, color=INK)
text(s, MX + colw + 0.5, yb, colw, 6.85 - yb, [
    [("Bar 19 · t = 0.39 · p. ", {"bold": True, "color": RED}),
     ("The semitone clash, A against B flat, turns three voices to the rear. The two A’s share a direction and differ "
      "only in height.", {})]], size=15, color=INK)
notes(s, """
[7:50 to 9:00]
Two chords, from score to space. Top view, listener in the centre, facing up.
Bar 1, a G minor seventh chord, t = 0.23, pp. Three voices in front, the viola's B flat just behind on the left. The whole chord lies below ear level, because the register is low.
Bar 19, t = 0.39. The semitone clash turns three of the four voices to the rear. The two A's share a direction; only their height differs.
""")

# ---------------------------------------------------------------------------
# 12  tutto l'estratto
# ---------------------------------------------------------------------------
s = new_slide()
title(s, "Only the sharper chords reach the rear", "RESULTS · ALL 52 POSITIONS")
pic, pw, ph = picture(s, FIG / "positions.png", MX, 1.8, w=8.15,
                      alt="All 52 voice positions: top view and height per chord.")
rx = MX + 8.15 + 0.45
stats = [("10 of 10", "triads keep every voice in front", INK),
         ("5 of 52", "positions behind the listener, all in chords with t > 0.2", RED),
         ("23 of 24", "positions in bars 1 to 11 below ear level; voices rise from bar 13", GREEN)]
for i, (big, small, col) in enumerate(stats):
    y = 1.9 + i * 1.58
    text(s, rx, y, W - MX - rx, 0.6, big, size=34, font=HEAD, color=col)
    text(s, rx, y + 0.66, W - MX - rx, 0.8, small, size=14, color=INK2)
notes(s, """
[9:00 to 9:45]
Over the whole excerpt: in the ten triads, every voice stays in front.
Only five of the 52 positions lie behind the listener, all in the three chords with tension above 0.2.
Height follows register: the low opening sits below ear level, and the voices rise from bar 13.

[VIDEO: if the 20 to 30 second clip is ready (objects moving in the renderer, with audio), play it here. The main hall has no multichannel system, so use a stereo render for the room, not the binaural one.]
""")

# ---------------------------------------------------------------------------
# 13  calibrazione globale
# ---------------------------------------------------------------------------
s = new_slide()
title(s, "One constraint for the whole piece", "GLOBAL CALIBRATION", kcolor=VIOLET)
pic, pw, ph = picture(s, FIG / "calibration.png", MX, 1.75, w=7.5,
                      alt="Mean x of each chord before (mean −0.41) and after calibration (0.00).")
text(s, MX, 1.75 + ph + 0.25, 7.5, 6.85 - (1.75 + ph + 0.25), [
    [("The scene leans left: ", {"bold": True}),
     ("G, A and B flat make up 32 of the 52 notes. One declaration, mean x = 0, shifts every chord "
      "and compresses x.", {})]], size=15, color=INK)
rx = MX + 7.5 + 0.55
text(s, rx, 1.8, W - MX - rx, 0.4, "What it costs", size=20, font=HEAD, color=VIOLET)
costs = [("22%", "compression of the x axis"),
         ("17° · 29°", "median and largest change of azimuth"),
         ("0.53", "largest move toward the listener: distance no longer encodes dynamics alone")]
for i, (big, small) in enumerate(costs):
    y = 2.4 + i * 1.12
    text(s, rx, y, W - MX - rx, 0.5, big, size=28, font=HEAD, color=INK)
    text(s, rx, y + 0.52, W - MX - rx, 0.6, small, size=13.5, color=INK2)
box(s, rx, 5.82, W - MX - rx, 0.98, fill=LIGHT)
text(s, rx + 0.2, 5.82, W - MX - rx - 0.4, 0.98,
     "A 42° rotation would keep distances but put 7 positions behind, not 5. "
     "Which invariant wins is an L1 decision.", size=13, color=INK, anchor=MSO_ANCHOR.MIDDLE)
notes(s, """
[9:45 to 11:00]
Now a problem the rules cannot see. R1 binds pitch class to direction, and this harmony dwells on G, A and B flat. So the scene leans left: the mean x is minus 0.41.
Each rule acts on one chord. Balance belongs to the whole piece.
So I declare one global constraint: mean x equals zero. A shift fixes the mean; the shift would leave the cube, so x is also compressed, by 22 percent.
This has a price, and I want to state it: azimuths move by 17 degrees in median, 29 at most, and the voices on the far left come up to 0.53 closer. After calibration, distance no longer encodes dynamics alone.
A rotation of 42 degrees would keep every distance, but it would put seven positions behind instead of five.
Which invariant wins is itself a compositional decision, at L1. A manual workflow faces this trade-off too, one automation lane at a time.
""")

# ---------------------------------------------------------------------------
# 14  limiti
# ---------------------------------------------------------------------------
s = new_slide()
title(s, "What this study does not show", "LIMITS")
lims = [("Geometry, not perception", "No listening test yet. Every result describes positions in the metadata."),
        ("Phantom images", "On a 7.1.4 layout, lateral and rear directions between loudspeaker pairs are ambiguous."),
        ("Radius is not distance", "Without a distance model, R2 becomes a panning change, not level and reverberation cues."),
        ("The renderer folds the scene", "Atmos places no object below ear level: 36 of 52 positions were rendered on the horizontal plane.")]
cw = (W - 2 * MX - 0.4) / 2
for i, (head, body) in enumerate(lims):
    x = MX + (i % 2) * (cw + 0.4)
    y = 1.9 + (i // 2) * 2.05
    box(s, x, y, cw, 1.8, fill=LIGHT)
    c = box(s, x + 0.3, y + 0.3, 0.5, 0.5, fill=INK, shape=MSO_SHAPE.OVAL)
    tf = c.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = str(i + 1)
    r.font.name, r.font.size, r.font.bold, r.font.color.rgb = BODY, Pt(15), True, rgb(WHITE)
    text(s, x + 1.05, y + 0.3, cw - 1.35, 0.45, head, size=19, bold=True, color=INK)
    text(s, x + 1.05, y + 0.8, cw - 1.35, 0.95, body, size=15, color=INK2)
text(s, MX, 6.15, W - 2 * MX, 0.6,
     "One excerpt, and tension never above 0.39: the full wrap near t = 1 remains untested.",
     size=15, color=MUTED, italic=True)
notes(s, """
[11:00 to 11:50]
What this study does not show.
Everything I reported is geometry, not perception. There is no listening test yet.
On a real 7.1.4 layout, lateral and rear directions are phantom images, and they are ambiguous.
R2 changes a radius in the metadata. Without a distance model, the renderer turns it into panning.
On the Atmos target, positions below ear level were folded onto the horizontal plane: 36 of 52. Domes and Wave Field Synthesis would keep much more of this geometry.
And it is one excerpt, with tension never above 0.39.
""")

# ---------------------------------------------------------------------------
# 15  conclusione
# ---------------------------------------------------------------------------
s = new_slide(dark=True)
text(s, 0.8, 1.3, 8.0, 2.6,
     "A score already holds the information to place its voices in space. What it lacks is a rule.",
     size=32, font=HEAD, color=WHITE, name="Title")
text(s, 0.8, 0.75, 6, 0.3, "CONCLUSION", size=12, color=SOFT, bold=True, spacing=1.5)
text(s, 0.8, 4.15, 7.6, 0.4, "Next", size=14, bold=True, color="E8A3AC", spacing=1.5)
text(s, 0.8, 4.55, 7.6, 1.5, [
    "an editor for L1, so that composers write their own rules",
    "more descriptors, from scores and from audio",
    "listening tests",
], size=17, color=SOFT, after=6)
text(s, 0.8, 6.05, 8.5, 0.75, [
    [("Lorenzo Marra", {"bold": True, "color": WHITE}), ("  ·  lorenzomarra93@gmail.com", {})],
    "Conservatorio di Vicenza · PhD mobility at ICST, Zurich University of the Arts",
], size=13, color=SOFT, after=3)
listener_motif(s, 10.75, 3.45, 1.6, bar_points(1), ring="6B7385", head=WHITE, marker=0.3)
text(s, 9.15, 5.25, 3.2, 0.5, "Bar 1: the same quartet, before the clash", size=12,
     color="9AA1AF", align=PP_ALIGN.CENTER)
notes(s, """
[11:50 to 12:30]
To close: a score already holds the information to place its voices in space. What it lacks is a rule.
The claim is narrow: space can be composed at the level of the rule, before the mix.
Next: an editor for L1, so that composers can write their own rules; more descriptors, from scores and from audio; and listening tests.
Thank you.

LIKELY QUESTIONS
1. "What do you actually hear?"  The contribution is the specification and its traceability. The paper measures geometry and states the perceptual limits (phantom images, radius is not perceived distance). The listening test is the next step.
2. "Why should D sit on the right?"  Each pitch class keeps a stable direction, so harmonic regions become spatial regions and a modulation moves the scene. The price is imbalance: that is why the calibration exists, with its measured cost.
3. "With Atmos, half of the geometry is gone."  Yes, and the paper says so: the dispatcher clips z. Up to the dispatcher the pipeline does not depend on the renderer; on a dome with loudspeakers below the listener the full geometry passes.
Backup slide with all equations follows.
""")

# ---------------------------------------------------------------------------
# 16  backup: equazioni
# ---------------------------------------------------------------------------
s = new_slide()
title(s, "Equations and constants", "BACKUP")
rows = [("R1 angle", "θᵢ = (1 − t) · π·pcᵢ / 11  +  t · 2π·pcᵢ / 12      (xᵢ, yᵢ) = (cos θᵢ, sin θᵢ)", "", RED),
        ("R1 height", "zᵢ = t · sin(2θᵢ + φ·kᵢ)  +  λ · (pᵢ − p̄) / 12", "φ = 0.7 rad, λ = 0.3", RED),
        ("R2 distance", "(x, y, z) ← s · (x, y, z),   s = 1 + κ (½ − v̄)", "κ = 0.3", BLUE),
        ("R3 height", "z ← z + 2 (p̄ − p_mid) / p_range", "p_mid = 64.5, p_range = 43", GREEN),
        ("Calibration", "x ← c (x − μ),   c = min(1, 1 / max|x − μ|)", "μ = −0.41, c = 0.78", VIOLET),
        ("Output", "/adm/obj/n/xyz at each chord onset, held until the next", "z clipped to [0, 1] for Atmos", INK2)]
tbl_h = 0.68 * len(rows)
gt = s.shapes.add_table(len(rows), 3, Inches(MX), Inches(1.85), Inches(W - 2 * MX), Inches(tbl_h))
gt.name = "Equations table"
tbl = gt.table
tbl.columns[0].width = Inches(2.0)
tbl.columns[1].width = Inches(7.15)
tbl.columns[2].width = Inches(W - 2 * MX - 9.15)
tbl.first_row = False
tbl.horz_banding = False
for i, (lab, eq, const, col) in enumerate(rows):
    for j, val in enumerate([lab, eq, const]):
        cell = tbl.cell(i, j)
        cell.fill.solid()
        cell.fill.fore_color.rgb = rgb(LIGHT if i % 2 == 0 else WHITE)
        cell.margin_left = Inches(0.15)
        cell.margin_top = cell.margin_bottom = Inches(0.06)
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf = cell.text_frame
        tf.text = ""
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.LEFT  # il modello allinea a destra le celle in Keynote
        r = p.add_run()
        r.text = val
        r.font.name = BODY
        r.font.size = Pt(15 if j == 1 else 14)
        r.font.bold = j == 0
        r.font.color.rgb = rgb(col if j == 0 else (INK if j == 1 else INK2))
    tbl.rows[i].height = Inches(0.68)
text(s, MX, 1.85 + tbl_h + 0.25, W - 2 * MX, 0.6,
     "pcᵢ pitch class, pᵢ MIDI pitch, kᵢ fixed instrument index; v̄ and p̄ chord means of velocity "
     "and pitch; μ time-weighted mean of x. Coordinates follow ADM-OSC: x left to right, y rear to front.",
     size=12, color=MUTED)
notes(s, """
Backup only: show it if someone asks about the exact mapping.
All constants are L1 choices. With the code and the MusicXML file, the scene can be regenerated exactly from the score.
""")

# il modello I3DA è salvato in vista Schema (lastView="sldMasterView"): PowerPoint aprirebbe
# il deck sui layout quasi vuoti invece che sulle slide (Keynote lo ignora)
for rel in prs.part.rels.values():
    if rel.reltype == RT.VIEW_PROPS:
        rel.target_part._blob = rel.target_part.blob.replace(b' lastView="sldMasterView"', b"")

prs.save(OUT)
print("saved", OUT, "slides:", len(prs.slides))
