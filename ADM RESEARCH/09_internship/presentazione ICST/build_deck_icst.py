"""build_deck_icst.py -- slide per l'institute meeting ICST, martedì 10 novembre 2026, ore 11, aula 5.F02.

Stessa estetica del deck I3DA (`08_paper_i3da_2026/presentazione I3DA/build_deck.py`):
modello I3DA 2026 come base (fatto con PowerPoint, quindi le note si aprono anche in Keynote),
layout bianco senza loghi, Arial, palette INK/LIGHT, occhiello sopra il titolo, numero in alto a destra.
Note del relatore in inglese, frasi corte da leggere, con i tempi (totale ~14 minuti).

Uso:
    "/Users/lorenzomarra/Desktop/PHD - VScode/.venv/bin/python" build_deck_icst.py
"""

from __future__ import annotations

from pathlib import Path

from lxml import etree
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.dml import MSO_LINE_DASH_STYLE
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

HERE = Path(__file__).resolve().parent
IMG = HERE / "immagini"
TEMPLATE = (HERE.parent.parent / "08_paper_i3da_2026" / "presentazione I3DA" / "template"
            / "I3DA2026_Presentation_Template.pptx")
OUT = HERE / "ICST2026_Marra_InstituteMeeting.pptx"

# --- palette del deck I3DA ---------------------------------------------------------
INK = "1C2230"
INK2 = "3A4255"
MUTED = "6B7385"
SOFT = "C9D1E0"
LIGHT = "F1F3F6"
LINE = "D5D9E0"
WHITE = "FFFFFF"
RED = "B2182B"
BLUE = "2166AC"
GREEN = "1B7837"
ORANGE = "E07B00"      # dal deck I3DA (viola); qui = ramo compositivo, come sul board Miro
ORANGE_D = "9A5200"    # testo arancio leggibile sul fondo chiaro
ORANGE_T = "FBEBD9"
BLUE_T = "E3ECF6"
BLUE_D = "1A4F86"

BODY = HEAD = "Arial"
W, H = 13.333, 7.5
MX = 0.64
FOOTER = "ICST Institute Meeting · ZHdK · 10 November 2026"

prs = Presentation(TEMPLATE)
prs.core_properties.title = "Space and Sound as a Compositional Process in Music for Media"
prs.core_properties.author = "Lorenzo Marra"
prs.core_properties.subject = "ICST Institute Meeting, ZHdK, 10 November 2026"

# via le due slide del modello (titolo con i loghi I3DA, esempio)
sld_ids = prs.slides._sldIdLst
for sid in list(sld_ids):
    prs.part.drop_rel(sid.rId)
    sld_ids.remove(sid)

LAYOUT = prs.slide_layouts[2]
SLIDES: list = []


# =============================================================================
# aiuti (dal deck I3DA)
# =============================================================================

def rgb(h):
    return RGBColor.from_string(h)


def drop_style(shape):
    st = shape._element.find(qn("p:style"))
    if st is not None:
        shape._element.remove(st)


def text(slide, x, y, w, h, paras, size=16, color=INK, font=BODY, bold=False, italic=False,
         align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, spacing=None, after=0, line=None, name=None):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        tb.name = name
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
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


def box(slide, x, y, w, h, fill=LIGHT, line=None, radius=0.08, shape=MSO_SHAPE.ROUNDED_RECTANGLE,
        lw=1.0, dash=False, name=None):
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
        if dash:
            s.line.dash_style = MSO_LINE_DASH_STYLE.DASH
    else:
        s.line.fill.background()
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        s.adjustments[0] = radius
    return s


def label_in(shape, paras, size=14, color=INK, bold=False, align=PP_ALIGN.CENTER,
             anchor=MSO_ANCHOR.MIDDLE, margin=0.12, after=0):
    tf = shape.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(margin)
    tf.margin_top = tf.margin_bottom = Inches(0.05)
    tf.vertical_anchor = anchor
    if isinstance(paras, str):
        paras = [paras]
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        if after:
            p.space_after = Pt(after)
        runs = [(para, {})] if isinstance(para, str) else para
        for txt, opt in runs:
            r = p.add_run()
            r.text = txt
            r.font.name = BODY
            r.font.size = Pt(opt.get("size", size))
            r.font.bold = opt.get("bold", bold)
            r.font.italic = opt.get("italic", False)
            r.font.color.rgb = rgb(opt.get("color", color))


def pill(slide, x, y, lab, fill, w=0.62, h=0.36, size=13, color=WHITE):
    s = box(slide, x, y, w, h, fill=fill, radius=0.5)
    label_in(s, lab, size=size, color=color, bold=True, margin=0)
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


def slide_number(slide):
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
    etree.SubElement(fill, qn("a:srgbClr"), val="9AA1AF")
    etree.SubElement(rpr, qn("a:latin"), typeface=BODY)
    t = etree.SubElement(fld, qn("a:t"))
    t.text = str(len(SLIDES))


