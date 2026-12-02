"""Crea Prova_P1_v1.1_attacchi_sincroni.docx (protocollo della prova P1, versione 1.1). 2 dicembre 2026.

Uso: "PHD - VScode/.venv/bin/python" crea_documento.py      (serve python-docx)
Legge le tabelle di verifica e la sessione dai file della prova, cosi' i numeri del documento sono quelli veri.
"""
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
USCITA = PROVA / "Prova_P1_v1.1_attacchi_sincroni.docx"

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
    r = p.add_run("Prova P1 · brillantezza e rumorosità · protocollo v1.1 · 2 dicembre 2026 · pagina ")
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


# ------------------------------------------------------------------------------------------------
# dati dai file della prova
# ------------------------------------------------------------------------------------------------
ver = list(csv.DictReader(open(PROVA / "verifica" / "verifica_qualita.csv")))
pos = list(csv.DictReader(open(PROVA / "sessione" / "sessione_posizioni.csv")))
par = list(csv.DictReader(open(PROVA / "parametri_stimoli.csv")))
acc = list(csv.DictReader(open(PROVA / "verifica" / "accordo_disposizioni.csv")))
RUOLI = {"a": {"A": (1, 3), "B": (2, 4)}, "b": {"A": (2, 4), "B": (1, 3)}}


def intervallo(vals):
    lo, hi = min(vals), max(vals)
    f = lambda v: f"{v:.2f}".replace(".", ",")
    return f(lo) if abs(hi - lo) < 0.005 else f"{f(lo)}–{f(hi)}"


def mmss(s):
    s = float(s)
    return f"{int(s // 60)}:{int(round(s % 60)):02d}"


righe_ver = [["Prova", "Classe", "brillantezza", "rumorosità", "attacco", "densità", "dinamica"]]
NOMI = {("brillantezza", "A"): "A scura", ("brillantezza", "B"): "B brillante",
        ("rumorosita", "A"): "A tonica", ("rumorosita", "B"): "B rumorosa"}
for q in ("brillantezza", "rumorosita"):
    for cl in ("A", "B"):
        sel = [r for r in ver if r["qualita"] == q and int(r["sorgente"]) in RUOLI[r["ruolo"]][cl]]
        riga = ["brillantezza" if q == "brillantezza" else "rumorosità", NOMI[(q, cl)]]
        for k, cat in (("q_brillantezza", "cat_brill"), ("q_rumorosita", "cat_rum"), ("q_attacco", "cat_att"),
                       ("q_densita", "cat_dens"), ("q_dinamica", None)):
            v = intervallo([float(r[k]) for r in sel])
            if cat:
                cats = sorted({r[cat] for r in sel})
                v += f"\ncat. {'/'.join(cats)}"
            riga.append(v)
        righe_ver.append(riga)
lufs = sorted({r["lufs"] for r in par})
picchi = [float(r["picco_dbfs"]) for r in par]
note = [int(r["note"]) for r in par]

acc_val = {r["disposizione"]: f"{float(r['accordo']):+.2f}".replace(".", ",").replace("-", "−") for r in acc}

reg = {r["regione"]: r for r in pos}
t_fine = max(float(r["fine_s"]) for r in pos)

# ------------------------------------------------------------------------------------------------
# DOCUMENTO (versione 1.1)
# ------------------------------------------------------------------------------------------------
t = doc.add_paragraph(style="Title")
t.add_run("Prova P1: brillantezza e rumorosità")
P("Somiglianza di timbro e vicinanza nello spazio in un cerchio di otto altoparlanti · versione 1.1, attacchi "
  "sincroni", size=13.5, colore=BLU, after=10)
P("Protocollo della prova d'ascolto · versione 1.1 del 2 dicembre 2026, scritta dopo tre prove di pratica e prima "
  "delle prove T", size=10, colore=GRIGIO, after=1)
P("Lorenzo Marra · visiting all'ICST, Zurigo · paper *L'analisi del timbro come strumento per comporre lo spazio "
  "immersivo*", size=10, colore=GRIGIO, after=1)
P("Per chi conduce la prova e per chi ascolta. La sezione 5 e l'appendice si stampano e restano accanto a chi "
  "ascolta.", size=10, colore=GRIGIO, after=12)

tabella([
    ["Scheda della prova", ""],
    ["Domanda", "Se due coppie di suoni differiscono per una sola qualità, la loro disposizione negli otto "
                "altoparlanti cambia chi sta con chi, e quanto si apre il suono?"],
    ["Versione", "1.1: i quattro suoni attaccano insieme e la domanda principale chiede come si dividono (§1.1). "
                 "Posizioni, ordine e chiave restano quelli della versione 1.0."],
    ["Qualità", "brillantezza; rumorosità (una alla volta)"],
    ["Disposizioni", "**C0** tutti nello stesso punto · **A** accordo, i simili vicini · **X** contraddizione, "
                     "i simili opposti"],
    ["Disegno", "entro il soggetto: 2 qualità × 3 disposizioni × 2 rotazioni × 2 ruoli = 24 prove, ripetute in "
                "2 blocchi = 48; ordine casuale e segreto; 4 prove di pratica"],
    ["Durata", f"{t_fine / 60:.0f} minuti, una sessione continua in REAPER"],
    ["Risposte", "per prova: qualità sentita, divisione dei quattro suoni (M / S / V / 3a / 3b / 4 / ?), "
                 "separazione (1–7), rapporto (con / contro / senza / ?), note"],
    ["Decisione", "C1 gruppi · C1b apertura · C2 rapporto · C3 stabilità (§3)"],
    ["Materiale", "`ICST Zurich/studio_dati/prova_P1b_sincroni_2026-12-02/` (§9)"],
], [3.2, 13.2], testa=True, size=9.5, grassetto_prima=True)
tb = doc.tables[-1]
tb.cell(0, 0).merge(tb.cell(0, 1))

