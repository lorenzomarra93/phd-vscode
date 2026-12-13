"""Methodology document for the ICST study (11 December 2026; miniatures chosen 13 December 2026), written for Hanna (ICST, auditory perception).
Build: "<root>/.venv/bin/python" crea_documento.py  ->  Study_design_timbre_space_ICST_2026-12-13.docx
Markup in the text: **bold**, *italic*, [[to confirm]] (yellow highlight)."""
import re
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_COLOR_INDEX
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

HERE = Path(__file__).parent
OUT = HERE / "Study_design_timbre_space_ICST_2026-12-13.docx"
INK = RGBColor(0x1F, 0x2A, 0x44)
MID = RGBColor(0x5A, 0x64, 0x78)
FONT = "Calibri"

doc = Document()
sec = doc.sections[0]
sec.page_height, sec.page_width = Cm(29.7), Cm(21.0)
for side in ("left_margin", "right_margin"):
    setattr(sec, side, Cm(2.3))
sec.top_margin, sec.bottom_margin = Cm(2.2), Cm(2.2)

st = doc.styles
st["Normal"].font.name = FONT
st["Normal"].font.size = Pt(11)
st["Normal"]._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
st["Normal"].paragraph_format.space_after = Pt(6)
st["Normal"].paragraph_format.line_spacing = 1.12
for name, size, before, after in (("Title", 22, 0, 4), ("Heading 1", 15, 16, 6), ("Heading 2", 12.5, 12, 4), ("Heading 3", 11, 10, 3)):
    s = st[name]
    s.font.name, s.font.size, s.font.bold, s.font.color.rgb = FONT, Pt(size), True, INK
    s.element.rPr.rFonts.set(qn("w:asciiTheme"), "") if False else None
    rf = s.element.rPr.rFonts
    for a in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rf.set(qn(a), FONT)
    for a in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
        if rf.get(qn(a)) is not None:
            del rf.attrib[qn(a)]
    s.paragraph_format.space_before, s.paragraph_format.space_after = Pt(before), Pt(after)
    s.paragraph_format.keep_with_next = True
st["Title"].font.italic = False
for name in ("List Bullet", "List Number"):
    st[name].font.name, st[name].font.size = FONT, Pt(11)
    st[name].paragraph_format.space_after = Pt(3)

TOKEN = re.compile(r"(\*\*.+?\*\*|\[\[.+?\]\]|\*.+?\*)")


def runs(par, text, size=None, color=None, italic=False):
    for part in TOKEN.split(text):
        if not part:
            continue
        if part.startswith("**"):
            r = par.add_run(part[2:-2]); r.bold = True
        elif part.startswith("[["):
            r = par.add_run(part[2:-2]); r.font.highlight_color = WD_COLOR_INDEX.YELLOW
        elif part.startswith("*"):
            r = par.add_run(part[1:-1]); r.italic = True
        else:
            r = par.add_run(part)
        if italic:
            r.italic = True
        if size:
            r.font.size = Pt(size)
        if color:
            r.font.color.rgb = color
    return par


def P(text, style=None, align=None, size=None, color=None, italic=False, after=None, before=None):
    par = doc.add_paragraph(style=style)
    runs(par, text, size, color, italic)
    if align:
        par.alignment = align
    if after is not None:
        par.paragraph_format.space_after = Pt(after)
    if before is not None:
        par.paragraph_format.space_before = Pt(before)
    return par


def H(text, level=1):
    return doc.add_heading(text, level=level)


def bullets(items, style="List Bullet"):
    for it in items:
        P(it, style=style)


def EQ(text):
    par = doc.add_paragraph()
    par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = par.add_run(text)
    r.font.name = "Cambria Math"
    r.font.size = Pt(11)
    par.paragraph_format.space_before, par.paragraph_format.space_after = Pt(2), Pt(6)
    return par


def shade(cell, hex_fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), hex_fill)
    tcPr.append(shd)


def cell_margins(table, top=60, bottom=60, left=90, right=90):
    tblPr = table._tbl.tblPr
    mar = OxmlElement("w:tblCellMar")
    for k, v in (("top", top), ("left", left), ("bottom", bottom), ("right", right)):
        e = OxmlElement(f"w:{k}"); e.set(qn("w:w"), str(v)); e.set(qn("w:type"), "dxa"); mar.append(e)
    tblPr.append(mar)


def TABLE(header, rows, widths_cm, size=9.5, first_col_bold=False, keep=True):
    t = doc.add_table(rows=1, cols=len(header))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    cell_margins(t)
    for i, h in enumerate(header):
        c = t.rows[0].cells[i]
        c.text = ""
        runs(c.paragraphs[0], f"**{h}**", size=size, color=INK)
        shade(c, "E6EBF2")
    for row in rows:
        cells = t.add_row().cells
        for i, val in enumerate(row):
            cells[i].text = ""
            parts = val.split("\n")
            for j, ptxt in enumerate(parts):
                par = cells[i].paragraphs[0] if j == 0 else cells[i].add_paragraph()
                runs(par, f"**{ptxt}**" if (first_col_bold and i == 0 and ptxt and "[[" not in ptxt) else ptxt, size=size)
                par.paragraph_format.space_after = Pt(1)
    for ri, row in enumerate(t.rows):
        for i, w in enumerate(widths_cm):
            row.cells[i].width = Cm(w)
        trp = row._tr.get_or_add_trPr()
        cs = OxmlElement("w:cantSplit"); cs.set(qn("w:val"), "true"); trp.append(cs)
        if keep:
            for c in row.cells:
                for par in c.paragraphs:
                    par.paragraph_format.keep_with_next = True
    # repeat header row
    trPr = t.rows[0]._tr.get_or_add_trPr()
    th = OxmlElement("w:tblHeader"); th.set(qn("w:val"), "true"); trPr.append(th)
    sp = doc.add_paragraph(); sp.paragraph_format.space_after = Pt(0); sp.paragraph_format.keep_with_next = keep
    return t


