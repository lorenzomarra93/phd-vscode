"""Prototipo in Python (numba) di otto_grani.genexpr, riga per riga, per verificare il motore
granulare fuori da Max e rendere un esempio. Uso:
    python prototipo.py prove A.wav [B.wav]        # verifiche (altezza, Slop, Morph, livelli)
    python prototipo.py demo A.wav B.wav [scala.scl]  # esempio di 40 s in prove/
"""
import sys, os, json, subprocess
import numpy as np
import soundfile as sf
from numba import njit

HERE = os.path.dirname(os.path.abspath(__file__))
SR = 48000
NAMES = ["morph", "spread", "bright", "pos", "scan", "disp", "grano", "dens", "irr", "slop", "vib", "life",
         "freq", "suona", "attacco", "rilascio", "volume", "larghezza", "seed"]
DEFAULT = dict(morph=0.0, spread=0.25, bright=1.0, pos=0.5, scan=0.0, disp=50.0, grano=120.0, dens=3.0, irr=0.3,
               slop=0.0, vib=0.2, life=0.3, freq=261.626, suona=0.0, attacco=800.0, rilascio=2500.0, volume=0.6,
               larghezza=0.8, seed=1.0)


@njit(cache=True)
def rd(buf, idx, ln):
    idx = idx % ln
    i0 = int(np.floor(idx)); fr = idx - i0
    i1 = i0 + 1
    if i1 >= ln:
        i1 = 0
    return buf[i0] + (buf[i1] - buf[i0]) * fr


