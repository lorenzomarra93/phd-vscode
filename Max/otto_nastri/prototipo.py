"""Prototipo in Python (numba) di Otto nastri: i due gen~ riga per riga; il fluid.audiotransport~ e' fatto
dallo strumento a riga di comando di FluCoMa (fluid-audiotransport) a blocchi sovrapposti.
    python prototipo.py prove                      # verifiche su campioni sintetici
    python prototipo.py demo A.wav B.wav [s.scl]   # esempio di 40 s in prove/
"""
import sys, os, json, subprocess, tempfile
import numpy as np
import soundfile as sf
from numba import njit

HERE = os.path.dirname(os.path.abspath(__file__))
SR = 48000
CLI = os.path.expanduser("~/Documents/FluCoMa-CLI/bin/fluid-audiotransport")
PRE = ["pos", "scan", "freeze", "disp", "grano", "intens", "forma", "spread", "slop", "vib", "life", "wow", "flutter",
       "freq", "seed", "strike", "livella", "appiatt"]
PRE_D = dict(pos=0.5, scan=0.0, freeze=0.0, disp=0.0, grano=1500.0, intens=2.0, forma=0.6, spread=0.25, slop=0.0,
             vib=0.0, life=0.15, wow=0.2, flutter=0.15, freq=261.626, seed=1.0, strike=0.0, livella=0.7, appiatt=1.0)
POST = ["bright", "spread", "satur", "life", "suona", "attacco", "rilascio", "volume", "larghezza", "seed", "strike"]
POST_D = dict(bright=1.0, spread=0.25, satur=0.2, life=0.15, suona=0.0, attacco=800.0, rilascio=2500.0, volume=0.7,
              larghezza=0.8, seed=1.0, strike=0.0)


@njit(cache=True)
def rd(buf, idx, ln):
    idx = idx % ln
    i0 = int(np.floor(idx)); fr = idx - i0
    i1 = i0 + 1
    if i1 >= ln:
        i1 = 0
    return buf[i0] + (buf[i1] - buf[i0]) * fr


@njit(cache=True)
def cent_loc(f0c, f0n, b, fr):
    n = f0n[b]
    if n < 1:
        return 0.0
    fr = min(max(fr, 0.0), n - 1.0)
    i0 = int(np.floor(fr)); i1 = min(i0 + 1, n - 1); w = fr - i0
    return f0c[b, i0] + (f0c[b, i1] - f0c[b, i0]) * w