# 1 ---------------------------------------------------------------------------------------------
H("1. Obiettivo")
P("Lo strumento *Timbro e spazio* misura quanto si somigliano due suoni e propone dove metterli. In accordo, i "
  "suoni simili stanno vicini e i diversi lontani; in contraddizione, il contrario. La prima domanda del paper "
  "(D1) chiede se questo rapporto fra distanza di timbro e distanza nello spazio si sente e serve a comporre. "
  "La prova risponde alla parte più semplice di D1, con una sola qualità in gioco. Lo spazio cambia chi sta con "
  "chi? E apre un suono che, nello stesso punto, si sente come uno?")
P("Qui la regola non lavora in tempo reale. Ho fissato le posizioni a mano, agli estremi: i simili sullo stesso "
  "lato (A), i simili ai lati opposti (X), tutti nello stesso punto (C0). Se il rapporto non si sente nemmeno "
  "così, la regola non può funzionare con quella qualità. Se si sente, la qualità entra negli schizzi di "
  "dicembre come asse della regola.")
P("La prova controlla anche la misura (D2). Lo strumento ha analizzato i 16 stem e li mette nelle categorie "
  "volute (§4.3): se l'analisi li vede diversi e l'orecchio non li divide, la misura sbaglia. L'indice di "
  f"accordo dello strumento vale {acc_val['A']} per A, {acc_val['X']} per X e {acc_val['C0']} per C0: conta "
  "come contraddizione anche due suoni diversi nello stesso punto, e mette C0 sotto X. Se all'ascolto C0 suona "
  "neutro e X suona \"contro\", l'indice va corretto prima degli schizzi.")
P("Brillantezza e rumorosità sono gli assi X e Y del pannello nel protocollo dello studio. Nella separazione di "
  "flussi orchestrali la differenza di centroide pesa poco e la piattezza dello spettro molto (Fischer et al. "
  "2021); due suoni scuri si fondono più facilmente di due brillanti (Sandell 1995). Nessuno studio che ho "
  "trovato incrocia la somiglianza di timbro con la separazione fra altoparlanti.")

H("1.1 Perché la versione 1.1", 2)
P("Nella versione 1.0 le quattro sorgenti suonavano con ritmi indipendenti. Le tre prove di pratica, ascoltate in "
  "sala il 2 dicembre, hanno dato questo:", keep=True)
tabella([
    ["Prova di pratica", "Coppie (0/1/2)", "Gruppi", "Separazione", "Rapporto"],
    ["PROVA 1 · brillantezza, accordo", "2 · 2", "2", "5", "con ✓"],
    ["PROVA 2 · rumorosità, contraddizione", "2 · 2", "2", "4", "contro ✓"],
    ["PROVA 3 · brillantezza, stesso punto", "2 · 2", "2", "5", "senza ✓"],
], [6.2, 2.8, 2.0, 2.6, 2.8], size=9.5, zebra=True, allinea="lcccc")
P("Il rapporto si riconosce in tutte e tre, ma i gruppi non cambiano mai e la separazione non segue lo spazio. Con "
  "quattro altezze diverse e ritmi indipendenti le quattro voci restano sempre distinte (\"essendo musicista "
  "percepisco sempre le note e le voci separate\"): il punto di partenza è già \"molti\", e il timbro forma le "
  "coppie da solo, anche da un punto. Lo spazio cambia solo la forma dei gruppi: compatti in accordo, sparsi e "
  "mobili in contraddizione. Con questa misura la regola di decisione avrebbe escluso la qualità per un tetto "
  "della scala, non perché lo spazio non si senta.")
P("La versione 1.1 cambia due cose. **I quattro suoni attaccano insieme**, con un solo ritmo: la sincronia degli "
  "attacchi lega i suoni più di ogni altro indizio (Bregman 1990), quindi il punto di partenza diventa un accordo "
  "ripetuto, cioè \"uno\". **La domanda principale chiede come si dividono i quattro suoni** (massa, gruppi per "
  "timbro, gruppi per posizione, tre cose, quattro voci): in contraddizione dice direttamente se vince il timbro o "
  "lo spazio. Restano uguali altezze, timbri, livelli, posizioni, ordine e chiave. La modifica è decisa dopo la "
  "pratica e prima di qualunque prova T; i file della versione 1.0 restano in archivio.")

# 2 ---------------------------------------------------------------------------------------------
H("2. Domande e ipotesi")
P("**T** misura in una prova quanto i suoni si raggruppano per timbro: S (i simili insieme) vale 1, 3a e 3b (una "
  "sola coppia di simili resta unita) valgono 0,5, tutte le altre risposte 0.", keep=True)
