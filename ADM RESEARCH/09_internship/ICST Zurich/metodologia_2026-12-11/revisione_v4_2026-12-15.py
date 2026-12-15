"""Version 4 of "Documento ICST metodologia" (15 December 2026): clean copy, asked by Lorenzo ("applica le modifiche proposte").
1. Accepts every tracked change of v3 (revisione_v3_2026-12-15.py) and removes its seven comments.
2. Applies what the comments proposed: shorter section 3; "spectral overlap" instead of "colour"; one paragraph for 4.2;
   one paragraph on the panel controls; section 5 compares b with c (a = reference for coherence), adds 5.2 Procedure
   and 5.3 Questions for you (from proposta_validazione_Hanna_2026-12-15.md, adapted to two passages x three versions);
   ITU-T P.800 in the references. Figure 1 is NOT changed: related_work_map.tex says the "This project" box was removed on purpose.
Panel controls checked in pipeline/timbro_spazio3.py: Molti/Uno = Sensitivity -/+ 0.25; link follows target with Join/Separate
times; output = previous stage + Strength x (rule position - previous stage); Memory = window of temporal proximity.
Usage: python revisione_v4_2026-12-15.py <unpacked v3 dir> <path of merge_runs.py>"""
import re
import subprocess
import sys
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(sys.argv[1])
MERGE = sys.argv[2]
D = ROOT / "word"
DOC = D / "document.xml"

# ---------- 1. accept tracked changes, remove comments ----------
doc = DOC.read_text(encoding="utf-8")
doc = doc.replace("<w:lastRenderedPageBreak/>", "")
PAR = re.compile(r"<w:p\b[^>]*/>|<w:p[ >].*?</w:p>", re.S)


def drop_deleted_paragraph(m):
    p = m.group(0)
    ppr = re.search(r"<w:pPr>.*?</w:pPr>", p, re.S)
    if ppr and re.search(r"<w:del\b[^>]*/>", ppr.group(0)):
        rest = re.sub(r"<w:del\b[^>]*[^/]>.*?</w:del>", "", p[ppr.end():], flags=re.S)
        assert not re.search(r"<w:t[ >]", rest), "deleted paragraph mark with live text"
        return ""
    return p


doc = PAR.sub(drop_deleted_paragraph, doc)
doc = re.sub(r"<w:del\b[^>]*[^/]>.*?</w:del>", "", doc, flags=re.S)
doc = re.sub(r"<w:ins\b[^>]*/>", "", doc)
doc = re.sub(r"<w:ins\b[^>]*[^/]>", "", doc).replace("</w:ins>", "")
assert not re.search(r"<w:(?:del|ins)\b", doc), "tracked changes left"
doc = re.sub(r'<w:commentRange(?:Start|End) w:id="\d+"/>', "", doc)
doc = re.sub(r'<w:r><w:rPr><w:rStyle w:val="CommentReference"/></w:rPr><w:commentReference w:id="\d+"/></w:r>', "", doc)
assert "<w:comment" not in doc, "comment markers left"
DOC.write_text(doc, encoding="utf-8")
for f in ["comments.xml", "commentsExtended.xml", "commentsIds.xml", "commentsExtensible.xml"]:
    (D / f).unlink(missing_ok=True)
rels = (D / "_rels" / "document.xml.rels").read_text(encoding="utf-8")
rels = re.sub(r'<Relationship [^>]*Target="comments[A-Za-z]*\.xml"[^>]*/>', "", rels)
(D / "_rels" / "document.xml.rels").write_text(rels, encoding="utf-8")
ct = (ROOT / "[Content_Types].xml").read_text(encoding="utf-8")
ct = re.sub(r'<Override PartName="/word/comments[A-Za-z]*\.xml"[^>]*/>', "", ct)
(ROOT / "[Content_Types].xml").write_text(ct, encoding="utf-8")
subprocess.run([sys.executable, MERGE, str(ROOT)], check=True, capture_output=True)
doc = DOC.read_text(encoding="utf-8")


# ---------- helpers for direct edits ----------
def visible(xml):
    return re.sub(r"<[^>]+>", "", xml)


def find_par(marker):
    hits = [m for m in PAR.finditer(doc) if marker in visible(m.group(0))]
    assert len(hits) == 1, (marker, len(hits))
    return hits[0]


def rep(old, new):
    """Replace text that sits inside one w:t."""
    global doc
    o, n = escape(old), escape(new)
    assert doc.count(o) == 1, (old[:50], doc.count(o))
    doc = doc.replace(o, n)