@njit(cache=True)
def lettura(P, degt_in, bufs, lens, roots, srs, gns, mps, sr, f0c, f0n, hopf0=256.0):
    n = P.shape[1]
    out = np.zeros((16, n))
    M = 2147483647.0
    rng = np.zeros(8); drift = np.zeros(8); dtar = np.zeros(8); dtim = np.zeros(8)
    jit = np.zeros(8); jtar = np.zeros(8); jtim = np.zeros(8)
    vph = np.zeros(8); vrate = np.zeros(8); wph = np.zeros(8); wrate = np.zeros(8); fph = np.zeros(8); frate = np.zeros(8)
    poff = np.zeros(8); degs = np.zeros(8); gclk = np.zeros(8); glast = -np.ones(8)
    gage = np.zeros(48); gdur = np.zeros(48); gfi = np.zeros(48); gfo = np.zeros(48); gia = np.zeros(48); gib = np.zeros(48)
    gea = np.zeros(48); geb = np.zeros(48)
    poa = np.zeros(8); pob = np.zeros(8); gca = np.ones(8); gcb = np.ones(8)
    lastseed = -1.0; laststrike = 0.0; scanpos = 0.0
    sm_pos, sm_slop, sm_freq = 0.5, 0.0, 261.626
    c30 = 1 - np.exp(-1 / (0.03 * sr)); c150 = 1 - np.exp(-1 / (0.15 * sr))
    cdr = 1 - np.exp(-1 / (0.9 * sr)); cj = 1 - np.exp(-1 / (0.06 * sr)); cl80 = 1 - np.exp(-1 / (0.08 * sr)); cl50 = 1 - np.exp(-1 / (0.05 * sr))
    for t in range(n):
        pos, scan, freeze, disp, grano, intens, forma, spread, slop, vib, life, wow, flutter, freq, seed, strike, livella, appiatt = P[:, t]
        if seed != lastseed:
            for i in range(8):
                x = (np.floor(abs(seed)) * 7919 + (i + 1) * 104729) % (M - 1) + 1
                for w in range(4):
                    x = (x * 16807) % M
                x = (x * 16807) % M; vrate[i] = 4.6 + 1.2 * x / M
                x = (x * 16807) % M; vph[i] = x / M
                x = (x * 16807) % M; wrate[i] = 0.3 + 0.6 * x / M
                x = (x * 16807) % M; wph[i] = x / M
                x = (x * 16807) % M; frate[i] = 6 + 4 * x / M
                x = (x * 16807) % M; fph[i] = x / M
                x = (x * 16807) % M; poff[i] = x / M - 0.5
                x = (x * 16807) % M; gclk[i] = x / M * 0.2 * sr
                glast[i] = -1
                rng[i] = x; dtim[i] = 0; jtim[i] = 0
            lastseed = seed
        po = sm_pos + (pos - sm_pos) * c30; sm_pos = po
        sl = sm_slop + (slop - sm_slop) * c30; sm_slop = sl
        fr0 = sm_freq + (freq - sm_freq) * c30; sm_freq = fr0
        fz = 1.0 if freeze > 0.5 else 0.0
        scp = scanpos
        if fz == 0:
            scp = scanpos + scan * 0.1 / sr; scp = scp - np.floor(scp)
        scanpos = scp
        dsp_ms = disp if fz == 0 else 0.0
        t1 = min(max(sl / 0.6, 0.0), 1.0); amp_dr = 60 * t1 * t1 * (3 - 2 * t1)
        t2 = min(max((sl - 0.45) / 0.55, 0.0), 1.0); q = t2 * t2 * (3 - 2 * t2)
        gdurs = min(max(grano, 100.0), 4000.0) * 0.001 * sr
        ffrac = 0.5 - 0.45 * min(max(forma, 0.0), 1.0)
        fos = max(gdurs * ffrac, 0.005 * sr)
        inten = min(max(intens, 1.0), 4.0)
        passo = max((gdurs - fos) / inten, 0.01 * sr)
        colpo = 0
        if strike != laststrike:
            colpo = 1; laststrike = strike
            for j in range(48):
                ag = gage[j]; du = gdur[j]
                if ag < du:
                    fo2 = min(0.02 * sr, du - ag); gfo[j] = fo2; gdur[j] = ag + fo2
        for i in range(8):
            x = rng[i]
            tm = dtim[i] - 1
            if tm <= 0:
                x = (x * 16807) % M; dtar[i] = 2 * x / M - 1
                x = (x * 16807) % M; tm = sr * (0.4 + 1.6 * x / M)
            dtim[i] = tm
            dv = drift[i] + (dtar[i] - drift[i]) * cdr; drift[i] = dv
            tm = jtim[i] - 1
            if tm <= 0:
                x = (x * 16807) % M; jtar[i] = 2 * x / M - 1
                x = (x * 16807) % M; tm = sr * (0.04 + 0.08 * x / M)
            jtim[i] = tm
            jv = jit[i] + (jtar[i] - jit[i]) * cj; jit[i] = jv
            dg = degs[i] + (degt_in[i] - degs[i]) * c150; degs[i] = dg
            vp = vph[i] + vrate[i] / sr; vp -= np.floor(vp); vph[i] = vp
            wp = wph[i] + wrate[i] / sr; wp -= np.floor(wp); wph[i] = wp
            fp = fph[i] + frate[i] / sr; fp -= np.floor(fp); fph[i] = fp
            cents = ((1 - q) * amp_dr * dv + q * dg + vib * 18 * np.sin(2 * np.pi * vp) + life * 7 * jv
                     + wow * 25 * np.sin(2 * np.pi * wp) + flutter * 6 * np.sin(2 * np.pi * fp))
            f = min(max(fr0 * 2 ** (cents / 1200), 1.0), sr * 0.45)
            gc = gclk[i] - 1
            if colpo > 0:
                gc = 0
            if gc <= 0:
                slot = -1
                for k in range(6):
                    if slot < 0 and gage[i * 6 + k] >= gdur[i * 6 + k]:
                        slot = k
                if slot >= 0:
                    gi = i * 6 + slot
                    x = (x * 16807) % M
                    jt = (2 * x / M - 1) * dsp_ms * 0.001
                    pr = po + spread * poff[i] * 0.5 + scp; pr -= np.floor(pr)
                    la = lens[0]; lb = lens[1]
                    ta = (pr * la + jt * srs[0]) % la
                    tb = (pr * lb + jt * srs[1]) % lb
                    gl = int(glast[i])
                    if colpo == 0 and gl >= 0:
                        if gage[gl] < gdur[gl]:
                            ra0 = gia[gl]; rb0 = gib[gl]
                            cza = cent_loc(f0c, f0n, int(mps[0]), ra0 / hopf0)
                            czb = cent_loc(f0c, f0n, int(mps[1]), rb0 / hopf0)
                            pa = srs[0] / (roots[0] * 2 ** (cza / 1200)); pb = srs[1] / (roots[1] * 2 ** (czb / 1200))
                            da = ta - ra0; da = da - la * np.floor(da / la + 0.5)
                            db = tb - rb0; db = db - lb * np.floor(db / lb + 0.5)
                            ta = (ra0 + pa * np.floor(da / pa + 0.5)) % la
                            tb = (rb0 + pb * np.floor(db / pb + 0.5)) % lb
                            for st2 in range(2):
                                pp = pa if st2 == 0 else pb
                                r0 = ra0 if st2 == 0 else rb0
                                t0 = ta if st2 == 0 else tb
                                bs = bufs[int(mps[st2])]; ln = lens[int(mps[st2])]
                                ll = min(np.floor(pp), 1200.0)
                                half = np.floor(pp * 0.5)
                                best = t0; bestc = -1e6
                                cc = -half
                                while cc <= half:
                                    num = 0.0; en = 0.0
                                    jj = 0.0
                                    while jj < ll:
                                        x1 = bs[int(np.floor((r0 + jj) % ln))]
                                        x2 = bs[int(np.floor((t0 + cc + jj) % ln))]
                                        num += x1 * x2; en += x2 * x2
                                        jj += 2
                                    sc = num / np.sqrt(en + 1e-12)
                                    if sc > bestc:
                                        bestc = sc; best = t0 + cc
                                    cc += 2
                                if st2 == 0:
                                    ta = best % la
                                else:
                                    tb = best % lb
                    gia[gi] = ta; gib[gi] = tb
                    ia0 = 0.0625 / max(gns[0] * gns[0], 1e-6); ib0 = 0.0625 / max(gns[1] * gns[1], 1e-6)
                    if gl >= 0:
                        ia0 = gea[gl]; ib0 = geb[gl]
                    gea[gi] = ia0; geb[gi] = ib0
                    glast[i] = gi
                    gdur[gi] = gdurs; gfo[gi] = fos
                    gfi[gi] = 0.005 * sr if colpo > 0 else fos
                    gage[gi] = 0
                gc = passo
            gclk[i] = gc
            sa = 0.0; sb = 0.0; ws = 0.0; da = 0.0; db = 0.0
            for k in range(6):
                gi = i * 6 + k
                ag = gage[gi]; du = gdur[gi]
                if ag < du:
                    va = rd(bufs[int(mps[0])], gia[gi], lens[int(mps[0])])
                    vb = rd(bufs[int(mps[1])], gib[gi], lens[int(mps[1])])
                    ui = min(max(ag / max(gfi[gi], 1.0), 0.0), 1.0)
                    uo = min(max((du - ag) / max(gfo[gi], 1.0), 0.0), 1.0)
                    wi = np.sin(np.pi / 2 * ui); wo = np.sin(np.pi / 2 * uo)
                    wg = wi * wi * wo * wo
                    gea[gi] += (va * va - gea[gi]) * cl80; geb[gi] += (vb * vb - geb[gi]) * cl80
                    la_g = min(max(0.25 / max(gns[0], 1e-6) / np.sqrt(max(gea[gi], 1e-10)), 0.25), 4.0)
                    lb_g = min(max(0.25 / max(gns[1], 1e-6) / np.sqrt(max(geb[gi], 1e-10)), 0.25), 4.0)
                    ka = 1 + (la_g - 1) * livella; kb = 1 + (lb_g - 1) * livella
                    sa += wg * va * ka; sb += wg * vb * kb; ws += wg
                    da += wg * np.sqrt(gea[gi]) * ka; db += wg * np.sqrt(geb[gi]) * kb
                    cla = cent_loc(f0c, f0n, int(mps[0]), gia[gi] / hopf0)
                    clb = cent_loc(f0c, f0n, int(mps[1]), gib[gi] / hopf0)
                    gia[gi] = (gia[gi] + f / (roots[0] * 2 ** (cla * appiatt / 1200)) * srs[0] / sr) % lens[0]
                    gib[gi] = (gib[gi] + f / (roots[1] * 2 ** (clb * appiatt / 1200)) * srs[1] / sr) % lens[1]
                    gage[gi] = ag + 1
            nrm = 1 / max(ws, 0.25)
            ya = sa * nrm; yb = sb * nrm
            poa[i] += (ya * ya - poa[i]) * cl50; pob[i] += (yb * yb - pob[i]) * cl50
            ca = 1.0; cb = 1.0
            if ws > 0.05 and poa[i] > 1e-10:
                ca = min(max(da * nrm / np.sqrt(poa[i]), 0.5), 2.0)
            if ws > 0.05 and pob[i] > 1e-10:
                cb = min(max(db * nrm / np.sqrt(pob[i]), 0.5), 2.0)
            gca[i] += (1 + (ca - 1) * livella - gca[i]) * cl50; gcb[i] += (1 + (cb - 1) * livella - gcb[i]) * cl50
            out[i, t] = ya * gca[i] * gns[0]
            out[8 + i, t] = yb * gcb[i] * gns[1]
            rng[i] = x
    return out


