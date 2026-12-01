"""Calibrazione dopo R1-R3 che limita lo spostamento di ogni voce.
theta' = theta - b*sin(theta): punti fissi a destra e sinistra, spostamento massimo = |b|."""
import numpy as np, pandas as pd
from pathlib import Path
from scipy.optimize import brentq
from cal_lib import *
STEP = np.pi/11

def kepler_th(th, b): return th-b*np.sin(th)
def temper(df, cap=STEP, target=0.0):
    f = lambda b: wmean(df, df.r*np.cos(kepler_th(df.th, b)))-target
    lo, hi = -.99, .99
    b = brentq(f, lo, hi) if f(lo)*f(hi) < 0 else (hi if f(hi) < 0 else lo)
    b0 = b; b = float(np.clip(b, -cap, cap))
    t = kepler_th(df.th, b)
    return out(df, df.r*np.cos(t), df.r*np.sin(t)), dict(b=b, deg=np.degrees(b), needed=np.degrees(b0))

def extra(raw, c):
    hc = lambda q: np.hypot(q.x.clip(-1, 1), q.y.clip(-1, 1))
    el = lambda q: np.degrees(np.arctan2(q.z, np.hypot(q.x, q.y)))
    cen = c.groupby('timestamp_s')[['x', 'y']].mean()
    return dict(corr=float(np.corrcoef(hc(c), raw.s)[0, 1]),
                d_el_med=float(np.median(np.abs(el(c)-el(raw)))), d_el_max=float(np.abs(el(c)-el(raw)).max()),
                dest=int((c.x > 0).sum()), acc_dest=int((cen.x > 0).sum()),
                dir_baric=float(np.degrees(np.arctan2(wmean(c), wmean(c, c.y)))))

if __name__ == '__main__':
    P = Path(__file__).parents[2]/'03_parameter_space_mapping_pipeline'/'outputs'
    raw = load(P/'i3da_final_raw.csv', P/'i3da_final_descriptors.csv')
    print('passo di R1 in gradi', round(np.degrees(STEP), 2))
    print(f'{"":26s} media  a_dest/52 acc_dest/13 baric  corrR2 d_elev  dietro(cons) az_med az_max gap_med gap_max forma ordine  passo  fuori')
    def row(n, c):
        m = metrics(raw, c); e = extra(raw, c)
        print(f'{n:26s} {m["mean_x"]:+.3f} {e["dest"]:5d} {e["acc_dest"]:7d}   {e["dir_baric"]:+6.1f} {e["corr"]:.3f} {e["d_el_med"]:5.1f}/{e["d_el_max"]:4.1f} {m["rear"]:3d}({m["rear_cons"]}) {m["az_med"]:6.1f} {m["az_max"]:5.1f} {m["gap_med"]:6.1f} {m["gap_max"]:6.1f} {m["gap_corr"]:.2f} {m["order_viol"]:3d} {m["step"]:.2f} {m["cube"]:3d}')
    row('nessuna', raw.copy()); row('sposta+comprime', slide_compress(raw)[0]); row('rotazione', rotation(raw)[0]); row('moebius media 0', moebius(raw)[0])
    for lab, cap in [('mezzo passo 8,2', STEP/2), ('un passo 16,4', STEP), ('due passi 32,7', 2*STEP), ('30 gradi', np.radians(30)), ('45 gradi', np.radians(45))]:
        c, p = temper(raw, cap); row('tempera '+lab, c)
    c, p = temper(raw, np.pi); print('b per media zero, gradi:', round(p['needed'], 1)); row('tempera senza limite', c)
    print('\nbaricentro per accordo')
    res = {}
    for n, c in [('nessuna', raw.copy()), ('sposta+comprime', slide_compress(raw)[0]), ('un passo', temper(raw)[0]), ('due passi', temper(raw, 2*STEP)[0])]:
        res[n] = c.groupby('measure').x.mean().round(2)
    print(pd.DataFrame(res).T.to_string())
    print('\ndove vanno le classi di altezza a t=0,108, un passo')
    for pc, n in [(2, 'Re'), (3, 'Mib'), (5, 'Fa'), (6, 'Fa#'), (7, 'Sol'), (9, 'La'), (10, 'Sib')]:
        t = .108; th = (1-t)*np.pi*pc/11+t*2*np.pi*pc/12
        print(n, round(np.degrees(th), 1), '->', round(np.degrees(kepler_th(th, STEP)), 1))
    print('\nordine delle classi di altezza nelle posizioni calibrate: inversioni rispetto a theta originale')
    c = temper(raw)[0]; a0 = np.abs(raw.th.values); a1 = np.abs(np.arctan2(c.y, c.x).values)
    print(int(((a0[:, None] < a0[None, :]) & (a1[:, None] > a1[None, :])).sum()))
    print('\naltri brani')
    S = Path('/private/tmp/claude-501/-Users-lorenzomarra-Desktop-PHD---VScode/b99e99ad-5709-4d1a-a7b1-551e8d23a5e2/scratchpad/cal')
    for n in ['quartetto_archi_i3da', 'Quartetto_archi', 'quartet', 'quartet2']:
        r = load(S/f'{n}.csv', S/f'{n}_desc.csv').reset_index(drop=True); c, p = temper(r); a, _ = slide_compress(r)
        e = extra(r, c); e0 = extra(r, r); ea = extra(r, a); m = metrics(r, c)
        print(f'{n:22s} media {wmean(r):+.3f} -> {wmean(c):+.3f}  gradi {p["deg"]:+.1f} (per lo zero {p["needed"]:+.1f}) corrR2 {e0["corr"]:.2f}->{e["corr"]:.2f} (sposta {ea["corr"]:.2f}) a destra {e0["dest"]}->{e["dest"]} su {len(r)} acc dest {e0["acc_dest"]}->{e["acc_dest"]} forma {m["gap_corr"]:.2f}')
