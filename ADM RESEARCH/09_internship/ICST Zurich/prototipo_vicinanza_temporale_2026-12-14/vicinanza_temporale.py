"""Prototipo (14 dic 2026): vicinanza temporale degli eventi contro la correlazione degli inviluppi (v3e).

Non tocca lo strumento. Costruisce tre casi di prova, li analizza con:
  1. ATTUALE   - correlazione degli inviluppi K a 5 ms sull'ultimo mezzo secondo, (r + 1) / 2 (modulo 3, v3e)
  2. ASSOLUTA  - distanza in ms fra gli eventi piu' vicini delle due tracce, su scala logaritmica:
                 <= T0 (35 ms) vale 1, >= T1 (1 s) vale 0
  3. RELATIVA  - la stessa distanza divisa per meta' dell'intervallo locale fra gli eventi (variante di confronto)
e salva audio, figure e un riassunto numerico.

Eventi: lo stesso rilevatore dello strumento (timbro_spazio.eventi).
Le misure 2 e 3 guardano solo il passato: per ogni evento della finestra di memoria (1,5 s) si cerca l'evento
piu' vicino dell'altra traccia fra quelli gia' avvenuti, nei due versi, e si fa la media. Se in memoria una delle
due tracce non ha eventi si tiene l'ultimo valore.

Uso: python vicinanza_temporale.py   (con la .venv di ADM RESEARCH: numpy, scipy, librosa, soundfile, matplotlib)
"""
import math
import sys
from pathlib import Path

import numpy as np
import soundfile as sf
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

QUI = Path(__file__).resolve().parent
sys.path.insert(0, str(QUI.parent / "pipeline"))
import timbro_spazio as v1          # noqa: E402  rilevatore di eventi dello strumento
import timbro_spazio3 as v3         # noqa: E402  inviluppo e correlazione del modulo 3

SR = 48000
FPS = v3.ENV_FPS                    # 200 valori al secondo, come il modulo 3
T0, T1 = 0.035, 1.0                 # soglie della scala assoluta (s)
MEMORIA = 1.5                       # finestra di memoria delle misure a eventi (s)
rng = np.random.default_rng(14122026)


# ---------------------------------------------------------------- suoni
def colpo(dur=0.12, f=None, decay=0.03, attacco=0.001, rumore=1.0):
    n = int(dur * SR)
    t = np.arange(n) / SR
    inv = np.minimum(t / attacco, 1.0) * np.exp(-np.maximum(t - attacco, 0) / decay)
    s = rumore * rng.standard_normal(n)
    if f:
        s = s * 0.15 + np.sin(2 * np.pi * f * t)
    return inv * s / (np.abs(s).max() + 1e-9)


def gesto(tipo):
    """Tre tipi di evento acusmatico: impulso di rumore, risonanza, entrata in crescendo."""
    if tipo == 0:
        return colpo(0.15, None, 0.025)
    if tipo == 1:
        return colpo(1.2, rng.uniform(250, 900), 0.35, 0.002, 0.3)
    return colpo(1.0, rng.uniform(200, 600), 0.25, 0.25, 0.5)   # attacco lento: 250 ms


def traccia(durata, eventi, suono):
    x = np.zeros(int(durata * SR) + SR)
    for t, s in zip(eventi, suono):
        i = int(t * SR)
        x[i:i + len(s)] += s[: len(x) - i]
    return 0.5 * x[: int(durata * SR)]


# ---------------------------------------------------------------- casi
def caso_ciclico():
    """4 tracce, 120 bpm, 20 s. T1 e T2 all'unisono (scarto casuale di +-8 ms), T3 in controtempo di un ottavo,
    T4 libera (eventi casuali, in media 2 al secondo)."""
    D = 20.0
    q = np.arange(0.5, D - 0.5, 0.5)
    t1 = q
    t2 = q + rng.uniform(-0.008, 0.008, len(q))
    t3 = q + 0.25
    t4 = np.sort(rng.uniform(0.5, D - 0.5, int(2 * D)))
    tracce = [traccia(D, t1, [colpo(0.12, 180, 0.05) for _ in t1]),
              traccia(D, t2, [colpo(0.10, None, 0.02) for _ in t2]),
              traccia(D, t3, [colpo(0.10, 2400, 0.03) for _ in t3]),
              traccia(D, t4, [colpo(0.12, 700, 0.04) for _ in t4])]
    return D, ["T1 grave", "T2 rumore (unisono con T1)", "T3 controtempo", "T4 libera"], tracce, \
        [(0, D, "tutto")]