@njit(cache=True)
def uscita(X, XA, XB, MV, P, sr, comp=1.0):
    n = X.shape[1]
    out = np.zeros((10, n))
    M = 2147483647.0
    rng = np.zeros(8); boff = np.zeros(8); eoff = np.zeros(8); flut = np.zeros(8); ftar = np.zeros(8); ftim = np.zeros(8)
    s1 = np.zeros(8); s2 = np.zeros(8); envv = np.zeros(8); colpo = np.zeros(8)
    ea = np.zeros(8); eb = np.zeros(8); eo = np.zeros(8); gk = np.ones(8)
    lastseed = -1.0; laststrike = 0.0; acc = 0.0
    sm_bright, sm_sat, sm_vol, sm_wid = 1.0, 0.2, 0.7, 0.8
    c30 = 1 - np.exp(-1 / (0.03 * sr)); cf = 1 - np.exp(-1 / (0.3 * sr)); cacc = np.exp(-1 / (0.25 * sr))
    ce3 = 1 - np.exp(-1 / (0.3 * sr)); cg = 1 - np.exp(-1 / (0.2 * sr))
    for t in range(n):
        bright, spread, satur, life, suona, attacco, rilascio, volume, larghezza, seed, strike = P[:, t]
        if seed != lastseed:
            for i in range(8):
                x = (np.floor(abs(seed)) * 6151 + (i + 1) * 92821) % (M - 1) + 1
                for w in range(4):
                    x = (x * 16807) % M
                x = (x * 16807) % M; boff[i] = x / M - 0.5
                x = (x * 16807) % M; eoff[i] = 0.6 + 0.8 * x / M
                rng[i] = x; ftim[i] = 0; gk[i] = 1.0
            lastseed = seed
        ac = acc * cacc
        if strike != laststrike:
            laststrike = strike; ac = 0.6
            for i in range(8):
                colpo[i] = 1
        acc = ac
        br = sm_bright + (bright - sm_bright) * c30; sm_bright = br
        st = sm_sat + (satur - sm_sat) * c30; sm_sat = st
        vo = sm_vol + (volume - sm_vol) * c30; sm_vol = vo
        lw = sm_wid + (larghezza - sm_wid) * c30; sm_wid = lw
        cr = 1 - np.exp(-4 / (max(rilascio, 1.0) * 0.001 * sr))
        c5 = 1 - np.exp(-4 / (0.005 * sr))
        drive = 1 + 9 * st * st
        dl = 0.0; dr = 0.0
        for i in range(8):
            x = rng[i]
            xin = X[i, t]; xa = XA[i, t]; xb = XB[i, t]
            ea[i] += (xa * xa - ea[i]) * ce3; eb[i] += (xb * xb - eb[i]) * ce3; eo[i] += (xin * xin - eo[i]) * ce3
            mi = min(max(MV[i, t], 0.0), 1.0)
            gt = 1.0
            if comp > 0.5 and ea[i] > 1e-7 and eb[i] > 1e-7 and eo[i] > 1e-7:
                atteso = np.sqrt(ea[i]) ** (1 - mi) * np.sqrt(eb[i]) ** mi
                gt = min(max(atteso / np.sqrt(eo[i]), 0.5), 4.0)
            gk[i] += (gt - gk[i]) * cg
            xin = xin * gk[i]
            tm = ftim[i] - 1
            if tm <= 0:
                x = (x * 16807) % M; ftar[i] = 2 * x / M - 1
                x = (x * 16807) % M; tm = sr * (0.2 + 0.6 * x / M)
            ftim[i] = tm
            fv = flut[i] + (ftar[i] - flut[i]) * cf; flut[i] = fv
            fc = min(max(200 * 100 ** min(max(br + 0.3 * spread * boff[i], 0.0), 1.0), 20.0), sr * 0.45)
            g = np.tan(np.pi * fc / sr)
            a1 = 1 / (1 + g * (g + 1.2)); a2 = g * a1; a3 = g * a2
            ic1 = s1[i]; ic2 = s2[i]
            v3 = xin - ic2; v1 = a1 * ic1 + a2 * v3; v2 = ic2 + a2 * ic1 + a3 * v3
            s1[i] = 2 * v1 - ic1; s2[i] = 2 * v2 - ic2
            y = xin if br > 0.995 else v2
            ys = np.tanh(drive * y) / np.tanh(drive * 0.3) * 0.3
            y = y + (ys - y) * st
            ev = envv[i]; cp = colpo[i]
            target = max(suona, cp)
            ce = cr
            if target > ev:
                ce = c5 if cp > 0 else 1 - np.exp(-4 / (max(attacco * eoff[i], 1.0) * 0.001 * sr))
            ev = ev + (target - ev) * ce
            if cp > 0 and ev > 0.98:
                colpo[i] = 0
            envv[i] = ev
            yo = y * ev * (1 + ac) * 10 ** (life * 2.5 * fv / 20) * vo
            out[i, t] = yo
            th = 0.785398 + lw * (i / 7 - 0.5) * 1.570796
            dl += yo * np.cos(th); dr += yo * np.sin(th)
            rng[i] = x
        out[8, t] = dl * 0.35; out[9, t] = dr * 0.35
    return out


