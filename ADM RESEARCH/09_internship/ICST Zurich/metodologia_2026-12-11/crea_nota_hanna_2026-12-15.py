"""Short note for Hanna Järveläinen (ICST, auditory perception): the research and the listening study in 4-5 pages.
15 December 2026: version of 14 December updated with temporal proximity (tool v3f), non-periodic rhythm miniatures
(../studio_dati/ascolto/miniature_ritmo_2026-12-15/), a paired comparison in Part 2 and a grouping question.
The full design of 13 December (crea_documento.py) is not yet aligned.
Build: "<root>/.venv/bin/python" crea_nota_hanna_2026-12-15.py  ->  Note_for_Hanna_timbre_space_listening_2026-12-15.docx
Markup in the text: **bold**, *italic*, [[to confirm]] (yellow highlight)."""
import re
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_COLOR_INDEX
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

HERE = Path(__file__).parent
OUT = HERE / "Note_for_Hanna_timbre_space_listening_2026-12-15.docx"
FIG_RHYTHM = HERE.parent / "studio_dati" / "ascolto" / "miniature_ritmo_2026-12-15" / "fig_miniature_ritmo.png"
INK = RGBColor(0x1F, 0x2A, 0x44)
MID = RGBColor(0x5A, 0x64, 0x78)
FONT = "Calibri"

doc = Document()
sec = doc.sections[0]
sec.page_height, sec.page_width = Cm(29.7), Cm(21.0)
for side in ("left_margin", "right_margin"):
    setattr(sec, side, Cm(2.1))
sec.top_margin, sec.bottom_margin = Cm(2.0), Cm(2.0)

st = doc.styles
st["Normal"].font.name = FONT
st["Normal"].font.size = Pt(11)
st["Normal"]._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
st["Normal"].paragraph_format.space_after = Pt(6)
st["Normal"].paragraph_format.line_spacing = 1.1
for name, size, before, after in (("Title", 20, 0, 4), ("Heading 1", 14, 14, 5), ("Heading 2", 11.5, 10, 3)):
    s = st[name]
    s.font.name, s.font.size, s.font.bold, s.font.color.rgb = FONT, Pt(size), True, INK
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


def runs(par, text, size=None, color=None):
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
        if size:
            r.font.size = Pt(size)
        if color:
            r.font.color.rgb = color
    return par


def P(text, style=None, size=None, color=None, after=None, before=None, align=None):
    par = doc.add_paragraph(style=style)
    runs(par, text, size, color)
    if after is not None:
        par.paragraph_format.space_after = Pt(after)
    if before is not None:
        par.paragraph_format.space_before = Pt(before)
    if align:
        par.alignment = align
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
    r.font.name, r.font.size = "Cambria Math", Pt(11)
    par.paragraph_format.space_before, par.paragraph_format.space_after = Pt(2), Pt(6)


def shade(cell, hex_fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), hex_fill)
    tcPr.append(shd)


def cell_margins(table, top=50, bottom=50, left=90, right=90):
    mar = OxmlElement("w:tblCellMar")
    for k, v in (("top", top), ("left", left), ("bottom", bottom), ("right", right)):
        e = OxmlElement(f"w:{k}"); e.set(qn("w:w"), str(v)); e.set(qn("w:type"), "dxa"); mar.append(e)
    table._tbl.tblPr.append(mar)


def TABLE(header, rows, widths_cm, size=9.5, first_col_bold=False):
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
            for j, ptxt in enumerate(val.split("\n")):
                par = cells[i].paragraphs[0] if j == 0 else cells[i].add_paragraph()
                bold = first_col_bold and i == 0 and ptxt and "[[" not in ptxt
                runs(par, f"**{ptxt}**" if bold else ptxt, size=size)
                par.paragraph_format.space_after = Pt(1)
    for row in t.rows:
        for i, w in enumerate(widths_cm):
            row.cells[i].width = Cm(w)
        trp = row._tr.get_or_add_trPr()
        cs = OxmlElement("w:cantSplit"); cs.set(qn("w:val"), "true"); trp.append(cs)
        for c in row.cells:
            for par in c.paragraphs:
                par.paragraph_format.keep_with_next = True
    th = OxmlElement("w:tblHeader"); th.set(qn("w:val"), "true"); t.rows[0]._tr.get_or_add_trPr().append(th)
    return t


