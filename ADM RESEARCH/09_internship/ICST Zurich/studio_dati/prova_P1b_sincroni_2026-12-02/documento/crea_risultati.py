"""Crea Prova_P1_risultati_sessione1_2026-12-02.docx (risultati intermedi della prova P1 v1.1). 2 dicembre 2026.

Uso: prima "ADM RESEARCH/.venv/bin/python" dati_risultati.py (numeri e figura), poi
     "PHD - VScode/.venv/bin/python" crea_risultati.py      (serve python-docx)
Gli stili e gli aiuti sono copiati da crea_documento.py, perche' i due documenti abbiano lo stesso aspetto.
"""
import json
import csv
import re
from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

QUI = Path(__file__).resolve().parent
PROVA = QUI.parent
USCITA = PROVA / "Prova_P1_risultati_sessione1_2026-12-02.docx"

BLU = RGBColor(0x1F, 0x3A, 0x5F)
GRIGIO = RGBColor(0x55, 0x55, 0x55)
FONT = "Calibri"
MONO = "Menlo"

doc = Document()

# ------------------------------------------------------------------------------------------------
# stili
# ------------------------------------------------------------------------------------------------
st = doc.styles
normal = st["Normal"]
normal.font.name = FONT
normal.font.size = Pt(11)
normal.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
lang = OxmlElement("w:lang")
lang.set(qn("w:val"), "it-IT")
normal.element.rPr.append(lang)
normal.paragraph_format.space_after = Pt(6)
normal.paragraph_format.line_spacing = 1.12

for nome, size, before, after in (("Title", 24, 0, 4), ("Heading 1", 15, 18, 6), ("Heading 2", 12.5, 12, 4),
                                  ("Heading 3", 11, 10, 3)):
    s = st[nome]
    s.font.name = FONT
    s.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    s.element.rPr.rFonts.set(qn("w:ascii"), FONT)
    s.element.rPr.rFonts.set(qn("w:hAnsi"), FONT)
    s.font.size = Pt(size)
    s.font.bold = True
    s.font.italic = False
    s.font.color.rgb = BLU
    s.paragraph_format.space_before = Pt(before)
    s.paragraph_format.space_after = Pt(after)
    s.paragraph_format.keep_with_next = True
st["Title"].font.bold = True
for nome in ("List Bullet", "List Number"):
    st[nome].font.name = FONT
    st[nome].font.size = Pt(11)
    st[nome].paragraph_format.space_after = Pt(3)

sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
for lato in ("left_margin", "right_margin"):
    setattr(sec, lato, Cm(2.3))
sec.top_margin, sec.bottom_margin = Cm(2.0), Cm(2.0)


def campo_pagina(par):
    r = par.add_run()
    for tipo, testo in (("begin", None), (None, "PAGE"), ("end", None)):
        if tipo:
            el = OxmlElement("w:fldChar")
            el.set(qn("w:fldCharType"), tipo)
        else:
            el = OxmlElement("w:instrText")
            el.set(qn("xml:space"), "preserve")
            el.text = testo
        r._r.append(el)
    r.font.size = Pt(8.5)
    r.font.color.rgb = GRIGIO


def piede(sezione):
    p = sezione.footer.paragraphs[0]
    p.text = ""
    r = p.add_run("Prova P1 · risultati della prima sessione (T01–T20) · 2 dicembre 2026 · pagina ")
    r.font.size = Pt(8.5)
    r.font.color.rgb = GRIGIO
    campo_pagina(p)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER


piede(sec)

# ------------------------------------------------------------------------------------------------
# testo con **grassetto**, *corsivo*, `codice`
# ------------------------------------------------------------------------------------------------
TOKEN = re.compile(r"(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)")


def runs(par, testo, size=None, colore=None):
    for pezzo in TOKEN.split(testo):
        if not pezzo:
            continue
        if pezzo.startswith("**"):
            r = par.add_run(pezzo[2:-2])
            r.bold = True
        elif pezzo.startswith("`"):
            r = par.add_run(pezzo[1:-1])
            r.font.name = MONO
            r._element.rPr.rFonts.set(qn("w:eastAsia"), MONO)
            r.font.size = Pt((size or 11) - 2)
        elif pezzo.startswith("*"):
            r = par.add_run(pezzo[1:-1])
            r.italic = True
        else:
            r = par.add_run(pezzo)
        if size and not pezzo.startswith("`"):
            r.font.size = Pt(size)
        if colore:
            r.font.color.rgb = colore
    return par


