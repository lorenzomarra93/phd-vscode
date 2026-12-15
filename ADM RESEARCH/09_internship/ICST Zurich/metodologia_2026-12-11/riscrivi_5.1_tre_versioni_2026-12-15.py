"""Rewrite section 5.1 (Material) of "Documento ICST metodologia.docx" for the design with two passages x three versions.
15 December 2026 (evening). Passage 1 harmonic -> spectral overlap; passage 2 rhythmic -> temporal proximity;
a = by hand, b = rule in agreement, c = rule in contradiction (a is the same for b and c).
Usage: python3 riscrivi_5.1_tre_versioni_2026-12-15.py <unpacked docx dir>
Changes only: the paragraph "I can divide the piece into four excerpts...", the table that follows it (now a classic Word grid
table, all borders, no caption as in Lorenzo's version), and the paragraph "Agreement lets space follow...".
Paragraph properties, empty paragraphs and headings stay as they are."""
import re
import sys
from pathlib import Path
from xml.sax.saxutils import escape

D = Path(sys.argv[1]) / "word"
doc = (D / "document.xml").read_text(encoding="utf-8")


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
        rpr = ('<w:rFonts w:ascii="Academico" w:hAnsi="Academico"/>' + ("<w:b/>" if b else "") + ("<w:i/>" if i else "")
               + f'<w:sz w:val="{size}"/><w:szCs w:val="{size}"/><w:lang w:val="en-GB"/>')
        out.append(f'<w:r><w:rPr>{rpr}</w:rPr><w:t xml:space="preserve">{escape(part)}</w:t></w:r>')
    return "".join(out)


def paragraph_span(marker):
    """Start and end of the one paragraph whose visible text contains marker (Word splits text across runs)."""
    found = []
    for m in re.finditer(r"<w:p\b[^>]*/>|<w:p[ >].*?</w:p>", doc, re.S):
        if marker in re.sub(r"<[^>]+>", "", m.group(0)):
            found.append((m.start(), m.end()))
    assert len(found) == 1, (marker, len(found))
    return found[0]


def replace_runs(marker, text):
    """Keep the paragraph's own tag and pPr, replace its content."""
    global doc
    start, end = paragraph_span(marker)
    p = doc[start:end]
    head = p[:p.index(">") + 1]
    ppr = re.search(r"<w:pPr>.*?</w:pPr>", p, re.S)
    doc = doc[:start] + head + (ppr.group(0) if ppr else "") + runs(text) + "</w:p>" + doc[end:]


# ---------- classic grid table ----------
W = [900, 2000, 1400, 3238, 2100]  # sum 9638 = text width; measured in Academico 9 pt
B = '<w:{0} w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
BORDERS = "<w:tblBorders>" + "".join(B.format(s) for s in ("top", "left", "bottom", "right", "insideH", "insideV")) + "</w:tblBorders>"


def cell(text, w, bold=False, italic=False, keep=True, span=1):
    return (f'<w:tc><w:tcPr><w:tcW w:w="{w}" w:type="dxa"/>' + (f'<w:gridSpan w:val="{span}"/>' if span > 1 else "")
            + '<w:vAlign w:val="center"/></w:tcPr>'
            f'<w:p><w:pPr>{"<w:keepNext/>" if keep else ""}<w:spacing w:before="40" w:after="40" w:line="240" w:lineRule="auto"/></w:pPr>'
            f'{runs(text, size=18, base_b=bold, base_i=italic)}</w:p></w:tc>')


def row(cells, header=False):
    return ("<w:tr><w:trPr><w:cantSplit/>" + ("<w:tblHeader/>" if header else "") + "</w:trPr>" + "".join(cells) + "</w:tr>")


HEAD = ["Version", "Measure", "Rule", "What happens in space", "Expected clarity"]
GROUPS = [
    ("Passage 1: harmonic", [
        ["1a", "none", "none", "movements written by hand", "reference"],
        ["1b", "Spectral overlap", "agreement", "similar colours come together", "more blended than 1a"],
        ["1c", "Spectral overlap", "contradiction", "similar colours move apart", "more distinct than 1a"]]),
    ("Passage 2: rhythmic", [
        ["2a", "none", "none", "movements written by hand", "reference"],
        ["2b", "Temporal proximity", "agreement", "alternating sounds move apart", "more distinct than 2a"],
        ["2c", "Temporal proximity", "contradiction", "alternating sounds come together", "more blended than 2a"]]),
]
tbl = (f'<w:tbl><w:tblPr><w:tblW w:w="{sum(W)}" w:type="dxa"/>{BORDERS}<w:tblLayout w:type="fixed"/>'
       '<w:tblCellMar><w:left w:w="80" w:type="dxa"/><w:right w:w="80" w:type="dxa"/></w:tblCellMar>'
       '<w:tblLook w:val="04A0" w:firstRow="1" w:lastRow="0" w:firstColumn="1" w:lastColumn="0" w:noHBand="0" w:noVBand="1"/></w:tblPr>'
       "<w:tblGrid>" + "".join(f'<w:gridCol w:w="{w}"/>' for w in W) + "</w:tblGrid>")
tbl += row([cell(h, w, bold=True) for h, w in zip(HEAD, W)], header=True)
n_rows = sum(len(r) for _, r in GROUPS) + len(GROUPS)
k = 0
for title, rows in GROUPS:
    k += 1
    tbl += row([cell(title, sum(W), italic=True, span=len(W))])
    for r in rows:
        k += 1
        tbl += row([cell(c, w, keep=k < n_rows) for c, w in zip(r, W)])
tbl += "</w:tbl>"

# ---------- texts ----------
INTRO = ("I can take two passages from the piece. A harmonic passage, where the colours of the sounds move closer and apart, "
         "tests spectral overlap. A rhythmic passage, where the sounds alternate and coincide without a regular pattern, tests "
         "temporal proximity. Each passage exists in three versions: in a I write the movements by hand (version A above); "
         "b and c are two forms of version B, with the rule in agreement (b) and in contradiction (c). Version a is the same "
         "for b and c, so the sign of the rule is the only difference between them.")
AFTER = ("Agreement lets space follow the grouping that the sounds already suggest; contradiction works against it. In each "
         "passage, b and c should therefore move clarity in opposite directions from a. If listeners judged both b and c as "
         "clearer than a, they would be reacting to something other than the rule, for example to a different amount of "
         "movement. The comparison between b and c is the strongest test: the music and the hand-written automation are the "
         "same, and only the sign of the rule changes.")

M_INTRO = "I can divide the piece into four excerpts"
M_AFTER = "Agreement lets space follow the grouping"

# the table that follows the intro paragraph
s0, e0 = paragraph_span(M_INTRO)
t0 = doc.index("<w:tbl>", e0)
t1 = doc.index("</w:tbl>", t0) + len("</w:tbl>")
old_tbl = re.sub(r"<[^>]+>", " ", doc[t0:t1])
assert "Expected clarity of B" in old_tbl and "Temporal proximity" in old_tbl, "unexpected table"
assert paragraph_span(M_AFTER)[0] > t1
doc = doc[:t0] + tbl + doc[t1:]
replace_runs(M_INTRO, INTRO)
replace_runs(M_AFTER, AFTER)
(D / "document.xml").write_text(doc, encoding="utf-8")
print("5.1 rewritten: intro, table (", n_rows, "rows + header ), paragraph after")
