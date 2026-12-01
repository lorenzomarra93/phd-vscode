"""Origine di R1 (prima delle regole) piu' mappa dell'angolo (dopo) sul quartetto."""
import numpy as np, pandas as pd
from pathlib import Path
from cal_lib import *
P = Path(__file__).parents[1].parent/'03_parameter_space_mapping_pipeline'/'outputs'
raw = load(P/'i3da_final_raw.csv', P/'i3da_final_descriptors.csv')
d = pd.read_csv(P/'i3da_final_descriptors.csv')
order = ['cello', 'viola', 'violin_1', 'violin_2']
pit = {(r.time_s, o): int(p) for r in d.itertuples() for o, p in zip(order, r.pitches.split(','))}
raw['pitch'] = [pit[(t, o)] for t, o in zip(raw.timestamp_s, raw.object_id)]
def r1(o):
    pc = (raw.pitch % 12 - o) % 12; t = raw.tension_t
    th = (1-t)*np.pi*pc/11 + t*2*np.pi*pc/12
    return raw.assign(x=raw.s*np.cos(th), y=raw.s*np.sin(th), th=np.arctan2(np.sin(th), np.cos(th)))
print('controllo o=0: scarto', float(np.abs(r1(0).x-raw.x).max()))
for o in [0, 1, 1.5, 2]:
    a = r1(o); m0 = metrics(raw, a); c, p = moebius(a); m = metrics(raw, c)
    print(f'o={o}: media {m0["mean_x"]:+.3f} dietro {m0["rear"]} (cons {m0["rear_cons"]}) battute {m0["rear_bars"]} forma {m0["gap_corr"]:.2f}'
          f' | + mappa: beta {p["beta"]:+.3f} media {m["mean_x"]:+.3f} dietro {m["rear"]} (cons {m["rear_cons"]}) forma {m["gap_corr"]:.2f} az_med {metrics(a,c)["az_med"]:.1f}')
