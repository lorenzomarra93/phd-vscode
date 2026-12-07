"""Timbro e spazio 2 (versione semplice, 3 dicembre 2026): matrice a spine, quattro descrittori, una regola, carrier.

La versione a moduli della mattina (due regole, sei descrittori) e' in reaper/archivio/v2_moduli_2026-12-03/.
L'analisi degli eventi e' quella della v1.2 (timbro_spazio.py, congelata il 30 novembre): "analizza" la richiama.

QUATTRO DESCRITTORI, ognuno con una spina (collegato o no) e un peso 0..1:
  0 sovrapposizione spettrale  coppia: profili di loudness sulle 24 bande Bark (somiglianza.py, "colore in comune"),
                               mediati sull'evento in corso di ciascuna traccia; distanza = 1 - sovrapposizione
  1 dinamica                   per suono: loudness dell'evento (LUFS, pesatura K), 0 = -54 LUFS, 1 = -6 LUFS
  2 centroide oppure f0        per suono: baricentro del profilo in Bark (4..16 Bark), assoluto;
                               oppure la fondamentale (50..1500 Hz in ottave; non misurabile nei rumori)
  3 rumorosita'                per suono: rapporto armonico/rumore (30 dB = 0 .. -5 dB = 1)
Distanza di timbro di una coppia = media quadratica pesata delle differenze sui descrittori collegati.
Somiglianza w rispetto alla soglia (Sensibilita') come nella v1.

UNA REGOLA, DISTANZA (R da -1 a +1): la distanza nello spazio si moltiplica per 1 - R (2w - 1).
  Carrier spento: fra tutte le coppie, sul piano orizzontale (come la v1).
  Carrier acceso: dal carrier. In piu' le sorgenti lo SEGUONO (guinzaglio ritardato):
     V = B + L (C(t - tau) - C(inizio del tratto)),  L = |R| w, tau = RITARDO (1 - w) in accordo,
     L = |R| (1 - w), tau = RITARDO w in contraddizione. Il carrier si muove solo con la sua automazione.
Poi Forza, rampa ai bordi della selezione, limiti -1..1. Stati per evento, Tenuta minima e Transizione come la v1.

Uso:
  python timbro_spazio2.py analizza ...       (identico alla v1)
  python timbro_spazio2.py applica EVENTI BASE USCITA STATI --wav T1.wav T2.wav ... [--t0 0]
         [--carrier-csv C.csv] [--segui] --pesi 1,0.6,0,0.4 [--centro centroide|f0] [--regola 0.8]
         [--ritardo 1500] [--forza 0.6] [--transizione 300] [--sensibilita 0.8] [--tenuta 2000] [--rampa 0.1]
"""
import argparse
import csv
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import timbro_spazio as v1  # noqa: E402

ND = 4
FPS_PROFILO = 20


def pesi(s):
    v = [float(x) for x in s.split(",")] if s else []
    return np.clip(np.array((v + [0.0] * ND)[:ND]), 0, 1)


def somiglianza(d, sens):
    d = np.asarray(d, dtype=float)
    return np.where(np.isfinite(d), np.clip(0.5 + ((1 - np.nan_to_num(d)) - sens) / (2 * v1.AMPIEZZA), 0, 1), np.nan)


def leggi_eventi(percorso, N):
    """Per traccia: lista di (inizio, fine, din, cen, f0, rum), valori 0..1."""
    ev = {k: [] for k in range(1, N + 1)}
    with open(percorso) as fh:
        righe = [r for r in fh if not r.startswith("#")]
    for r in csv.DictReader(righe):
        k = int(r["traccia"])
        if k > N:
            continue

        def f(n):
            v = r.get(n, "")
            return float(v) if v not in ("", "nan") else float("nan")
        bk = f("baricentro_bark")
        cen = v1.scala(bk, v1.BRILL_MIN, v1.BRILL_MAX) if math.isfinite(bk) else float("nan")
        ev[k].append((f("inizio_s"), f("fine_s"), f("q_dinamica"), cen, f("q_altezza"), f("q_rumorosita")))
    for k in ev:
        ev[k].sort()
    return ev


def profili(wavs, t0):
    """Profilo di loudness per banda Bark di ogni traccia (24 x fotogrammi) e i tempi di progetto dei fotogrammi."""
    import somiglianza as sm
    P, T = [], []
    for w in wavs:
        x, sr = sm.carica(w)
        p, _, _, liv = sm.colore(x, sr, FPS_PROFILO)
        p[:, liv < liv.max() - 60] = 0.0          # fotogrammi muti: niente profilo
        P.append(p)
        T.append(t0 + np.arange(p.shape[1]) / FPS_PROFILO)
    return P, T


