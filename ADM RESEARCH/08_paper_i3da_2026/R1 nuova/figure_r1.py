"""Viste dall'alto: la R1 proposta su accordi di riferimento e sul quartetto, contro quella attuale."""
import numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
from r1_lib import *
HERE = Path(__file__).parent
OUT = HERE.parents[1]/'03_parameter_space_mapping_pipeline'/'outputs'
INK, MUTED, SURF, GRID = '#0b0b0b', '#52514e', '#fcfcfb', '#d8d7d2'
COL = ['#2a78d6', '#eb6834', '#1baf7a', '#eda100']
LAB = ['violino I', 'violino II', 'viola', 'violoncello']
NOTE = ['Do', 'Do#', 'Re', 'Mib', 'Mi', 'Fa', 'Fa#', 'Sol', 'Lab', 'La', 'Sib', 'Si']
plt.rcParams.update({'font.family': 'Helvetica', 'font.size': 11})
num = lambda v, f='{:.2f}': f.format(v).replace('.', ',')
def base(ax):
    ax.set_facecolor(SURF); ax.set_aspect('equal'); ax.axis('off')
    ax.set_xlim(-1.5, 1.5); ax.set_ylim(-1.5, 1.5)
    ax.add_patch(plt.Circle((0, 0), 1, fill=False, color=GRID, lw=1))
    ax.plot([-1.08, 1.08], [0, 0], color=GRID, lw=.8, zorder=0)
    ax.plot([0, 0], [-1.08, 1.08], color=GRID, lw=.8, zorder=0)
def legend(fig, y):
    h = [plt.Line2D([], [], marker='o', ls='', ms=8, mfc=c, mec=SURF) for c in COL]
    fig.legend(h, LAB, loc='lower center', ncol=4, frameon=False, labelcolor=MUTED, bbox_to_anchor=(.5, y))
# accordi di riferimento
REF = [('Solo ottave', [72, 60, 60, 48]), ('Do maggiore', [72, 67, 64, 48]), ('La minore 7', [79, 72, 64, 57]), ('Do maj7', [71, 67, 64, 48]),
       ('Sol7', [77, 71, 62, 55]), ('Diminuita 7', [80, 77, 71, 62]), ('Cluster diatonico', [65, 64, 62, 60]), ('Cluster cromatico', [63, 62, 61, 60])]
fig, axs = plt.subplots(2, 4, figsize=(13, 7.4), facecolor=SURF)
for ax, (n, p) in zip(axs.ravel(), REF):
    base(ax); th = fan(p)[0]
    for a in seats(4):
        ax.plot([np.sin(a)*.93, np.sin(a)*1.0], [np.cos(a)*.93, np.cos(a)*1.0], color=MUTED, lw=1.2, zorder=1)
    for i in range(4):
        x, y = np.cos(th[i]), np.sin(th[i])
        ax.scatter(x, y, s=90, color=COL[i], edgecolor=SURF, lw=1.5, zorder=3)
        ax.text(1.27*x, 1.27*y, NOTE[p[i] % 12], ha='center', va='center', color=INK, fontsize=10)
    ax.set_title(f'{n}   t = {num(tension(p))}', color=INK, fontsize=12, pad=2)
legend(fig, .005)
fig.subplots_adjust(left=.01, right=.99, top=.95, bottom=.07, wspace=.02, hspace=.12)
fig.savefig(HERE/'r1_nuova_accordi_riferimento.png', dpi=170, facecolor=SURF)
# quartetto
d = pd.read_csv(OUT/'i3da_final_descriptors.csv')
alpha = ['cello', 'viola', 'violin_1', 'violin_2']; score = ['violin_1', 'violin_2', 'viola', 'cello']
ph = [alpha.index(o) for o in score]
ev = []
for r in d.itertuples():
    m = dict(zip(alpha, [int(x) for x in r.pitches.split(',')])); ev.append((r.measure, [m[o] for o in score], r.mean_velocity))
fig, axs = plt.subplots(2, 13, figsize=(17, 3.9), facecolor=SURF)
for c, (b, p, v) in enumerate(ev):
    s = 1+.3*(.5-v)
    for row, th in enumerate((r1_paper(p, ph)[0], fan(p)[0])):
        ax = axs[row, c]; base(ax); ax.set_xlim(-1.25, 1.25); ax.set_ylim(-1.25, 1.25)
        for i in range(4):
            ax.scatter(s*np.cos(th[i]), s*np.sin(th[i]), s=30, color=COL[i], edgecolor=SURF, lw=.8, zorder=3)
    axs[0, c].set_title(f'b. {b}\nt = {num(tension(p))}', color=INK, fontsize=10, pad=2)
fig.text(.006, .69, 'R1 attuale', rotation=90, va='center', color=INK, fontsize=12)
fig.text(.006, .28, 'R1 proposta', rotation=90, va='center', color=INK, fontsize=12)
legend(fig, -.01)
fig.subplots_adjust(left=.022, right=.998, top=.87, bottom=.08, wspace=0, hspace=0)
fig.savefig(HERE/'r1_quartetto_confronto.png', dpi=170, facecolor=SURF)
