"""Versione CASO del controllo (protocollo, blocco 6), 2 dicembre 2026.

Prende il risultato della regola (risultato.csv di timbro_spazio.py applica) e la base campionata, e scrive
un risultato con uno scarto casuale di pari ampiezza:
  - stessa ampiezza dello scarto, sorgente per sorgente e punto per punto (quindi stesso scarto medio,
    stesse rampe ai bordi, stessa transizione);
  - stessi istanti di cambio (gli stati della regola);
  - direzione a caso, una per sorgente e per stato, estratta col SEME (annotato nell'intestazione);
    nella transizione fra due stati la direzione gira sull'arco piu' breve.
Il file ha lo stesso formato del risultato della regola, quindi timbro_spazio_caso.lua lo scrive
nell'encoder come la regola. L'accordo finale si ricalcola con le distanze di timbro della regola
(stessi eventi, stesse impostazioni), cosi' il registro dice quanto il caso e' lontano dalla regola.
Non tocca lo strumento: importa solo le sue funzioni.

    python caso.py RISULTATO.csv BASE.csv EVENTI.csv USCITA.csv --seme 123
"""
import argparse
import csv
import math
import re
import sys

import numpy as np

import timbro_spazio as ts


def leggi_risultato(percorso):
    testa, righe, opz = None, [], {}
    with open(percorso, newline="") as fh:
        for r in csv.reader(fh):
            if not r:
                continue
            if r[0].startswith("#"):
                opz = dict(re.findall(r"(\w+)=([-\d.]+)", r[0]))
                continue
            if testa is None:
                testa = r
            else:
                righe.append(r)
    return testa, righe, {k: float(v) for k, v in opz.items()}


def distanze_per_punto(eventi, t, N, opz):
    """Le distanze di timbro per ogni punto, come in cmd_applica (stessi stati, stessa transizione)."""
    ev = ts.leggi_eventi(eventi, N)
    t0, t1 = t[0], t[-1]
    cambi = sorted({e[0] for k in ev for e in ev[k] if t0 - 1e-9 <= e[0] <= t1})
    cambi = ts.tenuta_minima(t0, t1, [c for c in cambi if c > t0 + 1e-6], opz.get("tenuta_ms", 0) / 1000.0)

    def qualita_a(tt):
        Q = np.full((N, ts.NQ), np.nan)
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
    assi = []
    for q in (int(opz.get("ax", 1)), int(opz.get("ay", 2)), int(opz.get("az", 3))):
        if 0 <= q < ts.NQ and q not in assi:
            assi.append(q)
    cat = opz.get("categorie", 0) > 0
    DS = [ts.distanze_timbro(ts.categorie(qualita_a(c)) if cat else qualita_a(c), assi) for c in cambi]
    I, J = np.triu_indices(N, 1)
    Dt = np.zeros((len(t), len(I)))
    tr = max(opz.get("transizione_ms", 300) / 1000.0, 1e-6)
    for g in range(len(t)):
        s = max(0, int(np.searchsorted(cambi, t[g] + 1e-9)) - 1)
        Dn = DS[s][I, J]
        if s > 0 and tr > 1e-6:
            u = min(1.0, (t[g] - cambi[s]) / tr)
            Dp = DS[s - 1][I, J]
            Dn = np.where(np.isfinite(Dp) & np.isfinite(Dn), (1 - u) * Dp + u * Dn, Dn)
        Dt[g] = Dn
    return Dt


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("risultato")
    ap.add_argument("base")
    ap.add_argument("eventi")
    ap.add_argument("uscita")
    ap.add_argument("--seme", type=int, required=True)
    a = ap.parse_args()

    testa, righe, opz = leggi_risultato(a.risultato)
    N = (len(testa) - 4) // 4
    G = len(righe)
    t = np.array([float(r[0]) for r in righe])
    stato = np.array([int(r[1]) for r in righe])
    F = np.zeros((G, N, 2))
    Z = np.zeros((G, N))
    for g, r in enumerate(righe):
        for k in range(N):
            c = 4 + 4 * k
            F[g, k] = float(r[c]), float(r[c + 1])
            Z[g, k] = float(r[c + 2])
    tb, B3 = ts.leggi_base(a.base)
    if B3.shape[0] != G or B3.shape[1] != N or np.max(np.abs(tb - t)) > 1e-3:
        sys.exit("La base non corrisponde al risultato (punti, sorgenti o tempi diversi).")
    B = B3[:, :, :2]
    ampiezza = np.linalg.norm(F - B, axis=2)                       # (G, N): lo scarto della regola

    rng = np.random.default_rng(a.seme)
    n_stati = int(stato.max()) + 1
    theta = rng.uniform(-math.pi, math.pi, size=(n_stati, N))     # una direzione per stato e sorgente

    # istanti di inizio degli stati e transizione
    inizio = {}
    for g in range(G):
        inizio.setdefault(int(stato[g]), t[g])
    tr = opz.get("transizione_ms", 300) / 1000.0
    C = np.zeros((G, N, 2))
    for g in range(G):
        s = int(stato[g])
        ang = theta[s].copy()
        if s > 0 and tr > 1e-6:
            u = min(1.0, (t[g] - inizio[s]) / tr)
            d = (theta[s] - theta[s - 1] + math.pi) % (2 * math.pi) - math.pi
            ang = theta[s - 1] + u * d
        C[g, :, 0] = B[g, :, 0] + ampiezza[g] * np.cos(ang)
        C[g, :, 1] = B[g, :, 1] + ampiezza[g] * np.sin(ang)
    C = np.clip(C, -1, 1)
    scarto = np.linalg.norm(C - B, axis=2)

    Dt = distanze_per_punto(a.eventi, t, N, opz)
    I, J = np.triu_indices(N, 1)
    sens = opz.get("sensibilita", 0.75)
    acc_b = np.array([ts.accordo(Dt[g], np.linalg.norm(B[g, I] - B[g, J], axis=1), sens) for g in range(G)])
    acc_c = np.array([ts.accordo(Dt[g], np.linalg.norm(C[g, I] - C[g, J], axis=1), sens) for g in range(G)])
    acc_r = np.array([float(r[3]) for r in righe])

    with open(a.uscita, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow([f"# CASO seme={a.seme} da {a.risultato.split('/')[-1]}; " +
                    " ".join(f"{k}={v:g}" for k, v in opz.items())])
        w.writerow(testa)
        for g in range(G):
            r = [f"{t[g]:.4f}", stato[g], f"{acc_b[g]:.4f}", f"{acc_c[g]:.4f}"]
            for k in range(N):
                r += [f"{C[g, k, 0]:.5f}", f"{C[g, k, 1]:.5f}", f"{Z[g, k]:.5f}", f"{scarto[g, k]:.5f}"]
            w.writerow(r)

    taglio = float(np.mean(scarto < ampiezza - 1e-4))
    print(f"caso: seme {a.seme}, sorgenti {N}, stati {n_stati}")
    print("scarto medio per sorgente, regola -> caso: " +
          ", ".join(f"{k + 1}: {ampiezza[:, k].mean():.3f} -> {scarto[:, k].mean():.3f}" for k in range(N)))
    print(f"accordo medio: base {acc_b.mean():+.2f}, regola {acc_r.mean():+.2f}, caso {acc_c.mean():+.2f}")
    if taglio > 0.01:
        print(f"ATTENZIONE: nel {taglio:.0%} dei punti il caso esce dalla scena e lo scarto e' tagliato "
              "(base troppo vicina al bordo).")


if __name__ == "__main__":
    main()