tabella([
    ["", "Domanda", "Ipotesi", "Misura e test"],
    ["Q1", "La disposizione cambia chi sta con chi?",
     "**H1** T(A) > T(X): in contraddizione i simili restano insieme meno spesso.",
     "T; permutazione esatta appaiata, unilaterale."],
    ["Q2", "In contraddizione vince il timbro o lo spazio?",
     "**H2** senza verso: la pratica fa pensare al timbro (A1), la sincronia toglie l'indizio del ritmo e può dare "
     "più peso allo spazio.",
     "prove X: S contro V, binomiale bilaterale."],
    ["Q3", "Lo spazio apre il suono?",
     "**H3** separazione(A) > separazione(C0); in C0 più risposte M.",
     "separazione 1–7; permutazione appaiata, unilaterale; X–C0 bilaterale."],
    ["Q4", "Quale coppia resta unita quando l'altra si apre?",
     "**H4** gli scuri più dei brillanti (Sandell 1995; pratica 2 su 2); per tonici e rumorosi nessuna previsione.",
     "3a contro 3b, test dei segni."],
    ["Q5", "Chi ascolta riconosce il rapporto?",
     "**H5** \"con\" in A e \"contro\" in X più spesso del caso (1/2).",
     "risposta *rapporto*; binomiale unilaterale."],
], [1.0, 4.0, 6.4, 5.0], size=9.5, zebra=True, grassetto_prima=True)

# 3 ---------------------------------------------------------------------------------------------
H("3. Criteri di decisione")
P("Li fisso prima delle prove T, per ciascuna qualità separatamente. Lo script `analisi/analizza_risposte.py` li "
  "applica così come sono scritti qui.", keep=True)
riquadro([
    "**C1 · gruppi.** T(A) − T(X) ≥ 0,25 e p < 0,05: lo spazio cambia chi sta con chi in almeno una prova su "
    "quattro.",
    "**C1b · apertura.** Separazione(A) − separazione(C0) ≥ 1 punto e p < 0,05: lo spazio apre il suono.",
    "**C2 · rapporto.** Almeno 12 risposte giuste sulle 16 prove A e X (p = 0,038 contro 1/2); \"senza\" e \"?\" "
    "contano come errori.",
    "**C3 · stabilità.** La stessa divisione nel blocco 1 e nel blocco 2 in almeno 8 delle 12 coppie di prove "
    "uguali. Riporto anche la kappa, ma non la uso come criterio: crolla quando una risposta domina (Byrt, Bishop e "
    "Carlin 1993), cioè proprio quando chi ascolta è coerente.",
])
tabella([
    ["Esito", "Che cosa ne faccio"],
    ["C3 no", "Divisioni instabili: ripeto i due blocchi un altro giorno."],
    ["C1 sì", "Lo spazio cambia chi sta con chi: la qualità entra negli schizzi come asse della regola; accordo e "
              "contraddizione producono gruppi diversi."],
    ["C1 no, C1b sì", "Lo spazio apre il suono ma i gruppi seguono il timbro: la qualità entra come asse per aprire "
                      "e chiudere (uno o molti), non per scegliere i gruppi."],
    ["solo C2", "Il rapporto si riconosce ma non cambia l'ascolto: con questo contrasto la qualità non entra come "
                "asse."],
    ["nessuno", "Nessun effetto dello spazio: la qualità non entra."],
], [3.4, 13.0], size=9.5, zebra=True, grassetto_prima=True)
P("Un esito negativo è un risultato. Lo scrivo nel paper con le stesse misure, e la conseguenza vale per lo "
  "strumento: un asse che l'orecchio non segue va tolto o pesato meno.")

# 4 ---------------------------------------------------------------------------------------------
H("4. Metodo")
H("4.1 Chi ascolta", 2)
P("Prima sessione: io, compositore e ascoltatore esperto, come prova pilota. Conosco il disegno e le ipotesi, "
  "non l'ordine delle prove: la chiave (`chiave_SEGRETA.csv`) resta chiusa fino al report dell'analisi. Dopo la "
  "pilota, la stessa sessione con due-quattro colleghi dell'ICST che non conoscono le ipotesi, uno alla volta, "
  "con le istruzioni della sezione 5.")

H("4.2 Sala e catena", 2)
P("Una stanza con otto altoparlanti uguali su un cerchio orizzontale, a 45° l'uno dall'altro, alla stessa "
  "distanza dal centro e all'altezza delle orecchie. Chi ascolta siede al centro, rivolto davanti. REAPER lavora "
  "a 48 kHz; le quattro sorgenti entrano nell'ICST AmbiEncoder_64 (AmbiPlugins 4.0) e l'ICST AmbiDecoder rende "
  "per gli otto altoparlanti all'ordine 3, con pesatura Max-rE. Uso la catena dello strumento perché il "
  "risultato deve valere per ciò che la regola produrrà. L'ordine 3 è il più alto che otto altoparlanti in "
  "cerchio sostengono (2N + 1 ≤ 8); la pesatura Max-rE dà le immagini più nette (Zotter e Frank 2019). Ogni "
  "sorgente sta sulla direzione di un altoparlante, a raggio 1 e quota 0; codifica della distanza, assorbimento "
  "dell'aria, Doppler e Blauert restano spenti. Le distanze (45° fra vicini, 180° fra opposti) stanno molto sopra "
  "la soglia di separazione dei flussi nel piano orizzontale, circa 8° (Middlebrooks e Onsan 2012).")