@njit(cache=True)
def render(P, degt_in, bufs, lens_in, roots, srs_in, gains, mp, ns, sr):
    n = P.shape[1]
    out = np.zeros((10, n))
    M = 2147483647.0
    rng = np.zeros(8); drift = np.zeros(8); dtar = np.zeros(8); dtim = np.zeros(8)
    jit = np.zeros(8); jtar = np.zeros(8); jtim = np.zeros(8)
    flut = np.zeros(8); ftar = np.zeros(8); ftim = np.zeros(8)
    vph = np.zeros(8); vrate = np.zeros(8); toff = np.zeros(8); poff = np.zeros(8); eoff = np.zeros(8)
    s1 = np.zeros(8); s2 = np.zeros(8); envv = np.zeros(8); degs = np.zeros(8); gclk = np.zeros(8)
    gage = np.zeros(48); gdur = np.zeros(48); gia = np.zeros(48); gib = np.zeros(48)
    gsa = np.zeros(48); gsb = np.zeros(48); gwb = np.zeros(48)
    lastseed = -1.0; scanpos = 0.0
    sm_morph, sm_spread, sm_bright, sm_pos = 0.0, 0.25, 1.0, 0.5
    sm_slop, sm_freq, sm_vol, sm_wid = 0.0, 261.626, 0.6, 0.8
    c30 = 1 - np.exp(-1 / (0.03 * sr)); c150 = 1 - np.exp(-1 / (0.15 * sr))
    cdr = 1 - np.exp(-1 / (0.9 * sr)); cj = 1 - np.exp(-1 / (0.06 * sr)); cf = 1 - np.exp(-1 / (0.3 * sr))
    for t in range(n):
        (morph, spread, bright, pos, scan, disp, grano, dens, irr, slop, vib, life, freq, suona, attacco,
         rilascio, volume, larghezza, seed) = P[:, t]
        if seed != lastseed:
            for i in range(8):
                x = (np.floor(abs(seed)) * 7919 + (i + 1) * 104729) % (M - 1) + 1
                for w in range(4):
                    x = (x * 16807) % M
                x = (x * 16807) % M; vrate[i] = 4.6 + 1.2 * x / M
                x = (x * 16807) % M; toff[i] = x / M - 0.5
                x = (x * 16807) % M; poff[i] = x / M - 0.5
                x = (x * 16807) % M; eoff[i] = 0.6 + 0.8 * x / M
                x = (x * 16807) % M; vph[i] = x / M
                x = (x * 16807) % M; gclk[i] = x / M * 0.05 * sr
                rng[i] = x; dtim[i] = 0; jtim[i] = 0; ftim[i] = 0
            lastseed = seed
        mo = sm_morph + (morph - sm_morph) * c30; sm_morph = mo
        sp = sm_spread + (spread - sm_spread) * c30; sm_spread = sp
        br = sm_bright + (bright - sm_bright) * c30; sm_bright = br
        po = sm_pos + (pos - sm_pos) * c30; sm_pos = po
        sl = sm_slop + (slop - sm_slop) * c30; sm_slop = sl
        fr0 = sm_freq + (freq - sm_freq) * c30; sm_freq = fr0
        vo = sm_vol + (volume - sm_vol) * c30; sm_vol = vo
        lw = sm_wid + (larghezza - sm_wid) * c30; sm_wid = lw
        scp = scanpos + scan * 0.1 / sr; scp = scp - np.floor(scp); scanpos = scp
        t1 = min(max(sl / 0.6, 0.0), 1.0); amp_dr = 60 * t1 * t1 * (3 - 2 * t1)
        t2 = min(max((sl - 0.45) / 0.55, 0.0), 1.0); q = t2 * t2 * (3 - 2 * t2)
        cr = 1 - np.exp(-4 / (max(rilascio, 1.0) * 0.001 * sr))
        gdurs = max(grano * 0.001 * sr, 16.0)
        gnorm = 1 / np.sqrt(max(dens, 1.0))
        dl = 0.0; dr = 0.0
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
            tm = ftim[i] - 1
            if tm <= 0:
                x = (x * 16807) % M; ftar[i] = 2 * x / M - 1
                x = (x * 16807) % M; tm = sr * (0.2 + 0.6 * x / M)
            ftim[i] = tm
            fv = flut[i] + (ftar[i] - flut[i]) * cf; flut[i] = fv
            dg = degs[i] + (degt_in[i] - degs[i]) * c150; degs[i] = dg
            vp = vph[i] + vrate[i] / sr; vp = vp - np.floor(vp); vph[i] = vp
            cents = (1 - q) * amp_dr * dv + q * dg + vib * 18 * np.sin(2 * np.pi * vp) + life * 7 * jv
            f = min(max(fr0 * 2 ** (cents / 1200), 1.0), sr * 0.45)
            gc = gclk[i] - 1
            if gc <= 0:
                if ns >= 1:
                    slot = -1
                    for k in range(6):
                        if slot < 0 and gage[i * 6 + k] >= gdur[i * 6 + k]:
                            slot = k
                    if slot >= 0:
                        gi = i * 6 + slot
                        m = min(max(mo + sp * toff[i], 0.0), 1.0)
                        ia = 0; wb = 0.0
                        if ns >= 2:
                            xx = m * (ns - 1); ia = int(min(np.floor(xx), ns - 2)); wb = xx - ia
                        sa = mp[ia]; sb = sa
                        if ns >= 2:
                            sb = mp[ia + 1]
                        x = (x * 16807) % M
                        jt = (2 * x / M - 1) * disp * 0.001
                        pr = po + sp * poff[i] * 0.5 + scp; pr = pr - np.floor(pr)
                        la = lens_in[sa]; lb = lens_in[sb]
                        gia[gi] = (pr * la + jt * srs_in[sa]) % la
                        gib[gi] = (pr * lb + jt * srs_in[sb]) % lb
                        gsa[gi] = sa; gsb[gi] = sb; gwb[gi] = wb; gdur[gi] = gdurs; gage[gi] = 0
                x = (x * 16807) % M
                gc = gdurs / max(dens, 1.0) * (1 + irr * 0.9 * (2 * x / M - 1))
            gclk[i] = gc
            acc = 0.0
            for k in range(6):
                gi = i * 6 + k
                ag = gage[gi]; du = gdur[gi]
                if ag < du:
                    sa = int(gsa[gi]); sb = int(gsb[gi]); wb = gwb[gi]
                    va = rd(bufs[sa], gia[gi], lens_in[sa]) * gains[sa]
                    vb = va
                    if wb > 0.0001:
                        vb = rd(bufs[sb], gib[gi], lens_in[sb]) * gains[sb]
                    win = 0.5 - 0.5 * np.cos(2 * np.pi * ag / du)
                    acc += win * (va + (vb - va) * wb)
                    gia[gi] = (gia[gi] + f / roots[sa] * srs_in[sa] / sr) % lens_in[sa]
                    gib[gi] = (gib[gi] + f / roots[sb] * srs_in[sb] / sr) % lens_in[sb]
                    gage[gi] = ag + 1
            src = acc * gnorm
            fc = min(max(f * 2 ** (1 + 6.5 * br + 1.5 * sp * toff[i]), 20.0), sr * 0.45)
            g = np.tan(np.pi * fc / sr)
            a1 = 1 / (1 + g * (g + 1.2)); a2 = g * a1; a3 = g * a2
            ic1 = s1[i]; ic2 = s2[i]
            v3 = src - ic2; v1 = a1 * ic1 + a2 * v3; v2 = ic2 + a2 * ic1 + a3 * v3
            s1[i] = 2 * v1 - ic1; s2[i] = 2 * v2 - ic2
            ev = envv[i]; ce = cr
            if suona > ev:
                ce = 1 - np.exp(-4 / (max(attacco * eoff[i], 1.0) * 0.001 * sr))
            ev = ev + (suona - ev) * ce; envv[i] = ev
            y = v2 * ev * 10 ** (life * 2.5 * fv / 20) * vo
            out[i, t] = y
            th = 0.785398 + lw * (i / 7 - 0.5) * 1.570796
            dl += y * np.cos(th); dr += y * np.sin(th)
            rng[i] = x
        out[8, t] = dl * 0.35; out[9, t] = dr * 0.35
    return out


