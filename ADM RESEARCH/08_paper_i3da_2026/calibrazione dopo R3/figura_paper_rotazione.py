"""Anteprime delle figure del paper con la rotazione minima. Non scrive nulla nella cartella del paper."""
import sys
import numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
from cal_lib import *
from rotazione_piccola import rot, need
from temperamento2 import lean
HERE = Path(__file__).parent
ROOT = HERE.parents[1]/'03_parameter_space_mapping_pipeline'
sys.path.insert(0, str(ROOT/'scripts'))
from plot_paper_figures import plot_calibration_balance
raw = load(ROOT/'outputs'/'i3da_final_raw.csv', ROOT/'outputs'/'i3da_final_descriptors.csv')
a = need(raw); cal = rot(raw, a)
print('rotazione', round(np.degrees(a), 2), 'direzione', round(lean(raw), 1), '->', round(float(np.degrees(np.arctan2(wmean(cal), wmean(cal, cal.y)))), 1))
# stessa figura del paper, stesso codice
plot_calibration_balance(raw, cal, HERE/'anteprima_fig_calibration_balance.png')
# alternativa: pianta della scena, con la zona frontale
RED, BLUE, GRID, INK, MUTED = '#b2182b', '#2166ac', '#d8d7d2', '#0b0b0b', '#52514e'
fig, axs = plt.subplots(1, 2, figsize=(7.2, 3.9))
for ax, c, col, mk, title in [(axs[0], raw, RED, 'o', 'uncalibrated'), (axs[1], cal, BLUE, 's', 'calibrated (rotated by 12°)')]:
    ax.set_aspect('equal'); ax.set_xlim(-1.32, 1.32); ax.set_ylim(-1.2, 1.32); ax.axis('off')
    ax.add_patch(plt.Circle((0, 0), 1, fill=False, color=GRID, lw=1))
    ax.plot([-1.15, 1.15], [0, 0], color=GRID, lw=.8, zorder=0)
    w = np.radians(30); ax.fill([0, -1.3*np.sin(w), 1.3*np.sin(w)], [0, 1.3*np.cos(w), 1.3*np.cos(w)], color=GRID, alpha=.45, lw=0, zorder=0)
    ax.scatter(c.x, c.y, s=20, marker=mk, color=col, edgecolor='white', lw=.5, zorder=3)
    mx, my = wmean(c), wmean(c, c.y)
    ax.plot([0, mx], [0, my], color=INK, lw=1.4, zorder=4)
    ax.scatter([mx], [my], s=52, marker='D', color=INK, edgecolor='white', lw=.8, zorder=5)
    ax.scatter([0], [0], s=16, color=INK, zorder=5)
    d = abs(np.degrees(np.arctan2(mx, my)))
    ax.set_title(f'{title}\ncentre of gravity {d:.0f}° left, mean $x$ = {mx:+.2f}', fontsize=9.5, color=INK, pad=2)
    ax.text(1.17, 0, 'R', va='center', ha='left', color=MUTED, fontsize=9); ax.text(-1.17, 0, 'L', va='center', ha='right', color=MUTED, fontsize=9)
fig.text(.5, .025, 'Grey sector: frontal stage (±30°). Diamond: centre of gravity. Listener at the centre, front at the top.', ha='center', color=MUTED, fontsize=8.5)
fig.subplots_adjust(left=.01, right=.99, top=.87, bottom=.08, wspace=.02)
fig.savefig(HERE/'anteprima_fig_calibration_pianta.png', dpi=180, facecolor='white')