def new_slide(number=True):
    s = prs.slides.add_slide(LAYOUT)
    s.background.fill.solid()
    s.background.fill.fore_color.rgb = rgb(WHITE)
    s.element.set("showMasterSp", "0")
    SLIDES.append(s)
    text(s, W - MX - 6.0, 7.02, 6.0, 0.25, FOOTER, size=11, color="9AA1AF", align=PP_ALIGN.RIGHT,
         name="Footer")
    if number:
        slide_number(s)
    return s


def title(slide, txt, kicker=None, kcolor=MUTED):
    text(slide, MX, 0.72, W - 2 * MX, 0.8, txt, size=32, font=HEAD, color=INK, name="Title")
    if kicker:
        text(slide, MX, 0.38, 10, 0.3, kicker, size=12, color=kcolor, bold=True, spacing=1.5)


def notes(slide, txt):
    slide.notes_slide.notes_text_frame.text = txt.strip()


def listener(slide, cx, cy, r0=0.13, face=WHITE, edge=INK):
    nose = box(slide, cx - 0.07, cy - r0 - 0.13, 0.14, 0.14, fill=edge,
               shape=MSO_SHAPE.ISOSCELES_TRIANGLE)
    nose.name = "listener nose"
    h_ = box(slide, cx - r0, cy - r0, 2 * r0, 2 * r0, fill=face, line=edge, shape=MSO_SHAPE.OVAL,
             lw=1.75)
    h_.name = "listener"


def dot(slide, cx, cy, d, fill, shape=MSO_SHAPE.OVAL, line=WHITE, name=None):
    return box(slide, cx - d / 2, cy - d / 2, d, d, fill=fill, line=line, shape=shape, lw=1.25,
               name=name)


# =============================================================================
# 1  titolo
# =============================================================================
s = new_slide(number=False)
text(s, 0.9, 1.5, 8.6, 0.3, "ICST INSTITUTE MEETING · ZHdK · 10 NOVEMBER 2026", size=12,
     color=MUTED, bold=True, spacing=1.5)
text(s, 0.9, 2.0, 8.4, 1.9, [
    [("Space and Sound as a Compositional Process in Music for Media", {"size": 34, "color": INK})],
    [("Methodologies for Analysis and Creative Practice", {"size": 20, "color": INK2})],
], after=8, name="Title")
text(s, 0.9, 4.2, 8.4, 1.8, [
    [("Lorenzo Marra", {"bold": True, "size": 20, "color": INK})],
    "Composer, PhD researcher, Conservatorio di Musica “Arrigo Pedrollo”, Vicenza",
    "Visiting researcher at ICST, November 2026 to January 2027",
    [("Supervisors: Marco Biscarini, Francesco Pellegrin", {"color": MUTED})],
], size=15, color=INK2, after=4)
text(s, 0.9, 6.15, 8.4, 0.3, "lorenzomarra93@gmail.com", size=13, color=MUTED)
# motivo: vista dall'alto, tre suoni simili fusi in uno, tre suoni diversi separati
cx, cy, R = 10.95, 3.75, 1.45
ring = box(s, cx - R, cy - R, 2 * R, 2 * R, fill=None, line="9AA1AF", shape=MSO_SHAPE.OVAL, lw=1.25,
           dash=True, name="room")
listener(s, cx, cy)
for dx, dy, col in [(-0.07, 0.03, "5590CC"), (0.07, 0.04, "3B7DBF"), (0.0, -0.06, BLUE)]:
    dot(s, cx - 0.62 + dx, cy - 0.85 + dy, 0.36, col, name="one: similar sounds")
dot(s, cx + 1.05, cy - 0.35, 0.34, ORANGE, name="many 1")
dot(s, cx + 0.75, cy + 0.95, 0.34, GREEN, shape=MSO_SHAPE.DIAMOND, name="many 2")
dot(s, cx - 0.55, cy + 1.0, 0.32, RED, shape=MSO_SHAPE.RECTANGLE, name="many 3")
text(s, cx - 1.7, cy + R + 0.25, 3.4, 0.55, "Seen from above: similar sounds fuse into one, different sounds stay many",
     size=11, color=MUTED, align=PP_ALIGN.CENTER)
notes(s, """
[0:00 to 0:40]
Good morning, and thank you for having me.
I am Lorenzo Marra, composer and PhD researcher at the Conservatorio of Vicenza.
My research is about space and sound as one compositional process, in music for media.
I am here until the end of January.
In fifteen minutes I will show you where the research comes from, and what I want to do here.
""")

# =============================================================================
# 2  suono, spazio, forma
# =============================================================================
s = new_slide()
title(s, "Sound, space and form", "THE RESEARCH")
cards = [("Sound", "morphology: spectrum, envelope, texture"),
         ("Space", "relations between sounds: how many we hear, how they group"),
         ("Form", "the sections and boundaries that space can create")]
