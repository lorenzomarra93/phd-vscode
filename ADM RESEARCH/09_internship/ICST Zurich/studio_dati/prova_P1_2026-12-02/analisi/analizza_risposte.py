"""Analisi della prova P1, scritta il 2 dicembre 2026 PRIMA dell'ascolto (piano preregistrato nel documento Word).

Uso: python analizza_risposte.py SCHEDA_COMPILATA.csv [--chiave ../chiave_SEGRETA.csv] [--uscita report.md]

Misure per prova (dalla scheda): coppia 1 = i due suoni scuri (brillantezza) o tonici (rumorosita'),
coppia 2 = i due brillanti o rumorosi; 0 = non formano un gruppo, 1 = in parte, 2 = si', chiaramente.
  G = (coppia 1 + coppia 2) / 4, fra 0 e 1: quanto i suoni simili si sentono insieme.
Confronti (per qualita'), appaiati per rotazione, ruolo e blocco (8 coppie di prove per confronto):
  principale: A contro X (H1-H2), test di permutazione esatto a segni scambiati, unilaterale (A > X);
  secondari:  A contro C0, C0 contro X, bilaterali, correzione di Holm.
Riconoscimento del rapporto: A -> "con", X -> "contro", C0 -> "senza". Il criterio usa solo le prove A e X,
  dove la scelta vera e' fra "con" e "contro" (C0 si riconosce subito: tutto da un punto), quindi il caso
  vale 1/2; "senza" e "?" contano come errori. Test binomiale unilaterale.
Affidabilita': accordo fra blocco 1 e blocco 2 sui punteggi di coppia (0/1/2); kappa pesata lineare.
Asimmetria (H4): coppia 1 contro coppia 2, test dei segni bilaterale.
Confronto fra le qualita' (H3): (G(A) - G(X)) in rumorosita' meno lo stesso in brillantezza, appaiato per
  rotazione, ruolo e blocco, permutazione esatta bilaterale.
Criteri di decisione (preregistrati, per qualita'):
  C1 effetto della disposizione: G(A) - G(X) >= 0,25 e p < 0,05;
  C2 rapporto riconoscibile: nelle 16 prove A e X almeno 12 risposte giuste (p = 0,038 contro 1/2);
  C3 affidabilita': kappa pesata fra i blocchi >= 0,40 (accordo almeno moderato, Landis e Koch 1977).
"""
import argparse
import csv
import itertools
import math
from collections import defaultdict
from pathlib import Path

QUI = Path(__file__).resolve().parent


def leggi(percorso):
    with open(percorso, newline="") as fh:
        return list(csv.DictReader(fh))


def colonna(riga, inizio):
    for k in riga:
        if k.startswith(inizio):
            return riga[k].strip()
    return ""


def perm_appaiata(d, unilaterale=True):
    """Test esatto a segni scambiati sulla media delle differenze d."""
    n = len(d)
    oss = sum(d) / n
    conta, tot = 0, 0
    for segni in itertools.product((1, -1), repeat=n):
        m = sum(s * x for s, x in zip(segni, d)) / n
        tot += 1
        if unilaterale:
            conta += m >= oss - 1e-12
        else:
            conta += abs(m) >= abs(oss) - 1e-12
    return oss, conta / tot


def binom_coda(k, n, p):
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k, n + 1))


def segni(d):
    pos, neg = sum(x > 0 for x in d), sum(x < 0 for x in d)
    n = pos + neg
    if n == 0:
        return pos, neg, 1.0
    k = max(pos, neg)
    return pos, neg, min(1.0, 2 * binom_coda(k, n, 0.5))


def kappa_pesata(a, b, categorie=(0, 1, 2)):
    k = len(categorie)
    idx = {c: i for i, c in enumerate(categorie)}
    O = [[0] * k for _ in range(k)]
    for x, y in zip(a, b):
        O[idx[x]][idx[y]] += 1
    n = len(a)
    ra = [sum(O[i]) for i in range(k)]
    cb = [sum(O[i][j] for i in range(k)) for j in range(k)]
    w = [[abs(i - j) / (k - 1) for j in range(k)] for i in range(k)]
    oss = sum(w[i][j] * O[i][j] for i in range(k) for j in range(k)) / n
    att = sum(w[i][j] * ra[i] * cb[j] for i in range(k) for j in range(k)) / n ** 2
    return 1 - oss / att if att > 0 else float("nan")