def runs(text, rpr):
    out = []
    for part in re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*)", text):
        if not part:
            continue
        r = rpr
        if part.startswith("**"):
            part, r = part[2:-2], re.sub(r"(<w:rFonts[^>]*/>)", r"\1<w:b/><w:bCs/>", rpr, count=1)
        elif part.startswith("*"):
            part, r = part[1:-1], re.sub(r"(<w:rFonts[^>]*/>)", r"\1<w:i/><w:iCs/>", rpr, count=1)
        out.append(f'<w:r>{r}<w:t xml:space="preserve">{escape(part)}</w:t></w:r>')
    return "".join(out)


def template(marker):
    p = find_par(marker).group(0)
    ppr = re.search(r"<w:pPr>.*?</w:pPr>", p, re.S).group(0)
    rpr = re.search(r"<w:r\b[^>]*>(<w:rPr>(?:(?!</w:rPr>).)*</w:rPr>)", p, re.S).group(1)
    rpr = rpr.replace("<w:b/>", "").replace("<w:bCs/>", "").replace("<w:i/>", "").replace("<w:iCs/>", "")
    return ppr, rpr


def par(text, tpl, ppr_extra=None):
    ppr, rpr = tpl
    if ppr_extra:
        ppr = ppr_extra(ppr)
    return f"<w:p>{ppr}{runs(text, rpr)}</w:p>"


def heading(text, tpl):
    ppr, rpr = tpl
    rpr_b = re.sub(r"(<w:rFonts[^>]*/>)", r"\1<w:b/><w:bCs/>", rpr, count=1)
    return f'<w:p>{ppr}<w:r>{rpr_b}<w:t xml:space="preserve">{escape(text)}</w:t></w:r></w:p>'


def set_text(marker, text, tpl):
    global doc
    m = find_par(marker)
    doc = doc[:m.start()] + par(text, tpl) + doc[m.end():]


def delete(marker):
    global doc
    m = find_par(marker)
    doc = doc[:m.start()] + doc[m.end():]


def insert_before(marker, xml):
    global doc
    m = find_par(marker)
    doc = doc[:m.start()] + xml + doc[m.start():]


def insert_after(marker, xml):
    global doc
    m = find_par(marker)
    doc = doc[:m.end()] + xml + doc[m.end():]


BODY = template("I can compare three versions of the same music")
TOOL = template("A carrier option draws all sounds")
SUB = template("Material")
REF = template("Ghisi, D. (2017).")
HANG = lambda ppr: ppr.replace('<w:spacing w:line="276" w:lineRule="auto"/>',
                               '<w:spacing w:after="80" w:line="276" w:lineRule="auto"/><w:ind w:left="360" w:hanging="360"/>', 1)

# ---------- 2. section 3, shorter ----------
set_text("Ghisi (2017, p. 26) sorts descriptors",
         "Ghisi (2017, p. 26), partly following McKay and Fujinaga (2006), sorts descriptors by how far they stand from the raw "
         "signal. *Low-level features*, such as the spectral centroid or the zero-crossing rate, come straight from the signal "
         "and carry no musical meaning in a strict sense. *Mid-level features*, such as an estimate of the fundamental frequency "
         "or the rhythmic density, already make sense to a trained listener. *High-level features* describe the audio through "
         "symbols, such as chords or a score. All of them describe one sound at a time.", BODY)
for m in ["capture computational properties of the signal", "already shape the information into a musical form",
          "describe the audio mainly through symbols", "A second division cuts across the three levels",
          "group the same descriptors by the aspect of sound they measure"]:
    delete(m)

# ---------- 3. "spectral overlap" instead of "colour" ----------
rep("Spectral overlap (colour).", "Spectral overlap.")
rep("Temporal proximity (time).", "Temporal proximity.")
rep("so it tells how much colour two sounds have in common", "so it tells how much of the spectrum two sounds share")
rep("where the colours of the sounds grow closer and further apart", "where the spectra of the sounds grow closer and further apart")
rep("similar colours come together", "similar spectra come together")
rep("similar colours move apart", "similar spectra move apart")

# ---------- 4. section 4.2, one paragraph before the figure ----------
insert_after("Sound morphology to space pipeline", par(
    "Figure 4 shows the steps from the sources to the encoder. The analysis describes each sound, the two measures compare "
    "each pair, and the rule turns each value into a distance. The rule sets a state, the distance between two sounds at "
    "each moment, and not a trajectory: the movement comes from how this distance changes over time. I keep, correct or "
    "reverse each proposal before the encoder receives it as automation.", BODY))