cw, cg = 3.45, 0.85
cx0 = (W - (3 * cw + 2 * cg)) / 2
for i, (head, sub) in enumerate(cards):
    x = cx0 + i * (cw + cg)
    hl = head == "Space"
    box(s, x, 1.9, cw, 1.75, fill=INK if hl else LIGHT)
    text(s, x + 0.3, 2.1, cw - 0.6, 0.5, head, size=26, font=HEAD, color=WHITE if hl else INK)
    text(s, x + 0.3, 2.7, cw - 0.6, 0.85, sub, size=15, color=SOFT if hl else INK2)
    if i < 2:
        arrow_line(s, x + cw + 0.15, 2.78, x + cw + cg - 0.15, 2.78, color=MUTED, width=2)
box(s, MX, 4.2, 6.0, 2.3, fill=None, line=LINE)
text(s, MX + 0.35, 4.2, 5.3, 2.3, [
    [("In object-based audio, every position is a number, stored apart from the audio.", {})],
    [("So space becomes data: ", {}), ("I can analyse it, and I can generate it with rules.",
                                       {"bold": True})],
], size=17, color=INK, after=12, anchor=MSO_ANCHOR.MIDDLE)
text(s, MX + 6.5, 4.2, W - 2 * MX - 6.5, 2.3,
     "Can space become a compositional parameter from the writing stage, and not only at the mix?",
     size=26, font=HEAD, italic=True, color=INK, anchor=MSO_ANCHOR.MIDDLE)
notes(s, """
[0:40 to 2:20]
The research starts from one relation: sound, space and form.
Sound means morphology: the spectrum, the envelope, the texture of a sound.
Space, for me, is not a list of positions. It is the relations between sounds: how many we hear, and how they group.
Form is what those relations can build: sections, boundaries, contrast.
Object-based audio makes this possible to study. Every position is a number, stored apart from the audio.
So space becomes data. I can analyse it, and I can generate it with rules.
My context is music for media, where space usually arrives at the mix.
So the question is: can space become a compositional parameter from the writing stage, and not only at the mix?
""")

# =============================================================================
# 3  mappa metodologica
# =============================================================================
s = new_slide()
title(s, "Methodological map", "METHOD")
text(s, MX, 1.72, 2.6, 0.3, "WAYS IN", size=11, color=MUTED, bold=True, spacing=1.5)
methods = ["Literature and existing immersive works", "Technical research on object metadata",
           "Artistic research"]
my = [2.15, 3.55, 4.95]
for t_, y in zip(methods, my):
    b = box(s, MX, y, 2.55, 0.9, fill=LIGHT)
    label_in(b, t_, size=14, color=INK, align=PP_ALIGN.LEFT, margin=0.18)
# fascia analisi
AX = 3.75
box(s, AX, 1.85, W - MX - AX, 1.85, fill=BLUE_T, radius=0.05)
oa = box(s, AX + 0.2, 2.3, 2.25, 0.95, fill=BLUE, radius=0.12)
label_in(oa, [[("Analysis", {"bold": True, "size": 16})], [("quantitative", {"size": 13})]],
         color=WHITE)
ma = box(s, AX + 2.85, 2.3, 2.75, 0.95, fill=WHITE, line=LINE)
label_in(ma, "Spatial composition in film music and in my own works", size=14, color=INK,
         align=PP_ALIGN.LEFT, margin=0.15)
arrow_line(s, AX + 2.47, 2.78, AX + 2.83, 2.78, color=BLUE, width=1.75)
chips_a = ["ADM metadata", "Multichannel audio", "Cineteca di Bologna archive"]
for j, c in enumerate(chips_a):
    y = 2.0 + j * 0.55
    b = box(s, AX + 6.0, y, W - MX - AX - 6.2, 0.45, fill=WHITE, line=LINE)
    label_in(b, c, size=14, color=BLUE_D, align=PP_ALIGN.LEFT, margin=0.15)
    arrow_line(s, AX + 5.62, 2.78, AX + 5.98, y + 0.225, color=BLUE, width=1.25)
# fascia composizione
CY = 3.95
box(s, AX, CY, W - MX - AX, 2.7, fill=ORANGE_T, radius=0.04)
oc = box(s, AX + 0.2, CY + 0.75, 2.25, 1.2, fill="B86200", radius=0.12)
label_in(oc, [[("Composition", {"bold": True, "size": 16})],
              [("new techniques for immersive work", {"size": 13})]], color=WHITE)
mc = box(s, AX + 2.85, CY + 0.75, 2.75, 1.2, fill=WHITE, line=LINE)
label_in(mc, "Space as an active compositional element: sound, space and form as one relation",
         size=14, color=INK, align=PP_ALIGN.LEFT, margin=0.15)
arrow_line(s, AX + 2.47, CY + 1.35, AX + 2.83, CY + 1.35, color=ORANGE, width=1.75)
chips_c = [("Score to space", "I3DA paper, 2026", False),
           ("Sound to space", "ICST Zurich, now", True),
           ("Space to sound", "Greenwich, London, 2027", False)]