H("4.3 Stimoli", 2)
P("Quattro sorgenti, ognuna con una nota fissa: s1 La3 220,00 Hz, s2 Do4 261,63 Hz, s3 Mi♭4 311,13 Hz, s4 Fa♯4 "
  "369,99 Hz, una settima diminuita a passi uguali di 3 semitoni. Le coppie di timbro sono a incastro, s1+s3 e "
  "s2+s4: dentro ogni coppia c'è un tritono, e nessuna coppia è favorita dalla vicinanza d'altezza o "
  "dall'armonicità. Il ruolo a mette la classe A su s1+s3 e la classe B su s2+s4; il ruolo b le scambia.")
P("Le altezze restano diverse per due motivi. Dentro una coppia il timbro deve essere lo stesso, quindi i due "
  "suoni non possono differire per forma d'onda: differiscono per nota. E due segnali identici da due altoparlanti "
  "si fondono in un'immagine fantasma fra i due: la prova misurerebbe la localizzazione, non il raggruppamento. "
  "Note diverse rendono i quattro segnali indipendenti.")
P("Le quattro sorgenti attaccano insieme: un solo ritmo, note di 0,30 s con attacco lineare di 30 ms e "
  "decadimento esponenziale (costante 0,15 s), intervalli casuali fra 0,38 e 0,62 s, "
  f"{max(note)} attacchi in 12 secondi. Lo strumento rileva gli stessi istanti d'attacco sulle quattro tracce "
  "(scarto 0 ms). Ogni stem è portato a "
  f"{float(lufs[0]):.0f}".replace("-", "−") + " LUFS (ITU-R BS.1770-4); la somma delle quattro sorgenti, il "
  "caso peggiore di C0, ha il picco a −5,5 dBFS. Per ogni qualità e ruolo i quattro stem sono gli stessi in "
  "tutte le dodici prove: fra le disposizioni cambia solo lo spazio.")
didascalia("Tabella 1. Le due classi di ogni qualità (sintesi additiva, `pipeline/genera_prova_P1.py --sincroni`, "
           "seme 20261202).")
tabella([
    ["Qualità", "Classe A", "Classe B", "Uguale nelle due classi"],
    ["brillantezza", "**scura**: armoniche in 1/k, passa-basso a 500 Hz",
     "**brillante**: armoniche in 1/k elevato a 0,3 (calano più piano), passa-basso a 12 kHz",
     "nessun rumore; inviluppo, ritmo, livello"],
    ["rumorosità", "**tonica**: armoniche in 1/k, passa-basso a 1200 Hz",
     "**rumorosa**: 90 % della potenza in rumore con l'inviluppo spettrale del tono",
     "inviluppo spettrale, ritmo, livello"],
], [2.6, 4.6, 4.9, 4.3], size=9.5, grassetto_prima=True)
P("Lo strumento (v1.2) ha misurato ogni stem con le impostazioni del protocollo. La qualità in gioco passa dalla "
  "categoria bassa (0) all'alta (2); l'altra resta bassa; attacco, densità e dinamica restano uguali fra le "
  "classi.", keep=True)
didascalia("Tabella 2. Verifica con lo strumento: valori fra 0 e 1 (minimo–massimo sui quattro stem di ogni classe, "
           "ruoli a e b); categorie: 0 sotto 1/3, 1 fra 1/3 e 2/3, 2 sopra 2/3. Dati in "
           "`verifica/verifica_qualita.csv`.")
tabella(righe_ver, [2.4, 2.4, 2.6, 2.6, 2.3, 2.3, 1.8], size=9, zebra=True, allinea="llccccc")

H("4.4 Disposizioni", 2)
P("Le direzioni si contano da 0 a 7 in senso orario; l'azimut è offset + 45° × d, e l'offset dipende dal preset "
  "del decoder (tabella 3).", keep=True)
fig = doc.add_paragraph()
fig.alignment = WD_ALIGN_PARAGRAPH.CENTER
fig.paragraph_format.keep_with_next = True
fig.add_run().add_picture(str(QUI / "figura_disposizioni.png"), width=Cm(16.2))
didascalia(sopra=False, testo="Figura 1. Le tre disposizioni viste dall'alto, davanti in alto (rotazione R1, ruolo "
           "a, preset Octagon). I quadrati sono gli altoparlanti con il loro numero; le linee tratteggiate uniscono "
           "i suoni simili. L'indice di accordo è quello calcolato dallo strumento.")
righe_dir = [["d", "Octagon: azimut", "Octagon: altoparlante", "Centered: azimut", "Centered: altoparlante"]]
for d in range(8):
    righe_dir.append([str(d), f"{(22.5 + 45 * d) % 360:.1f}°".replace(".", ","), str((d + 1) % 8 + 1),
                      f"{45 * d}°", str(d + 1)])
didascalia("Tabella 3. Direzioni e altoparlanti nei due preset dell'ICST AmbiDecoder. \"Regular 2D - Octagon (8)\": "
           "altoparlante 1 a −22,5° (avanti a sinistra), poi in senso orario. \"Regular 2D - Centered Octagon "
           "(8)\": altoparlante 1 a 0° (davanti), poi in senso orario.")