def CAPTION(text):
    P(text, size=9.5, color=MID, after=10, before=3)


def box(lines):
    t = doc.add_table(rows=1, cols=1)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    cell_margins(t, 110, 110, 150, 150)
    c = t.rows[0].cells[0]
    c.width = Cm(16.4)
    shade(c, "EEF1F6")
    c.text = ""
    for j, ln in enumerate(lines):
        par = c.paragraphs[0] if j == 0 else c.add_paragraph()
        runs(par, ln, size=10.5)
        par.paragraph_format.space_after = Pt(4)
    doc.add_paragraph().paragraph_format.space_after = Pt(0)


def footer(section):
    par = section.footer.paragraphs[0]
    par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = par.add_run("Marra · Note for Hanna Järveläinen · draft of 15 December 2026 · page ")
    r.font.size, r.font.color.rgb = Pt(8.5), MID
    r2 = par.add_run()
    for kind, txt in (("begin", None), (None, "PAGE"), ("end", None)):
        if kind:
            f = OxmlElement("w:fldChar"); f.set(qn("w:fldCharType"), kind); r2._r.append(f)
        else:
            it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = txt; r2._r.append(it)
    r2.font.size, r2.font.color.rgb = Pt(8.5), MID


footer(sec)

# ---------------------------------------------------------------- title
P("Can listeners hear space follow timbre?", style="Title", after=2)
P("My research at ICST and the listening study I plan for January", size=13, color=MID, after=8)
P("**Lorenzo Marra**, PhD candidate, Conservatorio di Vicenza; visiting researcher at ICST until 29 January 2027", size=10, color=MID, after=0)
P("Note for Hanna Järveläinen, 15 December 2026. Yellow marks details I have not fixed yet.", size=10, color=MID,
  after=10)

box([
    "**In brief.** I am composing a study for loudspeakers with a tool that measures how alike two sounds are and "
    "moves them closer together or further apart. Before I build a piece on this link between timbre and space, I need "
    "to know whether listeners can hear it.",
    "In January I would like to test this with six to eight ICST colleagues. They hear 30-second miniatures with two "
    "sounds, each in three versions that move by comparable amounts but relate differently to the sounds, and for "
    "each pair of versions they say which one follows a stated relation. Your suggestion of comparing the piece with and without the analysis stays in the session in a "
    "smaller form.",
    "Section 6 lists six questions on which I would value your advice, ideally before a pilot in the week of "
    "21 December.",
])

# ---------------------------------------------------------------- 1
H("1. What I want to find out")
P("Take two sustained tones a major third apart. One stays dark; the other slowly brightens until it sounds like a "
  "different instrument. A composer who writes for loudspeakers around the listener must decide whether these two "
  "tones should meet or part as their colours diverge. Today that decision is made by ear and then drawn by hand as "
  "coordinates; the software does not know what the sounds are.")
P("My research asks to what extent measured relations between sounds can guide such decisions. Spectral composers "
  "turned sound analysis into a way of writing harmony and orchestration; I want to find out whether analysis can "
  "also become a way of writing space. The study is practice-led. Most of the evidence comes from composing a piece "
  "of six to eight minutes with the tool and logging each time I keep, correct or reverse what it proposes, and why. "
  "Two questions follow, and the second serves the first:")
bullets([
    "**Compositional (main).** What does the analysis let me hear that I had missed, and where does it mislead me?",
    "**Perceptual.** Can listeners hear whether space follows the relation between two sounds, works against it, or "
    "ignores it? A relation that nobody can hear is not material a composer can use.",
])
P("The listening test answers the perceptual question, and it comes first in time: its results tell me on which "
  "materials the rule deserves a place in the piece.")

# ---------------------------------------------------------------- 2
H("2. What the tool does")
P("The tool runs in Reaper with the ICST AmbiEncoder. Twenty times per second it compares each pair of tracks and "
  "returns a number between 0 and 1 for how alike they are. It offers two measures of similarity:")