for j, (h_, sub, now) in enumerate(chips_c):
    y = CY + 0.18 + j * 0.82
    b = box(s, AX + 6.0, y, W - MX - AX - 6.2, 0.7, fill=WHITE, line=ORANGE_D if now else LINE,
            lw=2.25 if now else 1.0)
    label_in(b, [[(h_, {"bold": True, "color": ORANGE_D})], [(sub, {"color": INK2, "size": 13})]],
             size=14, align=PP_ALIGN.LEFT, margin=0.15)
    arrow_line(s, AX + 5.62, CY + 1.35, AX + 5.98, y + 0.35, color=ORANGE, width=1.25)
# frecce dagli ingressi
arrow_line(s, MX + 2.57, my[0] + 0.45, AX + 0.18, 2.62, color=MUTED, width=1.25)
arrow_line(s, MX + 2.57, my[1] + 0.45, AX + 0.18, 2.95, color=MUTED, width=1.25)
arrow_line(s, MX + 2.57, my[1] + 0.45, AX + 0.18, CY + 1.0, color=MUTED, width=1.25)
arrow_line(s, MX + 2.57, my[2] + 0.45, AX + 0.18, CY + 1.4, color=MUTED, width=1.25)
notes(s, """
[2:20 to 3:40]
This is the map of the method.
Three ways in: the literature and existing immersive works, technical research on object metadata, and artistic research.
They lead to two objectives.
In blue, analysis: how film music uses space, measured from the audio and from the metadata.
In orange, composition: new techniques, where space is an active element.
The composition branch has three steps.
From the score to space: my I3DA paper.
From sound to space: the work here in Zurich.
From space to sound: London, next year.
I will go through the map in this order.
""")

# =============================================================================
# 4  analisi dello spazio nei film
# =============================================================================
s = new_slide()
title(s, "Analysing space in film music", "ANALYSIS · TOOLS", kcolor=BLUE)
c1x, c1w = MX, 3.55
c2x, c2w = MX + 3.95, 3.85
c3x = c2x + c2w + 0.4
c3w = W - MX - c3x
for x, lab in [(c1x, "SOURCES"), (c2x, "WHAT I MEASURE, SCENE BY SCENE"), (c3x, "WHAT I LOOK FOR")]:
    text(s, x, 1.72, 4.0, 0.3, lab, size=11, color=MUTED, bold=True, spacing=1.5)
srcs = [("ADM metadata", "positions as numbers: statistics, clusters, trajectory shapes"),
        ("Multichannel audio", "the original lossless track of each film, as a home mix"),
        ("Cineteca di Bologna", "the archive that gives access to the films")]
for i, (h_, sub) in enumerate(srcs):
    y = 2.1 + i * 1.1
    box(s, c1x, y, c1w, 0.98, fill=LIGHT)
    text(s, c1x + 0.25, y + 0.13, c1w - 0.5, 0.3, h_, size=16, bold=True, color=BLUE_D)
    text(s, c1x + 0.25, y + 0.45, c1w - 0.5, 0.5, sub, size=13, color=INK2)
box(s, c2x, 2.1, c2w, 3.18, fill=LIGHT)
text(s, c2x + 0.3, 2.1, c2w - 0.6, 3.18, [
    "Energy in each zone, over time",
    "Direction per frequency band",
    "Coherence between channels: a point or a field",
    "Movement",
    "Morphology and novelty: where the music changes section",
], size=15, color=INK, after=9, anchor=MSO_ANCHOR.MIDDLE)
box(s, c3x, 2.1, c3w, 3.18, fill=INK)
text(s, c3x + 0.3, 2.1, c3w - 0.6, 3.18, [
    "Does the morphology drive space inside a cue?",
    "How is the spectrum spread in space?",
    "Do spatial boundaries match musical sections, or the cuts?",
    "Where do music and sound design fuse?",
], size=15, color=WHITE, after=10, anchor=MSO_ANCHOR.MIDDLE)
arrow_line(s, c1x + c1w + 0.07, 3.69, c2x - 0.07, 3.69, color=MUTED, width=2)
arrow_line(s, c2x + c2w + 0.07, 3.69, c3x - 0.07, 3.69, color=MUTED, width=2)
facts = [("Listen first.", " Then measure, scene by scene."),
         ("A typological question.", " Eight whole films, as different as possible; a pilot on Sicario."),
         ("A gap in the tools.", " No existing tool joins morphology and space over time.")]
fw = (W - 2 * MX - 2 * 0.4) / 3
for i, (lead, rest) in enumerate(facts):
    text(s, MX + i * (fw + 0.4), 5.65, fw, 1.1, [[(lead, {"bold": True, "color": INK}), (rest, {})]],
         size=14, color=INK2)