def CAPTION(text):
    par = P(text, size=9.5, color=MID, after=10)
    return par


def box(lines):
    t = doc.add_table(rows=1, cols=1)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    cell_margins(t, 120, 120, 160, 160)
    c = t.rows[0].cells[0]
    c.width = Cm(16.4)
    shade(c, "EEF1F6")
    c.text = ""
    for j, ln in enumerate(lines):
        par = c.paragraphs[0] if j == 0 else c.add_paragraph()
        runs(par, ln, size=10.5)
        par.paragraph_format.space_after = Pt(5)
    doc.add_paragraph().paragraph_format.space_after = Pt(0)


def footer_page_numbers(section):
    par = section.footer.paragraphs[0]
    par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = par.add_run("Marra · Study design, ICST · draft of 13 December 2026 · page ")
    r.font.size, r.font.color.rgb = Pt(8.5), MID
    r2 = par.add_run()
    for kind, txt in (("begin", None), (None, "PAGE"), ("end", None)):
        if kind:
            f = OxmlElement("w:fldChar"); f.set(qn("w:fldCharType"), kind); r2._r.append(f)
        else:
            it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = txt; r2._r.append(it)
    r2.font.size, r2.font.color.rgb = Pt(8.5), MID


footer_page_numbers(sec)

# ---------------------------------------------------------------- title
P("Timbre Analysis as a Tool for Composing Immersive Space", style="Title", after=2)
P("Aims, method and listening tests of a practice-led study at ICST", size=13.5, color=MID, after=10)
P("**Lorenzo Marra**", after=0)
P("PhD candidate, Conservatorio di Musica “Arrigo Pedrollo”, Vicenza", size=10, color=MID, after=0)
P("Visiting researcher, Institute for Computer Music and Sound Technology (ICST), Zurich University of the Arts, "
  "2 November 2026 – 29 January 2027", size=10, color=MID, after=0)
P("Draft for discussion at ICST, 13 December 2026. Items in [[yellow]] are still to be confirmed.", size=10, color=MID, after=12)

box([
    "**In brief.** I am composing a short electroacoustic piece with a tool that reads the timbre of the sounds and proposes "
    "how close they should be in space. The tool follows one rule with a sign: sounds that are alike move together "
    "(agreement) or apart (contradiction). It measures how alike two sounds are in two ways: by how much their spectra "
    "overlap, and by how often they strike together.",
    "The listening test in January asks a narrow question first. When listeners know what to listen for, can they tell "
    "whether space follows the relation between two sounds, works against it, or ignores it? Thirty-second miniatures "
    "with two sounds come in three versions that differ only in this relation, and listeners classify each one. "
    "Before that, listeners hear the whole piece and say what they notice without being told; a short final part compares "
    "the rule with my own spatialisation by hand.",
    "I would value your advice on the control version, the task, the number of listeners and trials, the decision "
    "criteria and the ethics procedure (Section 12).",
])

# ---------------------------------------------------------------- 1
H("1. Why this study")
P("In 1975 Gérard Grisey turned the spectrum of a low trombone note into the orchestral chords of *Partiels*. Sound "
  "analysis has since become a way of writing harmony and orchestration, but space has stayed outside this story. A "
  "composer who writes for loudspeakers around the listener, in Ambisonics, wave field synthesis or Dolby Atmos, still "
  "drags each sound to a point on a screen, and the software cannot tell a thunderclap from a whisper.")
P("Listeners do not hear coordinates. They hear relations: two sounds that merge or come apart, a sound that fills the "
  "room or stays a point. Whether these relations appear depends on timbre, on how bright or noisy sounds are, how they "
  "begin and how much they resemble each other (Bregman, 1990). Composers use this knowledge by ear, piece by piece, so "
  "it stays inside the works. They cannot state, let alone test, how space should follow the sounds.")
P("Existing systems take two routes (Table 1). Some split one sound into spectral parts and let the room fuse or "
  "separate them (Topper et al., 2002; Kim-Boyle, 2008; Normandeau, 2009). Others turn the features of each sound into "
  "its own position (Einbond, 2017; Gatti & Fiorini, 2025). Composers and theorists describe relations between distinct "
  "sounds (Barrett, 2002; Smalley, 2007), but rarely write them as rules. Automatic mixing does compare tracks, yet it "
  "hides its rules and aims only at separation (Perez Gonzalez & Reiss, 2010). Among the works I found, none derives "
  "space from the relation between distinct sounds and then lets the composer follow or contradict it.")
TABLE(["", "Space follows the features of each sound", "Space follows relations between sounds"], [
    ["Analysis decides", "Inside one sound: Topper et al. 2002; Kim-Boyle 2008; Normandeau 2009.\nDescriptors move each "
     "source: Einbond 2017; Gatti & Fiorini 2025.", "Automatic mixing (Perez Gonzalez & Reiss 2010): hidden rules, "
     "separation only.\n**This study**: one explicit rule on relations, agreement or contradiction, every correction logged."],
    ["Composer decides", "Point panning in a DAW; geometric trajectory tools such as the ICST Motion Maps; "
     "Catena & Frisk 2024.", "Relations by ear: Barrett 2002; Smalley 2007; Frisk & Schacher 2025."],
], [2.6, 6.9, 6.9], first_col_bold=True)
CAPTION("Table 1. Where spatial decisions come from in related work.")
P("Perception research sets the limits. For simultaneous sounds, spatial separation is a weak grouping cue: shared "
  "onsets and harmonicity weigh more (Bregman, 1990), and estimates of how many sources sound at once barely change when "
  "the sources are spread in space (Pilaszanovich et al., 2026; Siedenburg et al., 2026). For sounds in succession, "
  "position separates streams from about 8° in the horizontal plane (Middlebrooks & Onsan, 2012). A rule that ties "
  "space to timbre may therefore be heard in some situations and not in others. The listening test is designed to find "
  "out which.")

