"""Attrazione verso il fronte: gli estremi del brano restano fermi, il resto si avvicina con legge esponenziale.
psi = angolo dal fronte (+ destra). Agisce solo sull'azimut: raggio e z non cambiano."""
import numpy as np, pandas as pd
from pathlib import Path
from scipy.optimize import brentq
from cal_lib import *
from temperamento import extra
from rotazione_piccola import rot, need

def psi_of(df):  # gradi dal fronte, + = destra
    return (90-np.degrees(df.th.values)+180) % 360-180
def g_exp(u, k):
    return u if abs(k) < 1e-9 else (np.exp(k*u)-1)/(np.exp(k)-1)
def attract(df, k, law=g_exp):
    p = psi_of(df); EL = abs(p[p < 0].min()) if (p < 0).any() else 1.; ER = p[p > 0].max() if (p > 0).any() else 1.
    E = np.where(p < 0, EL, ER); q = np.sign(p)*E*law(np.abs(p)/E, k)
    th = np.radians(90-q)
    o = out(df, df.r*np.cos(th), df.r*np.sin(th)); o['psi2'] = q
    return o, dict(EL=EL, ER=ER, k=k)
def wmedian(v, w):
    i = np.argsort(v); c = np.cumsum(w[i])/w.sum(); return float(v[i][np.searchsorted(c, .5)])
def front_share(df, c):
    p = np.abs((90-np.degrees(np.arctan2(c.y.values, c.x.values))+180) % 360-180)
    return float(np.average(p <= 30, weights=df.w.values)), wmedian(p, df.w.values), p
def k_for_median(df, target=30.):
    f = lambda k: front_share(df, attract(df, k)[0])[1]-target
    return brentq(f, 0, 12) if f(0) > 0 and f(12) < 0 else (0. if f(0) <= 0 else 12.)
def minsep(df, c):
    th = np.arctan2(c.y.values, c.x.values); m = []
    for _, i in df.groupby('timestamp_s').indices.items():
        a = np.sort(th[i]); g = np.diff(np.r_[a, a[0]+2*np.pi]); pcs = len(set(df.pitch.values[i] % 12)) if 'pitch' in df else 4
        d = np.sort(np.degrees(g)); m.append(d[len(i)-pcs] if pcs < len(i) else d[0])   # salta i raddoppi
    return np.array(m)
def line(raw, n, c):
    m = metrics(raw, c); e = extra(raw, c); s, md, p = front_share(raw, c); ms = minsep(raw, c)
    cons = raw.tension_t.values < .2; ten = ~cons
    print(f'{n:26s} entro30 {s*100:4.0f}% mediana {md:5.1f} media {m["mean_x"]:+.2f} dir {e["dir_baric"]:+6.1f} a_dest {e["dest"]:2d} dietro {m["rear"]}({m["rear_cons"]}) {str(m["rear_bars"]):14s} corrR2 {e["corr"]:.2f} az {m["az_med"]:4.0f}/{m["az_max"]:3.0f} gap {m["gap_med"]:4.0f}/{m["gap_max"]:3.0f} forma {m["gap_corr"]:.2f} sep min {ms.min():4.1f} ord {m["order_viol"]} |psi| cons {p[cons].mean():4.0f} tesi {p[ten].mean():4.0f} passo {m["step"]:.2f}')