# ---------- 5. panel controls ----------
insert_before("A carrier option draws all sounds", par(
    "In the panel, Rule runs from −1 (contradiction) to +1 (agreement), and its size sets how strongly the sounds are "
    "bound. Sensitivity sets the similarity at which two sounds count as alike: below Sensitivity − 0.25 they count as "
    "different, above Sensitivity + 0.25 as alike. Join and Separate set how many seconds the sounds take to come "
    "together or to move apart. Strength sets how much of the offset reaches the automation. Memory sets how many seconds "
    "of past events temporal proximity looks at. In the listening study these values stay fixed for each passage.", TOOL))

# ---------- 6. section 5 ----------
rep("Listening study: PROPOSAL", "Listening study: a proposal")
rep("with the rule in agreement (b) and in contradiction (c). ",
    "with the rule in agreement (b) and in contradiction (c). I test the rule by comparing b with c, which move by the "
    "same amount and differ only in the sign of the rule. Version a is the reference for the coherence question.")
rep("more blended than 1a", "more blended than 1c")
rep("more distinct than 1a", "more distinct than 1b")
rep("more distinct than 2a", "more distinct than 2c")
rep("more blended than 2a", "more blended than 2b")

NEW5 = "".join([
    heading("Procedure", SUB),
    par("Six to eight ICST staff and students who work with spatial audio and have not heard the piece take part, one at "
        "a time. They sit at the centre of the composition studio (17 loudspeakers in three rings). I decode the "
        "Ambisonics mix at order [3] and play it at about [70] dB(A) at the listening position.", BODY),
    par("**Before the session.** I write and date version a of each passage before I run the tool on it, so the hand "
        "version does not borrow from the tool. Versions b and c start from the automation of a. For each passage I "
        "compute the mean angular speed of the sounds and their mean separation. If b or c differs from a by more than "
        "15 % in speed or 10° in separation, I lower the strength of the rule; otherwise listeners might simply prefer "
        "the version that moves more.", BODY),
    par("**Paired comparisons (about 30 min).** Each trial plays two versions of the same passage, with one replay "
        "allowed. Each passage gives three pairs (a–b, a–c, b–c), each heard once in each order: 12 trials in all. After "
        "each pair the listener answers the two questions above on a scale from −3 (the first version much more) to +3 "
        "(the second version much more), as in comparison category rating (ITU-T, 1996). Listeners do not know which "
        "version comes from the tool.", BODY),
    par("**Conversation (5–10 min).** I tell the listener which version is which and ask what they noticed. I record "
        "the conversation only with consent.", BODY),
    par("**Analysis.** For clarity, the ratings of b against c should follow the expected direction in each passage (see "
        "the table). For coherence, I compare b and c with a. With six to eight listeners I read the results as "
        "estimates and report every listener.", BODY),
    heading("Questions for you", SUB),
    par("This is the first test with participants that I design, so I would like your opinion on these points:", BODY),
    par("1.\tIs comparing b with c, with a as reference, a fair test of the rule? Would you add a version that moves as "
        "much as b but does not follow the sounds, for example the rule applied to the similarity curve shifted in time?",
        BODY, HANG),
    par("2.\tWhich response would you use: a comparison scale for each pair, a forced choice, separate ratings of each "
        "version, or a continuous response during listening?", BODY, HANG),
    par("3.\tHow would you measure whether sounds are heard as distinct or blended: with a direct question, by asking "
        "listeners to count the sounds, or with a detection task?", BODY, HANG),
    par("4.\tAre six to eight experienced listeners and 12 pairs enough? Which analysis would you choose?", BODY, HANG),
    par("5.\tIs matching the amount of movement enough to keep the comparison fair, or should I control something else?",
        BODY, HANG),
    par("6.\tHow would you check the level at the listening position, and which ZHdK procedure applies for ethics and "
        "consent?", BODY, HANG),
])
t0 = doc.rindex("<w:tbl>")
end_tbl = doc.index("</w:tbl>", t0) + len("</w:tbl>")
assert "more blended than 1c" in visible(doc[t0:end_tbl])
doc = doc[:end_tbl] + NEW5 + doc[end_tbl:]

insert_after("Ghisi, D. (2017).", par(
    "ITU-T (1996). *Recommendation P.800: Methods for subjective determination of transmission quality*. "
    "International Telecommunication Union.", REF))

DOC.write_text(doc, encoding="utf-8")
print("v4 done")