tabella(righe_dir, [1.2, 3.5, 3.9, 3.5, 4.3], size=9.5, zebra=True, allinea="ccccc")


def sp(ds):
    o = [str((d + 1) % 8 + 1) for d in ds]
    c = [str(d + 1) for d in ds]
    return f"d{', d'.join(map(str, ds))} → {' e '.join(o)} ({' e '.join(c)})"


didascalia("Tabella 4. Dove stanno le due classi: direzioni → altoparlanti nel preset Octagon (fra parentesi "
           "Centered). Per classe le posizioni sono uguali nei due ruoli.")
tabella([
    ["Disposizione", "Rot.", "Classe A (scura / tonica)", "Classe B (brillante / rumorosa)"],
    ["C0 stesso punto", "R1", sp([0]), sp([0])],
    ["", "R2", sp([7]), sp([7])],
    ["A accordo", "R1", sp([0, 1]), sp([4, 5])],
    ["", "R2", sp([2, 3]), sp([6, 7])],
    ["X contraddizione", "R1", sp([0, 4]), sp([1, 5])],
    ["", "R2", sp([2, 6]), sp([3, 7])],
], [3.6, 1.2, 5.8, 5.8], size=9.5, grassetto_prima=True)
P("La rotazione R2 sposta tutto di 90°; ogni classe sta davanti in una rotazione e dietro nell'altra. A e X usano "
  "le stesse quattro direzioni e differiscono solo per chi sta dove: X è una permutazione di A, e controlla che "
  "l'effetto venga dal rapporto fra timbro e spazio e non dalle direzioni. In X i vicini sono s1+s4 e s2+s3, né "
  "coppie di timbro né coppie di registro.")

H("4.5 Disegno e svolgimento", 2)
P("Disegno entro il soggetto, fattoriale completo: 2 qualità × 3 disposizioni × 2 rotazioni × 2 ruoli = 24 "
  "prove, ripetute in due blocchi = 48, in ordine casuale (seme 20261202) senza due prove di seguito con la "
  "stessa qualità e disposizione. Prima dei blocchi, quattro prove di pratica con condizioni note, una quarta "
  "sopra; non entrano nell'analisi. Ogni confronto è appaiato: stessa rotazione, stesso ruolo, stesso blocco.")
p1, p4 = reg["PROVA 1"], reg["PROVA 4"]
t01, t24, t25, t48, pa = reg["T01"], reg["T24"], reg["T25"], reg["T48"], reg["PAUSA"]
didascalia("Tabella 5. La sessione (minuti:secondi), una sola riproduzione dall'inizio alla fine.")
tabella([
    ["Regioni", "Da", "A", "Che cosa succede"],
    ["CAL-1 … CAL-8", mmss(reg["CAL-1"]["inizio_s"]), mmss(reg["CAL-8"]["fine_s"]),
     "rumore rosa dalla sorgente 1, un altoparlante alla volta in senso orario, 1,5 s ciascuno"],
    ["PROVA 1 … 4", mmss(p1["inizio_s"]), mmss(p4["fine_s"]), "pratica, condizioni note (sezione 5)"],
    ["T01 … T24", mmss(t01["inizio_s"]), mmss(t24["fine_s"]), "blocco 1"],
    ["PAUSA", mmss(pa["inizio_s"]), mmss(pa["fine_s"]), "30 s"],
    ["T25 … T48", mmss(t25["inizio_s"]), mmss(t48["fine_s"]), "blocco 2"],
], [3.4, 1.8, 1.8, 9.4], size=9.5, zebra=True, allinea="lccl")
P("Ogni prova dura 34 s: 2 s di silenzio (le sorgenti cambiano posizione mentre tutto tace), 12 s di suono, 20 s "
  "per rispondere. Ogni prova T si ascolta una volta sola. Il livello resta fisso: rumore di calibrazione intorno "
  "a 60 dB(A) al posto d'ascolto.")

# 5 ---------------------------------------------------------------------------------------------
H("5. Come valutare ogni prova", nuova_pagina=True)
P("*Istruzioni per chi ascolta. Da leggere prima di cominciare e da tenere accanto alla scheda.*", colore=GRIGIO,
  after=4)
P("**Che cosa senti.** In ogni prova quattro suoni attaccano insieme, come un accordo ripetuto per 12 secondi. Due "
  "suoni si somigliano fra loro e gli altri due fra loro: in alcune prove due sono **scuri** e due **brillanti**, "
  "in altre due **tonici** (note pulite) e due **rumorosi** (note soffiate). Fra una prova e l'altra cambiano i "
  "timbri e la disposizione nella sala.", after=4)
P("**La domanda principale: come si dividono i quattro suoni?** Un gruppo è un insieme di suoni che senti "
  "appartenersi, anche se dentro distingui le note. Non chiederti se riesci a sentire le note: chiediti come si "
  "organizza quello che senti. Cerchia una sola risposta.", keep=True, after=4)
