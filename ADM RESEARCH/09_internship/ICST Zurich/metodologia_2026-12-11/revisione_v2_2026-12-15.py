"""Version 2 of "Documento ICST metodologia.docx" (15 December 2026, from Lorenzo's file of 15:12/15:20).
Proposed changes as Word tracked changes (author "Claude"), so Lorenzo can accept or reject each one, plus the reference list.
Only content fixes (wrong or missing facts), not style: the text stays Lorenzo's, typos included.
Usage: python3 revisione_v2_2026-12-15.py <unpacked docx dir, after merge_runs.py>
Checked against: pipeline/timbro_spazio3.py and somiglianza.py (profile divided by its sum; rule of module 3; carrier),
Ghisi 2017 p. 26, Gatti & Fiorini 2025 p. 1, reading notes in 06_bibliography/literature_notes and paper_latex/*.bib."""
import re
import sys
from pathlib import Path
from xml.sax.saxutils import escape

D = Path(sys.argv[1]) / "word"
doc = (D / "document.xml").read_text(encoding="utf-8")
AUTHOR, DATE = "Claude", "2026-12-15T15:40:00Z"
used = {int(x) for x in re.findall(r'w:id="(\d+)"', doc)}
_next = [max(used | {9000})]


def nid():
    _next[0] += 1
    return _next[0]


def paragraphs():
    return list(re.finditer(r"<w:p\b[^>]*/>|<w:p[ >].*?</w:p>", doc, re.S))


def visible(xml):
    return re.sub(r"<[^>]+>", "", xml)


def find_par(marker, exact=False):
    hits = [m for m in paragraphs() if (visible(m.group(0)).strip() == marker if exact else marker in visible(m.group(0)))]
    assert len(hits) == 1, (marker, len(hits))
    return hits[0]


RUN = re.compile(r'<w:r\b[^>]*>(<w:rPr>.*?</w:rPr>)?<w:t(?: [^>]*)?>([^<]*)</w:t></w:r>', re.S)


def plain(rpr, text):
    return f'<w:r>{rpr}<w:t xml:space="preserve">{text}</w:t></w:r>' if text else ""


def ins(rpr, text):
    return (f'<w:ins w:id="{nid()}" w:author="{AUTHOR}" w:date="{DATE}"><w:r>{rpr}'
            f'<w:t xml:space="preserve">{escape(text)}</w:t></w:r></w:ins>')


def dele(rpr, text):
    return (f'<w:del w:id="{nid()}" w:author="{AUTHOR}" w:date="{DATE}"><w:r>{rpr}'
            f'<w:delText xml:space="preserve">{escape(text)}</w:delText></w:r></w:del>')


def track(marker, old, new, anchor=None, exact=False):
    """Replace old with new as tracked changes; with old empty, insert new right after anchor."""
    global doc
    pm = find_par(marker, exact)
    p = pm.group(0)
    key = escape(old if old else anchor)
    runs = [r for r in RUN.finditer(p) if key in r.group(2)]
    assert len(runs) == 1, (marker, old or anchor, len(runs))
    r = runs[0]
    rpr, t = r.group(1) or "", r.group(2)
    assert t.count(key) == 1, (old or anchor)
    i = t.index(key)
    if old:
        new_run = plain(rpr, t[:i]) + dele(rpr, old) + (ins(rpr, new) if new else "") + plain(rpr, t[i + len(key):])
    else:
        j = i + len(key)
        new_run = plain(rpr, t[:j]) + ins(rpr, new) + plain(rpr, t[j:])
    doc = doc[:pm.start()] + p[:r.start()] + new_run + p[r.end():] + doc[pm.end():]


def italic(rpr):
    # schema order inside rPr: rFonts, b, bCs, i, ...
    return re.sub(r'(<w:rFonts[^>]*/>(?:<w:b/>)?(?:<w:bCs/>)?)', r'\1<w:i/>', rpr, count=1)