bullets([
    "**Spectral overlap.** Each spectrum (windows of 4096 samples) is summed into 24 critical bands; bands more than "
    "60 dB below the strongest are set to zero, and the rest are compressed with the exponent 0.23 of Zwicker's "
    "loudness model and scaled to sum to one; the overlap is the sum of the band-wise minima. Because the "
    "bands follow frequency, the measure also depends on pitch.",
    "**Temporal proximity.** How close in time the events of the two sounds fall. The tool finds the attacks and "
    "entries of each sound; every event of the last 1.5 s looks for the nearest event of the other sound. A distance "
    "up to 35 ms scores 1; beyond that the score falls linearly and reaches 0 halfway between two events (half the "
    "median interval, never beyond 1 s), so a delay counts in relation to the pace of the music. The measure is the "
    "mean of the scores. Sounds that strike together score 1.00, alternating sounds 0.00, independent sounds "
    "0.36–0.57 depending on density. It needs no regular pulse.",
])
P("One rule turns similarity into distance. I set its weight *r* between −1 and +1. In **agreement** (*r* > 0) two "
  "sounds come together as they become alike; in **contradiction** (*r* < 0) they come together as they become "
  "different. For two sounds the angle between them is")
EQ("θ(t) = (1 − λ(t)) · D")
P("where *D* is their separation in my own automation. The link λ, between 0 and 1, rises with similarity in "
  "agreement and with difference in contradiction, with a time constant of 0.5 s. The rule never writes positions from scratch: it offsets my automation, only in the time "
  "range I select, and it logs every run. The version used for the study will be frozen [[this week]] and any later "
  "change dated. Figure 1 shows the rule at work on one miniature.")
doc.add_picture(str(HERE / "fig_stimoli_2026-12-15.png"), width=Cm(12.0))
doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
CAPTION("Figure 1. One miniature in its three versions (illustrative curves computed with the rule, not measured "
        "data). A: similarity between the two sounds; the shaded band is the range in which the rule responds. "
        "B: angle between the two sounds, from a base separation of 120°. *r* is the correlation between similarity "
        "and closeness. All three versions move at about 15° per second on average.")

# ---------------------------------------------------------------- 3
H("3. A first test on my own ear")
P("In early December I listened alone to 20 of 48 planned trials. Four synthetic tones began together; two "
  "pairs differed only in brightness or only in noisiness. I arranged them by hand on eight loudspeakers: similar "
  "sounds close together (agreement), similar sounds opposite (contradiction), or all at one point. The arrangement "
  "did not change how many sounds or groups I heard. I did recognise the relation between space and timbre in 6 of 7 "
  "agreement and contradiction trials for brightness, but only in 3 of 7 for noisiness.")
P("One listener and 20 trials prove nothing about perception, but the test shaped this study: listeners are asked "
  "about the relation rather than about how many sounds they hear, and the colour miniatures change the shape of the "
  "spectrum broadly instead of adding noise.")

# ---------------------------------------------------------------- 4
H("4. Your suggestion: the piece with and without the analysis")
P("I would like to keep the aim of your suggestion and change the comparison. If one version moves and the other "
  "stays still, listeners will hear that something moves, and I cannot tell whether the link with timbre plays any "
  "part. Cadman (2025) compared a spatially composed version of a piece with a balanced mix: that design shows "
  "whether composed space matters, not whether listeners hear its link with the sounds. In the main test, therefore, "
  "all versions move by comparable amounts and only the link changes:")
bullets([
    "**Agreement** (*r* = +1): the two sounds come together as they become alike.",
    "**Contradiction** (*r* = −1): they come together as they become different.",
    "**Control**: the rule runs in agreement, but on the similarity curve shifted by half the miniature (15 s, wrapped "
    "around). The movement keeps the range, speed and shape of the agreement version and no longer follows the sounds.",
])
P("The shift works only if the miniature is not periodic. My first rhythm miniatures repeated a 10 s cycle, so a 15 s "
  "shift put the control half a cycle off: it correlated with the similarity at −0.65 and −0.57 and behaved like half "
  "a contradiction. The rhythm miniatures are therefore now built from states of irregular length (Table 2).")