def profilo_evento(P, T, a, b):
    m = (T >= a) & (T < max(b, a + 1.0 / FPS_PROFILO))
    if not m.any():
        return None
    q = P[:, m].sum(1)
    s = q.sum()
    return q / s if s > 0 else None


def tratti(c):
    out, g0 = [], 0
    for g in range(1, len(c) + 1):
        if g == len(c) or c[g] != c[g0]:
            out.append((g0, g, int(c[g0])))
            g0 = g
    return out


def risolvi_curva(B, Dt, r, sens, iterazioni=500, passo=0.05, ancora=0.04):
    """Come v1.risolvi (forza 1, piano X/Y), ma con la regola punto per punto: r ha forma (G,).
    Dove r = 0 la distanza obiettivo e' quella della base e la disposizione resta la base."""
    Gn, N, _ = B.shape
    I, J = np.triu_indices(N, 1)
    P = len(I)
    M = np.zeros((N, P))
    M[I, np.arange(P)] = 1.0
    M[J, np.arange(P)] = -1.0
    S = np.linalg.norm(B[:, I] - B[:, J], axis=2)                      # (G, P) distanze della base
    w = v1.somiglianza(Dt, sens)
    fattore = np.where(np.isfinite(w), 1 - r[:, None] * (2 * np.nan_to_num(w) - 1), 1.0)
    T = np.where(fattore > 1, np.maximum(S, v1.S_MIN), S) * fattore
    X = B.copy()
    if P > 0 and np.any(np.abs(r) > 0):
        for _ in range(iterazioni):
            d = X[:, I] - X[:, J]
            L = np.maximum(np.linalg.norm(d, axis=2), 1e-4)
            e = (L - T) / L
            g = np.einsum("np,gpc->gnc", M, e[:, :, None] * d)
            X -= passo * (g + ancora * (X - B))
    return X, T


def leggi_regola(a, t):
    """Regola per ogni punto della griglia: dalla curva (--regola-csv, t,regola) se c'e', altrimenti costante."""
    if a.regola_csv:
        tt, vv = [], []
        with open(a.regola_csv) as fh:
            for r in list(csv.reader(fh))[1:]:
                if len(r) >= 2:
                    tt.append(float(r[0]))
                    vv.append(float(r[1]))
        if tt:
            return np.clip(np.interp(t, tt, vv), -1, 1)
    return np.full(len(t), float(np.clip(a.regola, -1, 1)))


