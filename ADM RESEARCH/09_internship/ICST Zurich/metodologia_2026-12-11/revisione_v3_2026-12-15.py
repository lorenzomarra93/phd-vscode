"""Version 3 of "Documento ICST metodologia" (15 December 2026, from v2 of 16:20).
Lorenzo asked for unclear passages and sentences that sound written by an AI (review in revisione_documento_v2_2026-12-15.md).
Text changes as Word tracked changes (author "Claude"), so Lorenzo accepts or rejects each one; design questions as
Word comments in Italian, because they are his decisions (two or three versions in section 5, procedure, controls).
Usage: python revisione_v3_2026-12-15.py <unpacked docx dir, after merge_runs.py> <path of comment.py>
Checked against: pipeline/timbro_spazio3.py (vicinanza_temporale: median inter-onset interval of both tracks over
2 x memory, halved, capped at 1 s; 35 ms = together) and pipeline/somiglianza.py (Bark bands, energy^0.23, normalised)."""
import re
import subprocess
import sys
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(sys.argv[1])
COMMENT_PY = sys.argv[2]
D = ROOT / "word"
AUTHOR, DATE = "Claude", "2026-12-15T17:30:00Z"


def load():
    # Word's cached page-break marks split a run in two; they are layout cache, not content
    return (D / "document.xml").read_text(encoding="utf-8").replace("</w:t><w:lastRenderedPageBreak/><w:t xml:space=\"preserve\">", "").replace("<w:lastRenderedPageBreak/>", "")


doc = load()
used = {int(x) for x in re.findall(r'w:id="(\d+)"', doc)}
_next = [max(used | {9500})]


def nid():
    _next[0] += 1
    return _next[0]


def paragraphs():
    return list(re.finditer(r"<w:p\b[^>]*/>|<w:p[ >].*?</w:p>", doc, re.S))


def visible(xml):
    return re.sub(r"<[^>]+>", "", xml)


def find_par(marker):
    hits = [m for m in paragraphs() if marker in visible(m.group(0))]
    assert len(hits) == 1, (marker, len(hits))
    return hits[0]


RUN = re.compile(r'<w:r\b[^>]*>(<w:rPr>(?:(?!</w:rPr>).)*</w:rPr>)?<w:t(?: [^>]*)?>([^<]*)</w:t></w:r>', re.S)


def plain(rpr, text):
    return f'<w:r>{rpr}<w:t xml:space="preserve">{text}</w:t></w:r>' if text else ""


def ins(rpr, text):
    return (f'<w:ins w:id="{nid()}" w:author="{AUTHOR}" w:date="{DATE}"><w:r>{rpr}'
            f'<w:t xml:space="preserve">{escape(text)}</w:t></w:r></w:ins>')


def dele(rpr, text):
    return (f'<w:del w:id="{nid()}" w:author="{AUTHOR}" w:date="{DATE}"><w:r>{rpr}'
            f'<w:delText xml:space="preserve">{text}</w:delText></w:r></w:del>')


def track(marker, old, new, anchor=None):
    """Replace old with new as tracked changes; with old empty, insert new right after anchor."""
    global doc
    pm = find_par(marker)
    p = pm.group(0)
    key = escape(old if old else anchor)
    runs = [r for r in RUN.finditer(p) if key in r.group(2)]
    assert len(runs) == 1, (marker[:40], (old or anchor)[:40], len(runs))
    r = runs[0]
    rpr, t = r.group(1) or "", r.group(2)
    assert t.count(key) == 1, (old or anchor)
    i = t.index(key)
    if old:
        new_run = plain(rpr, t[:i]) + dele(rpr, key) + (ins(rpr, new) if new else "") + plain(rpr, t[i + len(key):])
    else:
        j = i + len(key)
        new_run = plain(rpr, t[:j]) + ins(rpr, new) + plain(rpr, t[j:])
    doc = doc[:pm.start()] + p[:r.start()] + new_run + p[r.end():] + doc[pm.end():]