def holm(p):
    ordine = sorted(range(len(p)), key=lambda i: p[i])
    adj, mx = [0] * len(p), 0
    for r, i in enumerate(ordine):
        mx = max(mx, min(1, (len(p) - r) * p[i]))
        adj[i] = mx
    return adj


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("scheda")
    ap.add_argument("--chiave", default=str(QUI.parent / "chiave_SEGRETA.csv"))
    ap.add_argument("--uscita", default=None)
    a = ap.parse_args()
    chiave = {r["prova"]: r for r in leggi(a.chiave)}
    risp = [r for r in leggi(a.scheda) if r["prova"] in chiave]
    out = []
    p = out.append

    dati, mancanti = [], []
    for r in risp:
        k = chiave[r["prova"]]
        try:
            c1 = int(colonna(r, "coppia_1"))
            c2 = int(colonna(r, "coppia_2"))
        except ValueError:
            mancanti.append(r["prova"])
            continue
        gruppi = colonna(r, "gruppi")
        sep = colonna(r, "separazione")
        dati.append(dict(prova=r["prova"], blocco=int(k["blocco"]), q=k["qualita"], lay=k["disposizione"],
                         rot=k["rotazione"], ruolo=k["ruolo"], c1=c1, c2=c2, G=(c1 + c2) / 4,
                         gruppi=int(gruppi) if gruppi.isdigit() else None,
                         sep=int(sep) if sep.isdigit() else None,
                         rapp=colonna(r, "rapporto").lower(), qs=colonna(r, "qualita_sentita").upper()))
    p(f"# Prova P1: risultati\n\nProve analizzate: {len(dati)} su {len(chiave)}"
      + (f"; senza risposta: {', '.join(mancanti)}" if mancanti else "") + "\n")

    # controllo della qualita' sentita
    giuste = sum((d["qs"][:1] == "B") == (d["q"] == "brillantezza") for d in dati if d["qs"])
    con_qs = sum(1 for d in dati if d["qs"])
    if con_qs:
        p(f"Qualita' riconosciuta: {giuste}/{con_qs}\n")

    decisioni = {}
    for q in ("brillantezza", "rumorosita"):
        D = [d for d in dati if d["q"] == q]
        if not D:
            continue
        p(f"\n## {q}\n")
        p("| disposizione | G medio | coppia 1 | coppia 2 | gruppi (mediana) | separazione (mediana) | n |")
        p("|---|---|---|---|---|---|---|")
        med = lambda v: sorted(v)[len(v) // 2] if v else float("nan")
        G = {}
        for lay in ("C0", "A", "X"):
            L = [d for d in D if d["lay"] == lay]
            if not L:
                continue
            G[lay] = sum(d["G"] for d in L) / len(L)
            p(f"| {lay} | {G[lay]:.2f} | {sum(d['c1'] for d in L) / len(L):.2f} | {sum(d['c2'] for d in L) / len(L):.2f} "
              f"| {med([d['gruppi'] for d in L if d['gruppi']])} | {med([d['sep'] for d in L if d['sep']])} | {len(L)} |")
        idx = {(d["lay"], d["rot"], d["ruolo"], d["blocco"]): d["G"] for d in D}

        def diff(l1, l2):
            return [idx[(l1, r, u, b)] - idx[(l2, r, u, b)] for r in ("R1", "R2") for u in ("a", "b")
                    for b in (1, 2) if (l1, r, u, b) in idx and (l2, r, u, b) in idx]
        dAX = diff("A", "X")
        mAX, pAX = perm_appaiata(dAX, True) if dAX else (float("nan"), float("nan"))
        sec = [("A", "C0"), ("C0", "X")]
        ps, ms = [], []
        for l1, l2 in sec:
            dd = diff(l1, l2)
            m, pp = perm_appaiata(dd, False) if dd else (float("nan"), float("nan"))
            ms.append(m)
            ps.append(pp)
        pa = holm(ps)
        p(f"\nPrincipale A - X: differenza media di G {mAX:+.2f} (n = {len(dAX)}), p = {pAX:.4f} (unilaterale, esatto)")
        for (l1, l2), m, pp, ph in zip(sec, ms, ps, pa):
            p(f"Secondario {l1} - {l2}: {m:+.2f}, p = {pp:.4f}, Holm {ph:.4f}")

        # rapporto
        attesa = {"A": "con", "X": "contro", "C0": "senza"}
        p("\nRapporto (righe: disposizione; colonne: risposta)\n")
        p("| | con | contro | senza | ? |")
        p("|---|---|---|---|---|")
        for lay in ("A", "X", "C0"):
            L = [d for d in D if d["lay"] == lay]
            cnt = defaultdict(int)
            for d in L:
                cnt[d["rapp"] if d["rapp"] in ("con", "contro", "senza") else "?"] += 1
            p(f"| {lay} | {cnt['con']} | {cnt['contro']} | {cnt['senza']} | {cnt['?']} |")
        AX = [d for d in D if d["lay"] in ("A", "X")]
        k_ok = sum(d["rapp"] == attesa[d["lay"]] for d in AX)
        p_rap = binom_coda(k_ok, len(AX), 1 / 2) if AX else float("nan")
        tutte_ok = sum(d["rapp"] == attesa[d["lay"]] for d in D)
        p(f"\nRiconoscimento nelle prove A e X: {k_ok}/{len(AX)} (p = {p_rap:.4f} contro 1/2); in tutte: {tutte_ok}/{len(D)}")

        # affidabilita'
        b1 = {(d["lay"], d["rot"], d["ruolo"]): d for d in D if d["blocco"] == 1}
        b2 = {(d["lay"], d["rot"], d["ruolo"]): d for d in D if d["blocco"] == 2}
        com = [k for k in b1 if k in b2]
        x1 = [b1[k]["c1"] for k in com] + [b1[k]["c2"] for k in com]
        x2 = [b2[k]["c1"] for k in com] + [b2[k]["c2"] for k in com]
        acc = sum(u == v for u, v in zip(x1, x2)) / len(x1) if x1 else float("nan")
        kap = kappa_pesata(x1, x2) if x1 else float("nan")
        p(f"Affidabilita' fra i blocchi: accordo esatto {acc:.0%}, kappa pesata {kap:.2f} ({len(x1)} punteggi)")

        # asimmetria
        pos, neg, ps_ = segni([d["c1"] - d["c2"] for d in D])
        nome1, nome2 = ("scuri", "brillanti") if q == "brillantezza" else ("tonici", "rumorosi")
        p(f"Asimmetria: coppia dei {nome1} piu' unita in {pos} prove, dei {nome2} in {neg} (test dei segni p = {ps_:.4f})")

        C1 = (mAX >= 0.25) and (pAX < 0.05)
        C2 = len(AX) > 0 and k_ok >= 12 * len(AX) / 16
        C3 = (kap >= 0.40) if kap == kap else acc == 1.0      # kappa indefinita: risposte tutte uguali
        decisioni[q] = dict(C1=C1, C2=C2, C3=C3, idx=idx)
        p(f"\nCriteri: C1 {'si' if C1 else 'no'}, C2 {'si' if C2 else 'no'}, C3 {'si' if C3 else 'no'}")
        if C1 and C3 and C2:
            p("Decisione: la qualita' entra negli schizzi come asse della regola; il rapporto si sente e si riconosce.")
        elif C1 and C3:
            p("Decisione: la qualita' entra negli schizzi; la disposizione cambia i gruppi, ma il rapporto non si nomina.")
        elif C1:
            p("Decisione: effetto presente ma risposte poco stabili fra i blocchi: ripetere i due blocchi un altro giorno.")
        elif C3:
            p("Decisione: risposte stabili e nessun effetto: con questo contrasto la qualita' non entra negli schizzi.")
        else:
            p("Decisione: nessun effetto e risposte poco stabili: non si decide, ripetere dopo un'altra pratica.")
    if len(decisioni) == 2:
        ib, ir = decisioni["brillantezza"]["idx"], decisioni["rumorosita"]["idx"]
        dd = []
        for r in ("R1", "R2"):
            for u in ("a", "b"):
                for b in (1, 2):
                    ch = [("A", r, u, b), ("X", r, u, b)]
                    if all(c in ib and c in ir for c in ch):
                        dd.append((ir[ch[0]] - ir[ch[1]]) - (ib[ch[0]] - ib[ch[1]]))
        if dd:
            m, pp = perm_appaiata(dd, False)
            p(f"\n## Fra le qualita' (H3)\n\nEffetto della disposizione (A - X) in rumorosita' meno brillantezza: "
              f"{m:+.2f} (n = {len(dd)}), p = {pp:.4f} (bilaterale, esatto)")
    testo = "\n".join(out)
    print(testo)
    if a.uscita:
        Path(a.uscita).write_text(testo + "\n")


if __name__ == "__main__":
    main()
