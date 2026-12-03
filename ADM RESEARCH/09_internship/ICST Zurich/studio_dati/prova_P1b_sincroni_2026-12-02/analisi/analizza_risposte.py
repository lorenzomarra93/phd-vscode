"""Analisi della prova P1, versione 1.1 (attacchi sincroni). Scritta il 2 dicembre 2026 dopo le prove di pratica
e PRIMA delle prove T (piano preregistrato nel documento Word v1.1).

Uso: python analizza_risposte.py SCHEDA_COMPILATA.csv [--chiave ../chiave_SEGRETA.csv] [--uscita report.md]

Risposta principale, per prova: come si dividono i quattro suoni
  M  una massa unica
  S  due gruppi: i simili insieme (per timbro)
  V  due gruppi: i vicini insieme (gruppi misti; possibile solo in X)
  3a tre cose: i due scuri (o tonici) insieme, gli altri due separati
  3b tre cose: i due brillanti (o rumorosi) insieme, gli altri due separati
  4  quattro voci
  ?  non so
Misure derivate:
  T = raggruppamento per timbro: S = 1; 3a, 3b = 0,5; M, V, 4, ? = 0
  separazione 1-7 come scritta.
Confronti per qualita', appaiati per rotazione, ruolo e blocco (8 coppie di prove):
  H1  T(A) > T(X): lo spazio cambia chi sta con chi. Permutazione esatta a segni scambiati, unilaterale.
  H2  in X: quante S (vince il timbro) e quante V (vince lo spazio); binomiale bilaterale fra S e V.
  H2b (aggiunta il 2 dic dopo 20 prove T, prima della chiave) eccesso di V in X rispetto ad A e C0, appaiato:
      V fuori da X non viene dallo spazio (per esempio dall'altezza). Esplorativa, non entra nei criteri.
  H3  separazione(A) > separazione(C0): lo spazio apre il suono (uno o molti). Permutazione unilaterale;
      X - C0 bilaterale; conteggio delle M per disposizione.
  H4  3a contro 3b: quale coppia resta unita quando l'altra si apre (Sandell 1995); test dei segni.
  Fra le qualita': effetto T(A) - T(X) in rumorosita' meno brillantezza, bilaterale (esplorativo).
Criteri di decisione (preregistrati, per qualita'):
  C1  gruppi: T(A) - T(X) >= 0,25 e p < 0,05
  C1b apertura: separazione(A) - separazione(C0) >= 1 punto e p < 0,05
  C2  rapporto: almeno 12 risposte giuste sulle 16 prove A e X (p = 0,038 contro 1/2)
  C3  stabilita': stessa divisione nel blocco 1 e nel blocco 2 in almeno 8 delle 12 coppie di prove (2/3).
      Si riportano anche kappa e PABAK; la kappa non e' il criterio perche' crolla quando una risposta domina
      (paradosso della prevalenza, Byrt, Bishop e Carlin 1993), cioe' proprio quando chi ascolta e' coerente.
"""
import argparse
import csv
import itertools
import math
from collections import Counter
from pathlib import Path

QUI = Path(__file__).resolve().parent
CATEGORIE = ["M", "S", "V", "3A", "3B", "4", "?"]
PUNTI_T = {"S": 1.0, "3A": 0.5, "3B": 0.5}


def leggi(percorso):
    # utf-8-sig: Excel aggiunge il BOM; separatore , o ; (Excel e Numbers in italiano salvano con ;)
    with open(percorso, newline="", encoding="utf-8-sig") as fh:
        testo = fh.read()
    sep = ";" if testo.splitlines()[0].count(";") > testo.splitlines()[0].count(",") else ","
    righe = list(csv.DictReader(testo.splitlines(), delimiter=sep))
    return [{(k or "").strip(): v for k, v in r.items()} for r in righe]


def colonna(riga, inizio):
    for k in riga:
        if k.startswith(inizio):
            return (riga[k] or "").strip()
    return ""


def perm_appaiata(d, unilaterale=True):
    n = len(d)
    oss = sum(d) / n
    conta = 0
    for segni in itertools.product((1, -1), repeat=n):
        m = sum(s * x for s, x in zip(segni, d)) / n
        conta += (m >= oss - 1e-12) if unilaterale else (abs(m) >= abs(oss) - 1e-12)
    return oss, conta / 2 ** n


def binom_coda(k, n, p):
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k, n + 1))


def binom_bilaterale(k, n):
    if n == 0:
        return 1.0
    return min(1.0, 2 * binom_coda(max(k, n - k), n, 0.5))


def kappa_cohen(a, b):
    n = len(a)
    if n == 0:
        return float("nan"), float("nan")
    acc = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    att = sum(ca[c] * cb[c] for c in set(a) | set(b)) / n ** 2
    return acc, ((acc - att) / (1 - att) if att < 1 else float("nan"))


