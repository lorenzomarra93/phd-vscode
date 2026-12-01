"""Anteprima: scena prima e dopo l'attrazione verso il fronte, e la curva usata."""
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
from cal_lib import *
from attrazione import attract, psi_of, g_exp, front_share
HERE = Path(__file__).parent
P = HERE.parents[1]/'03_parameter_space_mapping_pipeline'/'outputs'
raw = load(P/'i3da_final_raw.csv', P/'i3da_final_descriptors.csv')
K = 1.5
cal, info = attract(raw, K)
RED, BLUE, GRID, INK, MUTED = '#b2182b', '#2166ac', '#d8d7d2', '#0b0b0b', '#52514e'
fig, axs = plt.subplots(1, 3, figsize=(11, 3.9), gridspec_kw={'width_ratios': [1, 1, 1.05]})
for ax, c, col, mk, title in [(axs[0], raw, RED, 'o', 'uncalibrated'), (axs[1], cal, BLUE, 's', f'attraction, k = {K}')]:
    ax.set_aspect('equal'); ax.set_xlim(-1.32, 1.32); ax.set_ylim(-1.2, 1.32); ax.axis('off')
    ax.add_patch(plt.Circle((0, 0), 1, fill=False, color=GRID, lw=1)); ax.plot([-1.15, 1.15], [0, 0], color=GRID, lw=.8, zorder=0)
    w = np.radians(30); ax.fill([0, -1.3*np.sin(w), 1.3*np.sin(w)], [0, 1.3*np.cos(w), 1.3*np.cos(w)], color=GRID, alpha=.45, lw=0, zorder=0)
    ax.scatter(c.x, c.y, s=22, marker=mk, color=col, edgecolor='white', lw=.5, zorder=3)
    mx, my = wmean(c), wmean(c, c.y); ax.plot([0, mx], [0, my], color=INK, lw=1.4, zorder=4)
    ax.scatter([mx], [my], s=52, marker='D', color=INK, edgecolor='white', lw=.8, zorder=5); ax.scatter([0], [0], s=16, color=INK, zorder=5)
    s = front_share(raw, c)[0]; ax.set_title(f'{title}\n{s*100:.0f}% of positions within ±30°', fontsize=10.5, color=INK, pad=2)
    ax.text(1.17, 0, 'R', va='center', ha='left', color=MUTED, fontsize=9); ax.text(-1.17, 0, 'L', va='center', ha='right', color=MUTED, fontsize=9)
ax = axs[2]; EL, ER = info['EL'], info['ER']
u = np.linspace(-EL, ER, 400); E = np.where(u < 0, EL, ER); v = np.sign(u)*E*g_exp(np.abs(u)/E, K)
ax.axhspan(-30, 30, color=GRID, alpha=.45, lw=0); ax.plot([-EL, ER], [-EL, ER], color=MUTED, lw=1, ls='--', label='no calibration')
ax.plot(u, v, color=BLUE, lw=2, label='attraction'); ax.scatter([-EL, ER], [-EL, ER], s=34, color=INK, zorder=5, label='extremes stay')
ax.scatter(psi_of(raw), np.sign(psi_of(raw))*np.where(psi_of(raw) < 0, EL, ER)*g_exp(np.abs(psi_of(raw))/np.where(psi_of(raw) < 0, EL, ER), K), s=10, color=BLUE, alpha=.7, zorder=4)
ax.set_xlabel('angle from the front before (°)', fontsize=9.5); ax.set_ylabel('after (°)', fontsize=9.5); ax.set_title('left: negative; right: positive', fontsize=10.5, color=INK, pad=6)
ax.spines[['top', 'right']].set_visible(False); ax.tick_params(labelsize=8.5); ax.legend(frameon=False, fontsize=8.5, loc='upper left')
fig.subplots_adjust(left=.01, right=.985, top=.86, bottom=.14, wspace=.2)
fig.savefig(HERE/'anteprima_attrazione.png', dpi=170, facecolor='white')