def caso_acusmatico():
    """2 tracce libere, 60 s, eventi di tre tipi (impulso, risonanza, crescendo). A ha intervalli casuali 0,6-2,5 s.
    0-20 s: B risponde a ogni evento di A dopo 40-80 ms (gesto legato)
    20-40 s: B risponde dopo 350-500 ms (domanda e risposta)
    40-60 s: B indipendente (stessa densita')."""
    D = 60.0
    ta, t = [], 0.8
    while t < D - 1.5:
        ta.append(t)
        t += rng.uniform(0.6, 2.5)
    ta = np.array(ta)
    tb = []
    for t in ta:
        if t < 20:
            tb.append(t + rng.uniform(0.04, 0.08))
        elif t < 40:
            tb.append(t + rng.uniform(0.35, 0.5))
    nb = int(np.sum(ta >= 40))
    tb = np.sort(np.concatenate([tb, rng.uniform(40, D - 1.5, nb)]))
    tipi_a = rng.integers(0, 3, len(ta))
    tipi_b = rng.integers(0, 3, len(tb))
    tracce = [traccia(D, ta, [gesto(k) for k in tipi_a]), traccia(D, tb, [gesto(k) for k in tipi_b])]
    return D, ["A", "B"], tracce, [(0, 20, "B risponde dopo 40-80 ms"), (20, 40, "B risponde dopo 350-500 ms"),
                                   (40, 60, "B indipendente")]


def caso_R2():
    """Miniatura R2: due tick di rumore brillante di 20 ms a 8,0 e 8,1 al secondo, 30 s. La fase va da insieme
    (0 s) ad alternati (5 s) e torna insieme (10 s), tre volte."""
    D = 30.0
    t1 = np.arange(0, D - 0.1, 1 / 8.0)
    t2 = np.arange(0, D - 0.1, 1 / 8.1)
    tick = lambda: colpo(0.02, None, 0.004)          # noqa: E731
    tracce = [traccia(D, t1, [tick() for _ in t1]), traccia(D, t2, [tick() for _ in t2])]
    return D, ["8,0 al s", "8,1 al s"], tracce, [(0, 30, "tutto"), (4, 6, "alternati (attorno a 5 s)"),
                                                 (9.5, 10.5, "insieme (attorno a 10 s)")]


# ---------------------------------------------------------------- misure
def scala_assoluta(d):
    d = np.maximum(d, 1e-6)
    return np.clip(1 - np.log(d / T0) / np.log(T1 / T0), 0, 1)


def misure_eventi(ea, eb, tempi):
    """Restituisce (assoluta, relativa) su 'tempi', guardando solo il passato."""
    ass = np.full(len(tempi), np.nan)
    rel = np.full(len(tempi), np.nan)
    pa, pr = np.nan, np.nan
    for k, t in enumerate(tempi):
        tc = t - T0                      # un evento conta dopo T0: il compagno simultaneo ha il tempo di arrivare
        A = ea[ea <= tc]
        B = eb[eb <= tc]
        Am = A[A > tc - MEMORIA]
        Bm = B[B > tc - MEMORIA]
        if len(Am) and len(Bm):
            dA = np.array([np.abs(B - a).min() for a in Am])
            dB = np.array([np.abs(A - b).min() for b in Bm])
            d = np.concatenate([dA, dB])
            pa = float(scala_assoluta(d).mean())
            # intervallo locale: dentro ciascuna traccia (non fra le due), sugli ultimi 2 x memoria
            ioi = np.concatenate([np.diff(A[A > tc - 2 * MEMORIA]), np.diff(B[B > tc - 2 * MEMORIA])])
            ioi = ioi[ioi > T0]
            if len(ioi):
                meta = max(np.median(ioi) / 2, T0)
                r = np.where(d <= T0, 1.0, np.clip(1 - (d - T0) / max(meta - T0, 1e-3), 0, 1))
                pr = float(r.mean())
        ass[k], rel[k] = pa, pr
    return ass, rel