def P(testo, size=None, colore=None, after=None, align=None, keep=False, indent=None):
    p = doc.add_paragraph()
    runs(p, testo, size, colore)
    if after is not None:
        p.paragraph_format.space_after = Pt(after)
    if align:
        p.alignment = align
    if keep:
        p.paragraph_format.keep_with_next = True
    if indent is not None:
        p.paragraph_format.left_indent = Cm(indent)
    return p


def B(testo, livello=0):
    p = doc.add_paragraph(style="List Bullet")
    runs(p, testo)
    if livello:
        p.paragraph_format.left_indent = Cm(0.63 + 0.6 * livello)
    return p


def PASSO(n, testo, dettagli=()):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(0.75)
    p.paragraph_format.first_line_indent = Cm(-0.75)
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run(f"{n}.\t")
    r.bold = True
    r.font.color.rgb = BLU
    p.paragraph_format.tab_stops.add_tab_stop(Cm(0.75))
    runs(p, testo)
    for d in dettagli:
        q = doc.add_paragraph(style="List Bullet")
        q.paragraph_format.left_indent = Cm(1.35)
        q.paragraph_format.space_after = Pt(2)
        runs(q, d)
    return p


def H(testo, livello=1, nuova_pagina=False):
    h = doc.add_heading(testo, level=livello)
    if nuova_pagina:
        h.paragraph_format.page_break_before = True
    return h


# ------------------------------------------------------------------------------------------------
# tabelle
# ------------------------------------------------------------------------------------------------
def sfondo(cella, colore):
    tcPr = cella._tc.get_or_add_tcPr()
    for vecchio in tcPr.findall(qn("w:shd")):
        tcPr.remove(vecchio)
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), colore)
    tcPr.append(shd)


def bordi(tabella, colore="B8C2CF", size=4, interni=True):
    tblPr = tabella._tbl.tblPr
    b = OxmlElement("w:tblBorders")
    lati = ["top", "left", "bottom", "right"] + (["insideH", "insideV"] if interni else [])
    for lato in lati:
        e = OxmlElement(f"w:{lato}")
        e.set(qn("w:val"), "single")
        e.set(qn("w:sz"), str(size))
        e.set(qn("w:space"), "0")
        e.set(qn("w:color"), colore)
        b.append(e)
    tblPr.append(b)


def margini_celle(tabella, alto=50, lato=90):
    tblPr = tabella._tbl.tblPr
    m = OxmlElement("w:tblCellMar")
    for nome, v in (("top", alto), ("bottom", alto), ("left", lato), ("right", lato)):
        e = OxmlElement(f"w:{nome}")
        e.set(qn("w:w"), str(v))
        e.set(qn("w:type"), "dxa")
        m.append(e)
    tblPr.append(m)


def ripeti_testa(riga):
    trPr = riga._tr.get_or_add_trPr()
    e = OxmlElement("w:tblHeader")
    e.set(qn("w:val"), "true")
    trPr.append(e)


def non_spezzare(riga):
    trPr = riga._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:cantSplit"))


def altezza(riga, cm, regola="atLeast"):
    trPr = riga._tr.get_or_add_trPr()
    h = OxmlElement("w:trHeight")
    h.set(qn("w:val"), str(int(cm * 567)))
    h.set(qn("w:hRule"), regola)
    trPr.append(h)


def tabella(righe, larghezze, testa=True, size=9.5, zebra=False, allinea=None, grassetto_prima=False, unita=True,
            margine_alto=50):
    t = doc.add_table(rows=len(righe), cols=len(larghezze))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    bordi(t)
    margini_celle(t, alto=margine_alto)
    for i, riga in enumerate(righe):
        non_spezzare(t.rows[i])
        for j, testo in enumerate(riga):
            c = t.cell(i, j)
            c.width = Cm(larghezze[j])
            c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            p = c.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.05
            parti = str(testo).split("\n")
            for k, parte in enumerate(parti):
                if k:
                    p = c.add_paragraph()
                    p.paragraph_format.space_after = Pt(0)
                    p.paragraph_format.line_spacing = 1.05
                runs(p, parte, size=size, colore=RGBColor(0xFF, 0xFF, 0xFF) if (testa and i == 0) else None)
                if testa and i == 0:
                    for r in p.runs:
                        r.bold = True
                elif grassetto_prima and j == 0:
                    for r in p.runs:
                        r.bold = True
                if allinea and allinea[j] == "c":
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            if testa and i == 0:
                sfondo(c, "1F3A5F")
            elif zebra and i % 2 == 0:
                sfondo(c, "F1F4F8")
    if testa:
        ripeti_testa(t.rows[0])
    if unita:                                   # la tabella non si spezza fra due pagine
        for riga in t.rows[:-1]:
            for c in riga.cells:
                for p in c.paragraphs:
                    p.paragraph_format.keep_with_next = True
    # larghezze anche sulla griglia
    grid = t._tbl.tblGrid
    for j, gc in enumerate(grid.findall(qn("w:gridCol"))):
        gc.set(qn("w:w"), str(int(larghezze[j] * 567)))
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