# ---------------------------------------------------------------- 2
H("2. Question, aims and expectations")
P("**Main question.** To what extent can measured relations between sounds guide where a composer places them in "
  "immersive space?")
bullets([
    "**Q1, audibility.** To what extent can listeners hear whether space follows the relation between two sounds "
    "(agreement), works against it (contradiction) or ignores it? Does this differ between spectral similarity and "
    "rhythmic coincidence?",
    "**Q2, practice.** What does the analysis make me hear that I had not heard, and where is it wrong? Where do I keep, "
    "correct or reverse what the rule proposes?",
    "**Q3, rooms.** How much adjustment does a piece written as relations need when it moves to another ICST room?",
])
P("The study should leave four results: one rule with a sign, defined clearly enough for other composers to use; an "
  "open Reaper tool, documented and left at ICST; a study of six to eight minutes; and an account of where analysis "
  "served composition and where it did not.", before=4)
P("For the listening test I expect the following, and each expectation can fail:")
bullets([
    "**E1.** Listeners who attend to the relation classify agreement, contradiction and control above chance, for both "
    "measures of similarity.",
    "**E2.** Rhythmic coincidence is easier to hear than spectral similarity, because position separates sounds in "
    "succession better than simultaneous sounds.",
    "**E3.** In the whole piece, few listeners mention the relation without being asked: listeners describe the sounds "
    "first and space second (Catena, 2025).",
])
P("If listeners confuse agreement with the control as often as they tell them apart, the relation is not audible even "
  "in its simplest form, and the piece cannot rely on it.")

# ---------------------------------------------------------------- 3
H("3. Approach")
P("The study is practice-led: it aims at new understanding about composing, and the piece is where I gather the "
  "evidence (Candy, 2006; Nelson, 2013). Using analysis while composing is not yet research. It becomes research when "
  "the choices leave traces that others can inspect. I therefore collect three kinds of evidence, one for each "
  "sub-question (Table 2). The listening test matters most here, because it checks from outside what I believe I hear.")
TABLE(["Question", "Evidence", "Who judges", "Analysis"], [
    ["Q1 audibility", "Listening test (Section 7)", "Six to eight ICST colleagues, blind to the version",
     "Proportion correct against chance, per listener and pooled; confusions between versions"],
    ["Q2 practice", "Decision log, diary, versions of key passages (Section 5)", "The composer, with categories fixed in advance",
     "Counts of decisions by reason and material; examples"],
    ["Q3 rooms", "Notes and recordings in two or three rooms (Section 8)", "The composer, plus measurements",
     "Adjustments needed; separation measured at the listening position"],
], [2.6, 4.6, 4.2, 5.0], first_col_bold=True)
CAPTION("Table 2. Questions, evidence and analysis.")
P("A protocol dated 30 November 2026, written before the first sketch, fixes the categories of the log, the versions "
  "and the listening questions; every later change is dated. This matters because I write the rule and also judge it.")

# ---------------------------------------------------------------- 4
H("4. The tool and the rule")
H("4.1 What the tool does", 2)
P("The tool, *Timbre and Space 3*, runs in Reaper. A Lua script exports each track as a dry mono file, a Python program "
  "analyses it 20 times per second, and the script writes the X, Y and Z automation of the ICST AmbiEncoder. The tool "
  "never replaces my automation. It starts from it and adds an offset, only inside the selected time range, and it logs "
  "every run with its settings. The version used in the study will be frozen [[on 14 December 2026]]; any later change is "
  "dated in the protocol.")
P("The tool also has a module that maps the features of each sound onto its own position, for example brightness onto "
  "elevation. The listening test keeps this module off: such mappings have precedents (Table 1) and would mix two "
  "effects.")
H("4.2 Two measures of how alike two sounds are", 2)
P("The rule needs one number for each pair of sounds at each moment. The tool offers two, which correspond to the two "
  "axes of a score.")
P("**Spectral overlap (vertical: colour).** The tool sums each spectrum (windows of 4096 samples) into 24 critical "
  "bands, sets bands more than 60 dB below the strongest to zero, raises each band to the power 0.23 as in Zwicker's "
  "loudness model, and scales the profile to sum to one. The overlap of two profiles is the sum of their band-wise minima, "
  "a histogram intersection (Swain & Ballard, 1991): 1 for identical profiles, 0 when no band is shared. The measure "
  "depends on pitch as well as colour: two triangle waves an octave apart score 0.16.")
P("**Rhythmic coincidence (horizontal: time).** The tool computes the loudness envelope of each sound (K-weighted level "
  "in 5 ms windows, 200 values per second) and the Pearson correlation *r* of two envelopes over the last 0.5 s. It "
  "reports *s* = (*r* + 1)/2. On synthetic strikes, sounds that strike together score 1.00, independent sounds 0.51 "
  "and alternating sounds 0.28. The measure reads timing, not level: a loud and a soft sound that strike together count "
  "as alike. It compares only simultaneous moments, so a canon counts as different.")
H("4.3 One rule, with a sign", 2)
P("The composer sets a sensitivity *S*. Similarity below *S* − 0.25 counts as “many” (the sounds should be heard as "
  "separate), similarity above *S* + 0.25 as “one”, and the tool maps the range in between linearly:")
