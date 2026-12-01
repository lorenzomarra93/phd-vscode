"""Regola per la forza k: arrivare a mediana 30 gradi, fermandosi prima di togliere dal retro una voce del picco."""
import numpy as np, pandas as pd
from pathlib import Path
from cal_lib import *
from temperamento import extra
from rotazione_piccola import rot, need
from attrazione import attract, front_share, psi_of, k_for_median, minsep, g_exp

def k_peak(df):
    peak = df.tension_t.values >= df.tension_t.max()-1e-9
    base = (df.y.values < -1e-9) & peak
    if not base.any(): return np.inf
    last = 0.
    for k in np.arange(.01, 12, .01):
        c = attract(df, k)[0]
        if (c.y.values[base] < -1e-9).all(): last = k
        else: break
    return float(last)
def choose(df):
    km, kp = k_for_median(df), k_peak(df)
    return min(km, kp), km, kp
def summary(n, df):
    k, km, kp = choose(df); c = attract(df, k)[0]; m0 = metrics(df, df.copy()); m = metrics(df, c); e = extra(df, c)
    s0, md0, p0 = front_share(df, df); s1, md1, p1 = front_share(df, c); cons = df.tension_t.values < .2
    print(f'{n:20s} k {k:.2f} (mediana {km:.2f}, picco {kp:.2f}) entro30 {s0*100:.0f}->{s1*100:.0f}% mediana {md0:.0f}->{md1:.0f} dir {extra(df, df)["dir_baric"]:+.0f}->{e["dir_baric"]:+.0f} media {wmean(df):+.2f}->{wmean(c):+.2f} dietro {m0["rear"]}({m0["rear_cons"]})->{m["rear"]}({m["rear_cons"]}) {m["rear_bars"]} forma {m["gap_corr"]:.2f} gap {m["gap_med"]:.0f}/{m["gap_max"]:.0f} az {m["az_med"]:.0f}/{m["az_max"]:.0f} passo {m0["step"]:.2f}->{m["step"]:.2f} cons/tesi {p0[cons].mean():.0f}/{p0[~cons].mean():.0f}->{p1[cons].mean():.0f}/{p1[~cons].mean():.0f}')
    return c, k
if __name__ == '__main__':
    P = Path(__file__).parents[2]/'03_parameter_space_mapping_pipeline'/'outputs'
    raw = load(P/'i3da_final_raw.csv', P/'i3da_final_descriptors.csv')
    d = pd.read_csv(P/'i3da_final_descriptors.csv'); alpha = ['cello', 'viola', 'violin_1', 'violin_2']
    pit = {(r.time_s, o): int(q) for r in d.itertuples() for o, q in zip(alpha, r.pitches.split(','))}
    raw['pitch'] = [pit[(t, o)] for t, o in zip(raw.timestamp_s, raw.object_id)]
    c, k = summary('quartetto del paper', raw)
    from attrazione import line
    line(raw, 'rotazione 12', rot(raw, need(raw))); line(raw, f'attrazione k={k:.2f}', c)
    e0 = psi_of(raw); q = (90-np.degrees(np.arctan2(c.y.values, c.x.values))+180) % 360-180
    print('estremi dopo', round(q.min(), 1), round(q.max(), 1), 'raggio scarto', float(np.abs(np.hypot(c.x, c.y)-raw.r).max()), 'z scarto', float(np.abs(c.z-raw.z).max()))
    print('battuta 19', raw[raw.measure == 19].assign(prima=e0[raw.measure == 19], dopo=q[raw.measure == 19])[['object_id', 'prima', 'dopo']].round(0).to_string(index=False))
    print('battuta 21', raw[raw.measure == 21].assign(prima=e0[raw.measure == 21], dopo=q[raw.measure == 21])[['object_id', 'prima', 'dopo']].round(0).to_string(index=False))
    print('battuta 1 ', raw[raw.measure == 1].assign(prima=e0[raw.measure == 1], dopo=q[raw.measure == 1])[['object_id', 'prima', 'dopo']].round(0).to_string(index=False))
    print('finestra di k con 4 voci dietro:', [round(kk, 2) for kk in np.arange(1, 2, .01) if int((attract(raw, kk)[0].y.values < -1e-9).sum()) == 4][::10], )
    for pc, nm in [(2, 'Re'), (3, 'Mib'), (5, 'Fa'), (6, 'Fa#'), (7, 'Sol'), (9, 'La'), (10, 'Sib')]:
        t_ = .108; th = np.degrees((1-t_)*np.pi*pc/11+t_*2*np.pi*pc/12); a = 90-th; E = abs(e0.min()) if a < 0 else e0.max()
        print(nm, round(a), '->', round(float(np.sign(a)*E*g_exp(abs(a)/E, k))), end='; ')
    print()
    S = Path('/private/tmp/claude-501/-Users-lorenzomarra-Desktop-PHD---VScode/b99e99ad-5709-4d1a-a7b1-551e8d23a5e2/scratchpad/cal')
    for n in ['Quartetto_archi', 'quartet', 'quartet2']:
        summary(n, load(S/f'{n}.csv', S/f'{n}_desc.csv').reset_index(drop=True))
    pc = (raw.pitch.values+1) % 12; t = raw.tension_t.values; tt = (1-t)*np.pi*pc/11+t*2*np.pi*pc/12
    z = raw.copy(); z['x'] = z.s*np.cos(tt); z['y'] = z.s*np.sin(tt); z['th'] = np.arctan2(np.sin(tt), np.cos(tt)); z['r'] = z.s
    summary('trasposto +1', z)