def riquadro(paragrafi, colore="EEF2F7", larghezza=16.4, size=10.5):
    t = doc.add_table(rows=1, cols=1)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    bordi(t, colore="9FB0C6", size=6, interni=False)
    margini_celle(t, alto=110, lato=160)
    c = t.cell(0, 0)
    c.width = Cm(larghezza)
    sfondo(c, colore)
    for k, testo in enumerate(paragrafi):
        p = c.paragraphs[0] if k == 0 else c.add_paragraph()
        p.paragraph_format.space_after = Pt(4)
        runs(p, testo, size=size)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


def didascalia(testo, sopra=True):
    p = P(testo, size=9, colore=GRIGIO, after=3 if sopra else 10, keep=sopra)
    return p



# ---- CORPO ----
R = json.loads((QUI / "risultati_dati.json").read_text())
QB, QR = R["qual"]["brillantezza"], R["qual"]["rumorosita"]
NL = {"C0": "un punto (C0)", "A": "accordo (A)", "X": "contraddizione (X)"}


def num(x, d=2, segno=False):
    if x is None:
        return "–"
    s = f"{x:+.{d}f}" if segno else f"{x:.{d}f}"
    return s.replace("-", "−").replace(".", ",")


def tst(t, segno=True):
    if not t["n"]:
        return "nessuna coppia"
    return f"{num(t['m'], 2, segno)} (n = {t['n']}, p = {num(t['p'], 2)}; minimo {num(t['pmin'], 3)})"


def conta(per, c):
    return per["div"].get(c, 0)


senza_R = sum(QR["per"][l]["rapp"].get("senza", 0) for l in ("C0", "A", "X"))
b_ok_tutti = sum(QB["per"][l]["rapp_ok"] for l in ("C0", "A", "X"))

# titolo -----------------------------------------------------------------------------------------
t = doc.add_paragraph(style="Title")
t.add_run("Prova P1: risultati della prima sessione")
P("Brillantezza e rumorosità in un cerchio di otto altoparlanti · versione 1.1, attacchi sincroni · prove "
  f"T01–T20 di {R['n_tot']}", size=13.5, colore=BLU, after=10)
P("Risultati intermedi · 2 dicembre 2026, aula ICST · un ascoltatore, l'autore", size=10, colore=GRIGIO, after=1)
P("Lorenzo Marra · visiting all'ICST, Zurigo · paper *L'analisi del timbro come strumento per comporre lo spazio "
  "immersivo* · protocollo: `Prova_P1_v1.1_attacchi_sincroni.docx`", size=10, colore=GRIGIO, after=12)

riquadro([
    "**In sintesi**",
    "**Con attacchi sincroni la disposizione non cambia come si dividono i quattro suoni.** Da un punto, in "
    "accordo e in contraddizione le risposte si distribuiscono quasi allo stesso modo, per la brillantezza e per "
    "la rumorosità.",
    f"**Per la brillantezza la disposizione si riconosce:** rapporto giusto in {QB['rapp_AX']['ok']} prove su "
    f"{QB['rapp_AX']['n']} in accordo e contraddizione, e \"senza\" in {QB['per']['C0']['rapp_ok']} su "
    f"{QB['per']['C0']['n']} da un punto. Lo spazio si sente come rapporto, ma non raggruppa.",
    "**I gruppi misti (V) non vengono dallo spazio:** compaiono anche quando i quattro suoni escono da un solo "
    "altoparlante. La causa più probabile è l'altezza: le coppie di timbro sono a incastro, quindi i due gravi e "
    "i due acuti sono misti.",
    f"**Per la rumorosità nemmeno il rapporto si riconosce** ({QR['rapp_AX']['ok']} su {QR['rapp_AX']['n']}).",
    f"**Sono risultati intermedi:** {R['n']} prove su {R['n_tot']}, da 1 a 4 coppie per confronto. Con così "
    "poche coppie nessun test può arrivare a p < 0,05: i numeri descrivono, non decidono.",
], size=10.5)