EQ("g(t) = clip( (s(t) − S + 0.25) / 0.5 , 0, 1 )")
P("The weight of the rule, *r*, runs from −1 to +1 and sets the target link λ* between two sounds:")
EQ("λ* = r · g   if r ≥ 0 (agreement)          λ* = |r| · (1 − g)   if r < 0 (contradiction)")
P("The link λ follows its target with two time constants, one for joining and one for separating, and looks only at "
  "the past. Each sound then moves to a weighted average of base positions: its own counts with weight 1, each other "
  "sound with weight λ/(2 − λ). For two sounds the result is simple: their angular separation is (1 − λ)·*D*, where *D* is their "
  "separation in the base automation. In full agreement, two sounds meet when they become alike; in full contradiction, "
  "they meet when they differ. The weight *r* is itself an automation curve, so the composer writes a score of rules "
  "rather than a score of positions.")
P("With more than two sounds the two signs behave differently. In contradiction every dissimilar pair is linked, so a "
  "group made of two similar pairs tends to collapse towards one place. This asymmetry is one reason why the listening "
  "test uses two sounds (Section 7.4).")

# ---------------------------------------------------------------- 5
H("5. Material, piece and decision log")
P("The material is synthesis: instruments I built in Max (oscillator banks, granular and additive voices, spectral "
  "interpolation between two recorded sounds) and the ICST Serge modular system. Each sound is a dry mono track, and the "
  "synthesis parameters are logged with the audio. Because colour and timing are composed separately, I can check the "
  "analysis against what the sound really is.")
P("The piece is a study of six to eight minutes for the ICST composition studio. It is built on three kinds of passage: "
  "timbre still while space changes; timbre changing while space stays still; and both changing at once, in agreement or "
  "in contradiction.")
P("Each time I apply the rule I record one decision and its reason (Table 3). After each studio session I spend ten "
  "minutes on a diary with three fixed questions: what did I hear that I did not expect; where did the analysis show me "
  "something I had not heard, and where was it wrong; what will I change next time.")
TABLE(["Decision", "Meaning", "Reasons (closed list)"], [
    ["Kept", "The proposal stays as it is", "M1 not audible\nM2 too strong\nM3 the analysis is wrong (the measure "
     "says one thing, the ear another)\nM4 formal choice\nM5 limit of the room or of the playback system\nM6 other, "
     "described"],
    ["Corrected", "Edited by hand, or strength and sensitivity changed and the rule run again", ""],
    ["Reversed", "The sign of the rule changed", ""],
    ["Discarded", "Back to the base automation", ""],
], [2.6, 6.2, 7.6], first_col_bold=True)
CAPTION("Table 3. Categories of the decision log. The tool records time, settings and the offset automatically; I add "
        "the decision, the reason and a short note.")
P("I expect more corrections and reversals in contradiction than in agreement, mostly for reasons M2 and M4. A majority "
  "of M1 would mean the rule is too weak to serve the piece.")

# ---------------------------------------------------------------- 6
H("6. A first test on my own ear")
P("Before composing, I tested whether the relation can be heard with one quality at a time. Four synthetic sounds "
  "attacked together on the notes of a diminished seventh chord; two differed from the other two only in brightness, or "
  "only in noisiness. They played in three hand-written arrangements on eight loudspeakers in a circle: all at one point "
  "(C0); similar sounds on neighbouring loudspeakers (agreement, A); the directions of A with similar sounds 180° apart "
  "(contradiction, X). The design has 48 trials in a secret random order, with decision criteria fixed before listening. "
  "I am the only listener, so the test calibrates my own choices and says nothing about perception in general; its "
  "logic follows small-N designs in psychophysics (Smith & Little, 2018).")
P("After 20 of 48 trials I opened the key for an interim check and read only the totals (Table 4). The arrangement did "
  "not change how the four sounds divided, for either quality. I recognised the relation between space and timbre in 6 "
  "of 7 agreement and contradiction trials for brightness and in 3 of 7 for noisiness. With so few trials no test can "
  "reach significance. The remaining 28 trials are still to be heard.")
TABLE(["Quality", "Arrangement", "One mass", "Similar together", "Neighbours together", "Openness (1–7)", "n"], [
    ["Brightness", "C0", "0", "0", "2", "4.0", "2"], ["", "A", "0", "2", "2", "3.5", "4"], ["", "X", "0", "1", "2", "3.3", "3"],
    ["Noisiness", "C0", "2", "1", "1", "2.0", "4"], ["", "A", "2", "1", "1", "2.8", "4"], ["", "X", "2", "0", "1", "2.3", "3"],
], [2.6, 2.4, 2.0, 2.6, 2.8, 2.4, 1.0], size=9.5)
CAPTION("Table 4. Interim results of the first test (20 of 48 trials, one listener): how the four sounds divided. No "
        "answer fell in the other categories.")
P("Two consequences shaped the listening test. Placing simultaneous sounds seemed to express a relation without "
  "changing the groups, so the test asks about the relation, not about how many sounds listeners hear. And brightness "
  "came through better than noisiness, so the colour miniatures change the shape of the spectrum broadly instead of "
  "adding noise.")

# ---------------------------------------------------------------- 7
H("7. Listening test with ICST colleagues")
H("7.1 What the test asks", 2)
P("The test separates two things that are easy to confuse. *Perceptibility* asks whether listeners can hear the "
  "relation when they know what to listen for. *Salience* asks whether they notice it on their own. Perceptibility comes "
  "first: if experienced listeners cannot hear the relation in its simplest form, nobody will notice it in a piece. A "
  "third question, exploratory, asks whether space from the rule works better musically than space written by hand. "
  "Table 5 shows the session.")