P("The control works like the Noise condition in your vibrotactile study with Eric Larrieux (Järveläinen & "
  "Larrieux, 2023): that signal followed the amplitude of the cello without matching its content, and here the "
  "movement keeps its character without matching the sounds. Before the "
  "sessions I check every stimulus. The correlation between similarity and closeness must be clearly positive in "
  "agreement, clearly negative in contradiction and between −0.2 and +0.2 in the control; mean angular speed must "
  "differ by less than 15 % between versions; and the mean opening of agreement and contradiction must differ by "
  "less than 10°, so that contradiction cannot be recognised by being more open overall. A stimulus that fails is "
  "rebuilt. Both rhythm miniatures pass (Figure 2).")
P("Your comparison stays in the session as Part 3: two passages of the piece, with space from the rule against space "
  "I wrote by hand before looking at the analysis. Both versions start from one base and both move, so listeners "
  "judge two ways of moving rather than movement against stillness.")

# ---------------------------------------------------------------- 5
H("5. The listening session")
P("The session separates two things that are easy to confuse. *Perceptibility* asks whether listeners can hear the "
  "relation when they know what to listen for; *salience* asks whether they notice it on their own. If experienced "
  "listeners cannot hear the relation in its simplest form, nobody will notice it in a piece, so perceptibility is "
  "the primary measure (Table 1).")
TABLE(["Part", "Question", "Material", "Task", "Min."], [
    ["1", "Salience: is the relation noticed without a hint?", "The whole piece once (or a finished section of "
     "about 3 min)", "Free notes on the space, then two open questions", "10"],
    ["2", "Perceptibility: can it be heard when listeners know what to listen for?", "Pairs of versions: 2 miniatures "
     "× 3 pairs × 2 orders = 12 pairs per block, a colour block and a rhythm block", "Choose the version of the pair "
     "that follows the stated relation", "26"],
    ["2b", "Grouping (exploratory)", "Agreement and contradiction of R1 and R2, once each", "While the sounds "
     "alternate: one line or two? (scale 1–7)", "3"],
    ["3", "Musical value (exploratory)", "2 passages of the piece, rule against hand", "Preference and reason", "5"],
    ["4", "Context", "Conversation after I reveal the versions", "Recorded only with consent", "8"],
], [1.1, 4.4, 4.8, 4.8, 1.3], first_col_bold=True)
CAPTION("Table 1. One session, about 55–60 minutes with welcome and consent. Part 1 comes first so that the "
        "instructions of Part 2 do not tell listeners what to listen for in the piece.")

H("Stimuli", 2)
P("Each measure is tested at two opposite poles, tonal and dark against noisy and bright (Table 2). If the relation "
  "is heard in C1 and in C2, it does not depend on pitch; if it is heard in R1 and in R2, it does not depend on whether "
  "the rhythm is written or produced by a process. When the rhythm miniatures alternate, the rule in agreement moves "
  "the sounds apart, so the test also covers sounds in succession, where position separates auditory streams best. "
  "C1 is the pair of tones from the opening of this note.")
TABLE(["", "Measure", "The two sounds"], [
    ["C1", "Spectral overlap", "A sustained harmonic tone near 220 Hz with weak upper partials, against a tone a major "
     "third higher that moves between the spectral envelope of A and a bright envelope with a formant near 3 kHz. "
     "Pitches fixed, soft attacks, no shared rhythm."],
    ["C2", "Spectral overlap", "A noise band centred near 2.5 kHz, against a band that moves between 2.5 kHz and about "
     "300 Hz. No pitch, so the overlap changes with colour alone."],
    ["R1", "Temporal proximity", "Two short low-pass-gate strikes from the ICST Serge system at close pitches "
     "(D4 and F4), about four per second. A written pattern of seven states of irregular length (3.5–6 s): together, "
     "alternating, independent, together, alternating, independent, together."],
    ["R2", "Temporal proximity", "Two noise ticks of about 20 ms, five per second, in two different bands (2.5 and "
     "6 kHz), so that two synchronous ticks remain two sounds rather than one phantom image. The phase of one tick "
     "moves in irregular steps, with slides of about 1 s: together 3.2 s, antiphase 4.9 s, together 3.1 s, antiphase "
     "5.9 s, a third of the interval 3.7 s, together 4.6 s. Antiphase lasts longer because the 35 ms margin makes "
     "‘together’ wider than ‘alternating’."],
], [1.1, 3.3, 12.0], first_col_bold=True)
CAPTION("Table 2. The four miniatures. Each lasts 30 s, ends in its initial state, and starts from base positions at "
        "−60° and +60°, at ear height and in the frontal half. Every state of the rhythm miniatures lasts at least "
        "3 s, because the measure follows a change with a delay of about one second.")
