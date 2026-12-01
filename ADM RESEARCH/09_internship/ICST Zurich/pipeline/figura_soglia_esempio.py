"""Figura d'esempio (dati inventati) per rappresentare la soglia fra uno e molti.

A. Funzioni psicometriche: probabilità di sentire "due" contro la separazione angolare,
   per tre livelli dell'indice di fusione F. La soglia è il punto al 50%.
B. Diagramma di fase: indice di fusione F (rapporti fra i suoni) contro separazione
   (spazio). Sotto la curva si sente uno, sopra due, attorno alla curva il bordo.
C. Confronto fra sale: la soglia di sei coppie in tre sale. Se le linee non si
   incrociano, l'ordine delle aperture resta (attesa A4).

Uso: python figura_soglia_esempio.py  ->  ../figure/soglia_esempio.png
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent.parent / "figure" / "soglia_esempio.png"

# Palette di riferimento (primi tre colori, validati a coppie) e inchiostri neutri
BLU, ARANCIO, ACQUA = "#2a78d6", "#eb6834", "#1baf7a"
INK, INK2, GRID, SURF = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"

plt.rcParams.update({
    "font.family": "sans-serif", "font.size": 9, "axes.edgecolor": INK2,
    "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
    "axes.spines.top": False, "axes.spines.right": False,
    "figure.facecolor": SURF, "axes.facecolor": SURF,
})


def soglia(F):
    """Soglia angolare (gradi) in funzione dell'indice di fusione: forma ipotetica."""
    return 4 + 70 * F ** 3


def logistica(x, x50, pendenza=0.35):
    return 1 / (1 + np.exp(-pendenza * (x - x50)))


fig, (a, b, c) = plt.subplots(1, 3, figsize=(11, 3.6), gridspec_kw={"wspace": 0.35})

# A. Funzioni psicometriche
x = np.linspace(0, 90, 300)
for F, col, nome in [(0.3, BLU, "F = 0,3"), (0.6, ARANCIO, "F = 0,6"), (0.85, ACQUA, "F = 0,85")]:
    s = soglia(F)
    a.plot(x, logistica(x, s, 0.35 if F < 0.8 else 0.12), color=col, lw=2, label=f"{nome}: soglia {s:.0f}°")
    a.plot([s], [0.5], "o", ms=6, color=col, mec=SURF, mew=2)
a.axhline(0.5, color=GRID, lw=1, zorder=0)
a.legend(loc="lower right", frameon=False, fontsize=7.5, handlelength=1.5)
a.set(xlim=(0, 90), ylim=(-0.02, 1.02), xlabel="separazione angolare (gradi)",
      ylabel='risposte "due" (proporzione)')
a.set_title("A. Una curva per livello di fusione", loc="left", fontsize=10, color=INK)

# B. Diagramma di fase
F = np.linspace(0, 1, 300)
s = soglia(F)
FMIN, FMAX, MAXSEP = 0.15, 0.9, 90
b.fill_between(F, 0, np.minimum(s * 0.8, MAXSEP), color="#c6dcff", lw=0)   # uno
b.fill_between(F, np.minimum(s * 0.8, MAXSEP), np.minimum(s * 1.25, MAXSEP), color="#f8d3af", lw=0)  # bordo
b.fill_between(F, np.minimum(s * 1.25, MAXSEP), MAXSEP, color="#e8f5ee", lw=0)  # due
b.plot(F, np.minimum(s, MAXSEP), color=INK, lw=2)
for xv in (FMIN, FMAX):
    b.axvline(xv, color=INK2, lw=1, ls=(0, (3, 3)))
b.text(0.015, 74, "già\ndue", fontsize=7.5, color=INK2)
b.text(0.925, 3, "lo spazio non basta", fontsize=7.5, color=INK2, rotation=90, va="bottom")
b.text(0.40, 70, "DUE", fontsize=9, color=INK, fontweight="bold")
b.text(0.62, 6, "UNO", fontsize=9, color=INK, fontweight="bold")
b.annotate("bordo", xy=(0.74, 33), xytext=(0.45, 45), fontsize=8.5, color=INK,
           arrowprops=dict(arrowstyle="-", color=INK2, lw=1))
b.set(xlim=(0, 1), ylim=(0, MAXSEP), xlabel="indice di fusione F (rapporti fra i suoni)",
      ylabel="separazione angolare (gradi)")
b.set_title("B. Rapporti fra suoni contro spazio", loc="left", fontsize=10, color=INK)

# C. Confronto fra sale (stesse coppie, tre sale)
sale = ["studio 17 ch", "cupola", "WFS 256"]
coppie = {"granulari quasi uguali": [48, 60, 34], "tonale / residuo": [22, 29, 15],
          "due pad simili": [36, 45, 25], "pad / rumore": [12, 16, 8],
          "transitorio / tenuto": [7, 9, 5], "pianoforte / pianoforte": [30, 38, 21]}
xs = np.arange(len(sale))
etichette = []
for nome, v in coppie.items():
    c.plot(xs, v, color=INK2, lw=1.5, marker="o", ms=6, mfc=SURF, mec=INK2, mew=1.5)
    etichette.append([v[-1], nome])
etichette.sort()
for k in range(1, len(etichette)):          # distanzia le etichette vicine
    etichette[k][0] = max(etichette[k][0], etichette[k - 1][0] + 4)
for y, nome in etichette:
    c.text(xs[-1] + 0.12, y, nome, va="center", fontsize=7.5, color=INK)
c.set_xticks(xs, sale)
c.set(xlim=(-0.2, 3.1), ylim=(0, 65), ylabel="soglia (gradi)")
c.set_title("C. Stesse coppie, tre sale", loc="left", fontsize=10, color=INK)
c.grid(axis="y", color=GRID, lw=0.8)
c.set_axisbelow(True)

fig.text(0.01, -0.04, "Dati inventati, solo per mostrare la forma dei grafici.", fontsize=8, color=INK2)
OUT.parent.mkdir(exist_ok=True)
fig.savefig(OUT, dpi=200, bbox_inches="tight")
print(OUT)
