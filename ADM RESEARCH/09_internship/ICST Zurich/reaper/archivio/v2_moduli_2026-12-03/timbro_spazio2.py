"""Timbro e spazio 2: descrittori collegati alle regole e carrier. 3 dicembre 2026.

L'analisi e' quella della v1 (timbro_spazio.py, congelata il 30 novembre): questo file la richiama tale e quale
per il comando "analizza" e aggiunge un "applica" nuovo.

DUE REGOLE, ciascuna con i SUOI descrittori (quelli collegati nel pannello, ognuno con un peso 0..1):
  - DISTANZA: la distanza di timbro decide la distanza nello spazio (come la v1). Se il carrier e' collegato
    alla Distanza, si misura fra ogni sorgente e il carrier: simili vicini al carrier, diversi lontani
    (accordo) o il contrario (contraddizione). Se non e' collegato, vale fra tutte le coppie, come la v1.
  - SEGUI (guinzaglio ritardato): le sorgenti seguono il percorso del carrier. La somiglianza al carrier, sui
    descrittori collegati a Segui, decide QUANTO lo seguono (legame L fra 0 e 1) e CON QUANTO RITARDO:
    chi gli somiglia lo tallona, chi e' diverso arriva dopo (fino a RITARDO ms) o non lo segue (L = 0).
    In contraddizione il contrario. Il carrier si muove solo con la sua automazione.

Distanza di timbro fra due sorgenti, per una regola: media quadratica PESATA delle differenze sulle qualita'
collegate (peso 0 = non collegata), fra 0 e 1. Somiglianza w rispetto alla soglia (Sensibilita') come nella
v1: w = 0,5 + ((1 - d) - soglia) / 0,3, fra 0 e 1.

Posizione (3D, X destra, Y fronte, Z alto, da -1 a 1), per ogni sorgente i diversa dal carrier c:
  1. Segui:    V_i(t) = B_i(t) + L_i(t) * (C(t - tau_i(t)) - C(t_rif))
               C = percorso del carrier (la sua automazione), t_rif = inizio del tratto in cui c e' carrier;
               tau_i = RITARDO * (1 - w_i) in accordo, RITARDO * w_i in contraddizione;
               L_i = |S| * w_i in accordo (S > 0), |S| * (1 - w_i) in contraddizione (S < 0).
  2. Distanza: la distanza fra V_i e il carrier (adesso) si moltiplica per 1 - R (2 w_i - 1)
               (se deve crescere parte almeno da S_MIN).
  3. Forza:    F = B + FORZA * (risultato - B); rampa ai bordi della selezione; limiti -1..1.
Il carrier puo' cambiare nel tempo (colonna "carrier" del file --carrier-csv): al cambio i risultati dei due
tratti si incrociano in TRANSIZIONE ms.

Uso:
  python timbro_spazio2.py analizza ...                  (identico alla v1)
  python timbro_spazio2.py applica EVENTI BASE USCITA STATI --carrier-csv CARRIER.csv
         --pesi-dist 0,1,0.6,0,0,0 --pesi-segui 0,1,0,0.5,0,0 [--carrier-dist] [--carrier-segui]
         [--regola-dist 0.8] [--regola-segui 1] [--ritardo 1500] [--forza 0.6] [--transizione 300]
         [--sensibilita 0.8] [--tenuta 2000] [--categorie] [--rampa 0.1]
Qualita' (ordine dei pesi): attacco, brillantezza, rumorosita', densita', altezza, dinamica.
"""
import argparse
import csv
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import timbro_spazio as v1  # noqa: E402

NQ = v1.NQ
QUALITA = v1.QUALITA


def pesi(s):
    v = [float(x) for x in s.split(",")] if s else []
    v = (v + [0.0] * NQ)[:NQ]
    return np.clip(np.array(v), 0, 1)


def distanze_pesate(Q, w):
    """Q: (N, NQ); w: (NQ,) pesi. Matrice N x N delle distanze (NaN se nessuna qualita' collegata e misurabile)."""
    N = Q.shape[0]
    D = np.full((N, N), np.nan)
    for i in range(N):
        D[i, i] = 0.0
        for j in range(i + 1, N):
            num, den = 0.0, 0.0
            for q in range(NQ):
                if w[q] > 0 and np.isfinite(Q[i, q]) and np.isfinite(Q[j, q]):
                    num += w[q] * (Q[i, q] - Q[j, q]) ** 2
                    den += w[q]
            if den > 0:
                D[i, j] = D[j, i] = math.sqrt(num / den)
    return D