def analizza(nome, D, nomi, tracce, segmenti, cartella):
    for x, n in zip(tracce, nomi):
        sf.write(cartella / f"{nome}_{n.split()[0]}.wav", x.astype(np.float32), SR)
    ev = [np.array([s / SR for s, _, _ in v1.eventi(x, SR)]) for x in tracce]
    E = [v3.livello_fine(x, SR) for x in tracce]
    n = min(len(e) for e in E)
    tempi = np.arange(n) / FPS
    coppie = [(i, j) for i in range(len(tracce)) for j in range(i + 1, len(tracce))]
    ris = {}
    for i, j in coppie:
        att, ok = v3.misura_ritmo(E[i][:n], E[j][:n], int(0.5 * FPS))
        att = v3.tieni(att, ok)
        ass, rel = misure_eventi(ev[i], ev[j], tempi)
        ris[(i, j)] = (att, ass, rel)

    # figura
    fig, ax = plt.subplots(4, 1, figsize=(11, 8.5), sharex=True,
                           gridspec_kw={"height_ratios": [1.1, 1, 1, 1]})
    for k, e in enumerate(ev):
        ax[0].vlines(e, k + 0.6, k + 1.4, color=f"C{k}", lw=1)
    ax[0].set_yticks(range(1, len(nomi) + 1))
    ax[0].set_yticklabels(nomi, fontsize=8)
    ax[0].set_ylim(0.4, len(nomi) + 0.6)
    ax[0].invert_yaxis()
    ax[0].set_title("Eventi trovati dal rilevatore dello strumento", fontsize=10, loc="left")
    titoli = ["1. ATTUALE: correlazione degli inviluppi (0,5 s)",
              "2. PROPOSTA: distanza assoluta fra gli eventi (35 ms = 1, 1 s = 0, scala logaritmica)",
              "3. VARIANTE: distanza relativa all'intervallo locale fra gli eventi"]
    for m in range(3):
        a = ax[m + 1]
        for c, (i, j) in enumerate(coppie):
            a.plot(tempi, ris[(i, j)][m], lw=1.2, color=f"C{c}", label=f"{nomi[i].split()[0]}-{nomi[j].split()[0]}")
        a.set_ylim(-0.03, 1.03)
        a.axhline(0.5, color="0.8", lw=0.6, zorder=0)
        a.set_title(titoli[m], fontsize=10, loc="left")
        for s0, s1, _ in segmenti[1:] if len(segmenti) > 1 else []:
            a.axvspan(s0, s1, color="0.93", zorder=-1)
    ax[1].legend(fontsize=7, ncol=6, loc="lower right")
    ax[3].set_xlabel("tempo (s)")
    fig.tight_layout()
    fig.savefig(cartella / f"{nome}.png", dpi=130)
    plt.close(fig)

    righe = []
    for s0, s1, lab in segmenti:
        sel = (tempi >= s0 + (1 if s1 - s0 > 3 else 0)) & (tempi < s1)   # salta il primo secondo dei tratti lunghi
        for i, j in coppie:
            v = [np.nanmean(ris[(i, j)][m][sel]) for m in range(3)]
            righe.append((lab, f"{nomi[i].split()[0]}-{nomi[j].split()[0]}", *v))
    return ev, righe


def main():
    cartella = QUI / "risultati"
    cartella.mkdir(exist_ok=True)
    out = ["# Prototipo vicinanza temporale: valori medi per tratto\n",
           f"Scala assoluta: {int(T0 * 1000)} ms = 1, {T1:g} s = 0 (logaritmica). Memoria {MEMORIA:g} s. "
           "Media per tratto, saltando il primo secondo.\n"]
    for nome, f in [("A_ciclico_4_tracce", caso_ciclico), ("B_acusmatico_libero", caso_acusmatico),
                    ("C_miniatura_R2", caso_R2)]:
        D, nomi, tracce, segmenti = f()
        ev, righe = analizza(nome, D, nomi, tracce, segmenti, cartella)
        out.append(f"\n## {nome}\n")
        out.append("Eventi trovati: " + ", ".join(f"{n.split()[0]} {len(e)}" for n, e in zip(nomi, ev)) + "\n")
        out.append("| tratto | coppia | attuale (inviluppi) | assoluta (proposta) | relativa (variante) |")
        out.append("|---|---|---|---|---|")
        for lab, cp, a, b, c in righe:
            out.append(f"| {lab} | {cp} | {a:.2f} | {b:.2f} | {c:.2f} |")
    (cartella / "riassunto.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
