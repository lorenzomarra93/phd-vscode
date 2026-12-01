"""figura_test2.py -- confronto test 1 / test 2 dai CSV della pipeline.

In alto tensione e altezza media per accordo; al centro la vista dall'alto dei dodici
accordi; in basso z per voce. Posizioni grezze R1 -> R2 -> R3, senza calibrazione.

Con --calibrated usa test2_calibrated.csv: nelle viste dall'alto segna il settore di
+-30 gradi e, per ogni voce, la posizione di prima e l'arco percorso.
"""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D
from matplotlib.patches import Circle, Wedge
from matplotlib.ticker import FuncFormatter

HERE = Path(__file__).resolve().parent
PIPE = HERE.parents[1] / "03_parameter_space_mapping_pipeline" / "outputs"
SURFACE, INK, MUTED, GRID, REAR = "#fcfcfb", "#0b0b0b", "#52514e", "#e4e3df", "#f0efec"
T1_GRAY = "#a3a29c"
# palette validata con validate_palette.js --pairs all
VOICES = [("violin_1", "Vl I", "#2a78d6", "o"), ("violin_2", "Vl II", "#008300", "s"),
          ("viola", "Vla", "#eda100", "D"), ("cello", "Vc", "#e87ba4", "^")]
SIZE = {"violin_1": 5.5, "violin_2": 7.5, "viola": 9.5, "cello": 12}   # le voci coincidenti restano visibili
NAMES = ["Re–La", "Re min", "Re min add9", "Fa–Do / Si–Fa#", "Sib", "Sol min7", "Sol–La–Sib–Do",
         "La", "Sib (= 5)", "Sol#–La–Sib–Si", "Re min add9 (= 3)", "Re–La (= 1)"]
DYN = {0.25: "pp", 0.375: "p", 0.5: "mp", 0.625: "mf", 0.875: "ff"}

plt.rcParams.update({"font.family": "Arial", "font.size": 12, "axes.edgecolor": GRID, "text.color": INK,
                     "axes.labelcolor": MUTED, "xtick.color": MUTED, "ytick.color": MUTED,
                     "axes.spines.top": False, "axes.spines.right": False})