def params(n, **kw):
    P = np.zeros((len(NAMES), n))
    for j, nm in enumerate(NAMES):
        v = kw.get(nm, DEFAULT[nm])
        P[j] = v(np.arange(n) / SR) if callable(v) else v
    return P


def carica(files):
    """Legge i campioni (canale 1) e ne stima la nota con lo stesso otto_grani.js."""
    bufs, lens, roots, srs, gns = [], [], [], [], []
    for f in files:
        x, sr = sf.read(f)
        x0 = x[:, 0] if x.ndim > 1 else x
        S = os.path.join(HERE, "prove", "_nota.js")
        js = ("var OUT=[];function outlet(){OUT.push(Array.prototype.slice.call(arguments));}function post(){};"
              "function arrayfromargs(a){return Array.prototype.slice.call(a);}function Task(){this.schedule=function(){};}"
              f"var DATA={json.dumps([round(v, 6) for v in x0.tolist()])};var SR={sr};"
              "function Buffer(){this.framecount=function(){return DATA.length;};this.length=function(){return DATA.length/SR*1000;};"
              "this.peek=function(c,s,n){return DATA.slice(s,s+n);};}"
              + open(os.path.join(HERE, "otto_grani.js")).read()
              + "\ncarica('A','x');caricato('A');JSON.stringify([camp.A.root, camp.A.gain]);")
        open(S, "w").write(js)
        root, gain = json.loads(subprocess.run(["osascript", "-l", "JavaScript", S], capture_output=True, text=True).stdout)
        bufs.append(x0.astype(np.float64)); lens.append(float(len(x0))); roots.append(root); srs.append(float(sr)); gns.append(gain)
    while len(bufs) < 4:
        bufs.append(bufs[-1]); lens.append(lens[-1]); roots.append(roots[-1]); srs.append(srs[-1]); gns.append(gns[-1])
    L = int(max(lens))
    B = np.zeros((4, L))
    for k in range(4):
        B[k, :len(bufs[k])] = bufs[k]
    return B, np.array(lens), np.array(roots), np.array(srs), np.array(gns)


def gradi_js(scl=None, amb=2.0):
    """Gradi calcolati dallo stesso otto_grani.js (JavaScriptCore)."""
    S = os.path.join(HERE, "prove", "_gradi.js")
    txt = open(scl, encoding="latin-1").read() if scl else ""
    leggi = 'readscl("x");' if scl else ""
    js = ("function outlet(){};function post(){};function arrayfromargs(a){return Array.prototype.slice.call(a);}"
          "function Task(){this.schedule=function(){};}"
          "var T=" + json.dumps(txt) + ";function File(){this.isopen=true;this.l=T.split(String.fromCharCode(10));"
          "this.i=0;this.position=0;this.eof=this.l.length;}"
          "File.prototype.readline=function(){this.position++;return this.l[this.i++];};File.prototype.close=function(){};"
          + open(os.path.join(HERE, "otto_grani.js")).read()
          + "\nloadbang();" + leggi + "ambito(" + str(amb) + ");JSON.stringify([scale.name, gradi]);")
    open(S, "w").write(js)
    r = subprocess.run(["osascript", "-l", "JavaScript", S], capture_output=True, text=True)
    name, g = json.loads(r.stdout)
    return name, np.array(g)