# 1 ---------------------------------------------------------------------------------------------
H("1. Che cosa è stato fatto")
P("La prova chiede se, quando due coppie di suoni differiscono per una sola qualità, la loro disposizione negli "
  "otto altoparlanti cambia chi sta con chi e quanto si apre il suono. Quattro suoni di sintesi ripetono "
  "ciascuno una nota fissa su una settima diminuita (220, 262, 311 e 370 Hz); due differiscono dagli altri due "
  "per brillantezza o per rumorosità, e le coppie di timbro sono a incastro (220 con 311, 262 con 370). Gli "
  "stessi suoni suonano in tre disposizioni: tutti da un punto (C0), i simili su altoparlanti vicini (accordo, "
  "A), i simili ai lati opposti (contraddizione, X). Metodo, criteri e analisi sono nel protocollo.")
didascalia("Tabella 1. Svolgimento della sessione.")
tabella([
    ["Passo", "Che cosa", "Esito"],
    ["Pratica v1.0", "3 prove, ritmi indipendenti", "le coppie si formano sempre per timbro, anche da un punto; "
                                                     "lo spazio cambia solo la forma dei gruppi → versione 1.1"],
    ["Pratica v1.1", "4 prove, attacchi sincroni", "brillantezza fusa, rumorosità divisa per timbro (§2)"],
    ["Prove T01–T20", "blocco 1, ordine casuale e segreto", f"{R['n']} risposte complete; note vuote"],
    ["Controllo cieco", "formato e varietà delle risposte, senza la chiave",
     "qualità 20 su 20, risposte varie; la V compare anche fuori dalla contraddizione → analisi H2b fissata "
     "prima della chiave"],
    ["Chiave", "aperta alle 19:29 su richiesta di chi ascolta", "letta solo nei totali per disposizione (§3)"],
], [3.0, 5.0, 8.4], size=9.5, grassetto_prima=True)

# 2 ---------------------------------------------------------------------------------------------
H("2. Le prove di pratica")
P("Le prove di pratica hanno condizioni note. Le prime tre, con la versione 1.0, hanno mostrato il limite del "
  "primo disegno: con ritmi indipendenti le quattro voci restano sempre distinte, le coppie si formano per "
  "timbro anche da un punto e la misura satura. Lo spazio cambiava solo la forma dei gruppi: compatti in "
  "accordo, sparsi e mobili fra le casse in contraddizione.", keep=True)
didascalia("Tabella 2. Pratica con la versione 1.0 (ritmi indipendenti).")
tabella([
    ["Prova", "Condizione", "Coppie unite", "Gruppi", "Separazione", "Rapporto"],
    ["1", "brillantezza, accordo", "2", "2", "5", "con (giusto)"],
    ["2", "rumorosità, contraddizione", "2", "2", "4", "contro (giusto)"],
    ["3", "brillantezza, un punto", "2", "2", "5", "senza (giusto)"],
], [1.4, 4.6, 2.4, 1.8, 2.4, 3.8], size=9.5, allinea=["c", None, "c", "c", "c", None])
COND = {"PROVA 1": ("brillantezza, accordo", "con"), "PROVA 2": ("rumorosità, contraddizione", "contro"),
        "PROVA 3": ("brillantezza, un punto", "senza"), "PROVA 4": ("rumorosità, accordo", "con")}
P("Con gli attacchi sincroni (versione 1.1) la brillantezza si fonde in una massa e la rumorosità si divide per "
  "timbro. Un rumore e un suono armonico restano distinti anche se attaccano insieme: l'armonicità li separa.",
  keep=True)
didascalia("Tabella 3. Pratica con la versione 1.1 (attacchi sincroni), ascoltata di seguito.")
tabella([["Prova", "Condizione", "Qualità", "Divisione", "Separazione", "Rapporto (atteso)"]]
        + [[p["prova"].split()[1], COND[p["prova"]][0], p["qs"], p["div"], p["sep"],
            f"{p['rapp']} ({COND[p['prova']][1]})"] for p in R["pratica"]],
        [1.4, 4.6, 1.8, 2.2, 2.4, 4.0], size=9.5, allinea=["c", None, "c", "c", "c", None])