def comma(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


COMMA_AXIS = FuncFormatter(lambda value, _: comma(value, 1).replace("-", "−"))


d1 = pd.read_csv(PIPE / "i3da_final_descriptors.csv")
d2 = pd.read_csv(HERE / "test2_descriptors.csv")
parser = argparse.ArgumentParser()
parser.add_argument("--calibrated", action="store_true", help="usa la timeline calibrata")
calibrated = parser.parse_args().calibrated
raw = pd.read_csv(HERE / "test2_raw.csv")
timeline = pd.read_csv(HERE / "test2_calibrated.csv") if calibrated else raw


def azimuth(df):
    """Angolo dal fronte in gradi, positivo a destra."""
    return np.degrees(np.arctan2(df["x"], df["y"]))


def front_share(df):
    return 100 * np.mean(np.abs(azimuth(df)) <= 30)


def chords_with_rear(df):
    return df[df["y"] < -1e-9]["timestamp_s"].nunique()



fig = plt.figure(figsize=(15, 14), facecolor=SURFACE)
grid = fig.add_gridspec(4, 12, height_ratios=[1.5, 1.15, 1.15, 1.55], left=0.055, right=0.985,
                        top=0.885, bottom=0.055, hspace=0.46, wspace=0.5)
if calibrated:
    title = "Test 2 con la calibrazione"
    subtitle = (f"Attrazione verso il fronte, k = 1,5, estremi fermi: voci entro ±30° dal {front_share(raw):.0f} "
                f"al {front_share(timeline):.0f} %, accordi con voci dietro da {chords_with_rear(raw)} a "
                f"{chords_with_rear(timeline)}. Tensione, altezza e z non cambiano.")
else:
    title = "Test 2 contro test 1"
    subtitle = ("Tensione da 0,03 a 0,77 e altezza media su 36 semitoni, con correlazione quasi nulla fra le due. "
                "Posizioni R1 → R2 → R3, senza calibrazione.")
fig.text(0.055, 0.968, title, fontsize=22, fontweight="bold", va="center")
fig.text(0.055, 0.937, subtitle, fontsize=13.5, color=MUTED, va="center")


def curve(ax, column, title, ylim, label_low=None):
    for data, color, width, name in ((d1, T1_GRAY, 2, "test 1"), (d2, INK, 2, "test 2")):
        n = np.arange(1, len(data) + 1)
        ax.plot(n, data[column], "-o", color=color, lw=width, ms=7, mec=SURFACE, mew=1.5, label=name, zorder=3)
    ax.set_title(title, loc="left", fontsize=14, color=INK, fontweight="bold", pad=10)
    ax.set_xlabel("accordo")
    ax.set_xticks(range(1, 14))
    ax.set_ylim(*ylim)
    ax.grid(axis="y", color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    ax.spines["left"].set_visible(False)
    ax.tick_params(length=0)
    ax.legend(frameon=False, loc="lower right", ncol=2, fontsize=12, bbox_to_anchor=(1.0, 0.985), borderaxespad=0)


a = fig.add_subplot(grid[0, 0:6])
curve(a, "tension_t", "Tensione armonica t", (0, 0.85))
a.yaxis.set_major_formatter(COMMA_AXIS)
b = fig.add_subplot(grid[0, 6:12])
curve(b, "mean_pitch", "Altezza media (MIDI, Do centrale = 60)", (46, 92))

times = sorted(timeline["timestamp_s"].unique())
for k, time in enumerate(times):
    ax = fig.add_subplot(grid[1 + k // 6, (k % 6) * 2:(k % 6) * 2 + 2])
    ax.set_aspect("equal")
    ax.set_xlim(-1.3, 1.3)
    ax.set_ylim(-1.3, 1.3)
    ax.axis("off")
    ax.add_patch(Wedge((0, 0), 1, 180, 360, fc=REAR, ec="none", zorder=0))
    ax.add_patch(Circle((0, 0), 1, fc="none", ec="#c9c8c2", lw=1, zorder=1))
    ax.plot(0, 0, "+", color=MUTED, ms=9, mew=1.2, zorder=2)
    frame = timeline[timeline["timestamp_s"] == time].set_index("object_id")
    if calibrated:
        before = raw[raw["timestamp_s"] == time].set_index("object_id")
        for side in (-30, 30):
            ax.plot([0, np.sin(np.radians(side))], [0, np.cos(np.radians(side))], color="#c9c8c2", lw=0.8, zorder=1)
        for name, *_ in VOICES:
            start = np.arctan2(before.loc[name, "x"], before.loc[name, "y"])
            end = np.arctan2(frame.loc[name, "x"], frame.loc[name, "y"])
            radius = np.hypot(before.loc[name, "x"], before.loc[name, "y"])
            arc = np.linspace(start, end, 30)
            ax.plot(radius * np.sin(arc), radius * np.cos(arc), color=MUTED, lw=0.9, zorder=2)
            ax.plot(before.loc[name, "x"], before.loc[name, "y"], "o", mfc=SURFACE, mec=MUTED, mew=0.9, ms=4.5, zorder=2)
    for name, _, color, marker in reversed(VOICES):
        ax.plot(frame.loc[name, "x"], frame.loc[name, "y"], marker, color=color, ms=SIZE[name],
                mec=SURFACE, mew=1, zorder=3, clip_on=False)
    row = d2.iloc[k]
    ax.text(-1.3, 1.66, f"{k + 1}  {NAMES[k]}", fontsize=12, fontweight="bold", va="center", clip_on=False)
    ax.text(-1.3, 1.36, f"t {comma(row.tension_t)} · altezza {row.mean_pitch:.0f} · {DYN[row.mean_velocity]}",
            fontsize=11, color=MUTED, va="center", clip_on=False)
    if k == 0:
        ax.text(0, 1.1, "fronte", fontsize=10, color=MUTED, ha="center", va="center")
        ax.text(0, -0.62, "retro", fontsize=10, color=MUTED, ha="center", va="center")

c = fig.add_subplot(grid[3, :])
c.axhspan(-1.45, 0, color=REAR, zorder=0)
c.axhline(0, color=MUTED, lw=1, zorder=1)
c.axhline(1, color="#c9c8c2", lw=1, zorder=1)
offset = {"violin_1": -0.18, "violin_2": -0.06, "viola": 0.06, "cello": 0.18}
for name, _, color, marker in VOICES:
    rows = timeline[timeline["object_id"] == name].sort_values("timestamp_s")
    c.plot(np.arange(1, 13) + offset[name], rows["z"], marker, color=color, ms=9, mec=SURFACE, mew=1, zorder=3)
c.set_title("Altezza z di ogni voce secondo le regole" + (" (uguale con la calibrazione)" if calibrated else ""), loc="left", fontsize=14, color=INK, fontweight="bold", pad=10)
c.text(12.55, -0.06, "piano dell'ascoltatore", fontsize=11, color=MUTED, ha="right", va="top")
c.text(12.55, 1.04, "z = 1, limite del cubo", fontsize=11, color=MUTED, ha="right", va="bottom")
c.text(12.55, -1.38, "sotto il piano: il dispatcher per Atmos porta queste voci a z = 0", fontsize=11, color=MUTED, ha="right", va="bottom")
c.set_xlim(0.45, 12.6)
c.set_ylim(-1.45, 1.35)
c.set_xticks(range(1, 13))
c.set_xlabel("accordo")
c.set_ylabel("z")
c.yaxis.set_major_formatter(COMMA_AXIS)
c.tick_params(length=0)
c.spines["left"].set_visible(False)
c.spines["bottom"].set_visible(False)

handles = [Line2D([], [], marker=m, color="none", markerfacecolor=col, markeredgecolor=SURFACE, markersize=11, label=lab)
           for _, lab, col, m in VOICES]
c.legend(handles=handles, frameon=False, ncol=4, loc="lower right", bbox_to_anchor=(1.0, 1.0), fontsize=12, handletextpad=0.2)
extra = [Line2D([], [], marker="o", color=MUTED, lw=0.9, markerfacecolor=SURFACE, markeredgecolor=MUTED, markersize=6,
                label="prima della calibrazione")] if calibrated else []
fig.legend(handles=handles + extra, frameon=False, ncol=len(handles + extra), loc="center right",
           bbox_to_anchor=(0.985, 0.4945), fontsize=12, handletextpad=0.2)

output = "confronto_test1_test2_calibrato.png" if calibrated else "confronto_test1_test2.png"
fig.savefig(HERE / output, dpi=150, facecolor=SURFACE)
print("scritta", output)
