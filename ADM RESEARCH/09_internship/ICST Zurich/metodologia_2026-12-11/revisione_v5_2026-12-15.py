"""Version 5 of "Documento ICST metodologia" (15 December 2026), asked by Lorenzo: from v4, remove sections 5.2 Procedure
and 5.3 Questions for you (and the ITU-T reference, cited only in 5.2), and put back section 3 on audio descriptors as it was
(the six paragraphs of v2, copied as XML). The last sentence of section 3 stays as accepted in v3/v4.
Usage: python revisione_v5_2026-12-15.py <unpacked v4 dir> <unpacked v2 dir>"""
import re
import sys
from pathlib import Path

DOC = Path(sys.argv[1]) / "word" / "document.xml"
doc = DOC.read_text(encoding="utf-8")
v2 = (Path(sys.argv[2]) / "word" / "document.xml").read_text(encoding="utf-8").replace("<w:lastRenderedPageBreak/>", "")
PAR = re.compile(r"<w:p\b[^>]*/>|<w:p[ >].*?</w:p>", re.S)


def visible(xml):
    return re.sub(r"<[^>]+>", "", xml)


def find(text, marker):
    hits = [m for m in PAR.finditer(text) if marker in visible(m.group(0))]
    assert len(hits) == 1, (marker, len(hits))
    return hits[0]


# 1. section 3 as in v2
first = find(v2, "Ghisi (2017, p. 26) sorts descriptors")
last = find(v2, "group the same descriptors by the aspect of sound they measure")
old3 = v2[first.start():last.end()]
assert visible(old3).count("features") >= 3
m = find(doc, "Ghisi (2017, p. 26), partly following McKay")
doc = doc[:m.start()] + old3 + doc[m.end():]

# 2. remove 5.2 and 5.3: everything between the table of 5.1 and the References heading
t0 = doc.rindex("<w:tbl>")
end_tbl = doc.index("</w:tbl>", t0) + len("</w:tbl>")
refs = find(doc, "References")
gap = doc[end_tbl:refs.start()]
assert visible(gap).startswith("Procedure") and "How would you check the level" in visible(gap), visible(gap)[:80]
doc = doc[:end_tbl] + doc[refs.start():]

# 3. ITU-T, no longer cited
m = find(doc, "ITU-T (1996).")
doc = doc[:m.start()] + doc[m.end():]
assert "ITU-T" not in visible(doc)

DOC.write_text(doc, encoding="utf-8")
print("v5 done")