notes(s, """
[3:40 to 5:10]
First, analysis.
I work with two kinds of source.
ADM metadata, where the positions are already numbers.
And multichannel audio, from the original lossless track of the films. The Cineteca di Bologna gives me access to the films.
From the audio I measure, scene by scene: the energy in each zone, the direction for each frequency band, the coherence between channels, which tells a point from a field, the movement, and where the music changes section.
What I look for are relations. Does the morphology drive space inside a cue? Do spatial boundaries match the musical sections, or the cuts?
I listen first, then I measure.
No existing tool joins morphology and space over time, so I am building one.
""")

# =============================================================================
# 5  Book of Waters
# =============================================================================
s = new_slide()
title(s, "Book of Waters", "ARTISTIC RESEARCH · 2026")
_, iw, ih = picture(s, IMG / "bow_cisterna.jpg", MX, 1.8, w=5.5,
                    alt="The Conserva di Valverde seen from above: the octagonal cistern")
text(s, MX, 1.8 + ih + 0.12, 5.5, 0.6,
     "ArtCity Bologna, 5 to 8 February 2026 · with Armenia Panfolklorica · curated by Arianna "
     "Bettarelli · produced by Fondazione FRAME", size=11, color=MUTED)
rx = MX + 5.5 + 0.45
rw = W - MX - rx
text(s, rx, 1.8, rw, 2.75, [
    [("Site-specific, in the Conserva di Valverde, Bologna", {"bold": True, "size": 17})],
    "An underground cistern built in 1563: an octagonal dome and five tunnels.",
    "The subject: the absence of water, and its memory.",
    "We treated the cistern as the inside of a large wind instrument.",
    [("4 voices, flutes, ocarina, clarinets, electronics · quadraphonic performance and immersive "
      "installation · 40 minutes", {"color": INK2, "size": 14})],
], size=15, color=INK, after=7)
pw = (rw - 0.3) / 2
picture(s, IMG / "bow_performance.jpg", rx, 4.65, w=pw, alt="Performance in the cistern")
picture(s, IMG / "bow_pianta.jpg", rx + pw + 0.3, 4.65, w=pw,
        alt="Technical sheet: four loudspeakers around the octagon")
notes(s, """
[5:10 to 6:20]
Second, artistic research. Book of Waters, in February, for ArtCity Bologna.
A site-specific work in an underground cistern from 1563, with an octagonal dome and five tunnels.
The subject is the absence of water, and its memory.
We treated the cistern as the inside of a large wind instrument.
Four voices, flutes, clarinets and electronics, on four channels: a live performance and an installation, forty minutes.
Here, the place shaped the sound. Keep this in mind: it comes back at the end, in London.
""")

# =============================================================================
# 6  I3DA: dalla partitura allo spazio
# =============================================================================
s = new_slide()
title(s, "Score-Driven Spatial Automation", "SCORE TO SPACE · I3DA 2026, VENICE", kcolor=ORANGE_D)
_, iw, ih = picture(s, IMG / "i3da_score_to_space.png", MX, 1.75, w=8.4,
                    alt="Bars 1 and 19 of the case study: score and positions seen from above")
text(s, MX, 1.75 + ih + 0.05, 8.4, 0.3,
     "Bars 1 and 19 of the case study: the score, and the four voices seen from above",
     size=11, color=MUTED)
bx = MX + 8.4 + 0.35
box(s, bx, 1.75, W - MX - bx, ih, fill=LIGHT)
text(s, bx + 0.25, 1.75, W - MX - bx - 0.5, ih, [
    [("A rule engine", {"bold": True}), (" reads a MusicXML score and writes the spatial automation.", {})],
    [("Out: ", {"bold": True}), ("ADM-OSC, one object per voice.", {})],
    [("Case study: ", {"bold": True}), ("an original string quartet.", {})],
], size=14, color=INK, after=8, anchor=MSO_ANCHOR.MIDDLE)
rules = [("R1", RED, "tension → shape", "consonance narrow and frontal, tension open toward the rear"),
         ("R2", BLUE, "dynamics → distance", "louder chords come closer"),
         ("R3", GREEN, "register → height", "higher chords sit higher")]
rw3 = (W - 2 * MX - 2 * 0.35) / 3
for i, (lab, col, head, sub) in enumerate(rules):
    x = MX + i * (rw3 + 0.35)
    pill(s, x, 4.95, lab, col)
    text(s, x + 0.78, 4.95, rw3 - 0.8, 0.36, head, size=16, bold=True, color=INK,
         anchor=MSO_ANCHOR.MIDDLE)
    text(s, x + 0.78, 5.38, rw3 - 0.8, 0.6, sub, size=13, color=INK2)
box(s, MX, 6.15, W - 2 * MX, 0.62, fill=ORANGE_T)
text(s, MX + 0.3, 6.15, W - 2 * MX - 0.6, 0.62,
     [[("A score has no timbre: the rules never hear the sound. ", {}),
       ("That is the step I take at ICST.", {"bold": True})]],
     size=16, color=INK, anchor=MSO_ANCHOR.MIDDLE)