# 3 ---------------------------------------------------------------------------------------------
H("3. Le prove T01–T20")
P(f"La qualità è riconosciuta in {R['qualita_ok']} prove su {R['n']}. Delle {R['n']} prove, {QB['n']} sono di "
  f"brillantezza e {QR['n']} di rumorosità; per disposizione ce ne sono da 2 a 4 (tabelle 4 e 5, figura 1). I totali per "
  "disposizione sono tutto ciò che si è letto della chiave: la corrispondenza prova per prova resta chiusa fino "
  "alla fine del blocco 2.")


def righe_q(Q):
    out = []
    for l in ("C0", "A", "X"):
        per = Q["per"][l]
        out.append([NL[l], str(per["n"]), str(conta(per, "M")), str(conta(per, "S")), str(conta(per, "V")),
                    num(per["sep_media"], 1), f"{per['rapp_ok']} su {per['n']}"])
    return out


TESTA_Q = ["Disposizione", "n", "M", "S", "V", "Separazione media", "Rapporto giusto"]
LARG_Q = [3.8, 1.2, 1.2, 1.2, 1.2, 3.6, 4.2]
ALL_Q = [None, "c", "c", "c", "c", "c", "c"]
didascalia("Tabella 4. Brillantezza: divisione, separazione e rapporto per disposizione.")
tabella([TESTA_Q] + righe_q(QB), LARG_Q, size=9.5, allinea=ALL_Q, grassetto_prima=True)
didascalia("Tabella 5. Rumorosità: divisione, separazione e rapporto per disposizione.")
tabella([TESTA_Q] + righe_q(QR), LARG_Q, size=9.5, allinea=ALL_Q, grassetto_prima=True)
P("Nessuna prova ha avuto le risposte 3a, 3b, 4 o ?. Rapporto giusto: \"con\" in accordo, \"contro\" in "
  "contraddizione, \"senza\" da un punto.", size=9.5, colore=GRIGIO)
didascalia("Figura 1. Divisione dei quattro suoni (sopra) e separazione (sotto) per disposizione. In alto ogni "
           "barra somma le prove di una disposizione; in basso ogni punto è una prova e il tratto è la media.")
doc.add_picture(str(QUI / "figura_risultati.png"), width=Cm(16.0))
doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
doc.add_paragraph().paragraph_format.space_after = Pt(2)

H("3.1 I confronti del protocollo", 2)
P("Le coppie di prove sono appaiate per rotazione, ruolo e blocco: con 20 prove ne sono complete da 1 a 4 per "
  "confronto. Il \"minimo\" è il p più piccolo che quel numero di coppie permette, anche con tutte le risposte "
  "nella direzione attesa.", keep=True)
didascalia("Tabella 6. Confronti preregistrati (H1–H3) ed esplorativo (H2b), per qualità.")
tabella([
    ["Confronto", "Che cosa chiede", "Brillantezza", "Rumorosità"],
    ["H1 · T(A) − T(X)", "lo spazio cambia chi sta con chi?", tst(QB["H1"]), tst(QR["H1"])],
    ["H2 · in X, S contro V", "vince il timbro o lo spazio?", f"S {QB['H2']['S']}, V {QB['H2']['V']}",
     f"S {QR['H2']['S']}, V {QR['H2']['V']}"],
    ["H2b · V in X − V in A", "quanta V viene dallo spazio?", tst(QB["H2b_XA"]), tst(QR["H2b_XA"])],
    ["H2b · V in X − V in C0", "", tst(QB["H2b_XC"]), tst(QR["H2b_XC"])],
    ["H3 · separazione A − C0", "lo spazio apre il suono?", tst(QB["H3_AC"]), tst(QR["H3_AC"])],
    ["H3 · separazione X − C0", "", tst(QB["H3_XC"]), tst(QR["H3_XC"])],
    ["Rapporto in A e X", "la disposizione si riconosce?",
     f"{QB['rapp_AX']['ok']} su {QB['rapp_AX']['n']} (p = {num(QB['rapp_AX']['p'], 3)})",
     f"{QR['rapp_AX']['ok']} su {QR['rapp_AX']['n']} (p = {num(QR['rapp_AX']['p'], 2)})"],
], [3.6, 3.8, 4.5, 4.5], size=8.5, grassetto_prima=True)
P("T conta il raggruppamento per timbro: S = 1; 3a e 3b = 0,5; M, V, 4 e ? = 0. H1, H2b e H3 A − C0 sono "
  "unilaterali, H3 X − C0 bilaterale; permutazione esatta a segni scambiati. Rapporto: binomiale contro 1/2.",
  size=9.5, colore=GRIGIO)