def delete_par(marker):
    """Delete a whole paragraph: every run in w:del and the paragraph mark deleted."""
    global doc
    pm = find_par(marker)
    p = pm.group(0)
    p = RUN.sub(lambda r: dele(r.group(1) or "", r.group(2)), p)
    mark = f'<w:del w:id="{nid()}" w:author="{AUTHOR}" w:date="{DATE}"/>'
    if "<w:pPr>" in p and re.search(r"<w:pPr>.*?<w:rPr>", p, re.S) and "</w:rPr></w:pPr>" in p:
        p = re.sub(r"(<w:pPr>(?:(?!</w:pPr>).)*?<w:rPr>)", r"\1" + mark, p, count=1, flags=re.S)
    else:
        raise AssertionError("paragraph without pPr/rPr: " + marker)
    doc = doc[:pm.start()] + p + doc[pm.end():]


def comment(marker, text):
    """Add a Word comment anchored to the whole paragraph that contains marker."""
    global doc
    (D / "document.xml").write_text(doc, encoding="utf-8")
    out = subprocess.run([sys.executable, COMMENT_PY, str(ROOT), text, "--author", AUTHOR, "--initials", "C"],
                         capture_output=True, text=True, check=True).stdout
    cid = re.search(r"Added comment id=(\d+)", out).group(1)
    doc = load()
    pm = find_par(marker)
    p = pm.group(0)
    head = re.match(r"<w:p\b[^>]*>(<w:pPr>.*?</w:pPr>)?", p, re.S).group(0)
    body = p[len(head):-len("</w:p>")]
    ref = (f'<w:commentRangeEnd w:id="{cid}"/><w:r><w:rPr><w:rStyle w:val="CommentReference"/></w:rPr>'
           f'<w:commentReference w:id="{cid}"/></w:r>')
    doc = doc[:pm.start()] + head + f'<w:commentRangeStart w:id="{cid}"/>' + body + ref + "</w:p>" + doc[pm.end():]


# ---------- 1. sentences that read as AI (aphorisms, "not X. It Y", chiasmus) ----------
track("Listeners, however, do not hear coordinates",
      "Listeners, however, do not hear coordinates. They hear relations: two sounds that merge or come apart, one sound that steps in front of another.",
      "Listeners, however, hear the relations between sounds more than their coordinates: two sounds merge or come apart, one sound covers another.")
track("Listeners, however, do not hear coordinates",
      "so it stays inside the works: they cannot state, let alone test, how space should follow the sounds.",
      "so it stays inside the works and is rarely stated or tested.")
track("The rule does not replace my own spatial writing",
      "The rule does not replace my own spatial writing. It proposes an offset to it, and I keep, correct, reverse or discard each proposal.",
      "The rule proposes an offset to my own spatial writing, and I keep, correct or discard each proposal.")
track("These relations are heard and described",
      "These relations are heard and described, but rarely written as rules.",
      "Composers hear and describe these relations but rarely write them as rules.")
track("Each takes two sounds and returns one number",
      "Each takes two sounds and returns one number for the pair, at every moment: it measures a relation between sounds, not a quality of one of them. A bright sound has a centroid of its own, but it has a spectral overlap only with another sound. This is what the rule needs, since it turns how alike two sounds are into how close they sit in space.",
      "Each takes two sounds and returns one number for the pair at every moment. A bright sound has a centroid of its own, but a spectral overlap only with another sound. The rule needs this value of the pair, because it turns how alike two sounds are into the distance between them.")

# ---------- 2. terms and consistency ----------
# question 2 used "colour and timing", the rest of the document names the two measures
track("A perceptual question serves the main one", "differ between colour and timing?", "differ between the two measures?")
# section 3 called the measures mid-level features, 4.1 then said "unlike the descriptors above"
track("The two measures of this study are mid-level features",
      "one for the vertical axis (spectrum) and one for the time axis (events).",
      "one for the spectrum and one for the events in time. Unlike the descriptors above, they describe pairs of sounds.")
track("Each takes two sounds and returns one number", "Unlike the descriptors above, neither describes a single sound. ", "")

# ---------- 3. facts the reader needs (checked in somiglianza.py and timbro_spazio3.py) ----------
track("The tool cuts each sound into windows of 4096 samples", "", "; the energy in each band is compressed as in a loudness model",
      anchor="the frequency bands of the ear")
track("The tool finds the events of each sound",
      "half the typical interval between events within each sound.",
      "half the median interval between successive events of the two sounds over the last seconds (never more than 1 s).")
