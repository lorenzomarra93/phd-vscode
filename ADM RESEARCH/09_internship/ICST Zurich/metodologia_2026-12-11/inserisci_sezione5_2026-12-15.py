"""Insert section 5 (listening study proposal for Hanna) at the end of "Documento ICST metodologia.docx".
15 December 2026. Source text: proposta_validazione_Hanna_2026-12-15.md (without the draft line and the references).
Usage: python3 inserisci_sezione5_2026-12-15.py <unpacked docx dir>
Style as in the document: headings = List Paragraph with the document's heading numbering (the list of numId 1, restarted at "5." and "5.1");
body Academico 10 pt, line 276, en-GB; "−" and "×" in Times New Roman (Academico lacks them).
Adds two numbering definitions (dash bullets as in section 4.3, numbered lists).
Placement: after the last paragraph with text (the document ended with section 4 on 15 December, 14:45)."""
import re
import sys
from pathlib import Path
from xml.sax.saxutils import escape

D = Path(sys.argv[1]) / "word"
doc = (D / "document.xml").read_text(encoding="utf-8")
num = (D / "numbering.xml").read_text(encoding="utf-8")
assert "Listening study: a proposal" not in doc, "section 5 already present"

# ---------- numbering: bullets (abstract 90 / num 90) and numbered list (abstract 91 / num 91) ----------
BUL, NUM = 90, 91
SEC, QUE = 92, 93  # SEC: heading numbering of the document restarted at 5 / 5.1 (its level 1 starts at 2 because 4.1 is typed by hand); QUE: second numbered list
def lvl_bullet(i, char, left):
    return (f'<w:lvl w:ilvl="{i}"><w:start w:val="1"/><w:numFmt w:val="bullet"/><w:lvlText w:val="{char}"/>'
            f'<w:lvlJc w:val="left"/><w:pPr><w:ind w:left="{left}" w:hanging="360"/></w:pPr>'
            f'<w:rPr><w:rFonts w:ascii="Academico" w:hAnsi="Academico" w:hint="default"/></w:rPr></w:lvl>')
abs_bul = (f'<w:abstractNum w:abstractNumId="{BUL}"><w:multiLevelType w:val="hybridMultilevel"/>'
           + lvl_bullet(0, "-", 720) + lvl_bullet(1, "–", 1440) + "</w:abstractNum>")
abs_num = (f'<w:abstractNum w:abstractNumId="{NUM}"><w:multiLevelType w:val="hybridMultilevel"/>'
           f'<w:lvl w:ilvl="0"><w:start w:val="1"/><w:numFmt w:val="decimal"/><w:lvlText w:val="%1."/>'
           f'<w:lvlJc w:val="left"/><w:pPr><w:ind w:left="720" w:hanging="360"/></w:pPr>'
           f'<w:rPr><w:rFonts w:ascii="Academico" w:hAnsi="Academico" w:hint="default"/><w:sz w:val="20"/></w:rPr></w:lvl></w:abstractNum>')
assert all(f'w:numId="{k}"' not in num for k in (BUL, NUM, SEC, QUE)) and f'w:abstractNumId="{BUL}"' not in num
# the abstract list behind the headings (numId 1): Word renumbers abstract lists when it saves
HEAD_ABS = re.search(r'<w:num w:numId="1"[^>]*><w:abstractNumId w:val="(\d+)"/>', num).group(1)
# abstractNum elements must come before num elements
first_num = num.index("<w:num ")
num = num[:first_num] + abs_bul + abs_num + num[first_num:]
num = num.replace("</w:numbering>",
                  f'<w:num w:numId="{BUL}"><w:abstractNumId w:val="{BUL}"/></w:num>'
                  f'<w:num w:numId="{NUM}"><w:abstractNumId w:val="{NUM}"/><w:lvlOverride w:ilvl="0"><w:startOverride w:val="1"/></w:lvlOverride></w:num>'
                  f'<w:num w:numId="{SEC}"><w:abstractNumId w:val="{HEAD_ABS}"/><w:lvlOverride w:ilvl="0"><w:startOverride w:val="5"/></w:lvlOverride>'
                  f'<w:lvlOverride w:ilvl="1"><w:startOverride w:val="1"/></w:lvlOverride></w:num>'
                  f'<w:num w:numId="{QUE}"><w:abstractNumId w:val="{NUM}"/><w:lvlOverride w:ilvl="0"><w:startOverride w:val="1"/></w:lvlOverride></w:num></w:numbering>')