def params(names, defaults, n, **kw):
    P = np.zeros((len(names), n))
    for j, nm in enumerate(names):
        v = kw.get(nm, defaults[nm])
        P[j] = v(np.arange(n) / SR) if callable(v) else v
    return P


def carica(files):
    """Campioni (canale 1) con nota e guadagno stimati dallo stesso otto_nastri.js."""
    bufs, info = [], []
    for k, f in enumerate(files):
        x, sr = sf.read(f)
        x0 = x[:, 0] if x.ndim > 1 else x
        S = os.path.join(HERE, "prove", "_nota.js")
        js = ("function outlet(){};function post(){};function arrayfromargs(a){return Array.prototype.slice.call(a);}"
              "function Task(){this.schedule=function(){};}"
              f"var D={json.dumps([round(v, 6) for v in x0.tolist()])};var SR={sr};"
              "function Buffer(){this.framecount=function(){return D.length;};this.length=function(){return D.length/SR*1000;};"
              "this.peek=function(c,s,n){return D.slice(s,s+n);};}"
              + open(os.path.join(HERE, "otto_nastri.js")).read()
              + "\ncarica('A','x');caricato('A');JSON.stringify([camp.A.root, camp.A.gain]);")
        open(S, "w").write(js)
        root, gain = json.loads(subprocess.run(["osascript", "-l", "JavaScript", S], capture_output=True, text=True).stdout)
        bufs.append(x0.astype(np.float64)); info.append((float(len(x0)), root, float(sr), gain))
    L = int(max(i[0] for i in info))
    B = np.zeros((2, L))
    for k in range(2):
        B[k, :len(bufs[k])] = bufs[k]
    lens, roots, srs, gns = (np.array([i[j] for i in info]) for j in range(4))
    global F0C, F0N
    tr = [traccia_cent(bufs[k], roots[k]) for k in range(2)]
    F0N = np.array([len(c) for c in tr])
    F0C = np.zeros((2, max(F0N)))
    for k in range(2):
        F0C[k, :F0N[k]] = tr[k]
    return B, lens, roots, srs, gns