doc.add_picture(str(FIG_RHYTHM), width=Cm(13.5))
doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
CAPTION("Figure 2. The two rhythm miniatures, measured on the audio with the tool. For each: temporal proximity "
        "(the shaded band is the range in which the rule responds) and the angle between the two sounds in the three "
        "versions. R1 uses a synthetic preview of the Serge strikes; R2 is the final audio.")

H("Listeners, playback and task", 2)
P("Six to eight ICST staff and students who work with spatial audio and have not heard the piece come one at a time. Some may know my hypothesis from my presentation at the institute in November; I note this for each listener. "
  "They sit at the centre of the composition studio (17 loudspeakers in three rings), facing the front with the head "
  "free. I decode Ambisonics at order [[3]] and play at [[about 70 dB(A)]] at the listening position; all versions of a "
  "miniature use identical audio tracks and differ only in position. Three practice trials on separate material, "
  "with feedback, come first. The colour and rhythm blocks follow in counterbalanced order, with trials in random "
  "order and the second order of each pair mirrored left to right. Each trial is a pair of versions of one miniature, "
  "A then B, with one replay allowed. There are three kinds of pair: agreement against control, contradiction "
  "against control, agreement against contradiction. The listener answers one question that states the criterion:")
bullets([
    "*Colour block: In which version do the two sounds come closer (or: move apart) when they resemble each other more?*",
    "*Rhythm block: In which version do the two sounds come closer (or: move apart) when they play together?*",
])
P("The question asks *come closer* for agreement–control and agreement–contradiction pairs, where agreement is the "
  "correct answer, and *move apart* for contradiction–control pairs, where contradiction is correct. Listeners do not "
  "know which kind of pair they hear. A paired comparison has no “no relation” answer, which in a single "
  "classification attracts false alarms and response bias, and it is more sensitive for the same listening time.")
P("**Grouping (Part 2b, exploratory).** After the rhythm block the listener hears agreement and contradiction of R1 "
  "and R2 once more and rates, for the moments when the sounds alternate, whether they hear one line or two "
  "(1–7). In agreement the alternating sounds are apart, in contradiction they meet: if the ratings differ, space "
  "changes grouping, which my first test did not show for simultaneous sounds.")
P("The task assumes that listeners hear the measured similarity as similarity. If they do not, a wrong answer could "
  "come from the measure rather than from spatial hearing. I chose miniatures with large, obvious changes for this "
  "reason, and in the pilot I add a check: the listener hears each miniature without movement and marks when the two "
  "sounds seem most alike (colour) or play together (rhythm). If the marks do not follow the measure, I rebuild the "
  "miniature.")

H("What earlier studies taught me", 2)
P("Wendt et al. (2017) tested a composer's 30-second miniatures with six expert listeners and a control triad. Their "
  "odd-one-out task showed that the miniatures differed, not what listeners heard in them, so I ask a question with a "
  "stated criterion. Catena (2025) played whole pieces with free notes first and found that listeners describe the "
  "sounds before the space; Part 1 follows that procedure. In Marentakis et al. (2016), listeners detecting spatial "
  "displacement in a four-voice piece reported changes that had not occurred in 10–40 % of catch trials, and musical "
  "training made no difference. False alarms of that size are why the control matters and why I analyse confusions, "
  "not only correct answers. Danieli et al. (2021) describe their main result for listeners acquainted with spatial "
  "music, so I recruit by spatial experience rather than musicianship, and I record that experience.")

