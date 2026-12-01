import numpy as np, pandas as pd
from scipy.optimize import brentq

def load(raw, desc):
    df = pd.read_csv(raw); d = pd.read_csv(desc)
    df = df.merge(d[['time_s','tension_t','mean_velocity','pcs']], left_on='timestamp_s', right_on='time_s', how='left')
    assert df.tension_t.notna().all()
    df['s'] = 1 + .3*(.5-df.mean_velocity)
    ts = np.sort(df.timestamp_s.unique()); g = np.diff(ts)
    dur = dict(zip(ts[:-1], g)); dur[ts[-1]] = np.median(g)
    df['w'] = df.timestamp_s.map(dur)
    df['r'] = np.hypot(df.x, df.y); df['th'] = np.arctan2(df.y, df.x)
    return df

def wmean(df, x=None):
    x = df.x if x is None else x
    return float(np.average(x, weights=df.w))

def out(df, x, y):
    o = df.copy(); o['x'] = x; o['y'] = y; return o

def slide_compress(df):
    mu = wmean(df); c = min(1, 1/np.max(np.abs(df.x-mu)))
    return out(df, c*(df.x-mu), df.y), dict(mu=mu, c=c)

def slide_only(df):
    mu = wmean(df); return out(df, df.x-mu, df.y), dict(mu=mu)

def rotation(df):
    f = lambda a: wmean(df, df.r*np.cos(df.th+a))
    a = brentq(f, -np.pi/2, np.pi/2) if f(-np.pi/2)*f(np.pi/2) < 0 else 0
    return out(df, df.r*np.cos(df.th+a), df.r*np.sin(df.th+a)), dict(deg=np.degrees(a))

def mob(th, b):
    c, s = np.cos(th), np.sin(th); den = 1+b*c
    return (c+b)/den, s*np.sqrt(1-b*b)/den

def moebius(df, b=None):
    def f(b):
        c, _ = mob(df.th, b); return wmean(df, df.r*c)
    if b is None: b = brentq(f, -.999, .999)
    c, s = mob(df.th, b)
    return out(df, df.r*c, df.r*s), dict(beta=b, k=np.sqrt((1-b)/(1+b)))

def power(df):
    def warp(th, g):
        a = np.abs(th)/np.pi
        return np.sign(th)*np.pi*a**g
    f = lambda g: wmean(df, df.r*np.cos(warp(df.th, g)))
    g = brentq(f, .2, 8)
    t = warp(df.th, g)
    return out(df, df.r*np.cos(t), df.r*np.sin(t)), dict(gamma=g)

def reproject(df):
    # slide, then push each voice back to its R2 radius; solve shift so the mean is 0
    def go(m):
        x = df.x+m; y = df.y; n = np.hypot(x, y)
        return df.r*x/n, df.r*y/n
    m = brentq(lambda m: wmean(df, go(m)[0]), 0, 3)
    x, y = go(m); return out(df, x, y), dict(shift=m)

def mirror_split(df):
    # one seam: chords from the seam on are mirrored left-right
    ts = np.sort(df.timestamp_s.unique()); best = None
    for t0 in ts[1:]:
        sg = np.where(df.timestamp_s >= t0, -1, 1)
        m = abs(wmean(df, sg*df.x))
        if best is None or m < best[0]: best = (m, t0)
    sg = np.where(df.timestamp_s >= best[1], -1, 1)
    return out(df, sg*df.x, df.y), dict(seam_s=best[1], seam_bar=int(df[df.timestamp_s==best[1]].measure.iloc[0]))

def metrics(raw, c):
    d0 = np.sqrt(raw.x**2+raw.y**2+raw.z**2); d1 = np.sqrt(c.x**2+c.y**2+c.z**2)
    th0 = np.arctan2(raw.y, raw.x); th1 = np.arctan2(c.y, c.x)
    dth = np.degrees(np.abs((th1-th0+np.pi) % (2*np.pi)-np.pi))
    rear = c.y < -1e-9
    # inter-voice gaps inside each chord
    gaps = []
    for _, g in raw.groupby('timestamp_s'):
        idx = g.index.values
        for i in range(len(idx)):
            for j in range(i+1, len(idx)):
                a = (th0[idx[i]]-th0[idx[j]]+np.pi) % (2*np.pi)-np.pi
                b = (th1[idx[i]]-th1[idx[j]]+np.pi) % (2*np.pi)-np.pi
                if abs(a) > 1e-6: gaps.append((abs(a), abs(b)))
    gaps = np.degrees(np.array(gaps))
    # order of voices along x inside every chord
    viol = 0; pairs = 0
    for _, g in raw.groupby('timestamp_s'):
        idx = g.index.values
        for i in range(len(idx)):
            for j in range(i+1, len(idx)):
                if abs(raw.x[idx[i]]-raw.x[idx[j]]) < 1e-9: continue
                pairs += 1
                viol += (raw.x[idx[i]]-raw.x[idx[j]])*(c.x[idx[i]]-c.x[idx[j]]) < 0
    # same pitch class, same side?
    step = []
    for _, g in c.sort_values('timestamp_s').groupby('object_id'):
        step.append(np.sqrt(np.diff(g.x)**2+np.diff(g.y)**2))
    step = np.concatenate(step)
    return dict(
        mean_x=wmean(c), left=int((c.x < 0).sum()),
        corr=float(np.corrcoef(d1, raw.s)[0,1]),
        dmin=float(d1.min()), dmax=float(d1.max()),
        dd_max=float(np.abs(d1-d0).max()),
        rear=int(rear.sum()), rear_cons=int((rear & (raw.tension_t < .2)).sum()),
        rear_peak=int((rear & (raw.tension_t >= .2)).sum()),
        rear_bars=sorted(set(raw.measure[rear])),
        az_med=float(np.median(dth)), az_max=float(dth.max()),
        gap_med=float(np.median(np.abs(gaps[:,0]-gaps[:,1]))), gap_max=float(np.abs(gaps[:,0]-gaps[:,1]).max()),
        gap_corr=float(np.corrcoef(gaps[:,0], gaps[:,1])[0,1]),
        order_viol=int(viol), order_pairs=pairs,
        cube=int(((c.x.abs() > 1)|(c.y.abs() > 1)).sum()),
        step=float(step.mean()), step_max=float(step.max()),
    )
