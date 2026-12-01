"""Rotazione rigida con tolleranza: quanto basta per portare il baricentro entro +-30 gradi."""
import numpy as np, pandas as pd
from pathlib import Path
from cal_lib import *
from temperamento import kepler_th, extra
from temperamento2 import tolerance, pair_dist, lean

def rot(df, a):
    t = df.th+a
    return out(df, df.r*np.cos(t), df.r*np.sin(t))
def need(df, phi=30.0):
    """rotazione (radianti, con segno) che porta la direzione del baricentro al limite; 0 se e' dentro."""
    l = lean(df)
    return 0.0 if abs(l) <= phi else np.radians(np.sign(l)*(abs(l)-phi))
def margin(df, sign):
    """gradi che si possono ruotare nel verso `sign` (-1 = orario) prima che una voce attraversi la linea sinistra-destra."""
    th = np.degrees(df.th.values) % 360
    if sign < 0: m = np.where(th < 180, th, th-180)      # orario: theta scende verso 0 o 180
    else: m = np.where(th < 180, 180-th, 360-th)
    m = m[m > 1e-9]
    return float(m.min())

if __name__ == '__main__':
    P = Path(__file__).parents[2]/'03_parameter_space_mapping_pipeline'/'outputs'
    raw = load(P/'i3da_final_raw.csv', P/'i3da_final_descriptors.csv')
    th = np.degrees(raw.th.values) % 360
    print('voci dietro:'); print(raw.assign(th=th)[raw.y < 0][['measure', 'object_id', 'pcs', 'tension_t', 'th']].round(1).to_string(index=False))
    fr = raw.assign(th=th)[raw.y > 0].sort_values('th').head(4)
    print('voci davanti piu vicine alla destra:'); print(fr[['measure', 'object_id', 'tension_t', 'th']].round(1).to_string(index=False))
    a = need(raw); print('\nrotazione necessaria', round(np.degrees(a), 1), 'margine orario', round(margin(raw, -1), 1))
    print('\nrotazione  dir   media  a_dest  dietro(cons)  battute')
    for deg in [0, 5, 10, 11.6, 14, 14.5, 15, 15.5, 20, 25, 30, 35, 36, 40, 41.6]:
        c = rot(raw, -np.radians(deg)); m = metrics(raw, c); e = extra(raw, c)
        print(f'{deg:6.1f} {e["dir_baric"]:+6.1f} {m["mean_x"]:+.3f} {e["dest"]:3d}   {m["rear"]:2d}({m["rear_cons"]})  {m["rear_bars"]}')
    print('\nconfronto a tolleranza +-30')
    for n, c in [('nessuna', raw.copy()), ('attuale', slide_compress(raw)[0]), ('rotazione', rot(raw, a)), ('temperato', tolerance(raw)[0])]:
        m = metrics(raw, c); e = extra(raw, c); pdist = pair_dist(raw, c); dd = np.abs(pdist[:, 1]-pdist[:, 0])
        print(f'{n:10s} dir {e["dir_baric"]:+6.1f} media {m["mean_x"]:+.3f} a_dest {e["dest"]} acc_dest {e["acc_dest"]} corr {e["corr"]:.3f} elev_max {e["d_el_max"]:.1f} dietro {m["rear"]}({m["rear_cons"]}) {m["rear_bars"]} az {m["az_med"]:.1f}/{m["az_max"]:.1f} gap {m["gap_med"]:.1f}/{m["gap_max"]:.1f} forma {m["gap_corr"]:.2f} dist_obj {np.median(dd):.3f}/{dd.max():.3f} ordine {m["order_viol"]} fuori {m["cube"]}')
    print('\naltri brani: rotazione necessaria contro margine')
    S = Path('/private/tmp/claude-501/-Users-lorenzomarra-Desktop-PHD---VScode/b99e99ad-5709-4d1a-a7b1-551e8d23a5e2/scratchpad/cal')
    for n in ['quartetto_archi_i3da', 'Quartetto_archi', 'quartet', 'quartet2']:
        r = load(S/f'{n}.csv', S/f'{n}_desc.csv').reset_index(drop=True); aa = need(r)
        sg = -1 if aa < 0 else 1; mg = margin(r, sg); c = rot(r, aa); m = metrics(r, c); m0 = metrics(r, r.copy())
        print(f'{n:22s} direzione {lean(r):+.1f} serve {np.degrees(aa):+.1f} margine {mg:.1f} {"ok" if abs(np.degrees(aa)) <= mg else "NON BASTA"}  dietro {m0["rear"]}({m0["rear_cons"]}) -> {m["rear"]}({m["rear_cons"]}) media x {wmean(r):+.3f} -> {wmean(c):+.3f}')
    print('\n12 trasposizioni: quanto serve e quanto margine')
    d = pd.read_csv(P/'i3da_final_descriptors.csv'); alpha = ['cello', 'viola', 'violin_1', 'violin_2']
    pit = {(r.time_s, o): int(q) for r in d.itertuples() for o, q in zip(alpha, r.pitches.split(','))}
    p0 = np.array([pit[(t, o)] for t, o in zip(raw.timestamp_s, raw.object_id)])
    for k in range(12):
        pc = (p0+k) % 12; t = raw.tension_t.values; tt = (1-t)*np.pi*pc/11+t*2*np.pi*pc/12
        q = raw.copy(); q['x'] = q.s*np.cos(tt); q['y'] = q.s*np.sin(tt); q['th'] = np.arctan2(np.sin(tt), np.cos(tt)); q['r'] = q.s
        aa = need(q)
        if aa == 0: continue
        sg = -1 if aa < 0 else 1
        print(f'+{k}: direzione {lean(q):+.1f} serve {np.degrees(aa):+.1f} margine {margin(q, sg):.1f}; classi di altezza usate {sorted(set(pc.tolist()))}')
    print('\nil cerchio temperato a t = 0, gradi da destra')
    names = ['Do', 'Do#', 'Re', 'Mib', 'Mi', 'Fa', 'Fa#', 'Sol', 'Lab', 'La', 'Sib', 'Si']
    t0 = np.arange(12)*np.pi/11
    r2 = load(S/'Quartetto_archi.csv', S/'Quartetto_archi_desc.csv').reset_index(drop=True)
    b1 = tolerance(raw)[1]['b']; b2 = tolerance(r2)[1]['b']; print('beta', round(np.degrees(b1), 1), round(np.degrees(b2), 1))
    print(pd.DataFrame({'nota': names, 'R1': np.degrees(t0), 'b=22': np.degrees(kepler_th(t0, b1)), 'b=9': np.degrees(kepler_th(t0, b2))}).round(0).to_string(index=False))
    u, cnt = np.unique(p0 % 12, return_counts=True); print('note del quartetto', dict(zip([names[i] for i in u], cnt)))
