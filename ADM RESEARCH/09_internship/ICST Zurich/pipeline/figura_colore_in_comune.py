"""Figura didattica: come funziona il "colore in comune" (18 nov 2026).

Per cinque coppie di suoni mostra i due profili sulle 24 bande Bark (dopo compressione e
normalizzazione, come in somiglianza.py) e in grigio la parte in comune, la cui somma e' il valore.
Usa la funzione colore() di somiglianza.py, quindi i numeri sono quelli della pipeline.

Uso:  python figura_colore_in_comune.py   (scrive figura_colore_in_comune.png accanto a questo file)
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

import somiglianza as sm

HERE = Path(__file__).resolve().parent
SUONI = HERE.parent / "suoni_prova"
SR = 48000


def tri(f, dur=2.0):
    t = np.arange(int(SR * dur)) / SR
    return 2 * np.abs(2 * ((f * t) % 1) - 1) - 1


def seno(f, dur=2.0):
    t = np.arange(int(SR * dur)) / SR
    return np.sin(2 * np.pi * f * t)


def rumore_stretto(fc, larghezza, dur=2.0, seme=1):
    n = int(SR * dur)
    X = np.fft.rfft(np.random.default_rng(seme).standard_normal(n))
    f = np.fft.rfftfreq(n, 1 / SR)
    X[np.abs(f - fc) > larghezza / 2] = 0
    x = np.fft.irfft(X, n)
    return x / np.abs(x).max()


def da_file(nome, t0, t1):
    x, sr = sm.carica(str(SUONI / nome))
    assert sr == SR, sr
    return x[int(t0 * SR):int(t1 * SR)]


def profilo(x):
    """Profilo medio (normalizzato) sui fotogrammi della porzione."""
    p, *_ = sm.colore(x, SR, 25)
    p = p[:, 5:-5].mean(1)          # via i bordi della STFT
    return p / p.sum()


COPPIE = [
    ("Triangolo e la sua copia", da_file("01_triangolo.wav", 1, 3), da_file("04_triangolo_identico.wav", 1, 3)),
    ("Triangolo e triangolo col filtro chiuso", da_file("01_triangolo.wav", 26, 28),
     da_file("02_triangolo_filtro_chiude.wav", 26, 28)),
    ("Triangolo e triangolo + rumore rosa forte", da_file("01_triangolo.wav", 26, 28),
     da_file("03_triangolo_rumore_entra.wav", 26, 28)),
    ("Triangolo 220 Hz e triangolo 233 Hz (La e Si♭)", tri(220), tri(233.08)),
    ("Sinusoide 1 kHz e rumore stretto a 1 kHz", seno(1000), rumore_stretto(1000, 120)),
]

fig, axs = plt.subplots(len(COPPIE), 1, figsize=(9, 2.1 * len(COPPIE)), sharex=True)
b = np.arange(24)
for ax, (titolo, xa, xb) in zip(axs, COPPIE):
    pa, pb = profilo(xa), profilo(xb)
    c = np.minimum(pa, pb)
    ax.bar(b, c, width=0.9, color="#C9CED8", label="in comune")
    ax.step(b, pa, where="mid", color="#2166AC", lw=1.8, label="suono A")
    ax.step(b, pb, where="mid", color="#B2182B", lw=1.8, ls="--", label="suono B")
    ax.set_title(f"{titolo}   →   colore in comune = {c.sum():.2f}", fontsize=11, loc="left")
    ax.set_ylabel("quota")
    ax.spines[["top", "right"]].set_visible(False)
axs[0].legend(loc="upper right", fontsize=9, frameon=False)
# limite superiore di ogni banda con la formula di Traunmueller usata in somiglianza.py
fr = [1960 * (z + 0.53) / (26.81 - (z + 0.53)) for z in range(1, 25)]
axs[-1].set_xticks(b[::2])
axs[-1].set_xticklabels([f"{fr[i] / 1000:.1f}k" if fr[i] >= 1000 else f"{fr[i]:.0f}" for i in b[::2]], fontsize=8)
axs[-1].set_xlabel("banda Bark (frequenza superiore circa, Hz)")
fig.tight_layout()
out = HERE / "figura_colore_in_comune.png"
fig.savefig(out, dpi=130)
print("scritto", out)
for titolo, xa, xb in COPPIE:
    print(f"{np.minimum(profilo(xa), profilo(xb)).sum():.2f}  {titolo}")