tabella([
    ["Sigla", "Che cosa senti"],
    ["**M**", "una massa unica: un solo accordo, un solo oggetto"],
    ["**S**", "due gruppi, **i simili insieme**: gli scuri da una parte e i brillanti dall'altra (o i tonici e i "
              "rumorosi). Se i simili sono anche vicini, scegli S."],
    ["**V**", "due gruppi, **i vicini insieme**: ogni gruppo mescola un suono di un tipo e uno dell'altro, perché "
              "arrivano dalla stessa zona"],
    ["**3a**", "tre cose: i due scuri (o i due tonici) restano uniti, gli altri due si staccano ognuno per conto suo"],
    ["**3b**", "tre cose: i due brillanti (o i due rumorosi) restano uniti, gli altri due si staccano"],
    ["**4**", "quattro voci, nessun gruppo"],
    ["**?**", "non so dirlo"],
], [1.6, 14.8], size=9.5, grassetto_prima=False)
P("**Le altre risposte**, in quest'ordine:", keep=True, after=2)
tabella([
    ["Voce", "Risposta", "Che cosa significa"],
    ["Qualità", "B / R", "B se i suoni differiscono per brillantezza, R se per rumorosità."],
    ["Separazione", "1 – 7", "Quanto è aperto l'insieme. 1–2 una massa unica · 3 due strati, ognuno fuso · 4–5 "
                             "due gruppi con le voci riconoscibili dentro · 6–7 quattro voci indipendenti."],
    ["Rapporto", "con / contro / senza / ?", "**con** i simili arrivano dalla stessa zona · **contro** i simili "
                                             "arrivano da parti opposte · **senza** tutto da un punto, o nessun "
                                             "legame · **?** non so."],
    ["Note", "libere", "La forma dei gruppi (compatto, sparso, mobile fra le casse) e ciò che ti sorprende."],
], [2.6, 3.4, 10.4], size=9.5, grassetto_prima=True)
P("**Regole.** Prima la divisione, poi il rapporto: il giudizio sui gruppi non deve dipendere da quello sullo "
  "spazio. Prima impressione; nessuna risposta è giusta. Testa ferma, rivolta davanti, occhi chiusi durante il "
  "suono. Se ti serve tempo, metti in pausa nel silenzio; nessuna prova T si riascolta.", after=4)
P("**Le prove di pratica**, da ascoltare tutte e quattro di seguito prima di cominciare, per sentire la gamma: "
  "PROVA 1 brillantezza in accordo (con) · PROVA 2 rumorosità in contraddizione (contro) · PROVA 3 brillantezza "
  "da un punto (senza) · PROVA 4 rumorosità in accordo (con).")

# 6 ---------------------------------------------------------------------------------------------
H("6. In REAPER, passo per passo", nuova_pagina=True)
riquadro([
    "**Se hai già la sessione della versione 1.0, bastano tre passi.**",
    "1. Su ciascuna delle quattro tracce delle sorgenti sostituisci il file: seleziona l'item, **Item properties** "
    "(F2) › **Choose new file…** e scegli `prova_P1b_sincroni_2026-12-02/sessione/sorgente_1.wav` (poi 2, 3, 4). "
    "In alternativa cancella l'item e trascina il file nuovo all'inizio del progetto (0:00.000).",
    "2. Non serve rilanciare lo script delle posizioni: posizioni, regioni e ordine sono identici a quelli della "
    "versione 1.0 (stesso seme, file delle posizioni uguale byte per byte).",
    "3. Rifai il controllo di CAL-1 … CAL-8 e del livello (60 dB(A) sul rumore rosa). Nascondi radar, curve e "
    "console, poi ascolta le quattro prove di pratica di seguito.",
])
P("Da una sessione nuova, i passi completi:", keep=True)
n = 1
PASSO(n, "Apri **File › Open project…** › `/Users/Shared/AmbiPluginsTemp/ProjectTemplates/"
         "ICST_AmbiPlugins_MultiEncoder.RPP` e salvalo subito con **Save project as…** nella cartella della prova. "
         "**Project settings**: 48000 Hz; scheda audio a 48 kHz."); n += 1
PASSO(n, "Decoder (**ICST AmbiDecoder**): preset **Regular 2D - Octagon (8)** se davanti c'è una coppia di "
         "altoparlanti, **Regular 2D - Centered Octagon (8)** se uno sta esattamente davanti; ordine **3**, "
         "pesatura **Max-rE**; uscite 1–8 agli altoparlanti 1–8; **Speaker Test**."); n += 1
PASSO(n, "Encoder (**ICST AmbiEncoder_64 › Settings**): ordine **3**; Master Gain 0 dB; sorgenti 1–4 a 0 dB, "
         "5–16 mute; nessun gruppo (o gruppo in 0, 0, 0 con *Reset Stretch* e *Reset Rotation*); scheda "
         "**Encoding**: Distance Encoding, assorbimento dell'aria, Doppler e Blauert spenti."); n += 1
PASSO(n, "Trascina `sessione/sorgente_1.wav` … `sorgente_4.wav` della cartella v1.1 sulle tracce figlie delle "
         "sorgenti 1–4, a 0:00.000 (**Item properties**: Position 0, nessun fade, volume 0 dB)."); n += 1
PASSO(n, "**Actions › Show action list… › New action › Load ReaScript…** › `ICST Zurich/reaper/"
         "prova_P1_posizioni.lua` › **Run**; scrivi **1** (Octagon) o **2** (Centered) e conferma. Lo script "
         "legge le posizioni della versione 1.0, identiche: 61 cambi a gradino e 61 regioni."); n += 1