if __name__ == '__main__':
    P = Path(__file__).parents[2]/'03_parameter_space_mapping_pipeline'/'outputs'
    raw = load(P/'i3da_final_raw.csv', P/'i3da_final_descriptors.csv')
    d = pd.read_csv(P/'i3da_final_descriptors.csv'); alpha = ['cello', 'viola', 'violin_1', 'violin_2']
    pit = {(r.time_s, o): int(q) for r in d.itertuples() for o, q in zip(alpha, r.pitches.split(','))}
    raw['pitch'] = [pit[(t, o)] for t, o in zip(raw.timestamp_s, raw.object_id)]
    p = psi_of(raw); print('estremi: sinistra', round(p.min(), 1), 'destra', round(p.max(), 1))
    print(raw.assign(psi=p).sort_values('psi').head(3)[['measure', 'object_id', 'tension_t', 'psi']].round(1).to_string(index=False)); print(raw.assign(psi=p).sort_values('psi').tail(3)[['measure', 'object_id', 'tension_t', 'psi']].round(1).to_string(index=False))
    line(raw, 'nessuna', raw.copy()); line(raw, 'rotazione 12 (paper ora)', rot(raw, need(raw)))
    for k in [.5, 1, 1.5, 2, 2.5, 3, 4]:
        line(raw, f'attrazione k={k}', attract(raw, k)[0])
    km = k_for_median(raw); print('k per mediana a 30 gradi', round(km, 2)); line(raw, f'attrazione mediana 30', attract(raw, km)[0])
    print('\nsoglie del retro')
    for k in np.arange(0, 6.01, .25):
        c = attract(raw, k)[0]; m = metrics(raw, c); print(f'k {k:.2f} dietro {m["rear"]} {m["rear_bars"]}', end=' | ')
    print('\n\nposizioni: gradi dal fronte per chiave, prima e dopo (k mediana)')
    c = attract(raw, km)[0]
    for t_, pc in [(.108, 2), (.108, 3), (.108, 5), (.108, 6), (.108, 7), (.108, 9), (.108, 10)]:
        th = np.degrees((1-t_)*np.pi*pc/11+t_*2*np.pi*pc/12); q = 90-th
        E = abs(p.min()) if q < 0 else p.max(); print(['Do', 'Do#', 'Re', 'Mib', 'Mi', 'Fa', 'Fa#', 'Sol', 'Lab', 'La', 'Sib', 'Si'][pc], round(q, 1), '->', round(float(np.sign(q)*E*g_exp(abs(q)/E, km)), 1))
    print('\naltri brani (mediana a 30)')
    S = Path('/private/tmp/claude-501/-Users-lorenzomarra-Desktop-PHD---VScode/b99e99ad-5709-4d1a-a7b1-551e8d23a5e2/scratchpad/cal')
    for n in ['Quartetto_archi', 'quartet', 'quartet2']:
        r = load(S/f'{n}.csv', S/f'{n}_desc.csv').reset_index(drop=True); kk = k_for_median(r); c, pr = attract(r, kk); m0 = metrics(r, r.copy()); m = metrics(r, c); s0 = front_share(r, r)[0]; s1 = front_share(r, c)[0]
        print(f'{n:18s} estremi -{pr["EL"]:.0f} +{pr["ER"]:.0f} k {kk:.2f} entro30 {s0*100:.0f}->{s1*100:.0f}% media {wmean(r):+.2f}->{wmean(c):+.2f} dietro {m0["rear"]}({m0["rear_cons"]})->{m["rear"]}({m["rear_cons"]}) forma {m["gap_corr"]:.2f}')
    pc = (raw.pitch.values+1) % 12; t = raw.tension_t.values; tt = (1-t)*np.pi*pc/11+t*2*np.pi*pc/12
    q = raw.copy(); q['x'] = q.s*np.cos(tt); q['y'] = q.s*np.sin(tt); q['th'] = np.arctan2(np.sin(tt), np.cos(tt)); q['r'] = q.s
    kk = k_for_median(q); c, pr = attract(q, kk); m0 = metrics(q, q.copy()); m = metrics(q, c); print(f'trasposto +1       estremi -{pr["EL"]:.0f} +{pr["ER"]:.0f} k {kk:.2f} entro30 {front_share(q, q)[0]*100:.0f}->{front_share(q, c)[0]*100:.0f}% media {wmean(q):+.2f}->{wmean(c):+.2f} dietro {m0["rear"]}({m0["rear_cons"]})->{m["rear"]}({m["rear_cons"]}) forma {m["gap_corr"]:.2f}')
