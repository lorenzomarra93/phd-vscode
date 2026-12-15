"""v2 of "Documento ICST metodologia": remove the citations of Bregman (1990) and Kitahara (2010), whose texts Lorenzo
does not have, and add the page ranges of Kendall & Ardila (2008) and McKay & Fujinaga (2006). Direct edits, no tracked changes.
Usage: python3 togli_bregman_kitahara_2026-12-15.py <unpacked docx dir>"""
import re
import sys
from pathlib import Path

D = Path(sys.argv[1]) / "word"
doc = (D / "document.xml").read_text(encoding="utf-8")


def visible(xml):
    return re.sub(r"<[^>]+>", "", xml)


def paragraphs():
    return list(re.finditer(r"<w:p\b[^>]*/>|<w:p[ >].*?</w:p>", doc, re.S))


def in_run(old, new):
    """Replace text inside one w:t (must occur once in the whole document)."""
    global doc
    hits = [m for m in re.finditer(r"<w:t(?: [^>]*)?>([^<]*)</w:t>", doc) if old in m.group(1)]
    assert len(hits) == 1, (old, len(hits))
    m = hits[0]
    t = m.group(1)
    assert t.count(old) == 1, old
    start = m.start(1)
    doc = doc[:start] + t.replace(old, new) + doc[m.end(1):]


def drop_paragraph(starts_with):
    global doc
    hits = [m for m in paragraphs() if visible(m.group(0)).startswith(starts_with)]
    assert len(hits) == 1, (starts_with, len(hits))
    m = hits[0]
    doc = doc[:m.start()] + doc[m.end():]


# in-text citations
in_run(" (Bregman, 1990)", "")
in_run(" and Kitahara (2010)", "")
# reference list
drop_paragraph("Bregman, A. S. (1990).")
drop_paragraph("Kitahara, T. (2010).")
# page ranges (Zotero record of Kendall & Ardila, DOI 10.1007/978-3-540-85035-9_8; ICMC 2006 proceedings for McKay & Fujinaga)
in_run("(Lecture Notes in Computer Science, Vol. 4969)", "(Lecture Notes in Computer Science, Vol. 4969, pp. 125–138)")
# McKay & Fujinaga: the final "." is its own plain run after the italic title
hits = [m for m in paragraphs() if visible(m.group(0)).startswith("McKay, C.,")]
assert len(hits) == 1
p = hits[0].group(0)
last_t = list(re.finditer(r"<w:t(?: [^>]*)?>([^<]*)</w:t>", p))[-1]
assert last_t.group(1) == ".", last_t.group(1)
new_p = p[:last_t.start()] + '<w:t xml:space="preserve"> (pp. 302–305). New Orleans.</w:t>' + p[last_t.end():]
doc = doc[:hits[0].start()] + new_p + doc[hits[0].end():]

for gone in ("Bregman", "Kitahara"):
    assert gone not in visible(doc), gone
(D / "document.xml").write_text(doc, encoding="utf-8")
print("done")