PASSO(n, "Controlli: CAL-1 … CAL-8 gira in senso orario dall'altoparlante 2 (Octagon) o 1 (Centered); livello "
         "intorno a 60 dB(A) sul rumore rosa, poi fisso; finestre di encoder e decoder chiuse, curve nascoste "
         "(*Envelope: Hide all envelopes for tracks*), console chiusa, chiave chiusa."); n += 1
PASSO(n, "Siediti al centro, rivolto davanti, occhi chiusi durante il suono. **Home**, poi **Play** una volta: la "
         f"sessione va da sola per {t_fine / 60:.0f} minuti. Scrivi le risposte nei 20 s dopo ogni suono."); n += 1
PASSO(n, "Dopo: copia le risposte in una copia di `scheda_risposte.csv` della cartella v1.1 e lancia "
         "`python analisi/analizza_risposte.py scheda_risposte_LM.csv --uscita analisi/report_LM.md`. Solo dopo il "
         "report apri la chiave. Annota sala, preset, livello, data e ora; salva il progetto."); n += 1

# 7 ---------------------------------------------------------------------------------------------
H("7. Analisi")
P("Il piano è fissato prima delle prove T, nello script `analisi/analizza_risposte.py`, già provato su tre "
  "simulazioni (lo spazio decide i gruppi; il timbro decide i gruppi e lo spazio apre; risposte a caso). Per ogni "
  "qualità:")
B("conteggio delle divisioni (M, S, V, 3a, 3b, 4, ?) per disposizione, T medio e separazione media;")
B("H1: T(A) contro T(X), permutazione esatta a segni scambiati sulle 8 differenze appaiate (rotazione × ruolo × "
  "blocco), unilaterale;")
B("H2: nelle prove X, S contro V, binomiale bilaterale;")
B("H3: separazione A contro C0 (unilaterale) e X contro C0 (bilaterale), stessa permutazione; risposte M per "
  "disposizione;")
B("H4: 3a contro 3b, test dei segni; H5: rapporto, binomiale contro 1/2 nelle prove A e X;")
B("stabilità: accordo esatto fra i blocchi, con kappa e PABAK riportate; fra le qualità: effetto su T in "
  "rumorosità meno brillantezza, bilaterale, esplorativo.")
P("Una prova senza divisione esce dall'analisi e il report la nomina. Le note si leggono tutte e si riportano "
  "come sono. Con un solo ascoltatore i test dicono se le sue risposte cambiano con la disposizione oltre il "
  "caso, non quanto l'effetto vale per altri.")

# 8 ---------------------------------------------------------------------------------------------
H("8. Limiti e scelte")
B("**Un ascoltatore che conosce il disegno**, e che ha cambiato la prova dopo la pratica. Ordine e chiave sono "
  "segreti e l'audio è identico fra le disposizioni; la sessione si ripete con colleghi che non conoscono le "
  "ipotesi. La modifica è dichiarata qui, con il motivo, prima di ogni dato T.")
B("**L'ascolto analitico.** Un musicista sente le quattro note anche in un accordo sincrono. La domanda chiede "
  "come si organizza l'insieme, non se le note si distinguono; resta un limite per gli ascoltatori esperti.")
B("**Gli attacchi decidono molto.** La versione 1.0 (attacchi indipendenti) e la 1.1 (attacchi sincroni) stanno ai "
  "due estremi di questo indizio: insieme danno i limiti entro cui lo spazio può agire. Nel brano gli attacchi "
  "saranno in parte comuni e in parte no.")
B("**La catena allarga le sorgenti**: all'ordine 3 con Max-rE ogni sorgente arriva anche dagli altoparlanti "
  "vicini. Il risultato vale per la catena dello strumento.")
B("**Suoni semplici e sempre uguali**: massimo controllo, poca somiglianza con il materiale del brano; lo stesso "
  "audio torna dodici volte per qualità e ruolo. Il passo successivo sono suoni complessi.")
B("**Solo gli estremi**: classi nelle categorie 0 e 2. La soglia (A1) chiede contrasti intermedi, in una prova "
  "successiva. **La sala**: riflessioni e riverbero non sono controllati; si annota la sala.")

# 9 ---------------------------------------------------------------------------------------------
H("9. File della prova")
P("Tutti in `ADM RESEARCH/09_internship/ICST Zurich/`.", keep=True)
tabella([
    ["File", "Che cosa contiene"],
    ["`pipeline/genera_prova_P1.py --sincroni`", "genera stimoli, sessione, chiave e scheda (seme 20261202)"],
    ["`studio_dati/prova_P1b_sincroni_2026-12-02/`", "questa versione: stimoli, sessione, chiave, scheda, verifica, "
                                                     "analisi, documento"],
    ["`…/sessione/sorgente_1…4.wav`", "le quattro sorgenti per tutta la sessione"],
    ["`…/analisi/analizza_risposte.py`", "analisi e criteri della versione 1.1"],
    ["`reaper/prova_P1_posizioni.lua`", "posizioni e regioni (uguali nelle due versioni)"],
    ["`studio_dati/prova_P1_2026-12-02/`", "versione 1.0 (attacchi indipendenti), in archivio"],
], [7.4, 9.0], size=9, zebra=True)

