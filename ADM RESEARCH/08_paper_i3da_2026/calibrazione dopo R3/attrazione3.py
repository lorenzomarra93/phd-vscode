"""Forza fissa a L1 (k = 1,5), ridotta solo se toglierebbe dal retro una voce del picco."""
import numpy as np, pandas as pd
from pathlib import Path
from cal_lib import *
from temperamento import extra
from attrazione import attract, front_share
from attrazione2 import k_peak
K = 1.5
def show(n, df):
    k = min(K, k_peak(df)); c = attract(df, k)[0]; m0 = metrics(df, df.copy()); m = metrics(df, c); e0 = extra(df, df); e = extra(df, c)
    print(f'{n:20s} k {k:.2f} entro30 {front_share(df, df)[0]*100:.0f}->{front_share(df, c)[0]*100:.0f}% dir {e0["dir_baric"]:+.0f}->{e["dir_baric"]:+.0f} media {wmean(df):+.2f}->{wmean(c):+.2f} dietro {m0["rear"]}({m0["rear_cons"]})->{m["rear"]}({m["rear_cons"]}) forma {m["gap_corr"]:.2f} gap_max {m["gap_max"]:.0f} corrR2 {e["corr"]:.2f}')
P = Path(__file__).parents[2]/'03_parameter_space_mapping_pipeline'/'outputs'
S = Path('/private/tmp/claude-501/-Users-lorenzomarra-Desktop-PHD---VScode/b99e99ad-5709-4d1a-a7b1-551e8d23a5e2/scratchpad/cal')
raw = load(P/'i3da_final_raw.csv', P/'i3da_final_descriptors.csv'); show('quartetto del paper', raw)
for n in ['Quartetto_archi', 'quartet', 'quartet2']:
    show(n, load(S/f'{n}.csv', S/f'{n}_desc.csv').reset_index(drop=True))
d = pd.read_csv(P/'i3da_final_descriptors.csv'); alpha = ['cello', 'viola', 'violin_1', 'violin_2']
pit = {(r.time_s, o): int(q) for r in d.itertuples() for o, q in zip(alpha, r.pitches.split(','))}
p0 = np.array([pit[(t, o)] for t, o in zip(raw.timestamp_s, raw.object_id)])
for tr in (1, 5):
    pc = (p0+tr) % 12; t = raw.tension_t.values; tt = (1-t)*np.pi*pc/11+t*2*np.pi*pc/12
    z = raw.copy(); z['x'] = z.s*np.cos(tt); z['y'] = z.s*np.sin(tt); z['th'] = np.arctan2(np.sin(tt), np.cos(tt)); z['r'] = z.s
    show(f'trasposto +{tr}', z)