def cmd_applica(a):
    t, B = v1.leggi_base(a.base)
    G, N, _ = B.shape
    ev = leggi_eventi(a.eventi, N)
    t0, t1 = t[0], t[-1]
    dt = (t1 - t0) / max(G - 1, 1)
    W = pesi(a.pesi)
    qc = 2 if a.centro == "f0" else 1                    # colonna di Q per il terzo descrittore

    carr = np.zeros(G, dtype=int)
    if a.segui and a.carrier_csv:
        with open(a.carrier_csv) as fh:
            vals = [int(round(float(r[1]))) for r in list(csv.reader(fh))[1:] if r]
        for g in range(min(G, len(vals))):
            carr[g] = vals[g] if 0 <= vals[g] <= N else 0

    P, T = profili(a.wav[:N], a.t0)

    cambi = sorted({e[0] for k in ev for e in ev[k] if t0 - 1e-9 <= e[0] <= t1})
    cambi = v1.tenuta_minima(t0, t1, [x for x in cambi if x > t0 + 1e-6], a.tenuta / 1000.0)

    def stato_a(tt):
        """Qualita' (N x 4: din, cen, f0, rum) e sovrapposizione spettrale (N x N) nell'istante tt."""
        Q = np.full((N, 4), np.nan)
        prof = [None] * N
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
            e = ult or L[0]
            Q[k - 1] = e[2:6]
            if k - 1 < len(P):
                prof[k - 1] = profilo_evento(P[k - 1], T[k - 1], e[0], e[1])
        OV = np.full((N, N), np.nan)
        for i in range(N):
            OV[i, i] = 1.0
            for j in range(i + 1, N):
                if prof[i] is not None and prof[j] is not None:
                    OV[i, j] = OV[j, i] = float(np.minimum(prof[i], prof[j]).sum())
        return Q, OV

    ST = [stato_a(x) for x in cambi]

    def distanze(Q, OV):
        D = np.full((N, N), np.nan)
        for i in range(N):
            D[i, i] = 0.0
            for j in range(i + 1, N):
                comp = [(W[0], 1 - OV[i, j]), (W[1], abs(Q[i, 0] - Q[j, 0])),
                        (W[2], abs(Q[i, qc] - Q[j, qc])), (W[3], abs(Q[i, 3] - Q[j, 3]))]
                num = sum(w * d * d for w, d in comp if w > 0 and math.isfinite(d))
                den = sum(w for w, d in comp if w > 0 and math.isfinite(d))
                if den > 0:
                    D[i, j] = D[j, i] = math.sqrt(num / den)
        return D
    DS = [distanze(Q, OV) for Q, OV in ST]

    tr = max(a.transizione / 1000.0, 1e-6)
    Dd = np.zeros((G, N, N))
    stato = np.zeros(G, dtype=int)
    for g in range(G):
        s = max(0, int(np.searchsorted(cambi, t[g] + 1e-9)) - 1)
        stato[g] = s
        Dn = DS[s]
        if s > 0 and a.transizione > 0:
            u = min(1.0, (t[g] - cambi[s]) / tr)
            Dp = DS[s - 1]
            Dn = np.where(np.isfinite(Dp) & np.isfinite(Dn), (1 - u) * Dp + u * Dn, Dn)
        Dd[g] = Dn

    Rg = leggi_regola(a, t)                               # regola punto per punto (-1..+1)
    curva = bool(np.ptp(Rg) > 1e-6)
    attiva = W.sum() > 0 and bool(np.any(np.abs(Rg) > 0))
    Lg = np.zeros((G, N))
    Tau = np.zeros((G, N))
    DdC = np.full((G, N), np.nan)

    def soluzione(g0, g1, c, registra=True):
        idx = np.arange(g0, g1)
        X = B[idx].copy()
        if not attiva:
            return X
        if c == 0:
            if not a.segui:
                I, J = np.triu_indices(N, 1)
                F2, _ = risolvi_curva(B[idx, :, :2], Dd[idx][:, I, J], Rg[idx], a.sensibilita)
                X[:, :, :2] = F2
            return X
        ci = c - 1
        C = B[:, ci, :]
        rif = C[g0]
        Ri = Rg[idx]
        pos = Ri > 0
        for i in range(N):
            if i == ci:
                continue
            w = somiglianza(Dd[idx, i, ci], a.sensibilita)
            # guinzaglio ritardato
            wl = np.where(np.isfinite(w), np.nan_to_num(w), np.where(pos, 0.0, 1.0))
            L = np.abs(Ri) * np.where(pos, wl, 1 - wl)
            tau = (a.ritardo / 1000.0) * np.where(pos, 1 - wl, wl)
            tg = np.clip(t[idx] - tau, t[g0], t[-1])
            Cr = np.stack([np.interp(tg, t, C[:, k]) for k in range(3)], axis=1)
            X[:, i, :] = B[idx, i, :] + L[:, None] * (Cr - rif)
            # distanza dal carrier
            fatt = np.where(np.isfinite(w), 1 - Ri * (2 * np.nan_to_num(w) - 1), 1.0)
            o = X[:, i, :] - C[idx]
            Lo = np.linalg.norm(o, axis=1)
            ang = 2 * math.pi * i / max(N, 1)
            piccolo = Lo < 1e-4
            o[piccolo] = np.array([math.sin(ang), math.cos(ang), 0.0])
            base_l = np.where(piccolo, 0.0, Lo)
            Lo = np.where(piccolo, 1.0, Lo)
            Tm = np.where(fatt > 1, np.maximum(base_l, v1.S_MIN), base_l) * fatt
            X[:, i, :] = C[idx] + o / Lo[:, None] * Tm[:, None]
            if registra:
                Lg[idx, i] = L
                Tau[idx, i] = tau
                DdC[idx, i] = Dd[idx, i, ci]
        return X

    Rr = B.copy()
    ntr = max(1, int(round((a.transizione / 1000.0) / max(dt, 1e-9)))) if a.transizione > 0 else 0
    prec = None
    for (g0, g1, c) in tratti(carr):
        X = soluzione(g0, g1, c)
        if prec is not None and ntr > 0:
            pg0, pc = prec
            e = min(g1, g0 + ntr)
            Xp = soluzione(pg0, e, pc, registra=False)[g0 - pg0:]
            u = ((np.arange(g0, e) - g0 + 1) / (ntr + 1))[:, None, None]
            X[:e - g0] = (1 - u) * Xp + u * X[:e - g0]
        Rr[g0:g1] = X
        prec = (g0, c)

    F = B + a.forza * (Rr - B)
    if a.rampa > 0:
        rw = np.clip(np.minimum(t - t0, t1 - t) / a.rampa, 0, 1)
        F = B + rw[:, None, None] * (F - B)
    F = np.clip(F, -1, 1)
    scarto = np.linalg.norm(F - B, axis=2)

    def accordo(Pp, g):
        c = carr[g]
        coppie = [(i, c - 1) for i in range(N) if i != c - 1] if c > 0 else \
                 [(i, j) for i in range(N) for j in range(i + 1, N)]
        v = []
        for i, j in coppie:
            w = somiglianza(Dd[g, i, j], a.sensibilita)
            if np.isfinite(w):
                v.append((2 * w - 1) * (1 - np.linalg.norm(Pp[g, i] - Pp[g, j]) / v1.S_RIF))
        return float(np.clip(np.mean(v), -1, 1)) if v else 0.0
    acc_b = np.array([accordo(B, g) for g in range(G)])
    acc_f = np.array([accordo(F, g) for g in range(G)])

    with open(a.uscita, "w", newline="") as fh:
        reg_txt = f"curva {Rg[0]:+.2f}..{Rg[-1]:+.2f} (min {Rg.min():+.2f}, max {Rg.max():+.2f})" if curva else f"{Rg[0]:g}"
        fh.write(f"# v2-semplice regola={reg_txt} pesi={a.pesi} centro={a.centro} segui={int(a.segui)} ritardo_ms={a.ritardo:g} "
                 f"forza={a.forza:g} transizione_ms={a.transizione:g} sensibilita={a.sensibilita:g} tenuta_ms={a.tenuta:g}\n")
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

    def fmt(v):
        return "" if not np.isfinite(v) else f"{v:.4f}"
    with open(a.stati, "w", newline="") as fh:
        w = csv.writer(fh)
        intest = ["stato", "t"]
        for k in range(1, N + 1):
            intest += [f"din{k}", f"cen{k}", f"f0{k}", f"rum{k}"]
        intest += [f"ov{i}_{j}" for i in range(1, N + 1) for j in range(i + 1, N + 1)]
        w.writerow(intest)
        for s, x in enumerate(cambi):
            Q, OV = ST[s]
            r = [s, f"{x:.4f}"]
            for k in range(N):
                r += [fmt(v) for v in Q[k]]
            r += [fmt(OV[i, j]) for i in range(N) for j in range(i + 1, N)]
            w.writerow(r)

    seg = [k + 1 for k in range(N) if Lg[:, k].max() > 0.01]
    print(f"sorgenti {N}, punti {G}, stati {len(cambi)}, tratti di carrier {len(tratti(carr))}")
    print(f"pesi {a.pesi} ({a.centro}); carrier {'acceso' if a.segui else 'spento'}; "
          + (f"regola dalla curva, da {Rg.min():+.2f} a {Rg.max():+.2f}" if curva else f"regola {Rg[0]:+.2f}"))
    print(f"accordo della base: media {acc_b.mean():+.2f}; dopo la regola: media {acc_f.mean():+.2f}")
    print(f"scarto: medio {scarto.mean():.3f}, massimo {scarto.max():.3f}; seguono: {seg}")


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
    p.add_argument("--wav", nargs="+", required=True)
    p.add_argument("--t0", type=float, default=0.0, help="tempo di progetto dell'inizio dei file wav")
    p.add_argument("--carrier-csv", default="")
    p.add_argument("--segui", action="store_true")
    p.add_argument("--pesi", default="1,0,0,0")
    p.add_argument("--centro", choices=["centroide", "f0"], default="centroide")
    p.add_argument("--regola", type=float, default=0.8)
    p.add_argument("--regola-csv", default="", help="curva della regola nel tempo (t,regola); vince su --regola")
    p.add_argument("--ritardo", type=float, default=1500.0)
    p.add_argument("--forza", type=float, default=0.6)
    p.add_argument("--transizione", type=float, default=300.0)
    p.add_argument("--sensibilita", type=float, default=0.8)
    p.add_argument("--tenuta", type=float, default=2000.0)
    p.add_argument("--rampa", type=float, default=0.1)
    a = ap.parse_args()
    cmd_applica(a)


if __name__ == "__main__":
    main()