notes(s, """
[6:20 to 7:50]
Third, composition, and the first step: from the score to space.
This is my paper for I3DA, in Venice, later this month.
A rule engine reads a MusicXML score and writes the spatial automation, as ADM-OSC: one object per voice.
Three rules.
Harmonic tension sets the shape: consonance keeps a chord narrow and frontal, tension opens it toward the rear.
Dynamics set the distance: louder chords come closer.
Register sets the height.
I design the rules, as the composer. The case study is a string quartet of mine.
But a score has no timbre. The rules read pitch, dynamics and register. They never hear the sound itself.
That is the step I take here.
""")

# =============================================================================
# 7  dal suono allo spazio: uno o molti
# =============================================================================
s = new_slide()
title(s, "One or many", "SOUND TO SPACE · ICST, ZURICH", kcolor=ORANGE_D)
# schema a sinistra
text(s, MX, 1.8, 5.8, 0.35, "Similar sounds", size=16, bold=True, color=INK)
dot(s, MX + 0.6, 2.65, 0.6, BLUE, name="similar A")
dot(s, MX + 5.2, 2.65, 0.6, "4A8CCB", name="similar B")
arrow_line(s, MX + 0.6, 3.22, MX + 5.2, 3.22, color=INK2, width=1.5, head=True, tail=True)
text(s, MX, 3.32, 5.8, 0.3, "need more distance to be heard as two", size=13, italic=True,
     color=INK2, align=PP_ALIGN.CENTER)
text(s, MX, 3.95, 5.8, 0.35, "Different sounds", size=16, bold=True, color=INK)
dot(s, MX + 2.35, 4.8, 0.6, BLUE, name="different A")
dot(s, MX + 3.45, 4.8, 0.62, ORANGE, shape=MSO_SHAPE.DIAMOND, name="different B")
arrow_line(s, MX + 2.35, 5.37, MX + 3.45, 5.37, color=INK2, width=1.5, head=True, tail=True)
text(s, MX, 5.47, 5.8, 0.3, "are two even when close", size=13, italic=True, color=INK2,
     align=PP_ALIGN.CENTER)
strip = box(s, MX, 6.1, 5.8, 0.62, fill=ORANGE_T, radius=0.5)
text(s, MX + 0.25, 6.1, 5.3, 0.62, [[("0 · one sound", {"bold": True})]], size=14, color=ORANGE_D,
     anchor=MSO_ANCHOR.MIDDLE)