track("A carrier option draws all sounds",
      "in agreement, a similar sound reaches it at once, a different one later or never.",
      "in agreement, each sound reaches it after a delay that grows with their difference, so a similar sound arrives at once and a very different one later or never.")
track("A third module, ", "", " This module is not part of the listening study.",
      anchor="as its timbre changes.")

# ---------- 4. section 5: two versions in the text, three in the table; typos ----------
track("I can compare two versions of the same music",
      "I can compare two versions of the same music. In version A I write the movements by hand,  In version B the tool adds its offsets to the same hand-written automation, through the group modules (spectral overlap or temporal proximity).",
      "I can compare three versions of the same music. In version a I write the movements by hand; in versions b and c the tool adds its offsets to the same hand-written automation, through the group modules (spectral overlap or temporal proximity), with the rule in agreement (b) or in contradiction (c).")
track("I can compare two versions of the same music", "identical in A and B;", "identical in all versions;")
track("does the spatial movements fit", "does the spatial movements fit", "do the spatial movements fit")
track("in b and c using the groups descriptors", "in b and c using the groups descriptors with",
      "in b and c the tool uses the group modules, with")
track("where the colours of the sounds move closer and apart", "move closer and apart", "grow closer and further apart")

# ---------- 5. headings, byline, captions ----------
track("Software tool (Reaper plugin for ICST Ambisonic tools)",
      "Software tool (Reaper plugin for ICST Ambisonic tools)", "Software tool: Timbre and Space")
delete_par("The REAPER tool (Timbre and Space)")
track("ICST Visiting", "ICST Visiting", "visiting PhD student, ICST")
track("Figure 3. Temporal proximity", "", ".", anchor="Temporal proximity")
track("Figure 4. Pipeline overview", "", ".", anchor="Pipeline overview")

# ---------- 6. design questions: comments for Lorenzo ----------
comment("Listening study: PROPOSAL",
        "La sezione finisce con la tabella: non dice chi ascolta (quanti, esperti o no), come risponde (scala, scelta forzata), "
        "quante coppie, né come tieni uguale la quantità di movimento fra le versioni. E nella mail non ci sono più domande, "
        "quindi Hanna non sa su cosa darti un parere. Proposta: 5.2 Procedure e 5.3 Questions for you, ripresi in breve da "
        "proposta_validazione_Hanna_2026-12-15.md (5.3, 5.4 e 5.6).")
comment("Each passage exists in three versions",
        "La versione a mano non è un riferimento neutro: anche a orecchio segui i rapporti fra i suoni, quindi 'più fuso di 1a' "
        "dipende da cosa hai fatto in 1a. Il confronto pulito è b contro c: stessa quantità di movimento, segno opposto. "
        "La domanda 2 del §1 ('or ignores it') chiede inoltre una versione che si muova come b ma non segua i suoni "
        "(la C spostata nel tempo). Da decidere: a/b/c, A/B, o b/c + controllo.")
comment("An audio descriptor, also called an audio feature",
        "Per Hanna questa sezione è lunga: i descrittori li conosce. Basterebbero due o tre frasi (i tre livelli di Ghisi) "
        "e il punto che conta per te: le tue due misure valgono per una coppia di suoni.")
comment("The tool cuts each sound into windows of 4096 samples",
        "'Colour' promette più di quanto la misura dia: tu stesso scrivi che dipende dall'altezza (ottava = 0,16). "
        "Suggerisco di usare ovunque 'spectral overlap' e di dire una volta che non separa timbro e altezza.")
comment("Sound morphology to space pipeline",
        "Qui c'è solo la figura. Una frase per dire cosa si legge, e una per 'states, not trajectories', che senza spiegazione "
        "non si capisce.")
comment("Figure 5. The panel of the REAPER tool",
        "Il pannello mostra Strength, Sensitivity, Join, Separate, Memory e una regola continua da −1 a +1; il testo parla "
        "solo del segno. Una riga sui controlli usati nel test, oppure dire che i valori sono fissi.")
comment("Figure 1. Related works",
        "Nella figura il tuo studio non compare. Nel riquadro in alto a destra aggiungerei 'This study: relations → space, "
        "sign chosen by the composer', così il vuoto si vede subito.")

(D / "document.xml").write_text(doc, encoding="utf-8")
print("tracked changes and comments done; ids up to", _next[0])