def new_par(text, ppr_inner, rpr):
    """A whole inserted paragraph, tracked; *...* spans in italic."""
    out = []
    for part in re.split(r"(\*[^*]+\*)", text):
        if part:
            out.append(ins(italic(rpr), part[1:-1]) if part.startswith("*") else ins(rpr, part))
    mark = f'<w:ins w:id="{nid()}" w:author="{AUTHOR}" w:date="{DATE}"/>'
    return f"<w:p><w:pPr>{ppr_inner}{rpr.replace('<w:rPr>', '<w:rPr>' + mark, 1)}</w:pPr>{''.join(out)}</w:p>"


def insert_after(match, xml):
    global doc
    doc = doc[:match.end()] + xml + doc[match.end():]


RPR10 = '<w:rPr><w:rFonts w:ascii="Academico" w:hAnsi="Academico"/><w:sz w:val="20"/><w:szCs w:val="20"/><w:lang w:val="en-GB"/></w:rPr>'
PPR_BODY = '<w:spacing w:line="276" w:lineRule="auto"/>'

# ---------- 1. content fixes ----------
# Bregman: grouping depends on timing as well as on timbre, and the study measures both
track("Whether these relations appear depends on timbre", "", " and on timing", anchor="depends on timbre")
# "1 when the profiles are identical" holds because each profile is divided by its sum (somiglianza.py)
track("the frequency bands of the ear", "", " Each profile is divided by its sum, so the level of the sound does not count.",
      anchor="the frequency bands of the ear.")
# the tool adds an offset to the automation; it does not always move sounds away from it
track("It starts from the composer's own automation", "moves each sound away from it", "adds an offset to each sound")
# the rule is the same for both modules (colour or timing) and has two halves
track("In agreement: sounds with similar colour", "sounds with similar colour come together.",
      "similar sounds come together, different sounds move apart.")
track("In contradiction: sounds with different colour", "sounds with different colour come together and alike sounds stay apart.",
      "different sounds come together and similar sounds move apart.")
# carrier: "at once / later or never" holds in agreement (panel text; timbro_spazio3.py: tau = delay (1 - g))
track("A carrier option draws all sounds", "", "in agreement, ", anchor="towards one fixed sound: ")
# table of 5.1: the column describes the movement, not the coherence
track("Sound-Space coherence", "Sound-Space coherence", "What happens in space", exact=True)

# ---------- 2. figure captions (figures 2, 3 and 5 had none; the pipeline is the fourth figure) ----------
rels = (D / "_rels" / "document.xml.rels").read_text(encoding="utf-8")


def image_par(target):
    rid = re.search(rf'Id="(rId\d+)"[^>]*Target="media/{re.escape(target)}"', rels).group(1)
    hits = [m for m in paragraphs() if f'r:embed="{rid}"' in m.group(0)]
    assert len(hits) == 1, target
    return hits[0]


track("Fig2. Pipeline overview", "Fig2.", "Figure 4.")
for target, caption in [("image5.png", "Figure 5. The panel of the REAPER tool."),
                        ("image3.png", "Figure 3. Temporal proximity."),
                        ("image2.emf", "Figure 2. Spectral overlap.")]:
    insert_after(image_par(target), new_par("*" + caption + "*", PPR_BODY, RPR10))