def somiglianza(d, sens):
    """w fra 0 e 1 (NaN dove d e' NaN), come la v1."""
    d = np.asarray(d, dtype=float)
    return np.where(np.isfinite(d), np.clip(0.5 + ((1 - np.nan_to_num(d)) - sens) / (2 * v1.AMPIEZZA), 0, 1), np.nan)


def leggi_carrier(percorso, G, N):
    c = np.zeros(G, dtype=int)
    if not percorso:
        return c
    with open(percorso) as fh:
        r = [row for row in csv.reader(fh) if row and not row[0].startswith("#")]
    vals = [int(round(float(x[1]))) for x in r[1:]]
    for g in range(min(G, len(vals))):
        c[g] = vals[g] if 0 <= vals[g] <= N else 0
    if len(vals) < G and vals:
        c[len(vals):] = c[len(vals) - 1]
    return c


def tratti(c):
    """Tratti a carrier costante: [(g0, g1, carrier)], g1 escluso."""
    out, g0 = [], 0
    for g in range(1, len(c) + 1):
        if g == len(c) or c[g] != c[g0]:
            out.append((g0, g, int(c[g0])))
            g0 = g
    return out


def cmd_applica(a):
    t, B = v1.leggi_base(a.base)                   # (G,), (G, N, 3)
    G, N, _ = B.shape
    ev = v1.leggi_eventi(a.eventi, N)
    t0, t1 = t[0], t[-1]
    dt = (t1 - t0) / max(G - 1, 1)
    wd, ws = pesi(a.pesi_dist), pesi(a.pesi_segui)
    carr = leggi_carrier(a.carrier_csv, G, N)

    # stati, come la v1
    cambi = sorted({e[0] for k in ev for e in ev[k] if t0 - 1e-9 <= e[0] <= t1})
    cambi = v1.tenuta_minima(t0, t1, [x for x in cambi if x > t0 + 1e-6], a.tenuta / 1000.0)

    def qualita_a(tt):
        Q = np.full((N, NQ), np.nan)
        for k in range(1, N + 1):
            L = ev[k]
            if not L:
                continue
            ult = None
            for e in L:
                if e[0] <= tt + 1e-9:
                    ult = e
                else:
                    break
            Q[k - 1] = (ult or L[0])[1]
        return Q
    QS = [qualita_a(x) for x in cambi]
    QC = [v1.categorie(Q) if a.categorie else Q for Q in QS]
    DD = [distanze_pesate(Q, wd) for Q in QC]
    DS = [distanze_pesate(Q, ws) for Q in QC]

    # distanze per ogni punto della griglia, con la transizione fra stati
    tr = max(a.transizione / 1000.0, 1e-6)
    Dd = np.zeros((G, N, N))
    Ds = np.zeros((G, N, N))
    stato = np.zeros(G, dtype=int)
    for g in range(G):
        s = max(0, int(np.searchsorted(cambi, t[g] + 1e-9)) - 1)
        stato[g] = s
        for M, out in ((DD, Dd), (DS, Ds)):
            Dn = M[s]
            if s > 0 and a.transizione > 0:
                u = min(1.0, (t[g] - cambi[s]) / tr)
                Dp = M[s - 1]
                Dn = np.where(np.isfinite(Dp) & np.isfinite(Dn), (1 - u) * Dp + u * Dn, Dn)
            out[g] = Dn

    usa_dist = wd.sum() > 0 and abs(a.regola_dist) > 0
    usa_segui = a.carrier_segui and ws.sum() > 0 and abs(a.regola_segui) > 0
    Lg = np.zeros((G, N))
    Tau = np.zeros((G, N))
    DdC = np.full((G, N), np.nan)                  # distanza di timbro (Distanza) dal carrier, per il pannello

    def soluzione(g0, g1, c, registra=True):
        """Posizioni per i punti g0..g1-1 con il carrier c (1..N, 0 = nessuno). Restituisce (g1-g0, N, 3).
        registra=False: non scrive legame, ritardo e distanza dal carrier (serve per il tratto precedente prolungato)."""
        idx = np.arange(g0, g1)
        X = B[idx].copy()
        if c == 0:
            # nessun carrier: la Distanza vale fra tutte le coppie (v1), sul piano orizzontale
            if usa_dist and not a.carrier_dist:
                I, J = np.triu_indices(N, 1)
                Dt = Dd[idx][:, I, J]
                F2, _ = v1.risolvi(B[idx, :, :2], Dt, a.regola_dist, 1.0, False, a.sensibilita)
                X[:, :, :2] = F2
            return X
        ci = c - 1
        C = B[:, ci, :]                            # percorso del carrier (tutta la griglia)
        rif = C[g0]
        for i in range(N):
            if i == ci:
                continue
            # 1. Segui: guinzaglio ritardato
            if usa_segui:
                w = somiglianza(Ds[idx, i, ci], a.sensibilita)
                w = np.nan_to_num(w, nan=0.0 if a.regola_segui > 0 else 1.0)
                L = abs(a.regola_segui) * (w if a.regola_segui > 0 else 1 - w)
                tau = (a.ritardo / 1000.0) * ((1 - w) if a.regola_segui > 0 else w)
                tg = np.clip(t[idx] - tau, t[g0], t[-1])
                Cr = np.stack([np.interp(tg, t, C[:, k]) for k in range(3)], axis=1)
                X[:, i, :] = B[idx, i, :] + L[:, None] * (Cr - rif)
                if registra:
                    Lg[idx, i] = L
                    Tau[idx, i] = tau
            # 2. Distanza dal carrier (adesso)
            if usa_dist and a.carrier_dist:
                w = somiglianza(Dd[idx, i, ci], a.sensibilita)
                fatt = np.where(np.isfinite(w), 1 - a.regola_dist * (2 * np.nan_to_num(w) - 1), 1.0)
                o = X[:, i, :] - C[idx]
                Lo = np.linalg.norm(o, axis=1)
                # sorgenti sopra il carrier: direzione di riserva, diversa per ogni sorgente
                ang = 2 * math.pi * i / max(N, 1)
                riserva = np.array([math.sin(ang), math.cos(ang), 0.0])
                piccolo = Lo < 1e-4
                o[piccolo] = riserva
                Lo = np.where(piccolo, 1.0, Lo)
                base_l = np.where(piccolo, 0.0, np.linalg.norm(X[:, i, :] - C[idx], axis=1))
                T = np.where(fatt > 1, np.maximum(base_l, v1.S_MIN), base_l) * fatt
                X[:, i, :] = C[idx] + o / Lo[:, None] * T[:, None]
            if registra:
                DdC[idx, i] = Dd[idx, i, ci]
        return X

    # tratti a carrier costante, incrociati in TRANSIZIONE ms al cambio
    R = B.copy()
    ntr = max(1, int(round((a.transizione / 1000.0) / max(dt, 1e-9)))) if a.transizione > 0 else 0
    prec = None
    for (g0, g1, c) in tratti(carr):
        X = soluzione(g0, g1, c)
        if prec is not None and ntr > 0:
            pg0, pc = prec
            e = min(g1, g0 + ntr)
            Xp = soluzione(pg0, e, pc, registra=False)[g0 - pg0:]  # il tratto precedente, prolungato
            u = ((np.arange(g0, e) - g0 + 1) / (ntr + 1))[:, None, None]
            X[:e - g0] = (1 - u) * Xp + u * X[:e - g0]
        R[g0:g1] = X
        prec = (g0, c)

    F = B + a.forza * (R - B)
    if a.rampa > 0:
        rw = np.clip(np.minimum(t - t0, t1 - t) / a.rampa, 0, 1)
        F = B + rw[:, None, None] * (F - B)
    F = np.clip(F, -1, 1)
    scarto = np.linalg.norm(F - B, axis=2)

    # accordo (regola Distanza): +1 simili vicini e diversi lontani, -1 il contrario
    def accordo(P, g):
        c = carr[g]
        if c > 0 and a.carrier_dist:
            ci = c - 1
            coppie = [(i, ci) for i in range(N) if i != ci]
        else:
            coppie = [(i, j) for i in range(N) for j in range(i + 1, N)]
        v = []
        for i, j in coppie:
            w = somiglianza(Dd[g, i, j], a.sensibilita)
            if np.isfinite(w):
                v.append((2 * w - 1) * (1 - np.linalg.norm(P[g, i] - P[g, j]) / v1.S_RIF))
        return float(np.clip(np.mean(v), -1, 1)) if v else 0.0
    acc_b = np.array([accordo(B, g) for g in range(G)])
    acc_f = np.array([accordo(F, g) for g in range(G)])

    with open(a.uscita, "w", newline="") as fh:
        fh.write(f"# v2 regola_dist={a.regola_dist:g} regola_segui={a.regola_segui:g} ritardo_ms={a.ritardo:g} "
                    f"forza={a.forza:g} transizione_ms={a.transizione:g} sensibilita={a.sensibilita:g} "
                    f"pesi_dist={a.pesi_dist} pesi_segui={a.pesi_segui} carrier_dist={int(a.carrier_dist)} "
                    f"carrier_segui={int(a.carrier_segui)} tenuta_ms={a.tenuta:g} categorie={int(a.categorie)}\n")
        w = csv.writer(fh)
        intest = ["t", "stato", "carrier", "accordo_base", "accordo_finale"]
        for k in range(1, N + 1):
            intest += [f"x{k}", f"y{k}", f"z{k}", f"scarto{k}", f"legame{k}", f"ritardo{k}", f"dist_carrier{k}"]
        w.writerow(intest)
        for g in range(G):
            r = [f"{t[g]:.4f}", stato[g], int(carr[g]), f"{acc_b[g]:.4f}", f"{acc_f[g]:.4f}"]
            for k in range(N):
                dc = DdC[g, k]
                r += [f"{F[g, k, 0]:.5f}", f"{F[g, k, 1]:.5f}", f"{F[g, k, 2]:.5f}", f"{scarto[g, k]:.5f}",
                      f"{Lg[g, k]:.4f}", f"{Tau[g, k]:.4f}", ("" if not np.isfinite(dc) else f"{dc:.4f}")]
            w.writerow(r)

    # stati: stesso formato della v1 (forma e gruppi vuoti), cosi' il pannello li legge allo stesso modo
    with open(a.stati, "w", newline="") as fh:
        w = csv.writer(fh)
        intest = ["stato", "t", "forma", "gruppi"]
        for k in range(1, N + 1):
            intest += [f"gruppo{k}"] + [f"{q}{k}" for q in QUALITA]
        w.writerow(intest)
        for s, x in enumerate(cambi):
            r = [s, f"{x:.4f}", "", ""]
            for k in range(N):
                r += [0] + [("" if not np.isfinite(v) else f"{v:.4f}") for v in QS[s][k]]
            w.writerow(r)

    seg = [k for k in range(N) if Lg[:, k].max() > 0]
    print(f"sorgenti {N}, punti {G}, stati {len(cambi)}, tratti di carrier {len(tratti(carr))}")
    print(f"distanza: {'dal carrier' if a.carrier_dist else 'fra tutte le coppie'}, "
          f"{'attiva' if usa_dist else 'spenta'}; segui: {'attiva' if usa_segui else 'spenta'}")
    print(f"accordo della base: media {acc_b.mean():+.2f}; dopo le regole: media {acc_f.mean():+.2f}")
    print(f"scarto: medio {scarto.mean():.3f}, massimo {scarto.max():.3f}; seguono: {[k + 1 for k in seg]}")


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "analizza":
        v1.main()
        return
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("applica")
    p.add_argument("eventi")
    p.add_argument("base")
    p.add_argument("uscita")
    p.add_argument("stati")
    p.add_argument("--carrier-csv", default="")
    p.add_argument("--pesi-dist", default="0,1,1,0,0,0")
    p.add_argument("--pesi-segui", default="0,0,0,0,0,0")
    p.add_argument("--carrier-dist", action="store_true")
    p.add_argument("--carrier-segui", action="store_true")
    p.add_argument("--regola-dist", type=float, default=0.8)
    p.add_argument("--regola-segui", type=float, default=1.0)
    p.add_argument("--ritardo", type=float, default=1500.0, help="ritardo massimo (ms)")
    p.add_argument("--forza", type=float, default=0.6)
    p.add_argument("--transizione", type=float, default=300.0)
    p.add_argument("--sensibilita", type=float, default=0.8)
    p.add_argument("--tenuta", type=float, default=0.0)
    p.add_argument("--categorie", action="store_true")
    p.add_argument("--rampa", type=float, default=0.1)
    a = ap.parse_args()
    cmd_applica(a)


if __name__ == "__main__":
    main()
