"""Tutti i numeri dei Results, ricalcolati dalle timeline canoniche."""
import numpy as np, pandas as pd
from pathlib import Path
from cal_lib import *
from temperamento import extra
from attrazione import front_share
P = Path(__file__).parents[2]/'03_parameter_space_mapping_pipeline'/'outputs'
raw = load(P/'i3da_final_raw.csv', P/'i3da_final_descriptors.csv')
cal = pd.read_csv(P/'i3da_final_calibrated.csv'); c = raw.copy(); c['x'] = cal.x.values; c['y'] = cal.y.values; c['z'] = cal.z.values
assert (cal.object_id.values == raw.object_id.values).all() and (cal.timestamp_s.values == raw.timestamp_s.values).all()
m = metrics(raw, c); e = extra(raw, c); e0 = extra(raw, raw); m0 = metrics(raw, raw.copy())
s0, md0, p0 = front_share(raw, raw); s1, md1, p1 = front_share(raw, c); cons = raw.tension_t.values < .2
print('entro 30', round(s0*100, 1), round(s1*100, 1), 'mediana', round(md0, 1), round(md1, 1))
print('angolo consonanti', round(p0[cons].mean(), 1), round(p1[cons].mean(), 1), 'tesi', round(p0[~cons].mean(), 1), round(p1[~cons].mean(), 1), 'n tesi', int((~cons).sum()))
print('media x', round(wmean(raw), 3), round(wmean(c), 3), 'baricentro', round(e0['dir_baric'], 1), round(e['dir_baric'], 1))
print('corr R2', round(e0['corr'], 3), round(e['corr'], 3), 'raggio', float(np.abs(np.hypot(c.x, c.y)-raw.r).max()), 'z', float(np.abs(c.z-raw.z).max()))
print('dietro', m0['rear'], m['rear'], m['rear_bars'], 'consonanti', m['rear_cons'], 'ordine violato', m['order_viol'], 'lato cambiato', int((np.sign(raw.x) != np.sign(c.x)).sum()))
print('azimut', round(m['az_med'], 1), round(m['az_max'], 1), 'scarti', round(m['gap_med'], 1), round(m['gap_max'], 1), 'forma', round(m['gap_corr'], 3), 'passo', round(m0['step'], 3), round(m['step'], 3), round(1-m['step']/m0['step'], 3))
a = (90-np.degrees(np.arctan2(c.y.values, c.x.values))+180) % 360-180
a0 = (90-np.degrees(raw.th.values)+180) % 360-180
print('estremi', round(a0.min(), 1), round(a0.max(), 1), 'dopo', round(a.min(), 1), round(a.max(), 1))
for b in (1, 19, 21):
    i = raw.measure.values == b; print(b, list(raw.object_id.values[i]), np.round(a0[i], 1), np.round(a[i], 1), np.round(c.y.values[i], 3))