def f0_voce(y):
    import librosa
    f0, vf, _ = librosa.pyin(y.astype(np.float32), fmin=40, fmax=2500, sr=SR, frame_length=4096)
    return np.nanmedian(f0[vf]) if vf.any() else np.nan


def prove(files):
    os.makedirs(os.path.join(HERE, "prove"), exist_ok=True)
    B, lens, roots, srs, gns = carica(files)
    ns = len(files)
    mp = np.arange(4) if ns > 1 else np.zeros(4, dtype=np.int64)
    print("note dei campioni (otto_grani.js):", np.round(roots[:ns], 2), "Hz; guadagni", np.round(20 * np.log10(gns[:ns]), 1), "dB")
    ok = True
    still = dict(suona=1.0, attacco=20.0, vib=0.0, life=0.0, spread=0.0, freq=float(roots[0]))
    print("1) Slop 0, Fondamentale = nota di A: ogni voce deve suonare alla nota di A")
    for mv in ([0.0, 1.0] if ns > 1 else [0.0]):
        o = render(params(SR * 3, morph=mv, **still), np.zeros(8), B, lens, roots, srs, gns, mp, ns, SR)
        fs = [f0_voce(o[i, SR:]) for i in (0, 3, 7)]
        c = 1200 * np.log2(np.array(fs) / roots[0])
        print(f"   morph {mv}: voci 1, 4, 8 a {np.round(fs, 1)} Hz, scarto {np.round(c, 1)} cent")
        print("   (lo scarto comprende l'intonazione locale del campione: la prova esatta e' la 5)")
    print("2) Slop 1 con 24-EDO, ambito 1 ottava: voci sui gradi")
    name, g = gradi_js(None, 1.0)
    o = render(params(SR * 3, slop=1.0, **still), g, B, lens, roots, srs, gns, mp, ns, SR)
    fs = np.array([f0_voce(o[i, SR:]) for i in range(8)])
    c = 1200 * np.log2(fs / roots[0])
    print(f"   attesi {np.round(g).astype(int)}\n   misurati {np.round(c).astype(int)}")
    if np.nanmax(np.abs(c - g)) > 15:
        ok = False; print("   !! le voci non stanno sui gradi")
    if ns > 1:
        import librosa
        print("3) Morph A -> B: baricentro dello spettro della voce 1")
        for mv in [0.0, 0.5, 1.0]:
            o = render(params(SR * 3, morph=mv, **still), np.zeros(8), B, lens, roots, srs, gns, mp, ns, SR)
            cen = librosa.feature.spectral_centroid(y=o[0, SR:].astype(np.float32), sr=SR).mean()
            print(f"   morph {mv}: {cen:6.0f} Hz")
    print("4) livelli con densita' 6, dispersione 2 s, grano 1 s, tutto al massimo")
    o = render(params(SR * 4, suona=1.0, attacco=10.0, dens=6.0, disp=2000.0, grano=1000.0, life=1.0, vib=1.0,
                      spread=1.0, volume=1.0, larghezza=0.0, slop=0.5, morph=0.5), np.zeros(8), B, lens, roots, srs,
               gns, mp, ns, SR)
    pk = np.abs(o).max(axis=1)
    print(f"   picchi voci {np.round(pk[:8], 2)}  mix {np.round(pk[8:], 2)}  NaN: {np.isnan(o).any()}")
    if np.isnan(o).any():
        ok = False
    print("5) campioni sintetici ad altezza esatta (la trasposizione del motore)")
    ok = prova_sintetica() and ok
    print("VERIFICHE:", "tutte superate" if ok else "QUALCOSA NON TORNA")