def normalizza(v):
    v = v.strip().upper().replace(" ", "")
    return v if v in CATEGORIE else ("?" if v else "")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("scheda")
    ap.add_argument("--chiave", default=str(QUI.parent / "chiave_SEGRETA.csv"))
    ap.add_argument("--uscita", default=None)
    a = ap.parse_args()
    chiave = {r["prova"]: r for r in leggi(a.chiave)}
    out = []
    p = out.append

    dati, mancanti = [], []
    for r in leggi(a.scheda):
        if r["prova"] not in chiave:
            continue
        k = chiave[r["prova"]]
        div = normalizza(colonna(r, "divisione"))
        if not div:
            mancanti.append(r["prova"])
            continue
        sep = colonna(r, "separazione")
        dati.append(dict(prova=r["prova"], blocco=int(k["blocco"]), q=k["qualita"], lay=k["disposizione"],
                         rot=k["rotazione"], ruolo=k["ruolo"], div=div, T=PUNTI_T.get(div, 0.0),
                         sep=int(sep) if sep.isdigit() else None,
                         rapp=colonna(r, "rapporto").lower(), qs=colonna(r, "qualita_sentita").upper()))
    p(f"# Prova P1 v1.1 (attacchi sincroni): risultati\n\nProve analizzate: {len(dati)} su {len(chiave)}"
      + (f"; senza divisione: {', '.join(mancanti)}" if mancanti else "") + "\n")
    con_qs = [d for d in dati if d["qs"]]
    if con_qs:
        ok = sum((d["qs"][:1] == "B") == (d["q"] == "brillantezza") for d in con_qs)
        p(f"Qualita' riconosciuta: {ok}/{len(con_qs)}\n")

    effetti = {}
    for q in ("brillantezza", "rumorosita"):
        D = [d for d in dati if d["q"] == q]
        if not D:
            continue
        nome = ("scuri", "brillanti") if q == "brillantezza" else ("tonici", "rumorosi")
        p(f"\n## {q}\n")
        p("| disposizione | " + " | ".join(CATEGORIE) + " | T medio | separazione media | n |")
        p("|---" * (len(CATEGORIE) + 4) + "|")
        for lay in ("C0", "A", "X"):
            L = [d for d in D if d["lay"] == lay]
            if not L:
                continue
            c = Counter(d["div"] for d in L)
            seps = [d["sep"] for d in L if d["sep"] is not None]
            p(f"| {lay} | " + " | ".join(str(c[k]) for k in CATEGORIE)
              + f" | {sum(d['T'] for d in L) / len(L):.2f} | "
              + (f"{sum(seps) / len(seps):.1f}" if seps else "–") + f" | {len(L)} |")
        p(f"\n(3A = {nome[0]} insieme, 3B = {nome[1]} insieme)")

        iT = {(d["lay"], d["rot"], d["ruolo"], d["blocco"]): d["T"] for d in D}
        iS = {(d["lay"], d["rot"], d["ruolo"], d["blocco"]): d["sep"] for d in D if d["sep"] is not None}

        def diff(idx, l1, l2):
            return [idx[(l1, r, u, b)] - idx[(l2, r, u, b)] for r in ("R1", "R2") for u in ("a", "b")
                    for b in (1, 2) if (l1, r, u, b) in idx and (l2, r, u, b) in idx]

        dT = diff(iT, "A", "X")
        mT, pT = perm_appaiata(dT, True) if dT else (float("nan"), float("nan"))
        p(f"\nH1 gruppi, T(A) - T(X): {mT:+.2f} (n = {len(dT)}), p = {pT:.4f} (unilaterale, esatto)")
        X = Counter(d["div"] for d in D if d["lay"] == "X")
        pSV = binom_bilaterale(X["S"], X["S"] + X["V"])
        chi = "il timbro" if X["S"] > X["V"] else ("lo spazio" if X["V"] > X["S"] else "nessuno dei due")
        p(f"H2 in X: S (timbro) {X['S']}, V (spazio) {X['V']}, altre {sum(X.values()) - X['S'] - X['V']}; "
          f"binomiale S contro V p = {pSV:.4f}; prevale {chi}")
        # H2b, aggiunta il 2 dic dopo 20 prove T e PRIMA di aprire la chiave (controllo cieco: 6 V su 9 prove B,
        # quindi almeno 2 V fuori da X). V conta gruppi misti; in A e C0 lo spazio non li puo' formare, quindi
        # vengono da altro (per esempio dall'altezza: le coppie di timbro sono a incastro, gravi e acuti sono misti).
        # La parte di V dovuta allo spazio e' l'eccesso di V in X rispetto ad A e a C0, a parita' di prova.
        iV = {(d["lay"], d["rot"], d["ruolo"], d["blocco"]): float(d["div"] == "V") for d in D}
        nV = {lay: sum(1 for d in D if d["lay"] == lay and d["div"] == "V") for lay in ("C0", "A", "X")}
        dVA, dVC = diff(iV, "X", "A"), diff(iV, "X", "C0")
        mVA, pVA = perm_appaiata(dVA, True) if dVA else (float("nan"), float("nan"))
        mVC, pVC = perm_appaiata(dVC, True) if dVC else (float("nan"), float("nan"))
        p(f"H2b (esplorativa, fissata prima della chiave) V per disposizione: C0 {nV['C0']}, A {nV['A']}, "
          f"X {nV['X']}; eccesso di V in X: X - A {mVA:+.2f}, p = {pVA:.4f}; X - C0 {mVC:+.2f}, p = {pVC:.4f} "
          f"(unilaterali). V fuori da X = gruppi misti non dovuti allo spazio.")
        dA = diff(iS, "A", "C0")
        mA, pA = perm_appaiata(dA, True) if dA else (float("nan"), float("nan"))
        dX = diff(iS, "X", "C0")
        mX, pX = perm_appaiata(dX, False) if dX else (float("nan"), float("nan"))
        nM = {lay: sum(1 for d in D if d["lay"] == lay and d["div"] == "M") for lay in ("C0", "A", "X")}
        p(f"H3 apertura, separazione A - C0: {mA:+.2f} (n = {len(dA)}), p = {pA:.4f} (unilaterale); "
          f"X - C0: {mX:+.2f}, p = {pX:.4f} (bilaterale); risposte M: C0 {nM['C0']}, A {nM['A']}, X {nM['X']}")
        c3 = Counter(d["div"] for d in D)
        p(f"H4 coppia che resta unita: {nome[0]} {c3['3A']}, {nome[1]} {c3['3B']} "
          f"(test dei segni p = {binom_bilaterale(c3['3A'], c3['3A'] + c3['3B']):.4f})")

        attesa = {"A": "con", "X": "contro", "C0": "senza"}
        AX = [d for d in D if d["lay"] in ("A", "X")]
        k_ok = sum(d["rapp"] == attesa[d["lay"]] for d in AX)
        p(f"Rapporto nelle prove A e X: {k_ok}/{len(AX)} (p = {binom_coda(k_ok, len(AX), 0.5):.4f} contro 1/2); "
          f"in C0 'senza': {sum(d['rapp'] == 'senza' for d in D if d['lay'] == 'C0')}/"
          f"{sum(1 for d in D if d['lay'] == 'C0')}")

        b1 = {(d["lay"], d["rot"], d["ruolo"]): d["div"] for d in D if d["blocco"] == 1}
        b2 = {(d["lay"], d["rot"], d["ruolo"]): d["div"] for d in D if d["blocco"] == 2}
        com = [k for k in b1 if k in b2]
        acc, kap = kappa_cohen([b1[k] for k in com], [b2[k] for k in com])
        pabak = (len(CATEGORIE) * acc - 1) / (len(CATEGORIE) - 1) if com else float("nan")
        p(f"Stabilita' della divisione fra i blocchi: accordo {acc:.0%} "
          f"({sum(b1[k] == b2[k] for k in com)}/{len(com)}), kappa {kap:.2f}, PABAK {pabak:.2f}")

        C1 = mT >= 0.25 and pT < 0.05
        C1b = mA >= 1.0 and pA < 0.05
        C2 = len(AX) > 0 and k_ok >= 12 * len(AX) / 16
        C3 = len(com) > 0 and acc >= 2 / 3 - 1e-9
        effetti[q] = iT
        p(f"\nCriteri: C1 {'si' if C1 else 'no'}, C1b {'si' if C1b else 'no'}, C2 {'si' if C2 else 'no'}, "
          f"C3 {'si' if C3 else 'no'}")
        if not C3:
            p("Decisione: divisioni poco stabili fra i blocchi: ripetere i due blocchi un altro giorno.")
        elif C1:
            p("Decisione: lo spazio cambia chi sta con chi. La qualita' entra negli schizzi come asse della regola "
              "(accordo e contraddizione producono gruppi diversi).")
        elif C1b:
            p("Decisione: lo spazio apre il suono ma i gruppi seguono il timbro. La qualita' entra negli schizzi "
              "come asse per aprire e chiudere (uno o molti), non per scegliere i gruppi.")
        elif C2:
            p("Decisione: il rapporto si riconosce ma non cambia ne' i gruppi ne' l'apertura. Con questo contrasto "
              "la qualita' non entra come asse della regola.")
        else:
            p("Decisione: nessun effetto dello spazio. Con questo contrasto la qualita' non entra.")

    if len(effetti) == 2:
        ib, ir = effetti["brillantezza"], effetti["rumorosita"]
        dd = []
        for r in ("R1", "R2"):
            for u in ("a", "b"):
                for b in (1, 2):
                    A_, X_ = ("A", r, u, b), ("X", r, u, b)
                    if all(c in ib and c in ir for c in (A_, X_)):
                        dd.append((ir[A_] - ir[X_]) - (ib[A_] - ib[X_]))
        if dd:
            m, pp = perm_appaiata(dd, False)
            p(f"\n## Fra le qualita'\n\nEffetto sui gruppi (T(A) - T(X)) in rumorosita' meno brillantezza: {m:+.2f} "
              f"(n = {len(dd)}), p = {pp:.4f} (bilaterale, esplorativo)")
    testo = "\n".join(out)
    print(testo)
    if a.uscita:
        Path(a.uscita).write_text(testo + "\n")


if __name__ == "__main__":
    main()
