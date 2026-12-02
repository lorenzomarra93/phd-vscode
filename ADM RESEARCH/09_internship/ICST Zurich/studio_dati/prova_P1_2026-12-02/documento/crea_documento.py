"""Crea Prova_P1_brillantezza_rumorosita.docx (protocollo della prova P1). 2 dicembre 2026.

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
USCITA = PROVA / "Prova_P1_brillantezza_rumorosita.docx"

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
    r = p.add_run("Prova P1 · brillantezza e rumorosità · protocollo v1.0 · 2 dicembre 2026 · pagina ")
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
# DOCUMENTO
# ------------------------------------------------------------------------------------------------
t = doc.add_paragraph(style="Title")
t.add_run("Prova P1: brillantezza e rumorosità")
P("Somiglianza di timbro e vicinanza nello spazio in un cerchio di otto altoparlanti", size=13.5, colore=BLU,
  after=10)
P("Protocollo della prova d'ascolto · versione 1.0 del 2 dicembre 2026, scritta prima di ascoltare", size=10,
  colore=GRIGIO, after=1)
P("Lorenzo Marra · visiting all'ICST, Zurigo · paper *L'analisi del timbro come strumento per comporre lo spazio "
  "immersivo*", size=10, colore=GRIGIO, after=1)
P("Per chi conduce la prova e per chi ascolta. La sezione 5 e l'appendice si stampano e restano accanto a chi "
  "ascolta.", size=10, colore=GRIGIO, after=12)

tabella([
    ["Scheda della prova", ""],
    ["Domanda", "Se due coppie di suoni differiscono per una sola qualità, la loro disposizione negli otto "
                "altoparlanti cambia quali suoni si sentono insieme?"],
    ["Qualità", "brillantezza; rumorosità (una alla volta)"],
    ["Disposizioni", "**C0** tutti nello stesso punto · **A** accordo, i simili vicini · **X** contraddizione, "
                     "i simili opposti"],
    ["Disegno", "entro il soggetto: 2 qualità × 3 disposizioni × 2 rotazioni × 2 ruoli = 24 prove, ripetute in "
                "2 blocchi = 48; ordine casuale e segreto; 4 prove di pratica"],
    ["Durata", f"{t_fine / 60:.0f} minuti, una sessione continua in REAPER"],
    ["Risposte", "per prova: qualità sentita, due coppie (0/1/2), gruppi (1–4), separazione (1–7), "
                 "rapporto (con/contro/senza/?), note"],
    ["Decisione", "C1 effetto della disposizione · C2 rapporto riconoscibile · C3 risposte stabili (§3)"],
    ["Materiale", "`ICST Zurich/studio_dati/prova_P1_2026-12-02/` (§9)"],
], [3.2, 13.2], testa=True, size=9.5, grassetto_prima=True)
tb = doc.tables[-1]
tb.cell(0, 0).merge(tb.cell(0, 1))

# 1 ---------------------------------------------------------------------------------------------
H("1. Obiettivo")
P("Lo strumento *Timbro e spazio* misura quanto si somigliano due suoni e propone dove metterli. In accordo, i "
  "suoni simili stanno vicini e i diversi lontani; in contraddizione, il contrario. La prima domanda del paper "
  "(D1) chiede se questo rapporto fra distanza di timbro e distanza nello spazio si sente e serve a comporre. "
  "La prova risponde alla parte più semplice di D1: con una sola qualità in gioco, la disposizione cambia quali "
  "suoni si sentono insieme?")
P("Qui la regola non lavora in tempo reale. Ho fissato le posizioni a mano, agli estremi: i simili sullo stesso "
  "lato (A), i simili ai lati opposti (X), tutti nello stesso punto (C0). Se il rapporto non si sente nemmeno "
  "così, la regola non può funzionare con quella qualità. Se si sente, la qualità entra negli schizzi di "
  "dicembre come asse della regola.")
P("Le attese del paper dicono che cosa guardare. Secondo A1, suoni molto diversi si separano anche nello stesso "
  "punto. Con il contrasto massimo di questa prova, i due timbri dovrebbero formare due gruppi già in C0, e "
  "l'accordo (A) dovrebbe aggiungere poco. Lo spazio dovrebbe farsi sentire soprattutto quando va contro il "
  "timbro (X), cioè quando avvicina suoni diversi e allontana suoni simili; secondo A4 sono i passaggi più "
  "carichi all'ascolto. Per questo il confronto principale è A contro X, e il confronto C0 contro X dice quanto "
  "lo spazio può rompere un gruppo che il timbro forma da solo.")
P("La prova controlla anche la misura (D2). Lo strumento ha analizzato i 16 stem e li mette nelle categorie "
  "volute (§4.3): se l'analisi li vede diversi e l'orecchio non li raggruppa, la misura sbaglia. C'è un secondo "
  f"punto. L'indice di accordo dello strumento vale {acc_val['A']} per A, {acc_val['X']} per X e {acc_val['C0']} "
  "per C0: l'indice conta come contraddizione anche due suoni diversi nello stesso punto, e mette C0 sotto X. "
  "Se all'ascolto C0 suona neutro (\"senza\") e X suona \"contro\", l'indice ordina le disposizioni in modo "
  "diverso dall'orecchio e va corretto prima degli schizzi.")
P("Brillantezza e rumorosità sono gli assi X e Y del pannello nel protocollo dello studio. La letteratura le "
  "tratta in modo diverso. Nella separazione di flussi orchestrali la differenza di centroide esce dal modello e "
  "la piattezza dello spettro resta (Fischer et al. 2021); due suoni scuri si fondono più facilmente di due "
  "brillanti (Sandell 1995). Nessuno studio che ho trovato incrocia la somiglianza di timbro con la separazione "
  "fra altoparlanti: la prova lo fa per il caso più semplice.")

# 2 ---------------------------------------------------------------------------------------------
H("2. Domande e ipotesi")
P("**G** misura in una prova quanto i suoni simili si sentono insieme: G = (coppia 1 + coppia 2) / 4, da 0 "
  "(nessuna delle due coppie forma un gruppo) a 1 (entrambe, chiaramente). Le coppie sono definite dal timbro: "
  "coppia 1 i due suoni scuri o tonici, coppia 2 i due brillanti o rumorosi.", keep=True)
tabella([
    ["", "Domanda", "Ipotesi", "Misura e test"],
    ["Q1", "La disposizione cambia quanto i suoni simili stanno insieme?",
     "**H1** G(A) > G(X); C0 fra i due, più vicino ad A (A1).",
     "G; A contro X: permutazione esatta appaiata, unilaterale. A–C0 e C0–X: bilaterali, correzione di Holm."],
    ["Q2", "Chi ascolta riconosce il rapporto fra timbro e spazio?",
     "**H2** \"con\" nelle prove A e \"contro\" nelle prove X più spesso del caso (1/2).",
     "risposta *rapporto*; binomiale unilaterale."],
    ["Q3", "Le due qualità rispondono allo spazio allo stesso modo?",
     "**H3** (esplorativa) l'effetto A−X cambia fra rumorosità e brillantezza. Il verso non si prevede: un "
     "indizio di timbro più forte (la rumorosità, secondo Fischer et al. 2021) può sommarsi allo spazio in A o "
     "resistergli in X.",
     "differenza degli effetti A−X, permutazione bilaterale; G in C0 per qualità, descrittivo."],
    ["Q4", "Le due coppie si legano allo stesso modo?",
     "**H4** la coppia scura si lega più della brillante (Sandell 1995); per tonici e rumorosi nessuna "
     "previsione.",
     "coppia 1 contro coppia 2, test dei segni bilaterale."],
], [1.0, 4.0, 6.0, 5.4], size=9.5, zebra=True, grassetto_prima=True)

# 3 ---------------------------------------------------------------------------------------------
H("3. Criteri di decisione")
P("Li fisso oggi, prima di ascoltare, per ciascuna qualità separatamente. Lo script "
  "`analisi/analizza_risposte.py` li applica così come sono scritti qui.", keep=True)
riquadro([
    "**C1 · effetto della disposizione.** G(A) − G(X) ≥ 0,25 e p < 0,05. Una differenza di 0,25 vale un punto in "
    "più su una delle due coppie, in media su tutte le prove: la differenza più piccola che conta per comporre.",
    "**C2 · rapporto riconoscibile.** Almeno 12 risposte giuste sulle 16 prove A e X (p = 0,038 contro 1/2). Solo "
    "A e X entrano nel criterio, perché C0 si riconosce subito (tutto da un punto); \"senza\" e \"?\" contano "
    "come errori.",
    "**C3 · risposte stabili.** Kappa pesata fra blocco 1 e blocco 2, sui punteggi di coppia, ≥ 0,40: accordo "
    "almeno moderato (Landis e Koch 1977).",
])
tabella([
    ["Esito", "Che cosa ne faccio"],
    ["C1, C2, C3 sì", "La qualità entra negli schizzi come asse della regola; il rapporto si sente e si nomina."],
    ["C1 e C3 sì, C2 no", "La qualità entra negli schizzi: la disposizione cambia i gruppi, anche se il rapporto "
                          "non si riconosce come tale."],
    ["C1 sì, C3 no", "Effetto da confermare: ripeto i due blocchi un altro giorno."],
    ["C1 no, C3 sì", "Con questo contrasto la qualità non entra come asse della regola; resta come controllo."],
    ["C1 e C3 no", "Non decido: un'altra pratica, poi ripeto la prova."],
], [4.0, 12.4], size=9.5, zebra=True, grassetto_prima=True)
P("Un esito negativo è un risultato. Se una qualità non passa C1, lo scrivo nel paper con le stesse misure, e "
  "la conseguenza vale per lo strumento: un asse che l'orecchio non segue va tolto o pesato meno.")

# 4 ---------------------------------------------------------------------------------------------
H("4. Metodo")
H("4.1 Chi ascolta", 2)
P("Prima sessione: io, compositore e ascoltatore esperto, come prova pilota. Conosco il disegno e le ipotesi, "
  "non l'ordine delle prove: la chiave (`chiave_SEGRETA.csv`) resta chiusa fino al report dell'analisi. Dopo la "
  "pilota, la stessa sessione con due-quattro colleghi dell'ICST che non conoscono le ipotesi, uno alla volta, "
  "con le istruzioni della sezione 5. Analizzo le risposte prima una persona per volta, poi insieme.")

H("4.2 Sala e catena", 2)
P("Una stanza con otto altoparlanti uguali su un cerchio orizzontale, a 45° l'uno dall'altro, alla stessa "
  "distanza dal centro e all'altezza delle orecchie. Chi ascolta siede al centro, rivolto davanti. REAPER lavora "
  "a 48 kHz; le quattro sorgenti entrano nell'ICST AmbiEncoder_64 (AmbiPlugins 4.0) e l'ICST AmbiDecoder rende "
  "per gli otto altoparlanti all'ordine 3, con pesatura Max-rE.")
P("Uso l'Ambisonics, e non l'invio diretto agli altoparlanti, perché lo strumento lavora con questa catena: il "
  "risultato vale per ciò che la regola produrrà. L'ordine 3 è il più alto che otto altoparlanti in cerchio "
  "sostengono (2N + 1 ≤ 8); la pesatura Max-rE dà le immagini più nette (Zotter e Frank 2019; documentazione "
  "ICST). Ogni sorgente sta sulla direzione di un altoparlante, a raggio 1 e quota 0. Codifica della distanza, "
  "assorbimento dell'aria, Doppler e filtro di Blauert restano spenti: le sorgenti cambiano solo direzione, non "
  "livello né colore.")
P("Le distanze sono grandi: 45° fra i vicini, 180° fra gli opposti, molto sopra la soglia di separazione dei "
  "flussi nel piano orizzontale (circa 8°; Middlebrooks e Onsan 2012). All'ordine 3 una sorgente arriva anche "
  "dagli altoparlanti accanto, quindi due sorgenti a 45° si sovrappongono in parte. È voluto: i due suoni di un "
  "gruppo devono occupare la stessa zona.")

H("4.3 Stimoli", 2)
P("Quattro sorgenti, ognuna con una nota fissa: s1 La3 220,00 Hz, s2 Do4 261,63 Hz, s3 Mi♭4 311,13 Hz, s4 Fa♯4 "
  "369,99 Hz, cioè una settima diminuita a passi uguali di 3 semitoni. Le coppie di timbro sono sempre a "
  "incastro, s1+s3 e s2+s4: dentro ogni coppia c'è un tritono, e nessuna coppia è favorita dalla vicinanza "
  "d'altezza. Il ruolo a mette la classe A su s1+s3 e la classe B su s2+s4; il ruolo b le scambia, così ogni "
  "classe suona su entrambe le coppie d'altezze.")
P("Ogni sorgente ripete la sua nota per 12 secondi: note di 0,30 s, attacco lineare di 30 ms, decadimento "
  "esponenziale con costante di 0,15 s, intervalli casuali fra 0,38 e 0,62 s "
  f"({min(note)}–{max(note)} note per sorgente). I ritmi sono indipendenti e due attacchi di sorgenti diverse "
  "non cadono mai a meno di 40 ms: la sincronia degli attacchi, che lega i suoni più di ogni altro indizio "
  "(Bregman 1990; Fischer et al. 2021), non favorisce nessuna coppia. Ogni stem è portato a "
  f"{float(lufs[0]):.0f}".replace("-", "−") + " LUFS (ITU-R BS.1770-4); il picco più alto di uno stem è "
  f"{max(picchi):.1f} dBFS.".replace(".", ",", 1).replace("-", "−") + " Per ogni qualità e ruolo i quattro stem "
  "sono gli stessi in tutte le dodici prove: fra le disposizioni cambia solo lo spazio.")
didascalia("Tabella 1. Le due classi di ogni qualità (sintesi additiva, script `pipeline/genera_prova_P1.py`, "
           "seme 20261202).")
tabella([
    ["Qualità", "Classe A", "Classe B", "Uguale nelle due classi"],
    ["brillantezza", "**scura**: armoniche in 1/k, passa-basso a 500 Hz",
     "**brillante**: armoniche in 1/k elevato a 0,3 (calano più piano), passa-basso a 12 kHz", "nessun rumore; inviluppo, ritmo, livello"],
    ["rumorosità", "**tonica**: armoniche in 1/k, passa-basso a 1200 Hz",
     "**rumorosa**: 90 % della potenza in rumore con l'inviluppo spettrale del tono",
     "inviluppo spettrale, ritmo, livello"],
], [2.6, 4.6, 4.9, 4.3], size=9.5, grassetto_prima=True)
P("Lo strumento (v1.2) ha misurato ogni stem con le stesse impostazioni del protocollo. La qualità in gioco "
  "passa dalla categoria bassa (0) all'alta (2); l'altra resta bassa; attacco, densità e dinamica restano "
  "uguali fra le classi.", keep=True)
didascalia("Tabella 2. Verifica con lo strumento: valori fra 0 e 1 (minimo–massimo sui quattro stem di ogni classe, "
           "ruoli a e b); categorie: 0 sotto 1/3, 1 fra 1/3 e 2/3, 2 sopra 2/3. Dati in "
           "`verifica/verifica_qualita.csv`.")
tabella(righe_ver, [2.4, 2.4, 2.6, 2.6, 2.3, 2.3, 1.8], size=9, zebra=True, allinea="llccccc")

H("4.4 Disposizioni", 2)
P("Le direzioni si contano da 0 a 7 in senso orario; l'azimut è offset + 45° × d, e l'offset dipende dal preset "
  "del decoder (tabella 3). La figura mostra le tre disposizioni per una rotazione e un ruolo.", keep=True)
fig = doc.add_paragraph()
fig.alignment = WD_ALIGN_PARAGRAPH.CENTER
fig.paragraph_format.keep_with_next = True
fig.add_run().add_picture(str(QUI / "figura_disposizioni.png"), width=Cm(16.2))
didascalia(sopra=False, testo="Figura 1. Le tre disposizioni viste dall'alto, davanti in alto (rotazione R1, ruolo a, preset "
           "Octagon). I quadrati sono gli altoparlanti con il loro numero; le linee tratteggiate uniscono i suoni "
           "simili. L'indice di accordo è quello calcolato dallo strumento.")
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
           "Centered). Per classe le posizioni sono uguali nei due ruoli; il ruolo cambia solo quali altezze "
           "portano quale classe.")
tabella([
    ["Disposizione", "Rot.", "Classe A (scura / tonica)", "Classe B (brillante / rumorosa)"],
    ["C0 stesso punto", "R1", sp([0]), sp([0])],
    ["", "R2", sp([7]), sp([7])],
    ["A accordo", "R1", sp([0, 1]), sp([4, 5])],
    ["", "R2", sp([2, 3]), sp([6, 7])],
    ["X contraddizione", "R1", sp([0, 4]), sp([1, 5])],
    ["", "R2", sp([2, 6]), sp([3, 7])],
], [3.6, 1.2, 5.8, 5.8], size=9.5, grassetto_prima=True)
P("La rotazione R2 sposta tutto di 90°. In R1 i gruppi stanno avanti a destra e dietro a sinistra, in R2 dietro "
  "a destra e avanti a sinistra; ogni classe sta davanti in una rotazione e dietro nell'altra. A e X usano le "
  "stesse quattro direzioni e differiscono solo per chi sta dove: X è una permutazione di A, e controlla che "
  "l'effetto venga dal rapporto fra timbro e spazio e non dalle direzioni. In X i vicini sono s1+s4 e s2+s3, "
  "né coppie di timbro né coppie di registro (s1+s2 gravi, s3+s4 acuti).")

H("4.5 Disegno", 2)
P("Disegno entro il soggetto, fattoriale completo: 2 qualità × 3 disposizioni × 2 rotazioni × 2 ruoli = 24 "
  "prove, ripetute in due blocchi = 48. L'ordine è casuale in ogni blocco (seme 20261202), con un vincolo: mai "
  "due prove di seguito con la stessa qualità e la stessa disposizione. Prima dei blocchi vengono quattro prove "
  "di pratica con condizioni note (sezione 5), una quarta sopra e con un altro ritmo; non entrano nell'analisi. "
  "Ogni confronto fra disposizioni è appaiato: stessa rotazione, stesso ruolo, stesso blocco, otto coppie di "
  "prove per qualità.")

H("4.6 Svolgimento", 2)
p1, p4 = reg["PROVA 1"], reg["PROVA 4"]
t01, t24, t25, t48, pa = reg["T01"], reg["T24"], reg["T25"], reg["T48"], reg["PAUSA"]
didascalia("Tabella 5. La sessione (minuti:secondi), una sola riproduzione dall'inizio alla fine.")
tabella([
    ["Regioni", "Da", "A", "Che cosa succede"],
    ["CAL-1 … CAL-8", mmss(reg["CAL-1"]["inizio_s"]), mmss(reg["CAL-8"]["fine_s"]),
     "rumore rosa dalla sorgente 1, un altoparlante alla volta in senso orario, 1,5 s ciascuno"],
    ["silenzio", mmss(reg["CAL-8"]["fine_s"]), mmss(p1["inizio_s"]), "3 s"],
    ["PROVA 1 … 4", mmss(p1["inizio_s"]), mmss(p4["fine_s"]), "pratica, condizioni note (sezione 5)"],
    ["T01 … T24", mmss(t01["inizio_s"]), mmss(t24["fine_s"]), "blocco 1"],
    ["PAUSA", mmss(pa["inizio_s"]), mmss(pa["fine_s"]), "30 s"],
    ["T25 … T48", mmss(t25["inizio_s"]), mmss(t48["fine_s"]), "blocco 2"],
], [3.4, 1.8, 1.8, 9.4], size=9.5, zebra=True, allinea="lccl")
P("Ogni prova dura 34 s: 2 s di silenzio (le sorgenti cambiano posizione all'inizio, mentre tutto tace), 12 s di "
  "suono, 20 s per rispondere. Ogni prova si ascolta una volta sola. Il livello resta fisso per tutta la "
  "sessione: il rumore di calibrazione intorno a 60 dB(A) al posto d'ascolto; le prove, con quattro sorgenti "
  "insieme, suonano circa 6 dB più forte, intorno a 66 dB(A).")

# 5 ---------------------------------------------------------------------------------------------
H("5. Come valutare ogni prova", nuova_pagina=True)
P("*Istruzioni per chi ascolta. Da leggere prima di cominciare e da tenere accanto alla scheda.*", colore=GRIGIO)
P("**Che cosa senti.** In ogni prova quattro suoni ripetono ognuno una sola nota, con ritmi indipendenti, per 12 "
  "secondi. Due suoni si somigliano fra loro e gli altri due fra loro. In alcune prove due sono **scuri** e due "
  "**brillanti**; in altre due sono **tonici** (note pulite) e due **rumorosi** (note soffiate, piene di rumore). "
  "Fra una prova e l'altra cambiano i timbri e la disposizione nella sala.")
P("**Che cosa vuol dire gruppo.** Due suoni formano un gruppo quando li senti appartenersi: uno strato, una "
  "figura, una voce a due altezze, distinta dagli altri due suoni. Non conta dove pensi che stiano. Conta se li "
  "senti insieme.")
P("**Che cosa scrivere, in quest'ordine:**", keep=True)
tabella([
    ["Voce", "Risposta", "Che cosa significa"],
    ["Qualità", "B / R", "B se i suoni differiscono per brillantezza (scuri e brillanti); R se differiscono per "
                         "rumorosità (tonici e rumorosi)."],
    ["Coppia 1\nscuri o tonici", "0 / 1 / 2",
     "I due suoni scuri (o i due tonici) formano un gruppo?\n**2** sì, chiaramente: stanno insieme per tutta la "
     "prova, distinti dagli altri due.\n**1** in parte: a tratti, con fatica, o con un legame debole.\n**0** no: "
     "ognuno va per conto suo, oppure si lega a un suono dell'altra coppia."],
    ["Coppia 2\nbrillanti o rumorosi", "0 / 1 / 2", "La stessa domanda per i due suoni brillanti (o i due "
                                                     "rumorosi), con la stessa scala."],
    ["Gruppi", "1 – 4", "Quante cose distinte senti in tutto: 1 un solo blocco; 2 due strati; 3 per esempio una "
                        "coppia e due suoni soli; 4 quattro suoni separati."],
    ["Separazione", "1 – 7", "Quanto è aperto l'insieme: 1 una sola massa, 4 a metà, 7 quattro suoni del tutto "
                             "distinti."],
    ["Rapporto", "con / contro / senza / ?",
     "**con**: lo spazio conferma il timbro; i suoni simili arrivano dalla stessa zona, i diversi da zone "
     "lontane.\n**contro**: lo spazio va contro il timbro; i simili arrivano da zone lontane, e ogni zona "
     "mescola suoni diversi.\n**senza**: lo spazio non dice niente sui gruppi; tutto da un punto, o nessun "
     "legame fra timbro e posizione.\n**?**: non riesco a dirlo."],
    ["Note", "libere", "Ciò che ti sorprende: un suono che si stacca, una coppia che si lega contro lo spazio, "
                       "l'altezza che conta più del timbro, un suono che sembra muoversi."],
], [2.9, 2.6, 10.9], size=9.5, grassetto_prima=True)
P("**Regole.**", keep=True, after=2)
B("Rispondi alle coppie prima del rapporto: il giudizio sui gruppi non deve dipendere da quello sullo spazio.")
B("Ogni domanda ha la sua risposta: una coppia può valere 2 e l'altra 0.")
B("Usa tutta la scala. Nelle prove di pratica trova il tuo 0 e il tuo 2.")
B("Scrivi la prima impressione: nessuna risposta è giusta o sbagliata.")
B("Testa ferma, rivolta davanti, occhi chiusi durante il suono. Non girarti a cercare i suoni.")
B("Se ti serve più tempo per scrivere, chiedi una pausa nel silenzio. Nessuna prova si riascolta.")
P("**Le prove di pratica.** PROVA 1 brillantezza in accordo (con), PROVA 2 rumorosità in contraddizione "
  "(contro), PROVA 3 brillantezza tutta da un punto (senza), PROVA 4 rumorosità in accordo (con). Le loro "
  "condizioni sono note e servono a fissare la scala; non entrano nell'analisi.")

# 6 ---------------------------------------------------------------------------------------------
H("6. In REAPER, passo per passo", nuova_pagina=True)
P("Lo script `reaper/prova_P1_posizioni.lua` scrive tutte le posizioni nell'encoder: non serve muovere niente a "
  "mano. Il lavoro in sala è preparare la catena, controllarla e nascondere ciò che svela la condizione. Il "
  "percorso dei menu è quello di REAPER 7 su macOS.")
H("Prima di andare in sala", 3)
n = 1
PASSO(n, "Se il computer della sala non è il tuo, copia le cartelle `ICST Zurich/reaper/` e "
         "`ICST Zurich/studio_dati/prova_P1_2026-12-02/` con la stessa struttura. Lo script cerca le posizioni in "
         "`../studio_dati/prova_P1_2026-12-02/sessione/sessione_posizioni.csv` a partire dalla propria cartella; "
         "se non le trova, te le chiede."); n += 1
PASSO(n, "Stampa la sezione 5 e la scheda delle risposte (appendice). Porta un fonometro o un'app che misuri "
         "i dB(A)."); n += 1
H("Progetto", 3)
PASSO(n, "Apri REAPER e carica il template di progetto dell'ICST: **File › Open project…** › "
         "`/Users/Shared/AmbiPluginsTemp/ProjectTemplates/ICST_AmbiPlugins_MultiEncoder.RPP`. Contiene "
         "l'encoder multiplo con 16 tracce figlie mono, il Bformat Master e il decoder."); n += 1
PASSO(n, "Salvalo subito con **File › Save project as…** in `studio_dati/prova_P1_2026-12-02/` come "
         "`prova_P1.rpp`: il progetto salvato documenta la catena usata."); n += 1
PASSO(n, "**File › Project settings…** › Project sample rate **48000 Hz** (spunta la casella). In **REAPER › "
         "Settings… › Audio › Device** la scheda della sala a 48 kHz. Gli stimoli sono a 48 kHz: niente "
         "ricampionamento."); n += 1
H("Decoder", 3)
PASSO(n, "Sulla traccia del decoder apri l'**ICST AmbiDecoder** e scegli il preset degli altoparlanti:", [
    "**Regular 2D - Octagon (8)** se davanti a te c'è una coppia di altoparlanti (a ±22,5°): l'altoparlante 1 "
    "sta avanti a sinistra, poi in senso orario;",
    "**Regular 2D - Centered Octagon (8)** se un altoparlante sta esattamente davanti: è l'altoparlante 1, poi in "
    "senso orario;",
    "se la sala ha un preset suo, usalo solo se gli otto azimut coincidono con uno dei due casi.",
]); n += 1
PASSO(n, "Nel decoder: ordine **3**, pesatura **Max-rE**."); n += 1
PASSO(n, "Instrada le uscite 1–8 del decoder alle uscite della scheda che vanno agli altoparlanti 1–8 "
         "(pulsante **Route** della traccia › Audio hardware outputs). Premi **Speaker Test**: ogni altoparlante "
         "deve suonare nel posto che il preset gli assegna. Se la numerazione della sala non coincide, correggi "
         "l'instradamento; lo script non va toccato."); n += 1
H("Encoder", 3)
PASSO(n, "Sulla traccia dell'encoder multiplo apri l'**ICST AmbiEncoder_64** › ingranaggio **Settings**:", [
    "scheda **Sources**: ordine **3**, come il decoder; Master Gain 0 dB; Distance Scaler 1,0, *Infinite* "
    "spento; sorgenti 1–4 con Gain 0 dB e non mute; sorgenti 5–16 mute; colonna **Blauert** spenta per tutte;",
    "nessuna sorgente in un gruppo. Se il template ne crea uno, punto del gruppo in 0, 0, 0, poi *Reset "
    "Stretch* e *Reset Rotation* dal menu del gruppo: le posizioni delle sorgenti in un gruppo sono relative al "
    "gruppo, e lo script scrive posizioni assolute;",
    "scheda **Encoding**: Distance Encoding spento, assorbimento dell'aria spento, Doppler spento, Blauert "
    "spento.",
]); n += 1
PASSO(n, "Non toccare le posizioni delle sorgenti: le scrive lo script, con automazioni a gradino."); n += 1
H("Audio", 3)
PASSO(n, "Trascina `sessione/sorgente_1.wav` sulla traccia figlia della sorgente 1, all'inizio del progetto "
         "(0:00.000); poi `sorgente_2.wav` sulla sorgente 2, `sorgente_3.wav` sulla 3, `sorgente_4.wav` sulla 4. "
         "Controlla ogni item: **Item properties** (F2) › Position 0:00.000, nessun fade, volume 0 dB."); n += 1
PASSO(n, "Controlla che le quattro tracce figlie entrino negli ingressi 1–4 dell'encoder (il template le "
         "instrada già), con volume 0 dB, pan al centro e nessun effetto."); n += 1
H("Posizioni", 3)
PASSO(n, "**Actions › Show action list…** › **New action** › **Load ReaScript…** › "
         "`ICST Zurich/reaper/prova_P1_posizioni.lua` › **Run**. Dalla volta successiva lo trovi nell'elenco "
         "delle azioni."); n += 1
PASSO(n, "Alla domanda scrivi **1** (Octagon) o **2** (Centered): lo stesso preset del decoder. Conferma la "
         "finestra che mostra encoder, preset e file."); n += 1
PASSO(n, "Lo script scrive 61 cambi di posizione nelle automazioni X/Y/Z delle sorgenti 1–4 e crea 61 regioni "
         "colorate (CAL grigie, PROVA arancio, T blu, PAUSA verde). Nella console leggi: CAL-1 tutte a 22,5° (0° "
         "con Centered); CAL-2 sorgente 1 a 67,5° (45°); PROVA 1 a 22,5°, 202,5°, 67,5°, 247,5° (0°, 180°, 45°, "
         "225°). La console non mostra mai una prova T. Se rilanci lo script, niente si raddoppia."); n += 1
H("Controlli prima di ascoltare", 3)
PASSO(n, "Ascolta CAL-1 … CAL-8 (primi 12 s): il rumore rosa deve partire dall'altoparlante 2 (Octagon) o 1 "
         "(Centered) e girare in senso orario, un altoparlante ogni 1,5 s. Se gira al contrario o salta un "
         "altoparlante, fermati: c'è un errore nel preset o nell'instradamento."); n += 1
PASSO(n, "Livello: durante CAL regola l'ascolto perché il rumore rosa, al posto d'ascolto, stia intorno a "
         "**60 dB(A)**. Senza fonometro, scegli un livello comodo e moderato. Annota il valore e non toccarlo più "
         "fino alla fine."); n += 1
PASSO(n, "Nascondi ciò che svela la condizione:", [
    "chiudi le finestre dell'encoder e del decoder: il radar mostra le posizioni;",
    "nascondi le curve d'automazione (nella lista delle azioni: *Envelope: Hide all envelopes for tracks*), o "
    "comprimi la traccia dell'encoder;",
    "chiudi la console di ReaScript; non aprire `chiave_SEGRETA.csv`;",
    "spegni lo schermo o giralo: si ascolta con gli occhi chiusi.",
]); n += 1
PASSO(n, "Siediti al centro esatto del cerchio, orecchie all'altezza degli altoparlanti, rivolto davanti: fra "
         "gli altoparlanti 1 e 2 con Octagon, verso l'1 con Centered."); n += 1
H("Ascolto e dopo", 3)
PASSO(n, "Torna all'inizio (tasto **Home**) e premi **Play** una volta: la sessione va da sola per "
         f"{t_fine / 60:.0f} minuti. Nei 20 s dopo ogni suono scrivi le risposte sulla scheda. Se serve più "
         "tempo, metti in pausa (barra spaziatrice) nel silenzio, poi riprendi; non tornare indietro."); n += 1
PASSO(n, "Copia le risposte in una copia di `scheda_risposte.csv` (per esempio "
         "`scheda_risposte_LM_2026-12-03.csv`) e lancia l'analisi:"); n += 1
P("`python analisi/analizza_risposte.py scheda_risposte_LM_2026-12-03.csv --uscita analisi/report_LM.md`",
  indent=0.75, after=4)
PASSO(n, "Solo dopo il report apri la chiave, se vuoi controllare a mano. Annota nel registro: sala, preset, "
         "ordine, pesatura, livello, data e ora, chi ha ascoltato. Salva il progetto REAPER."); n += 1
PASSO(n, "Con un collega: stessa sessione, stesso livello, stesse istruzioni (sezione 5), una persona alla "
         "volta, una scheda per persona. Tu non resti nel suo campo visivo e non commenti fra le prove."); n += 1

# 7 ---------------------------------------------------------------------------------------------
H("7. Analisi")
P("Il piano è fissato prima dei dati, nello script `analisi/analizza_risposte.py`, già provato su risposte "
  "simulate con e senza effetto. Per ogni qualità:")
B("medie di G, delle due coppie, mediana dei gruppi e della separazione per disposizione;")
B("A contro X: test di permutazione esatto a segni scambiati sulle 8 differenze appaiate (rotazione × ruolo × "
  "blocco), unilaterale; A–C0 e C0–X bilaterali, con correzione di Holm;")
B("rapporto: matrice delle risposte per disposizione; nelle prove A e X, test binomiale contro 1/2;")
B("stabilità: accordo esatto e kappa pesata lineare fra blocco 1 e blocco 2 sui punteggi di coppia;")
B("asimmetria fra le coppie: test dei segni su coppia 1 − coppia 2;")
B("fra le qualità (H3): differenza degli effetti A−X, permutazione esatta bilaterale.")
P("Una prova senza punteggio di coppia esce dall'analisi e il report la nomina. Le note si leggono tutte e si "
  "riportano come sono, comprese quelle che contraddicono i numeri. In via esplorativa guardo anche davanti "
  "contro dietro (rotazione) e le altezze (ruolo), senza test. Con un solo ascoltatore i test dicono se le sue "
  "risposte cambiano con la disposizione oltre il caso, non quanto l'effetto vale per altri.")

# 8 ---------------------------------------------------------------------------------------------
H("8. Limiti e scelte")
B("**Un ascoltatore che conosce il disegno.** L'ordine è casuale e segreto, e l'audio è identico fra le "
  "disposizioni: un'aspettativa può agire solo attraverso ciò che si sente nello spazio. Ma so che A, X e C0 "
  "esistono. Per questo la sessione si ripete con colleghi che non conoscono le ipotesi.")
B("**La catena allarga le sorgenti.** All'ordine 3 con Max-rE ogni sorgente arriva anche dagli altoparlanti "
  "vicini. Il risultato vale per la catena dello strumento; un confronto con l'invio diretto agli altoparlanti "
  "è possibile in una seconda sessione.")
B("**Suoni semplici.** Una nota ripetuta di sintesi dà il massimo controllo e somiglia poco al materiale del "
  "brano. Il passo successivo sono suoni complessi, per esempio un violoncello trattato o il modulare.")
B("**Lo stesso audio torna dodici volte** per qualità e ruolo, e chi ascolta impara il ritmo. È voluto, perché "
  "cambia solo lo spazio; il confronto fra i blocchi mostra se la seconda metà è più facile.")
B("**Le altezze.** Le coppie di timbro sono a un tritono. In X i vicini sono a una sesta maggiore (s1+s4) e a "
  "una terza minore (s2+s3): in media 6 semitoni come il tritono, ma la terza minore può legare per vicinanza "
  "d'altezza. Le note dicono se l'altezza prevale.")
B("**La sala.** Riflessioni e riverbero non sono controllati. Annoto la sala; ripetere in un'altra sala "
  "risponde ad A3.")
B("**Solo gli estremi.** Le classi stanno nelle categorie 0 e 2: la prova dice se il rapporto si sente nel caso "
  "più favorevole, non dove sta la soglia (A1). La soglia chiede livelli intermedi, in una prova successiva.")

# 9 ---------------------------------------------------------------------------------------------
H("9. File della prova")
P("Tutti in `ADM RESEARCH/09_internship/ICST Zurich/`.", keep=True)
tabella([
    ["File", "Che cosa contiene"],
    ["`pipeline/genera_prova_P1.py`", "genera stimoli, sessione, chiave e scheda (seme 20261202)"],
    ["`studio_dati/prova_P1_2026-12-02/stimoli/`", "16 stem da 12 s e 8 stem di pratica, mono, 48 kHz, 24 bit"],
    ["`…/sessione/sorgente_1…4.wav`", "le quattro sorgenti per tutta la sessione, da mettere in REAPER"],
    ["`…/sessione/sessione_posizioni.csv`", "regioni, istanti di cambio e direzioni 0–7 di ogni sorgente"],
    ["`reaper/prova_P1_posizioni.lua`", "scrive le posizioni nell'encoder e crea le regioni"],
    ["`reaper/prove/finto_reaper_prova_P1.py`", "prova dello script fuori da REAPER (entrambi i preset: 0 errori)"],
    ["`…/scheda_risposte.csv`", "scheda vuota da copiare e riempire"],
    ["`…/chiave_SEGRETA.csv`", "condizione di ogni prova: da aprire solo dopo il report"],
    ["`…/verifica/`", "misure dello strumento, eventi, indice di accordo per disposizione"],
    ["`…/analisi/analizza_risposte.py`", "analisi e criteri di decisione"],
    ["`…/documento/`", "questo documento, la figura e gli script che li generano"],
], [7.4, 9.0], size=9, zebra=True)

H("Riferimenti")
for r in (
    "Bregman, A. S. (1990). *Auditory Scene Analysis: The Perceptual Organization of Sound*. MIT Press.",
    "Fischer, M., Soden, K., Thoret, E., Montrey, M., McAdams, S. (2021). Instrument Timbre Enhances Perceptual "
    "Segregation in Orchestral Music. *Music Perception*, 38(5), 473–498.",
    "Hartmann, W. M., Johnson, D. (1991). Stream Segregation and Peripheral Channeling. *Music Perception*, 9(2), "
    "155–184.",
    "ITU-R BS.1770-4 (2015). *Algorithms to Measure Audio Programme Loudness and True-Peak Audio Level*.",
    "Landis, J. R., Koch, G. G. (1977). The Measurement of Observer Agreement for Categorical Data. *Biometrics*, "
    "33(1), 159–174.",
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
H("Appendice · Scheda delle risposte", 1)
P("Ascoltatore ______________________   Data ____________   Sala ______________________   Preset  Octagon / "
  "Centered   Livello CAL ______ dB(A)", size=10, after=4)
P("Cerchia una risposta per colonna. Il promemoria delle scale è sotto la tabella della pratica.", size=9,
  colore=GRIGIO, after=6)
LARG = [1.7, 1.7, 2.3, 2.3, 2.5, 4.1, 4.3, 7.8]
SCELTE = ["B    R", "0    1    2", "0    1    2", "1   2   3   4", "1  2  3  4  5  6  7", "con  contro  senza  ?", ""]
TESTA = ["Prova", "Qualità", "Coppia 1", "Coppia 2", "Gruppi", "Separazione", "Rapporto", "Note"]


def scheda(nomi, colore=None):
    ts = tabella([TESTA] + [[nm] + SCELTE for nm in nomi], LARG, size=9.5, allinea="cccccccl", unita=False,
                 margine_alto=0)
    for i, riga in enumerate(ts.rows):
        if i == 0:
            continue
        altezza(riga, 0.62, "exact")
        for j in range(1, 7):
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
  "brillantezza C0 (senza) · PROVA 4 rumorosità A (con). Non entrano nell'analisi.", size=10, after=4, keep=True)
scheda([f"PROVA {i}" for i in range(1, 5)], colore="FBF3E6")
riquadro([
    "**Qualità** B se i suoni differiscono per brillantezza (scuri e brillanti), R per rumorosità (tonici e "
    "rumorosi).",
    "**Coppia 1** i due scuri o i due tonici · **Coppia 2** i due brillanti o i due rumorosi: formano un gruppo? "
    "**2** sì, chiaramente, per tutta la prova · **1** in parte, a tratti o con fatica · **0** no: ognuno per "
    "conto suo, o legato a un suono dell'altra coppia.",
    "**Gruppi** quante cose distinte senti (1–4) · **Separazione** 1 una sola massa … 7 quattro suoni del tutto "
    "distinti.",
    "**Rapporto** con: i simili dalla stessa zona · contro: i simili da zone lontane, ogni zona mescola suoni "
    "diversi · senza: lo spazio non dice niente sui gruppi · ?: non so.",
    "Prima le coppie, poi il rapporto. Prima impressione. Testa ferma, occhi chiusi durante il suono.",
], larghezza=26.7, size=10)

for titolo, nomi in (("Blocco 1 · T01–T24", [f"T{i:02d}" for i in range(1, 25)]),
                     ("Blocco 2 · T25–T48 (dopo la pausa di 30 s)", [f"T{i:02d}" for i in range(25, 49)])):
    h = P(f"**{titolo}**", size=11, colore=BLU, after=4, keep=True)
    h.paragraph_format.page_break_before = True
    scheda(nomi)

doc.core_properties.title = "Prova P1: brillantezza e rumorosità"
doc.core_properties.author = "Lorenzo Marra"
doc.core_properties.language = "it-IT"
doc.save(USCITA)
print(USCITA)