# ---------- runs with **bold**, *italic*, and Times New Roman for missing glyphs ----------
def runs(text, size=20, base_b=False, base_i=False):
    out = []
    for part in re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*)", text):
        if not part:
            continue
        b, i = base_b, base_i
        if part.startswith("**"):
            part, b = part[2:-2], True
        elif part.startswith("*"):
            part, i = part[1:-1], True
        for chunk in re.split(r"([−×])", part):
            if not chunk:
                continue
            font = "Times New Roman" if chunk in "−×" else "Academico"
            rpr = (f'<w:rFonts w:ascii="{font}" w:hAnsi="{font}"/>' + ("<w:b/>" if b else "") + ("<w:i/>" if i else "")
                   + (f'<w:sz w:val="{size}"/><w:szCs w:val="{size}"/>' if size else "") + '<w:lang w:val="en-GB"/>')
            out.append(f'<w:r><w:rPr>{rpr}</w:rPr><w:t xml:space="preserve">{escape(chunk)}</w:t></w:r>')
    return "".join(out)

def ppr(extra="", size=20, keep=False, space=""):
    # schema order: pStyle, keepNext, numPr, spacing
    sz = f'<w:sz w:val="{size}"/><w:szCs w:val="{size}"/>' if size else ""
    style, rest = "", extra
    if extra.startswith("<w:pStyle"):
        k = extra.index("/>") + 2
        style, rest = extra[:k], extra[k:]
    return (f'<w:pPr>{style}{"<w:keepNext/>" if keep else ""}{rest}<w:spacing {space}w:line="276" w:lineRule="auto"/>'
            + ('<w:contextualSpacing w:val="0"/>' if space else "") +
            f'<w:rPr><w:rFonts w:ascii="Academico" w:hAnsi="Academico"/>{sz}<w:lang w:val="en-GB"/></w:rPr></w:pPr>')

def H(text, level):  # numbered heading, same as "Method" (level 0) and "Sound morphology..." (level 1)
    extra = f'<w:pStyle w:val="Paragrafoelenco"/><w:numPr><w:ilvl w:val="{level}"/><w:numId w:val="{SEC}"/></w:numPr>'
    # space before also after a list (the list style suppresses spacing between its own paragraphs)
    space = 'w:before="240" w:after="80" ' if level == 0 else 'w:before="200" w:after="60" '
    return f"<w:p>{ppr(extra, size=None, keep=True, space=space)}{runs(text, size=None)}</w:p>"

def P(text, keep=False):
    return f"<w:p>{ppr(keep=keep)}{runs(text)}</w:p>"

def LI(text, level=0, numbered=False, numid=None):
    extra = (f'<w:pStyle w:val="Paragrafoelenco"/><w:numPr><w:ilvl w:val="{level}"/>'
             f'<w:numId w:val="{numid or (NUM if numbered else BUL)}"/></w:numPr>')
    return f"<w:p>{ppr(extra)}{runs(text)}</w:p>"

def CAPTION(text):
    return f"<w:p>{ppr(space='w:before=\"60\" ')}{runs(text, base_i=True)}</w:p>"

