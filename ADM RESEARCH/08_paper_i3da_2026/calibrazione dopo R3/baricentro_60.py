"""Cosa succede se il baricentro parte da 60 gradi: quartetto trasposto di un semitono."""
import numpy as np, pandas as pd
from pathlib import Path
from scipy.optimize import brentq
from cal_lib import *
from temperamento import kepler_th, extra
from temperamento2 import tolerance, lean
from rotazione_piccola import rot, need, margin
P = Path(__file__).parents[2]/'03_parameter_space_mapping_pipeline'/'outputs'
raw = load(P/'i3da_final_raw.csv', P/'i3da_final_descriptors.csv')
d = pd.read_csv(P/'i3da_final_descriptors.csv'); alpha = ['cello', 'viola', 'violin_1', 'violin_2']
pit = {(r.time_s, o): int(q) for r in d.itertuples() for o, q in zip(alpha, r.pitches.split(','))}
p0 = np.array([pit[(t, o)] for t, o in zip(raw.timestamp_s, raw.object_id)])
names = ['Do', 'Do#', 'Re', 'Mib', 'Mi', 'Fa', 'Fa#', 'Sol', 'Lab', 'La', 'Sib', 'Si']
pc = (p0+1) % 12; t = raw.tension_t.values; tt = (1-t)*np.pi*pc/11+t*2*np.pi*pc/12
q = raw.copy(); q['x'] = q.s*np.cos(tt); q['y'] = q.s*np.sin(tt); q['th'] = np.arctan2(np.sin(tt), np.cos(tt)); q['r'] = q.s; q['pc'] = pc
def show(n, c):
    m = metrics(q, c); e = extra(q, c)
    print(f'{n:30s} dir {e["dir_baric"]:+6.1f} media {m["mean_x"]:+.3f} a_dest {e["dest"]:2d} dietro {m["rear"]:2d} (cons {m["rear_cons"]:2d}) corrR2 {e["corr"]:.2f} az {m["az_med"]:.0f}/{m["az_max"]:.0f} gap_max {m["gap_max"]:.0f} forma {m["gap_corr"]:.2f} battute {m["rear_bars"]}')
print('note e posizioni a t=0,108:')
for k in sorted(set(pc.tolist())):
    print(names[k], int((pc == k).sum()), round(np.degrees((1-.108)*np.pi*k/11+.108*2*np.pi*k/12), 1))
show('trasposto, nessuna', q.copy())
a = need(q); mg = margin(q, -1); print('serve', round(np.degrees(a), 1), 'margine', round(mg, 1))
th = np.degrees(q.th.values) % 360
near = q.assign(th=th, nota=[names[k] for k in pc]).sort_values('th')
print('vicine alla linea: '); print(near[near.th < 40][['measure', 'object_id', 'nota', 'tension_t', 'th']].head(4).round(1).to_string(index=False)); r_ = near[(near.th > 180)]; print(r_[['measure', 'object_id', 'nota', 'tension_t', 'th']].head(6).round(1).to_string(index=False))
show('rotazione fermata al margine', rot(q, -np.radians(mg)))
show('rotazione di 15', rot(q, -np.radians(15)))
show('rotazione piena 30', rot(q, a))
c, p = tolerance(q); print(p); show('temperato (limite beta)', c)
def mob_dir(b):
    cc, ss = mob(q.th, b); return np.degrees(np.arctan2(wmean(q, q.r*cc), wmean(q, q.r*ss)))
b = brentq(lambda b: mob_dir(b)+30, 0, .99); print('moebius b', round(b, 3)); show('moebius a 30', moebius(q, b)[0])
print('\nsoglie della rotazione')
for deg in [0, .7, 1, 5, 10, 15, 20, 25, 30, 35, 40, 50, 60]:
    cc = rot(q, -np.radians(deg)); m = metrics(q, cc); e = extra(q, cc)
    print(f'{deg:5.1f} dir {e["dir_baric"]:+6.1f} media {m["mean_x"]:+.2f} dietro {m["rear"]:2d} (cons {m["rear_cons"]:2d}) battute {m["rear_bars"]}')
print('\nse il limite fosse +-60 sul quartetto del paper: direzione', round(lean(raw), 1), '-> nessuna azione')