# ---------------------------------------------------------------- 6 (analysis folded into 5? keep separate short)
H("How I plan to read the answers (criteria fixed before the first session)", 2)
bullets([
    "Chance is 1/2. With 12 pairs per listener and measure, 10 correct answers give *p* = 0.019 (exact binomial, "
    "one-sided). A measure counts as audible if at least half of the listeners reach this score; with six listeners, "
    "three or more would reach it by chance with *p* < 0.001.",
    "Pooled accuracy per measure is descriptive (with six listeners, 44 of 72 correct gives *p* = 0.04), because trials "
    "from one listener are not independent.",
    "The sign is read on the agreement–contradiction pairs (4 per listener and measure; pooled over six listeners, "
    "17 of 24 gives *p* = 0.03). Choices of the control in the other pairs estimate how often listeners hear a "
    "relation that is not there.",
    "Part 1 counts the listeners who link sounds and movement without being asked; Parts 2b and 3 are reported as "
    "exploratory.",
])
P("A single listener's test has modest power: at a true accuracy of 75 %, 12 pairs detect it with a probability of "
  "0.39 (0.74 at 85 %), while the pooled measure reaches 0.72 at 65 % and 0.93 at 70 %. I therefore read individual results as estimates, in the "
  "spirit of small-N designs (Smith & Little, 2018). With the paper I will publish the stimuli, the anonymised answers and the analysis code.")

P("**Timeline.** Pilot with one or two listeners before 23 December; piece and final stimuli 4–15 January; sessions "
  "[[18–22 January]]; analysis and a presentation at ICST 25–29 January.", before=4)

# ---------------------------------------------------------------- 6
H("6. Questions for you")
bullets([
    "Is the time-shifted control a fair “no relation” condition, or would you build it differently?",
    "The task relies on listeners hearing the measured similarity as similarity. Is a check in the pilot enough, or "
    "should every listener do it before Part 2?",
    "Is a paired comparison the right task here, or would you prefer a continuous response during listening, like the "
    "slider in your vibrotactile study?",
    "Six to eight experienced listeners with 24 pairs each, read listener by listener: is that enough, or would you "
    "take more listeners with fewer trials and a mixed-effects model?",
    "Does stating the criterion in the question lead the answer too much? Is feedback in the practice trials acceptable?",
    "Two practical points: how would you check level and loudness at the listening position, and which ZHdK "
    "procedure applies for ethics and consent?",
], style="List Number")
P("Could we meet for half an hour before the break? Your view on the first three questions would help most before "
  "the pilot. A longer document with the full design and the listening sheet is ready if you want it.", before=6)

# ---------------------------------------------------------------- references
H("References")
REFS = [
    "Cadman, R. (2025). *Spatial Musicality: A practice-led investigation into the application of spatial parameters in "
    "music composition* (PhD thesis). University of Derby.",
    "Catena, S. (2025). The intention and reception of spatialisation: analysis, findings and discussion. In "
    "*Proceedings of the Electroacoustic Music Studies Network Conference (EMS25)*, Paris.",
    "Danieli, L., Witek, M. A. G., & Haworth, C. (2021). Space, sonic trajectories and the perception of cadence in "
    "electroacoustic music. *Journal of New Music Research*, 50(3), 266–278. doi:10.1080/09298215.2021.1927116",
    "Järveläinen, H., & Larrieux, E. (2023). Vibrotactile feedback enhances perceived arousal and listening experience "
    "in music. In *Proceedings of the Sound and Music Computing Conference (SMC 2023)*, Stockholm, 72–78.",
    "Marentakis, G., Griffiths, C., & McAdams, S. (2016). Top-down influences in the detection of spatial displacement "
    "in a musical scene. *ACM Transactions on Applied Perception*, 14(1), 3. doi:10.1145/2911985",
    "Smith, P. L., & Little, D. R. (2018). Small is beautiful: In defense of the small-N design. *Psychonomic Bulletin & "
    "Review*, 25(6), 2083–2101.",
    "Wendt, F., Sharma, G. K., Frank, M., Zotter, F., & Höldrich, R. (2017). Perception of spatial sound phenomena "
    "created by the icosahedral loudspeaker. *Computer Music Journal*, 41(1), 76–88.",
]
for ref in REFS:
    par = P(ref, size=9, after=2)
    par.paragraph_format.left_indent = Cm(0.6)
    par.paragraph_format.first_line_indent = Cm(-0.6)

doc.save(OUT)
print("saved", OUT)
