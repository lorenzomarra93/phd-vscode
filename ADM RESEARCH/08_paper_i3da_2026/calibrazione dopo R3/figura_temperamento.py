"""Tre scene viste dall'alto e il cerchio di R1 prima e dopo la calibrazione con tolleranza."""
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
from cal_lib import *
from temperamento import kepler_th
from temperamento2 import tolerance
HERE = Path(__file__).parent
P = HERE.parents[1]/'03_parameter_space_mapping_pipeline'/'outputs'
raw = load(P/'i3da_final_raw.csv', P/'i3da_final_descriptors.csv')
new, info = tolerance(raw, 30.0)
INK, MUTED, SURF, GRID = '#0b0b0b', '#52514e', '#fcfcfb', '#d8d7d2'
CONS, TENS = '#2a78d6', '#eb6834'
plt.rcParams.update({'font.family': 'Helvetica', 'font.size': 11})
hc = lambda q: np.hypot(q.x.clip(-1, 1), q.y.clip(-1, 1))
corr = lambda c: np.corrcoef(hc(c), raw.s)[0, 1]
it = lambda v, f: f.format(v).replace('.', ',').replace('-', '−')
fig, axs = plt.subplots(1, 4, figsize=(15.5, 4.8), facecolor=SURF)
tense = raw.tension_t >= .2
for ax, (name, c) in zip(axs, [('Nessuna calibrazione', raw), ('Formula attuale', slide_compress(raw)[0]), ('Proposta: baricentro entro ±30°', new)]):
    ax.set_facecolor(SURF); ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-1.3, 1.3); ax.set_ylim(-1.3, 1.3)
    ax.add_patch(plt.Circle((0, 0), 1, fill=False, color=GRID, lw=1))
    a = np.radians(30); ax.fill([0, -1.25*np.sin(a), 1.25*np.sin(a)], [0, 1.25*np.cos(a), 1.25*np.cos(a)], color=GRID, alpha=.45, lw=0, zorder=0)
    ax.scatter(c.x[~tense], c.y[~tense], s=44, color=CONS, edgecolor=SURF, lw=1, zorder=3, label='accordi consonanti (t < 0,2)')
    ax.scatter(c.x[tense], c.y[tense], s=44, color=TENS, edgecolor=SURF, lw=1, zorder=3, label='bb. 1, 19, 21 (t ≥ 0,2)')
    mx, my = wmean(c), wmean(c, c.y)
    ax.plot([0, mx], [0, my], color=INK, lw=1.5, zorder=4); ax.scatter([mx], [my], s=70, color=INK, marker='D', edgecolor=SURF, lw=1, zorder=5, label='baricentro della scena')
    ax.set_title(name, color=INK, fontsize=12, pad=6)
    dirn = np.degrees(np.arctan2(mx, my))
    txt = f'baricentro {it(abs(dirn), "{:.0f}")}°' + (' a sinistra' if dirn < -.5 else ' (davanti)') + f'\nmedia x {it(mx+0.0 if abs(mx) > 5e-3 else 0.0, "{:+.2f}") if abs(mx) > 5e-3 else "0,00"}\ndistanza–R2 {it(corr(c), "{:.2f}")}'
    ax.text(0, -1.38, txt, ha='center', va='top', color=MUTED, fontsize=10.5, linespacing=1.4)
ax = axs[3]; ax.set_facecolor(SURF); ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-1.3, 1.3); ax.set_ylim(-1.3, 1.3)
ax.set_title('Il cerchio di R1 temperato (t = 0)', color=INK, fontsize=12, pad=6)
names = ['Do', 'Do#', 'Re', 'Mib', 'Mi', 'Fa', 'Fa#', 'Sol', 'Lab', 'La', 'Sib', 'Si']
th = np.arange(12)*np.pi/11; g = kepler_th(th, info['b'])
u = np.linspace(0, np.pi, 100); ax.plot(np.cos(u), np.sin(u), color=GRID, lw=1); ax.plot(.78*np.cos(u), .78*np.sin(u), color=GRID, lw=1)
for k in range(12):
    ax.plot([.97*np.cos(th[k]), 1.03*np.cos(th[k])], [.97*np.sin(th[k]), 1.03*np.sin(th[k])], color=MUTED, lw=1.3)
    ax.plot([.75*np.cos(g[k]), .81*np.cos(g[k])], [.75*np.sin(g[k]), .81*np.sin(g[k])], color=CONS, lw=1.8)
    ax.plot([.81*np.cos(g[k]), .97*np.cos(th[k])], [.81*np.sin(g[k]), .97*np.sin(th[k])], color=GRID, lw=.7, zorder=0)
    ax.text(1.15*np.cos(th[k]), 1.15*np.sin(th[k]), names[k], ha='center', va='center', color=INK, fontsize=8.5)
ax.text(0, -.05, 'esterno: passi uguali; interno: temperato', ha='center', va='top', color=MUTED, fontsize=10.5)
ax.text(0, -.26, f'Do resta a destra, Si a sinistra', ha='center', va='top', color=MUTED, fontsize=10.5)
ax.text(0, -.47, f'passi da {it(np.degrees(np.diff(g)).min(), "{:.0f}")}° a {it(np.degrees(np.diff(g)).max(), "{:.0f}")}°', ha='center', va='top', color=MUTED, fontsize=10.5)
h, l = axs[0].get_legend_handles_labels()
fig.legend(h, l, loc='lower center', ncol=3, frameon=False, labelcolor=MUTED, bbox_to_anchor=(.38, -.01))
fig.subplots_adjust(left=.005, right=.995, top=.92, bottom=.25, wspace=.04)
fig.savefig(HERE/'calibrazione_proposta.png', dpi=170, facecolor=SURF)