def TABLE(header, rows, widths):
    def cell(text, w, bold=False, top=False, bottom=False, keep=True):
        borders = ""
        if top or bottom:
            borders = "<w:tcBorders>" + ('<w:top w:val="single" w:sz="8" w:space="0" w:color="000000"/>' if top else "") + \
                      ('<w:bottom w:val="single" w:sz="4" w:space="0" w:color="000000"/>' if bottom else "") + "</w:tcBorders>"
        return (f'<w:tc><w:tcPr><w:tcW w:w="{w}" w:type="dxa"/>{borders}</w:tcPr>'
                f'<w:p><w:pPr>{"<w:keepNext/>" if keep else ""}<w:spacing w:before="40" w:after="40" w:line="240" w:lineRule="auto"/></w:pPr>'
                f'{runs(text, size=18, base_b=bold)}</w:p></w:tc>')
    total = sum(widths)
    x = (f'<w:tbl><w:tblPr><w:tblW w:w="{total}" w:type="dxa"/>'
         '<w:tblBorders><w:top w:val="single" w:sz="8" w:space="0" w:color="000000"/>'
         '<w:bottom w:val="single" w:sz="8" w:space="0" w:color="000000"/></w:tblBorders>'
         '<w:tblLayout w:type="fixed"/><w:tblCellMar><w:left w:w="80" w:type="dxa"/><w:right w:w="80" w:type="dxa"/></w:tblCellMar>'
         '<w:tblLook w:val="04A0" w:firstRow="1" w:lastRow="0" w:firstColumn="1" w:lastColumn="0" w:noHBand="0" w:noVBand="1"/></w:tblPr>'
         "<w:tblGrid>" + "".join(f'<w:gridCol w:w="{w}"/>' for w in widths) + "</w:tblGrid>")
    x += '<w:tr><w:trPr><w:tblHeader/></w:trPr>' + "".join(cell(h, w, True, bottom=True) for h, w in zip(header, widths)) + "</w:tr>"
    for n, r in enumerate(rows):  # keepNext on every row but the last keeps the table on one page
        x += "<w:tr><w:trPr><w:cantSplit/></w:trPr>" + "".join(cell(c, w, keep=n < len(rows) - 1) for c, w in zip(r, widths)) + "</w:tr>"
    return x + "</w:tbl>"

# ---------- content ----------
X = []
X.append(H("Listening study: a proposal", 0))
X.append(H("Aim", 1))
X.append(P("I want to know whether listeners hear a difference when space follows the relations between sounds, in a real piece "
           "and not only in test signals. I compare two versions of the same music. In version A I write the movements by hand, "
           "as I usually do. In version B the tool adds its offsets to the same hand-written automation, through the group modules "
           "(spectral overlap or temporal proximity). Sounds, levels and decoding are identical in A and B; only the positions differ."))
X.append(P("Two questions follow:", keep=True))
X.append(LI("**Coherence.** In which version does the movement fit the sound material better?", numbered=True))
X.append(LI("**Clarity.** In which version do listeners hear the individual sounds as more distinct, and in which as more blended?", numbered=True))
X.append(H("Material", 1))
X.append(P("I divide the piece into four excerpts of about 40–60 s [to confirm]. Each excerpt tests one measure with one sign of "
           "the rule, so that the four excerpts cross measure and sign (Table 1).", keep=True))
X.append(TABLE(["Excerpt", "Measure", "Rule", "What the rule does in B", "Expected clarity of B"],
               [["1", "Spectral overlap", "agreement", "sounds of similar colour come together", "more blended"],
                ["2", "Spectral overlap", "contradiction", "sounds of similar colour move apart", "more distinct"],
                ["3", "Temporal proximity", "agreement", "sounds that alternate move apart", "more distinct"],
                ["4", "Temporal proximity", "contradiction", "sounds that alternate come together", "more blended"]],
               [950, 2050, 1450, 3750, 1438]))
X.append(CAPTION("Table 1. The four excerpts. Each tests one measure with one sign of the rule."))
X.append(P("Agreement lets space follow the grouping that the sounds already suggest; contradiction works against it. The expected "
           "direction of the clarity question therefore changes from one excerpt to the next. If listeners judged B as clearer in "
           "all four excerpts, they would be reacting to something other than the rule, for example to a different amount of movement."))
X.append(H("Controls", 1))
X.append(LI("**Same starting point.** B starts from the automation of A, so the only difference between the versions is the offset added by the rule."))
X.append(LI("**Comparable movement.** For each excerpt I compute the mean angular speed of the sounds and their mean separation in A "
            "and B. They should differ by less than 15 % and 10° respectively; if B moves clearly more, I lower the strength of the "
            "rule. Otherwise listeners might simply choose the version that moves more."))
