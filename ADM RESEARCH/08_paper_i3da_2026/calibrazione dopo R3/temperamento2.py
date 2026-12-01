"""Calibrazione con tolleranza: il baricentro della scena deve stare entro +-phi_max dal fronte."""
import numpy as np, pandas as pd, itertools
from pathlib import Path
from scipy.optimize import brentq
from cal_lib import *
from temperamento import kepler_th, extra, STEP

def lean(df, b=0.0):
    t = kepler_th(df.th, b)
    return np.degrees(np.arctan2(wmean(df, df.r*np.cos(t)), wmean(df, df.r*np.sin(t))))
def tolerance(df, phi_max=30.0):
    """b piu' piccolo in modulo tale che |lean| <= phi_max. b = 0 se la scena e' gia' dentro."""
    l0 = lean(df)
    if abs(l0) <= phi_max: b = 0.0
    else:
        tgt = np.sign(l0)*phi_max; hi = np.sign(-l0)*.99
        f = lambda b: lean(df, b)-tgt
        b = brentq(f, 0, hi) if f(0)*f(hi) < 0 else hi
    t = kepler_th(df.th, b)
    return out(df, df.r*np.cos(t), df.r*np.sin(t)), dict(b=b, deg=np.degrees(b), lean0=l0, lean1=lean(df, b))
def pair_dist(raw, c):
    """variazione delle distanze 3D fra oggetti dello stesso accordo"""
    a = []; 
    for _, g in raw.groupby('timestamp_s'):
        for i, j in itertools.combinations(g.index, 2):
            d0 = np.sqrt((raw.x[i]-raw.x[j])**2+(raw.y[i]-raw.y[j])**2+(raw.z[i]-raw.z[j])**2)
            d1 = np.sqrt((c.x[i]-c.x[j])**2+(c.y[i]-c.y[j])**2+(c.z[i]-c.z[j])**2)
            a.append((d0, d1))
    a = np.array(a); return a

if __name__ == '__main__':
    P = Path(__file__).parents[2]/'03_parameter_space_mapping_pipeline'/'outputs'
    raw = load(P/'i3da_final_raw.csv', P/'i3da_final_descriptors.csv')
    print('media y', round(wmean(raw, raw.y), 3), 'direzione baricentro', round(lean(raw), 1))
    bs = np.linspace(0, .98, 50); L = [lean(raw, b) for b in bs]; print('direzione monotona in b:', bool(np.all(np.diff(L) > 0)), 'minimo modulo', round(min(np.abs(L)), 1))
    hdr = 'tolleranza  gradi  media  dir  a_dest acc_dest corrR2 dietro az_med az_max gap_med gap_max forma passo dist_obj_med dist_obj_max'
    print(hdr)
    def row(n, c, deg=0):
        m = metrics(raw, c); e = extra(raw, c); a = pair_dist(raw, c); dd = np.abs(a[:, 1]-a[:, 0])
        print(f'{n:12s} {deg:5.1f} {m["mean_x"]:+.3f} {e["dir_baric"]:+6.1f} {e["dest"]:3d} {e["acc_dest"]:3d}  {e["corr"]:.3f} {m["rear"]}({m["rear_cons"]}) {m["az_med"]:5.1f} {m["az_max"]:5.1f} {m["gap_med"]:5.1f} {m["gap_max"]:5.1f} {m["gap_corr"]:.2f} {m["step"]:.2f} {np.median(dd):.3f} {dd.max():.3f}  x_ord {m["order_viol"]}')
    row('nessuna', raw.copy()); row('paper', slide_compress(raw)[0])
    for ph in [35, 30, 25, 20, 15, 10]:
        c, p = tolerance(raw, ph); row(f'+-{ph}', c, p['deg'])
    print('\ncon tolleranza +-30: altri brani')
    S = Path('/private/tmp/claude-501/-Users-lorenzomarra-Desktop-PHD---VScode/b99e99ad-5709-4d1a-a7b1-551e8d23a5e2/scratchpad/cal')
    for n in ['quartetto_archi_i3da', 'Quartetto_archi', 'quartet', 'quartet2']:
        r = load(S/f'{n}.csv', S/f'{n}_desc.csv').reset_index(drop=True); c, p = tolerance(r)
        print(f'{n:22s} direzione {p["lean0"]:+.1f} -> {p["lean1"]:+.1f}  media x {wmean(r):+.3f} -> {wmean(c):+.3f}  gradi {p["deg"]:+.1f}')
    print('\n12 trasposizioni del quartetto (R1 ricalcolata, R2 e z fissi)')
    d = pd.read_csv(P/'i3da_final_descriptors.csv'); alpha = ['cello', 'viola', 'violin_1', 'violin_2']
    pit = {(r.time_s, o): int(q) for r in d.itertuples() for o, q in zip(alpha, r.pitches.split(','))}
    p0 = np.array([pit[(t, o)] for t, o in zip(raw.timestamp_s, raw.object_id)])
    for k in range(12):
        pc = (p0+k) % 12; t = raw.tension_t.values
        th = (1-t)*np.pi*pc/11+t*2*np.pi*pc/12
        q = raw.copy(); q['x'] = q.s*np.cos(th); q['y'] = q.s*np.sin(th); q['th'] = np.arctan2(np.sin(th), np.cos(th)); q['r'] = q.s
        c, pr = tolerance(q); rear0 = int((q.y < -1e-9).sum()); rear1 = int((c.y < -1e-9).sum())
        print(f'+{k:2d}: direzione {pr["lean0"]:+6.1f} -> {pr["lean1"]:+6.1f}  media x {wmean(q):+.2f} -> {wmean(c):+.2f}  gradi {pr["deg"]:+5.1f}  dietro {rear0}->{rear1}')
    print('\npassi di R1 a t=0 dopo la calibrazione +-30')
    b = tolerance(raw)[1]['b']; th = np.arange(12)*np.pi/11; g = np.degrees(kepler_th(th, b))
    print(np.round(g, 1)); print('passi', np.round(np.diff(g), 1))
