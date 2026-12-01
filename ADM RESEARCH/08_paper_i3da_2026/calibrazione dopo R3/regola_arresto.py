"""Regola di arresto rivista: la rotazione si ferma solo se peggiora il contrasto di R1."""
import numpy as np, pandas as pd
from pathlib import Path
from cal_lib import *
from temperamento2 import lean
from rotazione_piccola import rot, need
CONS = .2
def rear_stats(df, c):
    rear = c.y.values < -1e-9; cons = df.tension_t.values < CONS
    peak = df.tension_t.values >= df.tension_t.max()-1e-9
    return int((rear & cons).sum()), int((rear & peak).sum())
def limit(df, sign):
    """gradi massimi nel verso sign: niente voci consonanti in piu' dietro, picco con almeno una voce dietro se ne aveva"""
    c0, p0 = rear_stats(df, df)
    ok = lambda deg: (lambda c, p: c <= c0 and (p0 == 0 or p > 0))(*rear_stats(df, rot(df, sign*np.radians(deg))))
    want = abs(np.degrees(need(df)))
    if ok(want): return want                  # conta solo la rotazione applicata, non gli angoli intermedi
    for deg in np.arange(want, 0, -.1):
        if ok(deg): return deg
    return 0.
def report(n, df):
    a = need(df); sg = -1 if a < 0 else 1; L = limit(df, sg); deg = abs(np.degrees(a)); use = min(deg, L)
    c = rot(df, sg*np.radians(use)); c0, p0 = rear_stats(df, df); c1, p1 = rear_stats(df, c)
    print(f'{n:22s} direzione {lean(df):+6.1f} serve {deg:5.1f} limite {L:5.1f} applicata {use:5.1f} -> direzione {np.degrees(np.arctan2(wmean(c), wmean(c, c.y))):+6.1f} media {wmean(df):+.2f} -> {wmean(c):+.2f}  consonanti dietro {c0} -> {c1}, picco dietro {p0} -> {p1}')
P = Path(__file__).parents[2]/'03_parameter_space_mapping_pipeline'/'outputs'
S = Path('/private/tmp/claude-501/-Users-lorenzomarra-Desktop-PHD---VScode/b99e99ad-5709-4d1a-a7b1-551e8d23a5e2/scratchpad/cal')
raw = load(P/'i3da_final_raw.csv', P/'i3da_final_descriptors.csv')
report('quartetto del paper', raw)
for n in ['Quartetto_archi', 'quartet', 'quartet2']:
    report(n, load(S/f'{n}.csv', S/f'{n}_desc.csv').reset_index(drop=True))
d = pd.read_csv(P/'i3da_final_descriptors.csv'); alpha = ['cello', 'viola', 'violin_1', 'violin_2']
pit = {(r.time_s, o): int(q) for r in d.itertuples() for o, q in zip(alpha, r.pitches.split(','))}
p0 = np.array([pit[(t, o)] for t, o in zip(raw.timestamp_s, raw.object_id)])
pc = (p0+1) % 12; t = raw.tension_t.values; tt = (1-t)*np.pi*pc/11+t*2*np.pi*pc/12
q = raw.copy(); q['x'] = q.s*np.cos(tt); q['y'] = q.s*np.sin(tt); q['th'] = np.arctan2(np.sin(tt), np.cos(tt)); q['r'] = q.s
report('trasposto +1', q)