TABLE(["Part", "Question", "Material", "Task", "Time"], [
    ["1", "Salience", "The whole piece, once", "Free notes, then two open questions", "10 min"],
    ["2", "Perceptibility", "4 miniatures × 3 versions × 2 repetitions", "Classify each trial: closer, apart, or no clear relation", "20 min"],
    ["3", "Musical value (exploratory)", "2 passages of the piece, rule against hand", "Preference and reason", "5 min"],
    ["4", "Context", "Conversation", "Recorded only with consent", "8 min"],
], [1.2, 3.3, 4.4, 5.6, 1.9], first_col_bold=True)
CAPTION("Table 5. The session, about 45–50 minutes with welcome and consent. Part 1 comes first, so that the "
        "instructions of Part 2 do not tell listeners what to listen for in the piece.")
H("7.2 Listeners", 2)
P("Six to eight ICST staff and students who have not worked on the piece and who listen to spatial audio professionally "
  "or in their studies. They report normal hearing and come one at a time. Six experienced listeners are few for a "
  "perception study, but common in artistic research with a perceptual check: Wendt et al. (2017) used six listeners to "
  "test a composer's miniatures. The design compensates with repeated trials, so that each listener's data can be read "
  "on its own, as a replication (Smith & Little, 2018).")
H("7.3 Room and playback", 2)
P("The ICST composition studio has 17 loudspeakers in three rings (5 + 8 + 4). I render Ambisonics with the ICST "
  "AmbiEncoder and AmbiDecoder at order [[3]]. The listener sits at the centre, facing the front, with the head free. "
  "All versions of a stimulus use identical audio tracks and differ only in position, so they are equal in loudness at "
  "the source; I check the level at the listening position with a K-weighted meter and play at [[about 70 dB(A)]]. The "
  "sounds stay at ear height and in the frontal half, where localisation is most reliable.")
H("7.4 Stimuli for Part 2", 2)
P("Four miniatures of 30 seconds, each with two sounds: two miniatures for spectral overlap and two for rhythmic "
  "coincidence. Each miniature exists in three versions (Figure 1):")
bullets([
    "**Agreement** (*r* = +1): the two sounds come together as they become alike.",
    "**Contradiction** (*r* = −1): they come together as they become different.",
    "**Control**: the rule runs in agreement, but on the similarity curve shifted in time by half the miniature (15 s, "
    "wrapped around). The movements keep the range, speed and shape of the agreement version, but no longer follow the "
    "sounds.",
])
doc.add_picture(str(HERE / "fig_stimoli.png"), width=Cm(15.5))
doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
CAPTION("Figure 1. One miniature in its three versions: illustrative curves computed with the rule, not measured data. "
        "A: similarity between the two sounds over time; the shaded band is the window between “many” and “one” "
        "(sensitivity 0.55). B: angle between the two sounds, from a base separation of 120°. *r* is the correlation "
        "between similarity and closeness. In this example all three versions move at the same mean speed, about 15° "
        "per second.")
P("**Colour miniatures.** Pitches stay fixed, and attacks are soft and not synchronised, so rhythm does not compete. "
  "In C1 (tonal and dark) sound A is a sustained harmonic tone near 220 Hz with weak upper partials; sound B sits about a "
  "major third higher and moves, by spectral interpolation with a logged parameter, between the spectral envelope of A "
  "and a bright envelope with a formant near 3 kHz. Both stay above 200 Hz, where localisation is reliable. Because "
  "spectral overlap also depends on pitch (Section 4.2), C1 mixes colour and register to some degree. C2 (noisy and "
  "bright) removes this confound: sound A is band-limited noise centred near 2.5 kHz, and the band of sound B moves "
  "between 2.5 kHz and about 300 Hz. Noise has no pitch, so in C2 the overlap changes with colour alone.")
P("**Rhythm miniatures.** Two short percussive sounds of similar colour, at a constant density. The measure reads the "
  "last 0.5 s, so both miniatures use at least four strikes per second. In R1 (tonal, written) the sounds are short "
  "low-pass-gate strikes from the ICST Serge system at two close pitches (for example D4 and F4), about four strikes "
  "per second each; I write the pattern by hand so that it moves three times between striking together, alternating "
  "and independent. In R2 (noisy, a process) two bright noise ticks of about 20 ms repeat at 8.0 and 8.1 strikes per "
  "second. The phase between them drifts by itself, from together to alternating and back, once every 10 s: three "
  "cycles in 30 s, so the miniature ends in its initial state. In the base automation the two sounds sit 120° apart "
  "(−60° and +60°). Joining and separating use the same time constant (0.5 s), so that agreement and contradiction "
  "stay symmetric. Appendix B lists the four miniatures.")
P("**Why these four.** Each measure is tested at two opposite poles, tonal and dark against noisy and bright. If the "
  "relation is heard in both C1 and C2, it does not depend on pitch; if it is heard in both R1 and R2, it does not depend "
  "on whether the rhythm is written or produced by a process. The rhythm miniatures also cover sounds in succession: "
  "when the two sounds alternate, their similarity is low, and in agreement the rule moves them apart, which is the "
  "condition in which position separates auditory streams (Middlebrooks & Onsan, 2012). Colour cannot be tested in "
  "succession, because spectral overlap compares only simultaneous moments.")
P("**Why two sounds.** With two sounds the separation is (1 − λ)·*D* in both signs, so agreement and contradiction move "
  "the sounds by comparable amounts. In a group, contradiction links every dissimilar pair and draws the group together "
  "(Section 4.3), and listeners could identify it by the amount of movement alone. Two sounds give the relation its best "
  "chance: if it is not heard here, it will not be heard in a group; if it is, the piece shows how far it carries. Wendt "
  "et al. (2017) also built their miniatures from two elements.")
P("**Manipulation check.** Before the sessions I compute, for every stimulus, the correlation between similarity and "
  "closeness and the mean angular speed. The correlation should be clearly positive in agreement, clearly negative in "
  "contradiction and between −0.2 and +0.2 in the control; the speed should differ by less than 15 % between versions. "
  "A stimulus that fails is rebuilt, and I report all values.")