F0C, F0N = np.zeros((2, 1)), np.zeros(2, dtype=np.int64)
PITCH = os.path.expanduser("~/Documents/FluCoMa-CLI/bin/fluid-pitch")


def pulisci(hz, conf, root):
    """Copia di pulisci() in otto_nastri.js."""
    n = len(hz)
    v = np.where(hz > 0, 1200 * np.log2(np.maximum(hz, 1e-9) / root), 9999.0)
    ok = (conf >= 0.5) & (np.abs(v) < 600)
    if not ok.any():
        return np.zeros(n)
    idx = np.arange(n)
    c = np.interp(idx, idx[ok], v[ok])
    m = np.array([np.sort(c[max(0, i - 2):min(n, i + 3)])[len(c[max(0, i - 2):min(n, i + 3)]) // 2] for i in range(n)])
    return m


def traccia_cent(x, root):
    with tempfile.TemporaryDirectory() as td:
        fi, fo = os.path.join(td, "x.wav"), os.path.join(td, "f.wav")
        sf.write(fi, x, SR, subtype="FLOAT")
        subprocess.run([PITCH, "-source", fi, "-features", fo, "-fftsettings", "4096", "256", "4096", "4096", "-algorithm", "2", "-minfreq", "40", "-maxfreq", "2000"],
                       check=True, capture_output=True)
        F = sf.read(fo)[0]
    return pulisci(F[:, 0], F[:, 1], root)


def gradi_js(scl=None, amb=2.0):
    S = os.path.join(HERE, "prove", "_gradi.js")
    txt = open(scl, encoding="latin-1").read() if scl else ""
    leggi = 'readscl("x");' if scl else ""
    js = ("function outlet(){};function post(){};function arrayfromargs(a){return Array.prototype.slice.call(a);}"
          "function Task(){this.schedule=function(){};}"
          "var T=" + json.dumps(txt) + ";function File(){this.isopen=true;this.l=T.split(String.fromCharCode(10));"
          "this.i=0;this.position=0;this.eof=this.l.length;}"
          "File.prototype.readline=function(){this.position++;return this.l[this.i++];};File.prototype.close=function(){};"
          + open(os.path.join(HERE, "otto_nastri.js")).read()
          + "\nloadbang();" + leggi + "ambito(" + str(amb) + ");JSON.stringify([scale.name, gradi]);")
    open(S, "w").write(js)
    name, g = json.loads(subprocess.run(["osascript", "-l", "JavaScript", S], capture_output=True, text=True).stdout)
    return name, np.array(g)


def trasporto(a, b, interp, fft=(2048, 256, 4096, 4096), blocco=1.0):
    """fluid-audiotransport a blocchi di `blocco` s sovrapposti al 50 % (Hann), interpolazione al centro del blocco."""
    n = len(a); B = int(blocco * SR); H = B // 2
    win = np.hanning(B); out = np.zeros(n + B); norm = np.zeros(n + B)
    with tempfile.TemporaryDirectory() as td:
        fa, fb, fo = (os.path.join(td, x) for x in ("a.wav", "b.wav", "o.wav"))
        for s0 in range(0, n, H):
            sa = np.zeros(B); sb = np.zeros(B)
            seg = slice(s0, min(s0 + B, n))
            sa[:seg.stop - s0] = a[seg]; sb[:seg.stop - s0] = b[seg]
            v = float(np.clip(interp(min(s0 + H, n - 1) / SR), 0, 1))
            sf.write(fa, sa, SR, subtype="FLOAT"); sf.write(fb, sb, SR, subtype="FLOAT")
            subprocess.run([CLI, "-sourcea", fa, "-sourceb", fb, "-destination", fo, "-interpolation", f"{v:.4f}",
                            "-fftsettings", *map(str, fft)], check=True, capture_output=True)
            y = sf.read(fo)[0]
            y = y[:, 0] if y.ndim > 1 else y
            y = np.pad(y, (0, max(0, B - len(y))))[:B]
            out[s0:s0 + B] += y * win; norm[s0:s0 + B] += win
    return out[:n] / np.maximum(norm[:n], 1e-3)


def trasporto_continuo(a, b, mtraj, fft=(2048, 512, 4096, 4096), passi=10):
    """fluid-audiotransport sull'intera durata a passi+1 valori fissi di interpolazione; l'uscita passa con
    continuita' fra i due valori vicini al morph del momento (niente blocchi, niente giunture)."""
    n = len(a)
    mt = np.clip(mtraj, 0, 1) * passi
    k0, k1 = int(np.floor(mt.min())), int(min(np.ceil(mt.max()), passi))
    R = {}
    with tempfile.TemporaryDirectory() as td:
        fa, fb, fo = (os.path.join(td, x) for x in ("a.wav", "b.wav", "o.wav"))
        sf.write(fa, a, SR, subtype="FLOAT"); sf.write(fb, b, SR, subtype="FLOAT")
        for k in range(k0, k1 + 1):
            subprocess.run([CLI, "-sourcea", fa, "-sourceb", fb, "-destination", fo, "-interpolation", f"{k / passi:.4f}",
                            "-fftsettings", *map(str, fft)], check=True, capture_output=True)
            y = sf.read(fo)[0]
            y = y[:, 0] if y.ndim > 1 else y
            R[k] = np.pad(y, (0, max(0, n - len(y))))[:n]
    k = np.clip(np.floor(mt).astype(int), k0, max(k0, k1 - 1))
    w = np.clip(mt - k, 0, 1)
    out = np.zeros(n)
    for kk in range(k0, max(k0, k1 - 1) + 1):
        sel = k == kk
        nxt = R.get(kk + 1, R[kk])
        out[sel] = R[kk][sel] * (1 - w[sel]) + nxt[sel] * w[sel]
    return out


def prove():
    os.makedirs(os.path.join(HERE, "prove"), exist_ok=True)
    t = np.arange(SR * 3) / SR
    fa, fb = os.path.join(HERE, "prove", "_sega220.wav"), os.path.join(HERE, "prove", "_sin330.wav")
    sf.write(fa, 0.3 * (2 * ((220 * t) % 1) - 1), SR)
    sf.write(fb, 0.2 * np.sin(2 * np.pi * 330 * t), SR)
    B, lens, roots, srs, gns = carica([fa, fb])
    print("sintetici: note stimate", np.round(roots, 3), "Hz (vere 220 e 330); guadagni", np.round(20 * np.log10(gns), 1), "dB")
    ok = True
    still = dict(vib=0.0, life=0.0, wow=0.0, flutter=0.0, spread=0.0, freq=110.0)
    X = lettura(params(PRE, PRE_D, SR * 6, **still), np.zeros(8), B, lens, roots, srs, gns, np.arange(2), SR, F0C, F0N)
    print("1) varispeed: altezza dei flussi A e B (attesa 110 Hz), misurata dentro un grano di 1,5 s")
    for k, nm in [(0, "A"), (8, "B")]:
        y = X[k, 2 * SR:2 * SR + SR // 2]
        Nf = 1 << 21
        S = np.abs(np.fft.rfft(y * np.hanning(len(y)), Nf)); f = np.fft.rfftfreq(Nf, 1 / SR)
        bd = (f > 90) & (f < 130); pk = f[bd][np.argmax(S[bd])]
        c = 1200 * np.log2(pk / 110)
        print(f"   flusso {nm}: {pk:.3f} Hz ({c:+.2f} cent)")
        ok = ok and abs(c) < 2
    print("2) continuita' (sinusoide come sorgente): oscillazione del livello del flusso B, finestre di 20 ms")
    for inten, forma in [(1, 0.6), (2, 0.6), (2, 1.0), (4, 0.0)]:
        X = lettura(params(PRE, PRE_D, SR * 8, intens=float(inten), forma=forma, **still), np.zeros(8), B, lens, roots,
                    srs, gns, np.arange(2), SR, F0C, F0N)
        y = X[8, 2 * SR:]
        r = np.sqrt(np.convolve(y ** 2, np.ones(960) / 960, "valid"))[::480]
        db = 20 * np.log10(r + 1e-9)
        print(f"   intensita' {inten}, forma {forma}: livello {db.mean():5.1f} dB, oscillazione {db.max() - db.min():4.1f} dB")
        ok = ok and (db.max() - db.min()) < 6
    print("3) Strike: i grani si chiudono in 20 ms e ripartono con attacco di 5 ms; inviluppo d'uscita")
    sk = lambda tt: (tt > 3.0).astype(float)
    X = lettura(params(PRE, PRE_D, SR * 5, strike=sk, **still), np.zeros(8), B, lens, roots, srs, gns, np.arange(2), SR, F0C, F0N)
    Y = uscita(X[:8], X[:8], X[8:], np.zeros((8, X.shape[1])), params(POST, POST_D, SR * 5, strike=sk, suona=0.0, rilascio=600.0), SR)
    e = np.abs(Y[0]); i3 = 3 * SR
    pre = e[i3 - SR // 2:i3].max()
    tpk = np.argmax(e[i3:i3 + SR // 2]) / SR * 1000
    print(f"   prima dello Strike (Suona spento): picco {pre:.3f}; dopo: picco {e[i3:i3 + SR // 2].max():.3f} a {tpk:.0f} ms;"
          f" dopo 1,5 s: {e[i3 + int(1.5 * SR):i3 + 2 * SR].max():.3f}")
    ok = ok and pre < 1e-3 and e[i3:i3 + SR // 2].max() > 0.05
    print("4) saturazione al massimo e tutti i controlli alti: picchi e valori non numerici")
    X = lettura(params(PRE, PRE_D, SR * 4, intens=4.0, disp=2000.0, life=1.0, wow=1.0, flutter=1.0, vib=1.0, slop=0.5,
                       spread=1.0, scan=1.0), np.zeros(8), B, lens, roots, srs, gns, np.arange(2), SR, F0C, F0N)
    Y = uscita(X[:8], X[:8], X[8:], np.zeros((8, X.shape[1])), params(POST, POST_D, SR * 4, satur=1.0, suona=1.0, attacco=10.0, volume=1.0, life=1.0), SR)
    print(f"   picchi voci {np.round(np.abs(Y[:8]).max(axis=1), 2)}  mix {np.round(np.abs(Y[8:]).max(axis=1), 2)}"
          f"  NaN: {np.isnan(Y).any() or np.isnan(X).any()}")
    ok = ok and not (np.isnan(Y).any() or np.isnan(X).any())
    print("5) fluid-audiotransport (riga di comando) su un blocco: A=110 Hz dente di sega, B=110 Hz sinusoide, interpolazione 0,5")
    a = X[0, :SR]; b = X[8, :SR]
    y = trasporto(a, b, lambda tt: 0.5)
    print(f"   uscita: livello {20 * np.log10(np.sqrt((y ** 2).mean()) + 1e-9):.1f} dB (A {20 * np.log10(np.sqrt((a ** 2).mean())):.1f}, "
          f"B {20 * np.log10(np.sqrt((b ** 2).mean())):.1f})")
    print("6) compensazione del livello del trasporto (cello -> flauto), scarto dalla linea A-B in dB")
    D = "/Users/lorenzomarra/Desktop/ICST Pipeline/Audio exemples/"
    if os.path.exists(D + "cello.wav"):
        B2, l2, r2, s2_, g2 = carica([D + "cello.wav", D + "flute.wav"])
        X2 = lettura(params(PRE, PRE_D, SR * 4, **dict(still, freq=float(r2[0]))), np.zeros(8), B2, l2, r2, s2_, g2, np.arange(2), SR, F0C, F0N)
        a, b = X2[0, SR:], X2[8, SR:]
        ra, rb = [20 * np.log10(np.sqrt((v ** 2).mean())) for v in (a, b)]
        riga_s, riga_c = [], []
        for m in [0.25, 0.5, 0.75, 0.95]:
            y = trasporto(a, b, lambda tt, m=m: m)
            Pq = params(POST, POST_D, len(y), suona=1.0, attacco=1.0, life=0.0, satur=0.0, volume=1.0)
            Z = np.zeros((8, len(y))); Z[0] = y; ZA = np.zeros_like(Z); ZA[0] = a; ZB = np.zeros_like(Z); ZB[0] = b
            MV = np.full((8, len(y)), m)
            att = ra + (rb - ra) * m
            for c, riga in [(0.0, riga_s), (1.0, riga_c)]:
                Yc = uscita(Z, ZA, ZB, MV, Pq, SR, comp=c)[0, SR:]
                riga.append(20 * np.log10(np.sqrt((Yc ** 2).mean())) - att)
        print("   m 0,25 / 0,5 / 0,75 / 0,95   senza:", " ".join(f"{v:+.1f}" for v in riga_s), "  con:", " ".join(f"{v:+.1f}" for v in riga_c))
        ok = ok and max(abs(v) for v in riga_c) < 1.5
    print("VERIFICHE:", "tutte superate" if ok else "QUALCOSA NON TORNA")


def demo(files, scl=None):
    os.makedirs(os.path.join(HERE, "prove"), exist_ok=True)
    B, lens, roots, srs, gns = carica(files)
    name, g = gradi_js(scl, 2.0)
    dur = 40
    ramp = lambda a, b, t0, t1: (lambda t: a + (b - a) * np.clip((t - t0) / (t1 - t0), 0, 1))
    strike = lambda t: (t > 20.0).astype(float)
    X = lettura(params(PRE, PRE_D, SR * dur, freq=float(roots[0]), slop=ramp(0.0, 1.0, 4, 30), spread=0.35, grano=1800.0,
                       intens=2.0, forma=0.6, scan=0.03, wow=0.25, flutter=0.15, life=0.15, strike=strike),
                g, B, lens, roots, srs, gns, np.arange(2), SR, F0C, F0N)
    rs = np.random.default_rng(2)
    scarti = rs.uniform(-0.5, 0.5, 8) * 0.35
    V = np.zeros((8, X.shape[1]))
    tt = np.arange(X.shape[1]) / SR
    for i in range(8):
        V[i] = trasporto_continuo(X[i], X[8 + i], ramp(0.0, 1.0, 6, 26)(tt) + scarti[i])
        print(f"   voce {i + 1}: trasporto fatto", flush=True)
    MV = np.array([np.clip(ramp(0.0, 1.0, 6, 26)(np.arange(X.shape[1]) / SR) + scarti[i], 0, 1) for i in range(8)])
    Y = uscita(V, X[:8], X[8:], MV, params(POST, POST_D, SR * dur, suona=lambda t: (t < 33).astype(float), attacco=2500.0,
                                            rilascio=5000.0, satur=0.25, spread=0.35, strike=strike), SR)
    base = os.path.join(HERE, "prove", "demo_otto_nastri")
    sf.write(base + "_voci.wav", Y[:8].T.astype(np.float32), SR, subtype="FLOAT")
    sf.write(base + "_mix.wav", Y[8:].T.astype(np.float32), SR, subtype="FLOAT")
    print(f"campioni {[os.path.basename(f) for f in files]}, note {np.round(roots, 1)} Hz; scala {name}")
    print(f"scritto {base}_voci.wav e _mix.wav ({dur} s): Morph A -> B fra 6 e 26 s, Slop 0 -> 1 fra 4 e 30 s, Strike a 20 s")
    print("picchi:", np.round(np.abs(Y).max(axis=1), 2))


if __name__ == "__main__":
    if sys.argv[1] == "prove":
        prove()
    else:
        files = [a for a in sys.argv[2:] if not a.endswith(".scl")]
        scl = [a for a in sys.argv[2:] if a.endswith(".scl")]
        demo(files, scl[0] if scl else None)
