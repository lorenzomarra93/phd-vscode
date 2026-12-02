"""Figura delle tre disposizioni della prova P1 (R1, ruolo a, preset Octagon). 2 dic 2026."""
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, Polygon

QUI = Path(__file__).resolve().parent
OFF = 22.5
LAY = {"C0": [0, 0, 0, 0], "A": [0, 4, 1, 5], "X": [0, 5, 4, 1]}        # R1, ruolo a
CLASSE = ["A", "B", "A", "B"]                                         # ruolo a: s1, s3 classe A
TITOLI = {"C0": "C0  stesso punto", "A": "A  accordo", "X": "X  contraddizione"}
SOTTO = {"C0": "tutti dalla stessa direzione\nindice di accordo −0,27",
         "A": "i simili su altoparlanti vicini\nindice di accordo +0,63",
         "X": "stesse direzioni, simili opposti\nindice di accordo −0,15"}
COL = {"A": "#1f3a5f", "B": "#f2b134"}
plt.rcParams["font.family"] = "Helvetica"


def xy(az, r):
    a = math.radians(az)
    return r * math.sin(a), r * math.cos(a)


fig, assi = plt.subplots(1, 3, figsize=(7.2, 3.0), dpi=220)
for ax, lay in zip(assi, ("C0", "A", "X")):
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_xlim(-1.35, 1.35)
    ax.set_ylim(-1.75, 1.45)
    ax.add_patch(Circle((0, 0), 1.0, fill=False, ec="#bbbbbb", lw=0.8))
    for k in range(8):                                  # altoparlanti: 1 a 337,5 gradi, poi in senso orario
        az = 337.5 + 45 * k
        x, y = xy(az, 1.0)
        ax.add_patch(Rectangle((x - 0.055, y - 0.055), 0.11, 0.11, color="#444444",
                               transform=matplotlib.transforms.Affine2D().rotate_deg_around(x, y, -az) + ax.transData))
        tx, ty = xy(az, 1.2)
        ax.text(tx, ty, str(k + 1), ha="center", va="center", fontsize=6.5, color="#444444")
    ax.add_patch(Circle((0, 0), 0.09, color="#999999"))                       # ascoltatore
    ax.add_patch(Polygon([(-0.04, 0.08), (0.04, 0.08), (0, 0.15)], color="#999999"))
    pos = []
    for s, d in enumerate(LAY[lay]):
        az = OFF + 45 * d
        if lay == "C0":
            dx, dy = [(-0.07, 0.07), (0.07, 0.07), (-0.07, -0.07), (0.07, -0.07)][s]
            x, y = xy(az, 0.74)
            x, y = x + dx * 1.35, y + dy * 1.35
        else:
            x, y = xy(az, 0.74)
        pos.append((x, y))
    if lay != "C0":                                     # linee fra i simili
        for i, j, c in ((0, 2, COL["A"]), (1, 3, COL["B"])):
            ax.plot([pos[i][0], pos[j][0]], [pos[i][1], pos[j][1]], color=c, lw=1.0, ls=(0, (2, 1.5)), zorder=1)
    for s, (x, y) in enumerate(pos):
        r = 0.085 if lay == "C0" else 0.11
        ax.add_patch(Circle((x, y), r, color=COL[CLASSE[s]], ec="#1f3a5f", lw=0.6, zorder=3))
        ax.text(x, y, f"s{s + 1}", ha="center", va="center", fontsize=5 if lay == "C0" else 6,
                color="white" if CLASSE[s] == "A" else "#1f3a5f", zorder=4, fontweight="bold")
    ax.text(0, 1.38, TITOLI[lay], ha="center", va="center", fontsize=8.5, fontweight="bold", color="#1f3a5f")
    ax.text(0, -1.52, SOTTO[lay], ha="center", va="center", fontsize=6.3, color="#333333", linespacing=1.3)
fig.legend(handles=[Circle((0, 0), 1, color=COL["A"]), Circle((0, 0), 1, color=COL["B"], ec="#1f3a5f")],
           labels=["classe A: scuro / tonico", "classe B: brillante / rumoroso"], loc="lower center",
           ncol=2, fontsize=6.5, frameon=False, handlelength=1.0, bbox_to_anchor=(0.5, -0.02))
plt.subplots_adjust(left=0.01, right=0.99, top=0.98, bottom=0.08, wspace=0.05)
fig.savefig(QUI / "figura_disposizioni.png", dpi=220)
print("ok")