H("7.5 Procedure and questions", 2)
P("**Part 1.** The listener hears the whole piece once, without explanation, and writes anything they notice about the "
  "space; if the piece is not finished by then, a finished section of about three minutes takes its place. Afterwards "
  "they answer two questions: *Describe one moment where the space caught your attention. What was "
  "happening?* and *Did the sounds seem to move for a reason? If so, what reason?*")
P("**Part 2.** I explain the task with three practice trials on separate material, with feedback. The listener then "
  "hears two blocks, one for colour and one for rhythm, in counterbalanced order. Each block has 12 trials (2 miniatures "
  "× 3 versions × 2 repetitions) in random order, and the second repetition is mirrored left to right. After each trial, "
  "with one replay allowed, the listener answers one question:")
bullets([
    "Colour block: *When the two sounds resemble each other more, do they come closer, move apart, or is there no clear "
    "relation?*",
    "Rhythm block: *When the two sounds play together, do they come closer, move apart, or is there no clear relation?*",
])
P("Stating the criterion is deliberate. Part 2 measures perceptibility, and an explicit criterion keeps all listeners on "
  "one task; they still do not know which version they hear.")
P("**Part 3.** Two passages of the piece, each in two versions that start from the same base: space from the rule, and "
  "space I wrote by hand before looking at the analysis. For each pair: *Which version works better musically? Why, in a "
  "few words?* The order within pairs is balanced across listeners.")
P("**Part 4.** I explain the versions and ask whether anything from Parts 1–3 now makes more sense, or less, and whether "
  "anything in the space was disturbing or confusing. Appendix A gives the listening sheet.")
H("7.6 Analysis and decision criteria", 2)
P("I fix these criteria before the first session.")
bullets([
    "**Primary measure:** proportion of correct classifications, with chance at 1/3. With 12 trials per listener and "
    "measure, 8 correct answers are needed for *p* < 0.05 (exact binomial test, one-sided). A measure counts as audible "
    "if at least half of the listeners reach this score; with six listeners, the probability that three or more reach it "
    "by chance is below 0.001.",
    "**Pooled accuracy** per measure, with an exact binomial test (with six listeners, 32 of 72 correct gives *p* < 0.05). "
    "I treat it as descriptive, because trials from one listener are not independent.",
    "**Confusions** between versions. The sign is heard if agreement and contradiction are rarely confused with each "
    "other; the relation is weak if both are often classified as “no clear relation”.",
    "**Consistency:** the share of identical answers on the two repetitions of a stimulus.",
    "**Part 1:** the share of listeners who mention a link between the sounds and their movement without being asked; "
    "free text coded by theme (spatial, extra-spatial, emotional), after Catena (2025).",
    "**Part 3:** counts and reasons, reported as exploratory.",
])
P("Power is modest for a single listener: if a listener's true accuracy were 60 %, 12 trials would detect it with a "
  "probability of 0.44. The pooled measure is far more sensitive (0.86 at a true accuracy of 50 %). I therefore report "
  "both, and read individual results as estimates rather than verdicts.")
H("7.7 Pilot", 2)
P("One or two listeners run the full session in December, before ZHdK closes. The pilot checks the instructions, the "
  "duration, and that accuracy is neither at floor nor at ceiling. If the task is too easy, I reduce the base separation "
  "(for example from 120° to 60°) or the strength of the rule; if it is too hard, I widen the similarity changes. I do "
  "not analyse the pilot data.")
H("7.8 Designs I considered", 2)
P("Table 6 lists the alternatives and why I did not choose them for the main test. Several remain in the session in a "
  "smaller role.")
TABLE(["Design", "Precedent", "Why not as the main test"], [
    ["The piece with and without the descriptor automation", "Suggested at ICST",
     "One version moves and the other does not: listeners would hear movement, not the relation."],
    ["The same movements assigned to the wrong sounds", "My earlier plan",
     "When sounds form similar pairs, swapping them creates a contradiction rather than no relation."],
    ["Two full versions of the piece", "Cadman (2025)",
     "Ecological, but long and dependent on memory; the second version is the composer's own construction. Kept "
     "in small form as Part 3."],
    ["Paired comparison of two versions", "Common in audio evaluation",
     "More sensitive, but cannot test the sign and doubles listening time."],
    ["Open questions only", "Sharma et al. (2014); Catena (2025)",
     "Rich, but cannot show whether the relation was heard. Kept for Parts 1 and 4."],
    ["Counting distinct sounds", "My protocol of 30 November",
     "The first test suggests that the arrangement does not change how simultaneous sounds group."],
    ["Odd one out among three stimuli", "Wendt et al. (2017)",
     "Shows that versions differ, not that listeners hear the relation."],
], [4.8, 3.6, 8.0], first_col_bold=True)
CAPTION("Table 6. Alternative designs.")

# ---------------------------------------------------------------- 8
H("8. Rooms")
P("In January I plan to play the piece in the Ambisonics dome of [[the ICST lab]] and, if available, on the "
  "256-loudspeaker wave field synthesis system. In each room I first play the scene unchanged. I may then adjust only the "
  "global controls of the rule (sensitivity, strength) and the decoding, and I log every adjustment. If global "
  "adjustments are enough, the relations hold; if passages must be rewritten, the room acts as a co-author. Because the "
  "room changes fusion itself (Siedenburg et al., 2026), I also record each room at the listening position and measure "
  "the overlap of the pairs and their separation again. This part rests on my listening and on measurements, not on a "
  "test with listeners.")