H("Riferimenti")
for r in (
    "Bregman, A. S. (1990). *Auditory Scene Analysis: The Perceptual Organization of Sound*. MIT Press.",
    "Byrt, T., Bishop, J., Carlin, J. B. (1993). Bias, Prevalence and Kappa. *Journal of Clinical Epidemiology*, "
    "46(5), 423–429.",
    "Fischer, M., Soden, K., Thoret, E., Montrey, M., McAdams, S. (2021). Instrument Timbre Enhances Perceptual "
    "Segregation in Orchestral Music. *Music Perception*, 38(5), 473–498.",
    "ITU-R BS.1770-4 (2015). *Algorithms to Measure Audio Programme Loudness and True-Peak Audio Level*.",
    "Middlebrooks, J. C., Onsan, Z. A. (2012). Stream Segregation with High Spatial Acuity. *Journal of the "
    "Acoustical Society of America*, 132(6), 3896–3911.",
    "Sandell, G. J. (1995). Roles for Spectral Centroid and Other Factors in Determining \"Blended\" Instrument "
    "Pairings in Orchestration. *Music Perception*, 13(2), 209–246.",
    "Zotter, F., Frank, M. (2019). *Ambisonics: A Practical 3D Audio Theory for Recording, Studio Production, "
    "Sound Reinforcement, and Virtual Reality*. Springer.",
):
    p = P(r, size=9.5, after=3)
    p.paragraph_format.left_indent = Cm(0.6)
    p.paragraph_format.first_line_indent = Cm(-0.6)

# APPENDICE: scheda ------------------------------------------------------------------------------
sez = doc.add_section()
sez.orientation = WD_ORIENT.LANDSCAPE
sez.page_width, sez.page_height = Cm(29.7), Cm(21.0)
sez.left_margin = sez.right_margin = Cm(1.5)
sez.top_margin, sez.bottom_margin = Cm(1.2), Cm(1.2)
H("Appendice · Scheda delle risposte (versione 1.1)", 1)
P("Ascoltatore ______________________   Data ____________   Sala ______________________   Preset  Octagon / "
  "Centered   Livello CAL ______ dB(A)", size=10, after=4)
P("Cerchia una risposta per colonna. Il promemoria è sotto la tabella della pratica.", size=9, colore=GRIGIO,
  after=6)
LARG = [1.7, 1.7, 6.4, 4.3, 4.6, 8.0]
SCELTE = ["B    R", "M    S    V    3a    3b    4    ?", "1  2  3  4  5  6  7", "con  contro  senza  ?", ""]
TESTA = ["Prova", "Qualità", "Divisione", "Separazione", "Rapporto", "Note (forma dei gruppi, sorprese)"]


def scheda(nomi, colore=None):
    ts = tabella([TESTA] + [[nm] + SCELTE for nm in nomi], LARG, size=9.5, allinea="cccccl", unita=False,
                 margine_alto=0)
    for i, riga in enumerate(ts.rows):
        if i == 0:
            continue
        altezza(riga, 0.62, "exact")
        for j in range(1, 5):
            for q in riga.cells[j].paragraphs:
                for r in q.runs:
                    r.font.color.rgb = RGBColor(0x66, 0x66, 0x66)
        for q in riga.cells[0].paragraphs:
            for r in q.runs:
                r.bold = True
        if colore:
            for c in riga.cells:
                sfondo(c, colore)
    return ts


P("**Pratica** · condizioni note: PROVA 1 brillantezza A (con) · PROVA 2 rumorosità X (contro) · PROVA 3 "
  "brillantezza C0 (senza) · PROVA 4 rumorosità A (con). Ascoltale tutte e quattro di seguito prima di "
  "cominciare.", size=10, after=4, keep=True)
scheda([f"PROVA {i}" for i in range(1, 5)], colore="FBF3E6")
riquadro([
    "**Divisione** · **M** una massa unica · **S** due gruppi, i simili insieme (anche se sono vicini) · **V** due "
    "gruppi, i vicini insieme (misti) · **3a** restano uniti solo gli scuri o i tonici · **3b** restano uniti solo i "
    "brillanti o i rumorosi · **4** quattro voci · **?** non so",
    "**Separazione** 1–2 una massa · 3 due strati fusi · 4–5 due gruppi con le voci dentro · 6–7 quattro voci",
    "**Rapporto** con: i simili dalla stessa zona · contro: i simili da parti opposte · senza: tutto da un punto",
    "Prima la divisione, poi il rapporto. Prima impressione. Testa ferma, occhi chiusi durante il suono.",
], larghezza=26.7, size=10)

for titolo, nomi in (("Blocco 1 · T01–T24", [f"T{i:02d}" for i in range(1, 25)]),
                     ("Blocco 2 · T25–T48 (dopo la pausa di 30 s)", [f"T{i:02d}" for i in range(25, 49)])):
    h = P(f"**{titolo}**", size=11, colore=BLU, after=4, keep=True)
    h.paragraph_format.page_break_before = True
    scheda(nomi)

doc.core_properties.title = "Prova P1 v1.1: brillantezza e rumorosità, attacchi sincroni"
doc.core_properties.author = "Lorenzo Marra"
doc.core_properties.language = "it-IT"
doc.save(USCITA)
print(USCITA)