# 4 ---------------------------------------------------------------------------------------------
H("4. Che cosa dicono")
P(f"**1. La divisione non segue lo spazio.** In entrambe le qualità le tre disposizioni hanno quasi le stesse "
  f"risposte: per la rumorosità M {conta(QR['per']['C0'], 'M')}, {conta(QR['per']['A'], 'M')} e "
  f"{conta(QR['per']['X'], 'M')} in C0, A e X; per la brillantezza V {conta(QB['per']['C0'], 'V')}, "
  f"{conta(QB['per']['A'], 'V')} e {conta(QB['per']['X'], 'V')}. Con attacchi sincroni i quattro suoni si "
  "organizzano per altezza e timbro prima che lo spazio entri in gioco. È ciò che la letteratura prevede per "
  "suoni simultanei: la posizione è un indizio debole di raggruppamento (Culling e Summerfield 1995; Bregman "
  "1990), e l'orecchio prima forma gli oggetti, poi li localizza (Darwin e Hukin 1999).")
P(f"**2. La V misura anche altro.** Da un punto solo lo spazio non può formare gruppi misti, eppure la "
  f"brillantezza in C0 ha {conta(QB['per']['C0'], 'V')} V su {QB['per']['C0']['n']} e la rumorosità "
  f"{conta(QR['per']['C0'], 'V')} su {QR['per']['C0']['n']}. La categoria raccoglie gruppi misti di qualsiasi "
  "origine; con le coppie a incastro la più probabile è l'altezza, i due gravi contro i due acuti. Solo "
  "l'eccesso di V in contraddizione si può attribuire allo spazio (H2b): per ora è di "
  f"{num(QB['H2b_XA']['m'], 2)} rispetto all'accordo, cioè una prova, e nullo rispetto al punto.")
P(f"**3. Lo spazio si sente come rapporto.** Per la brillantezza il rapporto è giusto in {b_ok_tutti} prove su "
  f"{QB['n']}, punto compreso: chi ascolta sa dire dove stanno i simili, ma li raggruppa allo stesso modo. Per "
  "la composizione vuol dire che accordo e contraddizione sono leggibili come relazione fra timbro e posizione, "
  "non come un'altra organizzazione della scena.")
P(f"**4. Con il rumore il rapporto si perde.** Nelle prove di rumorosità la risposta \"senza\" compare "
  f"{senza_R} volte su {QR['n']}, e in accordo e contraddizione il rapporto è giusto {QR['rapp_AX']['ok']} volte "
  f"su {QR['rapp_AX']['n']}, come a caso. Due rumori diversi da due altoparlanti danno probabilmente "
  "un'immagine larga e poco localizzabile, come accade con segnali decorrelati (Kendall 2010).")
P(f"**5. Lo spazio non apre il suono in modo chiaro.** Per la brillantezza la separazione più alta è proprio da "
  f"un punto ({num(QB['per']['C0']['sep_media'], 1)}, contro {num(QB['per']['A']['sep_media'], 1)} in accordo); "
  f"per la rumorosità l'accordo supera il punto di {num(QR['H3_AC']['m'], 2)}, meno della soglia di un punto "
  "che il protocollo chiede per dire che lo spazio apre il suono (C1b).")
P("**6. Pratica e prove T non coincidono.** In pratica la brillantezza era una massa e la rumorosità si "
  f"divideva; nelle prove T la brillantezza non è mai M e la rumorosità è M {sum(conta(QR['per'][l], 'M') for l in ('C0', 'A', 'X'))} "
  f"volte su {QR['n']}. L'ascolto può essersi fatto più analitico dopo la pratica, oppure quattro prove di "
  "pratica sono poche per fissare un criterio. Il blocco 2 dirà se le risposte sono stabili (C3).")