# ---------------------------------------------------------------- 9
H("9. Ethics and data")
P("Participation is voluntary, with written consent, the right to withdraw at any time and anonymous codes (P1, P2, …). "
  "The conversation is recorded only with consent and transcribed without names. Data stay on [[ZHdK storage]] and in a "
  "private repository. I would like to know which ZHdK procedure applies: [[ethics review or institute consent form]]. "
  "After publication I plan to share the stimuli, the sheet and the anonymised answers.")

# ---------------------------------------------------------------- 10
H("10. Timeline")
TABLE(["When", "What"], [
    ["11–23 December", "Freeze the tool; build the four miniatures and a script for the control version; pilot with one "
     "or two listeners; finish the first test (28 trials)"],
    ["24 December – 3 January", "ZHdK closed: transcribe log and diary, draft the results of the first test"],
    ["4–15 January", "Compose the piece; prepare the two passages for Part 3; final stimuli and listening sheet"],
    ["18–22 January", "Listening sessions with six to eight colleagues"],
    ["January, [[dates to book]]", "Sessions in the dome and on the wave field synthesis system"],
    ["25–29 January", "Analysis, presentation at ICST, documentation of the tool"],
    ["February – May 2027", "Paper, target *Organised Sound*"],
], [4.4, 12.0], first_col_bold=True)
CAPTION("Table 7. Timeline.")

# ---------------------------------------------------------------- 11
H("11. Limits")
P("One piece by one composer documents a practice, not a general law. Listeners are experienced and sit at the centre; "
  "the relations may change elsewhere in the room. The miniatures simplify the group situation of the piece, and with two miniatures per measure a difference between the measures may come from the particular sounds rather than from the measure itself. The "
  "descriptors were validated on isolated instrumental notes, not on electronic textures. I write both the rule version "
  "and the hand version, so Part 3 stays exploratory. Part 2 measures what attentive listeners can hear, not what an "
  "audience notices in a concert, and Part 1 answers that only in part.")

# ---------------------------------------------------------------- 12
H("12. Questions for you")
bullets([
    "Is the time-shifted control a fair “no relation” condition, or would you build it differently?",
    "Is classification with three answers the right task, or would a paired comparison serve better?",
    "Are six to eight experienced listeners with 24 trials each enough? Should I add listeners without experience in "
    "spatial audio?",
    "Would you keep the per-listener criterion, or analyse the answers with a mixed-effects model?",
    "Is it acceptable to state the criterion and to give feedback in the practice trials?",
    "Are 30-second stimuli with one replay a reasonable choice?",
    "Do two pairs for each measure, at opposite poles, say enough about which sounds carry the relation?",
    "How would you check level and loudness at the listening position?",
    "Which ZHdK ethics or consent procedure applies?",
    "Is there ICST work on comparable tests that I should build on?",
], style="List Number")

# ---------------------------------------------------------------- references
H("References")
REFS = [
    "Barrett, N. (2002). Spatio-musical composition strategies. *Organised Sound*, 7(3), 313–323.",
    "Bregman, A. S. (1990). *Auditory Scene Analysis: The Perceptual Organization of Sound*. MIT Press.",
    "Cadman, R. (2025). *Spatial Musicality: A practice-led investigation into the application of spatial parameters in "
    "music composition* (PhD thesis). University of Derby. doi:10.48773/qx85y",
    "Candy, L. (2006). *Practice Based Research: A Guide* (CCS Report). Creativity and Cognition Studios, University of "
    "Technology Sydney.",
    "Catena, S. (2025). The Intention and Reception of spatialisation: analysis, findings and discussion. In "
    "*Proceedings of the Electroacoustic Music Studies Network Conference (EMS25)*, Paris. zenodo.org/records/18898494",
    "Catena, S., & Frisk, H. (2024). A Speaker Agnostic Approach to Spatialisation in Electroacoustic Music. In "
    "*Proceedings of the Sound and Music Computing Conference (SMC 2024)*.",
    "Einbond, A. (2017). Mapping the Klangdom Live: Cartographies for Piano with Two Performers and Electronics. "
    "*Computer Music Journal*, 41(1), 61–75.",
    "Frisk, H., & Schacher, J. C. (2025). Experience of Space in Sound: Perceptions, Concepts and Methods. *Organised "
    "Sound*. doi:10.1017/S1355771825100678",
    "Gatti, A., & Fiorini, M. (2025). Spatial Awareness and Influence for Co-Creative Agents: Introducing Automated "
    "Corpus Spatialization in Somax2. In *Proceedings of the Sound and Music Computing Conference (SMC 2025)*, Graz.",
    "Kim-Boyle, D. (2008). Spectral Spatialization: An Overview. In *Proceedings of the International Computer Music "
    "Conference (ICMC 2008)*, Belfast.",
    "Middlebrooks, J. C., & Onsan, Z. A. (2012). Stream Segregation with High Spatial Acuity. *Journal of the Acoustical "
    "Society of America*, 132(6), 3896–3911.",
    "Nelson, R. (2013). *Practice as Research in the Arts: Principles, Protocols, Pedagogies, Resistances*. Palgrave "
    "Macmillan.",
    "Normandeau, R. (2009). Timbre Spatialisation: The medium is the space. *Organised Sound*, 14(3), 277–285.",
    "Perez Gonzalez, E., & Reiss, J. D. (2010). A Real-Time Semiautonomous Audio Panning System for Music Mixing. "
    "*EURASIP Journal on Advances in Signal Processing*, 2010, 436895.",
    "Pilaszanovich, J., Schulz, M., Lange, L., Dörmann, N., Stephan, I., Olthoff, C., & Schönwiesner, M. (2026). Auditory "
    "Numerosity Judgement Is Driven by Non-Spatial Factors Across Azimuth, Elevation, and Distance. *Trends in Hearing*, "
    "30. doi:10.1177/23312165261474325",
    "Sharma, G. K., Zotter, F., & Frank, M. (2014). Orchestrating Wall Reflections in Space by Icosahedral Loudspeaker: "
    "Findings from First Artistic Research Exploration. In *Proceedings of ICMC|SMC 2014*, Athens, 830–835.",
    "Siedenburg, K., Hake, R., Jacobsen, S., & Bürgel, M. (2026). Auditory Scene Analysis in Music: A Synthetic Review. "
    "*Attention, Perception, & Psychophysics*, 88(6), 171.",
    "Smalley, D. (2007). Space-form and the acousmatic image. *Organised Sound*, 12(1), 35–58.",
    "Smith, P. L., & Little, D. R. (2018). Small Is Beautiful: In Defense of the Small-N Design. *Psychonomic Bulletin & "
    "Review*, 25(6), 2083–2101.",
    "Swain, M. J., & Ballard, D. H. (1991). Color Indexing. *International Journal of Computer Vision*, 7(1), 11–32.",
    "Topper, D., Burtner, M., & Serafin, S. (2002). Spatio-Operational Spectral (S.O.S.) Synthesis. In *Proceedings of "
    "the 5th International Conference on Digital Audio Effects (DAFx-02)*, Hamburg.",
    "Weale, R. (2006). Discovering How Accessible Electroacoustic Music Can Be: The Intention/Reception Project. "
    "*Organised Sound*, 11(2), 189–200.",
    "Wendt, F., Sharma, G. K., Frank, M., Zotter, F., & Höldrich, R. (2017). Perception of Spatial Sound Phenomena "
    "Created by the Icosahedral Loudspeaker. *Computer Music Journal*, 41(1), 76–88.",
]
for ref in REFS:
    par = P(ref, size=9.5, after=3)
    par.paragraph_format.left_indent = Cm(0.6)
    par.paragraph_format.first_line_indent = Cm(-0.6)