X.append(LI("**Hand version first.** I write and date version A of each excerpt before I run the tool on it, so the hand version "
            "does not borrow from the tool."))
X.append(LI("**A possible third version (C).** The rule runs on the similarity curve shifted by half the excerpt. C moves as much "
            "as B but no longer follows the sounds. Without C, a preference for B could come from a different movement rather than "
            "from the link with the sounds. C would make the session longer."))
X.append(H("Procedure", 1))
X.append(LI("Six to eight ICST staff and students who work with spatial audio and have not heard the piece, one at a time. They sit "
            "at the centre of the composition studio (17 loudspeakers in three rings). I decode Ambisonics at order 3 [to confirm] "
            "and play at about 70 dB(A) [to confirm] at the listening position."))
X.append(LI("**Part 1, free listening (10 min).** The listener hears the whole piece once in one version and writes free notes on "
            "the space, before any question tells them what to listen for (as in Catena, 2025)."))
X.append(LI("**Part 2, paired comparisons (about 30 min).** Each trial plays A and B of one excerpt, in balanced order, with one "
            "replay allowed. After each pair the listener answers two questions on a comparison scale from −3 (first version much "
            "more) to +3 (second version much more), as in comparison category rating (ITU-T P.800):"))
X.append(LI("*In which version does the movement fit the sounds better?*", level=1))
X.append(LI("*In which version can you tell the individual sounds apart more easily?*", level=1))
X.append(P("Four excerpts × two orders × two repetitions, the second mirrored left to right, give 16 pairs. Listeners do not know "
           "which version comes from the tool."))
X.append(LI("**Part 3, conversation (5–8 min).** I reveal the versions and ask what the listener noticed; recorded only with consent."))
X.append(H("Analysis, fixed before the first session", 1))
X.append(LI("For each excerpt and question, the mean rating per listener, with the sign set so that a positive value favours B."))
X.append(LI("**Coherence:** B fits better if most listeners rate it above zero (Wilcoxon signed-rank test over listeners, one-sided)."))
X.append(LI("**Clarity:** the rule changes what listeners hear if the ratings follow the predicted direction in each excerpt: B "
            "more distinct in excerpts 2 and 3, more blended in 1 and 4."))
X.append(LI("With six to eight listeners these tests are small. I read the results as estimates, in the spirit of small-N designs "
            "(Smith & Little, 2018), and report every listener."))
X.append(H("Questions for you", 1))
for q in [
    "Is a comparison between a hand-written and a tool version a fair test of the tool, or would you add the time-shifted version C as a control?",
    "Which response would you use: a comparison scale for each pair, a forced choice, separate ratings of each version, or a continuous response during listening, like the slider in your vibrotactile study?",
    "How would you measure whether sounds are heard as distinct or blended? A direct question, counting the sounds, or a detection task?",
    "Are six to eight experienced listeners and 16 pairs enough? Which analysis would you choose: a test per excerpt, or a mixed model with listener and excerpt?",
    "Is matching the amount of movement enough to keep the comparison fair, or should I control something else?",
    "I also built short two-sound miniatures, where the rule runs in agreement, in contradiction and in a control. Would a five-minute check with them before the piece be useful, or does it make the session too long?",
    "Two practical points: how would you check level and loudness at the listening position, and which ZHdK procedure applies for ethics and consent?",
]:
    X.append(LI(q, numid=QUE))

body = "".join(X)
# after the last paragraph with text (trailing empty paragraphs stay at the end)
end_body = doc.rindex("<w:sectPr")
i = None
for m in re.finditer(r"</w:p>", doc[:end_body]):
    start = max(k.start() for k in re.finditer(r"<w:p[ >]", doc[:m.start()]))
    if re.sub(r"<[^>]+>", "", doc[start:m.start()]).strip():
        i, last = m.end(), re.sub(r"<[^>]+>", "", doc[start:m.start()]).strip()
print("inserted after:", repr(last[:80]), "| heading list:", HEAD_ABS)
doc = doc[:i] + body + doc[i:]
(D / "document.xml").write_text(doc, encoding="utf-8")
(D / "numbering.xml").write_text(num, encoding="utf-8")
print("section 5 inserted:", len(X), "blocks")