# ---------- 3. references (APA 7; Peeters 2004 is cited "as cited in Ghisi", so only Ghisi is listed) ----------
REFS = [
    "Barrett, N. (2002). Spatio-musical composition strategies. *Organised Sound, 7*(3), 313–323.",
    "Bregman, A. S. (1990). *Auditory scene analysis: The perceptual organization of sound*. MIT Press.",
    "Cacciatore, M., & Schwarz, D. (2013). Tools for the writing of Tamonontamo (2012): A new way to relate concatenative synthesis and spatialization. *Emille, Journal of the Korean Electro-Acoustic Music Society, 11*, 19–26.",
    "Catena, S., & Frisk, H. (2024). A speaker agnostic approach to spatialisation in electroacoustic music. In *Proceedings of the 21st Sound and Music Computing Conference (SMC 2024)*. Porto.",
    "Einbond, A. (2017). Mapping the Klangdom live: Cartographies for piano with two performers and electronics. *Computer Music Journal, 41*(1), 61–75.",
    "Einbond, A., & Schwarz, D. (2010). Spatializing timbre with corpus-based concatenative synthesis. In *Proceedings of the International Computer Music Conference (ICMC 2010)*. New York.",
    "Ellberger, E., Toro Pérez, G., Cavaliero, L., Schütt, J., Zoia, G., & Zimmermann, B. (2016). Taxonomy and notation of spatialization. In *Proceedings of the International Conference on Technologies for Music Notation and Representation (TENOR 2016)*. Cambridge.",
    "Gatti, A. M., & Fiorini, M. (2025). Spatial awareness and influence for co-creative agents: Introducing automated corpus spatialization in Somax2. In *Proceedings of the Sound and Music Computing Conference (SMC 2025)*. Graz.",
    "Ghisi, D. (2017). *Music across music: Towards a corpus-based, interactive computer-aided composition* [Doctoral dissertation, Université Pierre et Marie Curie, IRCAM]. HAL tel-01880061.",
    "Kendall, G. S., & Ardila, M. (2008). The artistic play of spatial organization: Spatial attributes, scene analysis and auditory spatial schemata. In *Computer Music Modeling and Retrieval: Sense of Sounds (CMMR 2007)* (Lecture Notes in Computer Science, Vol. 4969). Springer.",
    "Kim-Boyle, D. (2008). Spectral spatialization: An overview. In *Proceedings of the International Computer Music Conference (ICMC 2008)*. Belfast.",
    "Kitahara, T. (2010). Mid-level representations of musical audio signals for music information retrieval. In Z. W. Raś & A. A. Wieczorkowska (Eds.), *Advances in music information retrieval* (pp. 65–91). Springer.",
    "Lee, K. J. M. (2026). Resonance and depth: Composing timbral identity and spatial form in an artist-in-the-loop co-creative multi-agent percussive performance. In *Proceedings of Timbre 2026, 4th International Conference on Timbre*. Montréal.",
    "McKay, C., & Fujinaga, I. (2006). jSymbolic: A feature extractor for MIDI files. In *Proceedings of the International Computer Music Conference (ICMC 2006)*.",
    "Normandeau, R. (2009). Timbre spatialisation: The medium is the space. *Organised Sound, 14*(3), 277–285.",
    "Perez Gonzalez, E., & Reiss, J. D. (2010). A real-time semiautonomous audio panning system for music mixing. *EURASIP Journal on Advances in Signal Processing, 2010*, 436895.",
    "Smalley, D. (2007). Space-form and the acousmatic image. *Organised Sound, 12*(1), 35–58.",
    "Wolstanholme, L., Vahidi, C., & McPherson, A. (2023). Hearing from within a sound: A series of techniques for deconstructing and spatialising timbre. In *Proceedings of the AES International Conference on Spatial and Immersive Audio*. Huddersfield.",
]
RPR_HEAD = '<w:rPr><w:rFonts w:ascii="Academico" w:hAnsi="Academico"/><w:b/><w:bCs/><w:lang w:val="en-GB"/></w:rPr>'
bib = new_par("References", '<w:keepNext/><w:spacing w:before="360" w:after="120" w:line="276" w:lineRule="auto"/>', RPR_HEAD)
for ref in REFS:
    bib += new_par(ref, '<w:spacing w:after="80" w:line="276" w:lineRule="auto"/><w:ind w:left="720" w:hanging="720"/>', RPR10)
t0 = doc.rindex("<w:tbl>")
end_tbl = doc.index("</w:tbl>", t0) + len("</w:tbl>")
assert "What happens in space" in visible(doc[t0:end_tbl]), "the last table is not the one of 5.1"
doc = doc[:end_tbl] + bib + doc[end_tbl:]

(D / "document.xml").write_text(doc, encoding="utf-8")
print("tracked changes done,", len(REFS), "references; ids up to", _next[0])