text(s, MX + 0.25, 6.1, 5.3, 0.62, "the edge", size=14, italic=True, color=ORANGE_D,
     align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
text(s, MX + 0.25, 6.1, 5.3, 0.62, [[("1 · many sounds", {"bold": True})]], size=14,
     color=ORANGE_D, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)
text(s, MX, 5.83, 5.8, 0.25, "THE OPENING CURVE, WRITTEN BY ME", size=10, color=ORANGE_D, bold=True,
     spacing=1.2)
# passi a destra
sx = MX + 6.45
steps = ["Two very different sounds in one place: I hear two.",
         "Two similar sounds in one place: I hear one.",
         "I move them apart. At some distance one becomes two: that is the threshold.",
         "The more similar the sounds, the more distance they need.",
         "I write the opening, from one to many. The rules find the distance, room by room."]
for i, st in enumerate(steps):
    y = 1.85 + i * 0.83
    pill(s, sx, y + 0.02, str(i + 1), INK if i < 4 else ORANGE, w=0.4, h=0.4, size=14)
    text(s, sx + 0.6, y, W - MX - sx - 0.6, 0.75, st, size=16, color=INK)
text(s, sx, 6.15, W - MX - sx, 0.6, [
    [("Outcomes by January: ", {"bold": True, "color": INK}),
     ("thresholds measured in three ICST rooms · an étude · an open tool for Reaper", {})]],
    size=13, color=INK2)
notes(s, """
[7:50 to 10:20]
So, from sound to space. The question of my stay is simple: one or many.
Put two sounds in the same place. If they are very different, a voice and a drum, I already hear two.
If they are very similar, two voices on the same note, I hear one.
Now I move them apart. At some distance, the similar pair splits. One becomes two. That distance is the threshold.
The threshold depends on similarity. Similar sounds need more distance to separate. Different sounds need little, or none.
So I do not write positions. I write one curve, the opening. Zero means one sound, one means many.
The rules compute how far apart each pair must be.
Each room has its own thresholds. That is why I want to measure them here: in the studio, in the dome, and with the WFS.
Between one and two there is an edge, where you are not sure. That edge is the state I most want to compose with.
By the end of January I would like to leave three things: a map of thresholds for your rooms, an étude, and the tool, open, at ICST.
""")

# =============================================================================
# 8  pipeline di Zurigo
# =============================================================================
s = new_slide()
title(s, "Reaper, Lua and Python", "PIPELINE · ICST, ZURICH", kcolor=ORANGE_D)
bw, gap, PW = 1.68, 0.3, 4.1
x1 = MX
x2 = x1 + bw + gap
xp = x2 + bw + gap
x4 = xp + PW + gap
x5 = x4 + bw + gap
TOP, BH = 2.05, 2.2
outer = [(x1, "Reaper", "DAW with the ICST Ambisonics plugins"),
         (x2, "Lua: export", "each track as a mono stem"),
         (x4, "Lua: write", "reads positions.csv: source, time, x, y, z"),
         (x5, "Encoder", "AmbiEncoder: X, Y, Z automation inside the time selection")]
for x, h_, sub in outer:
    box(s, x, TOP, bw, BH, fill=LIGHT)
    text(s, x + 0.17, TOP + 0.18, bw - 0.34, 0.6, h_, size=16, bold=True, color=INK)
    text(s, x + 0.17, TOP + 0.85, bw - 0.34, 1.3, sub, size=13, color=INK2)
box(s, xp, 1.8, PW, 2.7, fill=INK, name="Python")
text(s, xp + 0.2, 1.88, 2.0, 0.3, "PYTHON", size=11, bold=True, color=SOFT, spacing=1.5)
iw_ = (PW - 0.45) / 2
inner = [("Sound profile", "brightness, roughness, noisiness, loudness, attacks · 25 per second"),
         ("Rules", "compare the profiles, use the room thresholds, give the positions")]
for k, (h_, sub) in enumerate(inner):
    ix = xp + 0.15 + k * (iw_ + 0.15)
    box(s, ix, 2.2, iw_, 2.1, fill=INK2)
    text(s, ix + 0.15, 2.35, iw_ - 0.3, 0.4, h_, size=16, bold=True, color=WHITE)
    text(s, ix + 0.15, 2.85, iw_ - 0.3, 1.4, sub, size=13, color=SOFT)
arrow_line(s, xp + 0.15 + iw_ + 0.02, 3.25, xp + 0.15 + iw_ + 0.13, 3.25, color=SOFT, width=1.5)
for xa, xb in [(x1 + bw, x2), (x2 + bw, xp), (xp + PW, x4), (x4 + bw, x5)]:
    arrow_line(s, xa + 0.04, 3.15, xb - 0.04, 3.15, color=MUTED, width=2)
rules_x = xp + 0.15 + iw_ + 0.15
cb = box(s, rules_x, 4.85, iw_, 0.68, fill=ORANGE_T)
label_in(cb, [[("I write the opening curve", {"bold": True})]], size=13, color=ORANGE_D, margin=0.1)
arrow_line(s, rules_x + iw_ / 2, 4.83, rules_x + iw_ / 2, 4.32, color=ORANGE, width=1.75)
ab = box(s, x4, 4.85, x5 + bw - x4, 0.68, fill=None, line=MUTED, dash=True)
label_in(ab, "or ADM-OSC to the Dolby Atmos renderer", size=13, color=INK2)
arrow_line(s, xp + PW - 0.05, 4.4, x4 - 0.02, 5.19, color=MUTED, width=1.5, dash=True)
half = (W - 2 * MX - 0.4) / 2
box(s, MX, 5.85, half, 0.92, fill=LIGHT)
text(s, MX + 0.25, 5.85, half - 0.5, 0.92, [
    [("Working at home already: ", {"bold": True, "color": INK}),
     ("export from a region, profiles of real sounds, a test circle written as automation.", {})]],
    size=13, color=INK2, anchor=MSO_ANCHOR.MIDDLE)
box(s, MX + half + 0.4, 5.85, half, 0.92, fill=ORANGE_T)
text(s, MX + half + 0.65, 5.85, half - 0.5, 0.92, [
    [("Built here: ", {"bold": True, "color": ORANGE_D}),
     ("the full loop, and the calibration for each room: thresholds, zoom, rotation.", {"color": INK})]],
    size=13, anchor=MSO_ANCHOR.MIDDLE)
notes(s, """
[10:20 to 12:20]
This is how it works in practice.
The piece lives in Reaper, with your Ambisonics plugins.
A Lua script exports each track as a mono stem.
Python builds a profile of each sound, twenty-five times a second: brightness, roughness, noisiness, loudness, attacks.
The rules compare the profiles and compute the positions, following the opening curve that I write.
Python never touches Reaper. It writes a table of positions: source, time, X, Y, Z.
A second Lua script turns that table into X, Y, Z automation on the AmbiEncoder, only inside the time selection. My manual edits stay.
The same scene can also go to the Atmos renderer, as ADM.
At home the parts already work: the export, the profiles, a test circle written as automation.
The full loop, and the calibration for each room, I build here.
It follows the conventions of your Reaper scripts. The difference is that the geometry comes from the sound.
""")

# =============================================================================
# 9  dallo spazio al suono: Londra
# =============================================================================
s = new_slide()
title(s, "Space to sound", "SPACE TO SOUND · SOUND/IMAGE, GREENWICH", kcolor=ORANGE_D)
D = 1.45
sxl, sxr, sy = MX + 0.3, MX + 3.75, 1.95
for x, lab in [(sxl, "SOUND"), (sxr, "SPACE")]:
    c = box(s, x, sy, D, D, fill=INK, shape=MSO_SHAPE.OVAL)
    label_in(c, lab, size=15, bold=True, color=WHITE, margin=0)
fx, fy = (sxl + sxr) / 2, 4.4
fc = box(s, fx, fy, D, D, fill=LIGHT, line=LINE, shape=MSO_SHAPE.OVAL)
label_in(fc, "FORM", size=15, bold=True, color=INK, margin=0)
gl, gr = sxl + D + 0.08, sxr - 0.08
arrow_line(s, gl, sy + 0.5, gr, sy + 0.5, color=INK2, width=2.25)
text(s, gl, sy + 0.05, gr - gl, 0.3, "Zurich", size=13, bold=True, color=INK2, align=PP_ALIGN.CENTER)
arrow_line(s, gr, sy + 0.95, gl, sy + 0.95, color=ORANGE, width=2.25)
text(s, gl, sy + 1.05, gr - gl, 0.3, "London", size=13, bold=True, color=ORANGE_D,
     align=PP_ALIGN.CENTER)
arrow_line(s, sxl + D * 0.75, sy + D * 0.95, fx + D * 0.2, fy + 0.15, color=MUTED, width=1.5)
arrow_line(s, sxr + D * 0.25, sy + D * 0.95, fx + D * 0.8, fy + 0.15, color=MUTED, width=1.5)
rx = MX + 6.0
rw = W - MX - rx
text(s, rx, 1.8, rw, 0.95, "How does a real place change the morphology of a sound?", size=22,
     font=HEAD, italic=True, color=INK)
text(s, rx, 2.95, rw, 2.6, [
    [("The place enters the timbre: ", {"bold": True}),
     ("impulse responses, hydrophones, geophones, recordings in situ.", {})],
    [("Precedents: ", {"bold": True}),
     ("Lucier, I Am Sitting in a Room · Blumberg, The Brutalist · Barrett, The Swifts of Pesaro.", {})],
    [("Then the image, ", {"bold": True}), ("as a constraint on space, as in film.", {})],
    [("Outcome: ", {"bold": True}),
     ("an immersive audiovisual composition, made and performed at SOUND/IMAGE.", {})],
], size=15, color=INK, after=9)
text(s, rx, 5.65, rw, 0.35,
     "Centre for Sound and Image, University of Greenwich · February to April 2027 · with Andrew Knight-Hill",
     size=11, color=MUTED)
box(s, MX, 6.3, W - 2 * MX, 0.55, fill=LIGHT)
text(s, MX + 0.3, 6.3, W - 2 * MX - 0.6, 0.55,
     [[("Two stays, one loop: ", {"bold": True}),
       ("sound shapes space, space shapes sound, and both shape form.", {})]],
     size=16, color=INK, anchor=MSO_ANCHOR.MIDDLE)
notes(s, """
[12:20 to 14:00]
Last, London. From February to April I will be at the Centre for Sound and Image in Greenwich, with Andrew Knight-Hill.
There I reverse the arrow: from space to sound.
How does a real place change the morphology of a sound?
Impulse responses, hydrophones, geophones, recordings made in the place itself.
Think of Lucier, I Am Sitting in a Room, or of Daniel Blumberg's reverb recorded in a marble quarry for The Brutalist.
Then the image comes in, as a constraint on space, as it is in film.
The outcome is an immersive audiovisual composition.
So the two stays close one loop. Here, sound shapes space. In London, space shapes sound. In both, I look at how this becomes form.
Thank you. I am happy to take your questions.

LIKELY QUESTIONS
1. Spatial timbre (Rama): your work goes from space to timbre. Here I go the other way: I read the morphology, and rules decide how far apart the sounds sit. The threshold itself is my material.
2. How do you know it is one or many? First my ear. Then short listening sessions, a few listeners and many trials, in each room. The fusion index steers the threshold. It is not a perceptual model.
3. Spatial cues are weak for grouping. Yes, and that is the point. Space alone does not open a coherent sound, so I compose coherence and separation together.
4. Why automation and not OSC (Johannes)? I want to edit the result by hand. The rules write a first draft on the curves, and I refine it. Real time can come later, with the same rules.
5. Who composes, you or the rules (Germán)? Designing the rules is composing, like designing a synthesis patch. The rules give me a draft. I keep the last word.
6. Film music? In film, the border between score and sound design is a one-or-many question between layers. Here I build the tool. In London I add the image.
If I do not know: "I don't know yet. That is one of the things I came here to find out."
""")

# vista normale all'apertura (il modello è salvato in vista Schema)
for rel in prs.part.rels.values():
    if rel.reltype == RT.VIEW_PROPS:
        rel.target_part._blob = rel.target_part.blob.replace(b' lastView="sldMasterView"', b"")

prs.save(OUT)
print("saved", OUT, "slides:", len(prs.slides))