# ---------------------------------------------------------------- appendix A
doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
H("Appendix A. Listening sheet")
P("Code: P___      Date: ________      Seat: centre", size=10.5)
P("**About you** (tick one per line)", size=10.5, after=2)
P("Spatial audio:  ☐ I work with it    ☐ some experience    ☐ none", size=10.5, after=0)
P("Electroacoustic music:  ☐ I compose or perform it    ☐ I listen to it    ☐ rarely", size=10.5)
H("Part 1. The whole piece (about 7 minutes, played once)", 3)
P("While you listen, write down anything you notice about the space: where sounds are, how they move, when something "
  "changes. Words, arrows or sketches are all fine.", size=10.5)
P("After the piece: (1) Describe one moment where the space caught your attention. What was happening? (2) Did the "
  "sounds seem to move for a reason? If so, what reason?", size=10.5)
H("Part 2. Miniatures (30 seconds each)", 3)
P("Answer after each trial. You may ask to hear a trial once more. Colour block: *When the two sounds resemble each other "
  "more, do they come closer, move apart, or is there no clear relation?* Rhythm block: *When the two sounds play "
  "together, do they come closer, move apart, or is there no clear relation?*", size=10.5)
TABLE(["Trial", "Closer", "Apart", "No clear relation"], [[f"{i}", "☐", "☐", "☐"] for i in range(1, 13)],
      [2.0, 3.0, 3.0, 3.6], size=9.5)
CAPTION("One table per block; the practice trials are not scored.")
H("Part 3. Two pairs from the piece", 3)
TABLE(["Pair", "Which version works better musically?", "Why, in a few words?"],
      [["1", "A  ·  B  ·  no difference", ""], ["2", "A  ·  B  ·  no difference", ""]], [1.6, 6.4, 8.4], size=9.5)
H("Part 4. Conversation (recorded only with your consent)", 3)
P("Now that you know what changes between the versions, does anything from Parts 1–3 make more sense, or less? Was "
  "anything in the space disturbing or confusing?", size=10.5)

# ---------------------------------------------------------------- appendix B
H("Appendix B. The four miniatures")
TABLE(["Miniature", "Measure", "What changes", "What stays fixed"], [
    ["C1", "Spectral overlap", "Tonal and dark. A: sustained harmonic tone near 220 Hz, weak upper partials. B: about a "
     "major third higher, moves between the spectral envelope of A and a bright envelope (formant near 3 kHz), three "
     "times in 30 s, at irregular intervals", "Pitches, soft attacks, no shared rhythm, loudness"],
    ["C2", "Spectral overlap", "Noisy and bright. A: noise band centred near 2.5 kHz. B: noise band moving between 2.5 kHz "
     "and about 300 Hz, three times in 30 s, at irregular intervals",
     "No pitch (controls the pitch dependence of C1), soft attacks, no shared rhythm, loudness"],
    ["R1", "Rhythmic coincidence", "Tonal, written. Two low-pass-gate strikes (ICST Serge) at close pitches, about four "
     "per second; the written pattern moves three times between striking together, alternating and independent",
     "Colour (similar), pitches, density of strikes"],
    ["R2", "Rhythmic coincidence", "Noisy, a process. Two bright noise ticks (about 20 ms) at 8.0 and 8.1 per second; the "
     "phase drifts from together to alternating and back every 10 s, three cycles in 30 s",
     "Colour (similar), density of strikes"],
], [2.2, 3.2, 6.6, 4.4], first_col_bold=True)
CAPTION("Table B1. Each miniature exists in three versions (agreement, contradiction, control); base positions −60° and "
        "+60° at ear height; joining and separating time 0.5 s; sensitivity set so that the similarity crosses the "
        "whole window. Each miniature begins and ends in the same state, so the 15 s shift of the control leaves no jump.")

doc.save(OUT)
print("saved", OUT)
