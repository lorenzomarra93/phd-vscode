"""Vista dall'alto delle 52 posizioni del quartetto per ogni calibrazione dopo R3."""
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
from cal_lib import *
HERE = Path(__file__).parent
P = HERE.parents[1]/'03_parameter_space_mapping_pipeline'/'outputs'
raw = load(P/'i3da_final_raw.csv', P/'i3da_final_descriptors.csv')
hc = lambda q: np.hypot(q.x.clip(-1, 1), q.y.clip(-1, 1))
corr = lambda c: np.corrcoef(hc(c), raw.s)[0, 1]
panels = [('Nessuna', raw.copy()), ('Sposta e comprime (paper)', slide_compress(raw)[0]),
          ('Rotazione', rotation(raw)[0]), ('Mappa dell\'angolo (β = 0,75)', moebius(raw)[0]),
          ('Specchio da b. 17', mirror_split(raw)[0])]
INK, MUTED, SURF = '#0b0b0b', '#52514e', '#fcfcfb'
CONS, TENS = '#2a78d6', '#eb6834'
plt.rcParams.update({'font.family': 'Helvetica', 'font.size': 11})
fig, axs = plt.subplots(1, 5, figsize=(16, 4.3), facecolor=SURF)
for ax, (name, c) in zip(axs, panels):
    ax.set_facecolor(SURF); ax.set_aspect('equal')
    ax.set_xlim(-1.3, 1.3); ax.set_ylim(-1.3, 1.3); ax.axis('off')
    ax.add_patch(plt.Circle((0, 0), 1, fill=False, color='#d8d7d2', lw=1))
    ax.plot([-1.25, 1.25], [0, 0], color='#d8d7d2', lw=.8, zorder=0)
    ax.plot([0, 0], [-1.25, 1.25], color='#d8d7d2', lw=.8, zorder=0)
    tense = raw.tension_t >= .2
    ax.scatter(c.x[~tense], c.y[~tense], s=46, color=CONS, edgecolor=SURF, lw=1, zorder=3, label='accordi consonanti (t < 0,2)')
    ax.scatter(c.x[tense], c.y[tense], s=46, color=TENS, edgecolor=SURF, lw=1, zorder=3, label='bb. 1, 19, 21 (t ≥ 0,2)')
    m = wmean(c) + 0.0; m = 0.0 if abs(m) < 5e-3 else m; ax.plot([m, m], [-1.25, 1.25], color=INK, lw=1.5, zorder=2)
    ax.set_title(name, color=INK, fontsize=12, pad=8)
    rear = int((c.y < -1e-9).sum()); rc = int(((c.y < -1e-9) & ~tense).sum())
    txt = (f'media x {m:+.2f}' if m else 'media x 0,00').replace('.', ',').replace('-', '−') + f'\ndistanza–R2 {corr(c):.2f}'.replace('.', ',') + f'\ndietro {rear}, consonanti {rc}'
    ax.text(0, -1.42, txt, ha='center', va='top', color=MUTED, fontsize=10.5, linespacing=1.4)
    ax.text(0, 1.2, 'fronte', ha='center', va='bottom', color=MUTED, fontsize=8.5) if ax is axs[0] else None
h, l = axs[0].get_legend_handles_labels()
fig.legend(h, l, loc='lower center', ncol=2, frameon=False, labelcolor=MUTED, bbox_to_anchor=(.5, -.02))
fig.subplots_adjust(left=.01, right=.99, top=.9, bottom=.27, wspace=.05)
fig.savefig(HERE/'confronto_calibrazioni.png', dpi=170, facecolor=SURF)