riquadro([
    "**Per il paper.** Il quadro va nella direzione che il paper già scrive in §2.6: lo spazio non decide i "
    "raggruppamenti, li sposta solo dove timbro e attacchi lasciano il campo aperto. Con un accordo sincrono il "
    "campo lo occupano l'altezza e il timbro. Se il blocco 2 lo conferma, per D1 la regola si sente come rapporto "
    "ma non organizza la scena; per A1 la finestra in cui lo spazio sposta i gruppi va cercata in tessiture dove "
    "né l'altezza né la sincronia decidono prima.",
], size=10)

# 5 ---------------------------------------------------------------------------------------------
H("5. Limiti")
B(f"**Numeri piccoli.** {R['n']} prove su {R['n_tot']}: il blocco 1 si ferma a T20 e il blocco 2 non è ancora "
  "fatto. Da 1 a 4 coppie per confronto: nessun criterio del protocollo si può ancora valutare.")
B("**Un solo ascoltatore**, l'autore: esperto, ascolta in modo analitico, conosce le ipotesi ma non l'ordine. "
  "I risultati tarano le scelte dello studio, non descrivono la percezione in generale.")
B("**Chiave aperta a metà.** Si sono letti solo i totali per disposizione. I totali però lasciano dedurre la "
  "composizione delle quattro prove che chiudono il blocco 1 (T21–T24): nell'analisi finale si guardano i "
  "risultati anche senza quelle quattro. L'ordine del blocco 2 resta segreto.")
B("**Note vuote.** Non sappiamo ancora che cosa teneva insieme i gruppi V: l'altezza è un'ipotesi.")
B("**La categoria V mescola spazio e altezza** (punto 2 di §4). H2b la separa solo in parte.")

# 6 ---------------------------------------------------------------------------------------------
H("6. Prossimi passi")
B("**3 dicembre:** T21–T48, circa 15 minuti. Stesse categorie del blocco 1; nelle note, per ogni prova, che "
  "cosa tiene insieme ogni gruppo (zona, altezza o timbro) e dove sta la massa.")
B("**Analisi completa** con i criteri preregistrati e con H2b, con e senza T21–T24. Risultati nel paper (§4.5), "
  "nel registro, nel protocollo e nella tesi.")
B("**Se il quadro resta piatto** (da decidere dopo l'analisi): prima dell'asincronia va trattata l'altezza. Due "
  "strade: misurarla, con una condizione in cui le coppie di timbro coincidono con gravi e acuti invece di "
  "incastrarsi; oppure renderla neutra, con note più vicine. Poi la sonda con piccoli scarti fra le voci, e "
  "dopo i suoni complessi.")

H("Riferimenti")
for r in (
    "Bregman, A. S. (1990). *Auditory Scene Analysis: The Perceptual Organization of Sound*. MIT Press.",
    "Culling, J. F., Summerfield, Q. (1995). Perceptual separation of concurrent speech sounds: Absence of "
    "across-frequency grouping by common interaural delay. *Journal of the Acoustical Society of America*, "
    "98(2), 785–797.",
    "Darwin, C. J., Hukin, R. W. (1999). Auditory objects of attention: The role of interaural time differences. "
    "*Journal of Experimental Psychology: Human Perception and Performance*, 25(3), 617–629.",
    "Kendall, G. S. (2010). Spatial Perception and Cognition in Multichannel Audio for Electroacoustic Music. "
    "*Organised Sound*, 15(3), 228–238.",
    "Smith, P. L., Little, D. R. (2018). Small is beautiful: In defense of the small-N design. *Psychonomic "
    "Bulletin & Review*, 25(6), 2083–2101.",
):
    p = P(r, size=9.5, after=3)
    p.paragraph_format.left_indent = Cm(0.6)
    p.paragraph_format.first_line_indent = Cm(-0.6)

P("File: `studio_dati/prova_P1b_sincroni_2026-12-02/` · scheda `scheda_risposte_compilata.csv` · totali "
  "`analisi/report_intermedio_20_prove.md` · numeri e figura `documento/dati_risultati.py` · questo documento "
  "`documento/crea_risultati.py`.", size=9, colore=GRIGIO)

doc.core_properties.title = "Prova P1: risultati della prima sessione (T01–T20)"
doc.core_properties.author = "Lorenzo Marra"
doc.core_properties.language = "it-IT"
doc.save(USCITA)
print(USCITA)