def prova_sintetica():
    """Campioni ad altezza esatta (dente di sega 220 Hz, triangolo 523,25 Hz): l'uscita deve stare a 110 Hz."""
    os.makedirs(os.path.join(HERE, "prove"), exist_ok=True)
    t = np.arange(SR * 3) / SR
    a = 0.3 * (2 * ((220 * t) % 1) - 1)
    b = 0.05 * (2 * np.abs(2 * ((523.25 * t) % 1) - 1) - 1)
    fa, fb = os.path.join(HERE, "prove", "_sega220.wav"), os.path.join(HERE, "prove", "_tri523.wav")
    sf.write(fa, a, SR); sf.write(fb, b, SR)
    B, lens, roots, srs, gns = carica([fa, fb])
    print("sintetici: note stimate", np.round(roots[:2], 3), "Hz (vere 220 e 523,25); guadagni", np.round(20 * np.log10(gns[:2]), 1), "dB")
    ok = True
    for mv in [0.0, 1.0]:
        # un grano lungo, senza irregolarita' ne' dispersione: si misura dentro il grano (con grani brevi
        # e fasi casuali lo spettro e' una banda larga ~1/grano e il suo picco cade a caso nella banda)
        o = render(params(SR * 4, morph=mv, suona=1.0, attacco=5.0, vib=0.0, life=0.0, spread=0.0, freq=110.0,
                          grano=1000.0, dens=1.0, irr=0.0, disp=0.0),
                   np.zeros(8), B, lens, roots, srs, gns, np.arange(4), 2, SR)
        env = np.convolve(np.abs(o[0]), np.ones(2400) / 2400, "same")
        cc = SR + int(np.argmax(env[SR:3 * SR]))
        y = o[0, cc - SR // 4: cc + SR // 4]
        Nf = 1 << 21
        S = np.abs(np.fft.rfft(y * np.hanning(len(y)), Nf)); f = np.fft.rfftfreq(Nf, 1 / SR)
        bnd = (f > 90) & (f < 130)
        pk = f[bnd][np.argmax(S[bnd])]
        rms = 20 * np.log10(np.sqrt((y ** 2).mean()))
        c = 1200 * np.log2(pk / 110)
        print(f"   morph {mv}: picco a {pk:.3f} Hz ({c:+.2f} cent), livello {rms:.1f} dB")
        ok = ok and abs(c) < 2
    return ok


def demo(files, scl=None):
    os.makedirs(os.path.join(HERE, "prove"), exist_ok=True)
    B, lens, roots, srs, gns = carica(files)
    ns = len(files)
    name, g = gradi_js(scl, 2.0)
    ramp = lambda a, b, t0, t1: (lambda t: a + (b - a) * np.clip((t - t0) / (t1 - t0), 0, 1))
    P = params(SR * 40, suona=lambda t: (t < 33).astype(float), attacco=2500.0, rilascio=5000.0, freq=float(roots[0]),
               morph=ramp(0.0, 1.0, 6, 26), slop=ramp(0.0, 1.0, 4, 30), spread=0.35, dens=4.0, grano=180.0,
               disp=120.0, irr=0.4, vib=0.25, life=0.35, volume=0.7, larghezza=0.9, scan=0.05)
    o = render(P, g, B, lens, roots, srs, gns, np.arange(4), ns, SR)
    base = os.path.join(HERE, "prove", "demo_otto_grani")
    sf.write(base + "_voci.wav", o[:8].T.astype(np.float32), SR, subtype="FLOAT")
    sf.write(base + "_mix.wav", o[8:].T.astype(np.float32), SR, subtype="FLOAT")
    print(f"campioni {[os.path.basename(f) for f in files]}, note {np.round(roots[:ns], 1)} Hz; scala {name}")
    print(f"scritto {base}_voci.wav e _mix.wav (40 s): Morph A -> B fra 6 e 26 s, Slop 0 -> 1 fra 4 e 30 s")
    print("picchi:", np.round(np.abs(o).max(axis=1), 2))


if __name__ == "__main__":
    if sys.argv[1] == "prove":
        prove(sys.argv[2:])
    else:
        files = [a for a in sys.argv[2:] if not a.endswith(".scl")]
        scl = [a for a in sys.argv[2:] if a.endswith(".scl")]
        demo(files, scl[0] if scl else None)
