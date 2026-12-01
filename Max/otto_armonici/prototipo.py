"""Prototipo in Python (numba) di Otto armonici: il gen~ di sintesi riga per riga; gli armonici vengono dallo
stesso otto_armonici.js (JavaScriptCore) con le analisi della CLI FluCoMa (pitch, sinefeature, loudness); lo stadio d'uscita e' quello
di Otto nastri (../otto_nastri/prototipo.py).
    python prototipo.py prove A.wav B.wav
    python prototipo.py demo A.wav B.wav [scala.scl]
"""
import sys, os, json, subprocess, tempfile, importlib.util
import numpy as np
import soundfile as sf
from numba import njit

HERE = os.path.dirname(os.path.abspath(__file__))
SR = 48000
PITCH = os.path.expanduser("~/Documents/FluCoMa-CLI/bin/fluid-pitch")
SINE = os.path.expanduser("~/Documents/FluCoMa-CLI/bin/fluid-sinefeature")
LOUD = os.path.expanduser("~/Documents/FluCoMa-CLI/bin/fluid-loudness")
_spec = importlib.util.spec_from_file_location("nastri", os.path.join(HERE, "..", "otto_nastri", "prototipo.py"))
N = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(N)

SIN = ["pos", "scan", "freeze", "lent", "nharm", "aria", "spread", "slop", "vib", "life", "wow", "flutter", "freq", "seed"]
SIN_D = dict(pos=0.5, scan=0.05, freeze=0.0, lent=0.5, nharm=32.0, aria=0.3, spread=0.25, slop=0.0, vib=0.0, life=0.3,
             wow=0.1, flutter=0.05, freq=261.626, seed=1.0)


@njit(cache=True)
def sintesi(P, degt_in, MD, H, nf, gains, sr):
    n = P.shape[1]
    out = np.zeros((8, n))
    M = 2147483647.0
    rng = np.zeros(8); drift = np.zeros(8); dtar = np.zeros(8); dtim = np.zeros(8)
    vph = np.zeros(8); vrate = np.zeros(8); wph = np.zeros(8); wrate = np.zeros(8); fph = np.zeros(8); frate = np.zeros(8)
    poff = np.zeros(8); degs = np.zeros(8); nlev = np.zeros(8); ntgt = np.zeros(8)
    amp = np.zeros(256); tgt = np.zeros(256); px = np.zeros(256); py = np.zeros(256); cw = np.ones(256); sw = np.zeros(256)
    jit = np.zeros(256); jtar = np.zeros(256); jtim = np.zeros(256); det = np.zeros(256)
    lastseed = -1.0; scanpos = 0.0; tick = 0
    sm_pos, sm_slop, sm_freq = 0.5, 0.0, 261.626
    c150 = 1 - np.exp(-1 / (0.15 * sr / 32)); cdr = 1 - np.exp(-1 / (0.9 * sr / 32)); cj = 1 - np.exp(-1 / (0.5 * sr / 32))
    for t in range(n):
        pos, scan, freeze, lent, nharm, aria, spread, slop, vib, life, wow, flutter, freq, seed = P[:, t]
        ca = 1 - np.exp(-1 / (max(lent, 0.02) * sr))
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
                for k in range(32):
                    j = i * 32 + k
                    x = (x * 16807) % M; th0 = 2 * np.pi * x / M
                    px[j] = np.cos(th0); py[j] = np.sin(th0)
                    x = (x * 16807) % M; det[j] = 2 * x / M - 1
                    jtim[j] = 0
                rng[i] = x; dtim[i] = 0
            lastseed = seed
        fz = freeze > 0.5
        scp = scanpos
        if not fz:
            scp = scanpos + scan * 0.1 / sr; scp -= np.floor(scp)
        scanpos = scp
        tick += 1
        if tick >= 32:
            tick = 0
            po = sm_pos + (pos - sm_pos) * c150; sm_pos = po
            sl = sm_slop + (slop - sm_slop) * c150; sm_slop = sl
            fr0 = sm_freq + (freq - sm_freq) * c150; sm_freq = fr0
            t1 = min(max(sl / 0.6, 0.0), 1.0); amp_dr = 60 * t1 * t1 * (3 - 2 * t1)
            t2 = min(max((sl - 0.45) / 0.55, 0.0), 1.0); q = t2 * t2 * (3 - 2 * t2)
            nh = int(np.floor(min(max(nharm, 1.0), 32.0)))
            for i in range(8):
                x = rng[i]
                tm = dtim[i] - 32
                if tm <= 0:
                    x = (x * 16807) % M; dtar[i] = 2 * x / M - 1
                    x = (x * 16807) % M; tm = sr * (0.4 + 1.6 * x / M)
                dtim[i] = tm
                dv = drift[i] + (dtar[i] - drift[i]) * cdr; drift[i] = dv
                dg = degs[i] + (degt_in[i] - degs[i]) * c150; degs[i] = dg
                vp = vph[i] + 32 * vrate[i] / sr; vp -= np.floor(vp); vph[i] = vp
                wp = wph[i] + 32 * wrate[i] / sr; wp -= np.floor(wp); wph[i] = wp
                fp = fph[i] + 32 * frate[i] / sr; fp -= np.floor(fp); fph[i] = fp
                cents = ((1 - q) * amp_dr * dv + q * dg + vib * 18 * np.sin(2 * np.pi * vp)
                         + wow * 25 * np.sin(2 * np.pi * wp) + flutter * 6 * np.sin(2 * np.pi * fp))
                f = min(max(fr0 * 2 ** (cents / 1200), 1.0), sr * 0.45)
                pr = po + spread * poff[i] * 0.5 + scp; pr -= np.floor(pr)
                fa = pr * max(nf[0] - 1, 0); fb = pr * max(nf[1] - 1, 0)
                fa0 = int(np.floor(fa)); fb0 = int(np.floor(fb)); wa = fa - fa0; wb = fb - fb0
                fa1 = int(min(fa0 + 1, max(nf[0] - 1, 0))); fb1 = int(min(fb0 + 1, max(nf[1] - 1, 0)))
                mi = min(max(MD[i, t], 0.0), 1.0)
                na = H[0, fa0 * 33 + 32] + (H[0, fa1 * 33 + 32] - H[0, fa0 * 33 + 32]) * wa
                nb = H[1, fb0 * 33 + 32] + (H[1, fb1 * 33 + 32] - H[1, fb0 * 33 + 32]) * wb
                ntgt[i] = na + (nb - na) * mi
                for k in range(32):
                    j = i * 32 + k
                    tj = jtim[j] - 32
                    if tj <= 0:
                        x = (x * 16807) % M; jtar[j] = 2 * x / M - 1
                        x = (x * 16807) % M; tj = sr * (0.3 + 0.9 * x / M)
                    jtim[j] = tj
                    jv = jit[j] + (jtar[j] - jit[j]) * cj; jit[j] = jv
                    fk = (k + 1) * f * 2 ** (life * 2 * det[j] / 1200)
                    at = 0.0
                    if k < nh and fk < sr * 0.45:
                        aa = (H[0, fa0 * 33 + k] + (H[0, fa1 * 33 + k] - H[0, fa0 * 33 + k]) * wa) * gains[0]
                        ab = (H[1, fb0 * 33 + k] + (H[1, fb1 * 33 + k] - H[1, fb0 * 33 + k]) * wb) * gains[1]
                        at = np.exp((1 - mi) * np.log(aa + 1e-5) + mi * np.log(ab + 1e-5)) - 1e-5
                        at = max(at, 0.0) * 10 ** (life * 3 * jv / 20)
                    tgt[j] = at
                    wk = 2 * np.pi * fk / sr
                    cw[j] = np.cos(wk); sw[j] = np.sin(wk)
                    rr = np.sqrt(px[j] ** 2 + py[j] ** 2)
                    if rr > 0:
                        px[j] /= rr; py[j] /= rr
                rng[i] = x
        for i in range(8):
            s = 0.0
            for k in range(32):
                j = i * 32 + k
                a = amp[j] + (tgt[j] - amp[j]) * ca; amp[j] = a
                nx = px[j] * cw[j] - py[j] * sw[j]; ny = px[j] * sw[j] + py[j] * cw[j]
                px[j] = nx; py[j] = ny
                s += a * ny
            nlev[i] += (ntgt[i] - nlev[i]) * ca
            x = (rng[i] * 16807) % M; rng[i] = x
            nz = 2 * x / M - 1
            out[i, t] = s + nz * s * aria * 2 * np.sqrt(max(nlev[i], 0.0))
    return out


def params(n, **kw):
    P = np.zeros((len(SIN), n))
    for j, nm in enumerate(SIN):
        v = kw.get(nm, SIN_D[nm])
        P[j] = v(np.arange(n) / SR) if callable(v) else v
    return P


def analisi_flucoma(fi, td):
    """Le stesse tre analisi della patch, con la CLI di FluCoMa: intonazione, picchi sinusoidali, potenza."""
    fo, fs, fm, fl = (os.path.join(td, n) for n in ("f.wav", "sf.wav", "sm.wav", "ld.wav"))
    subprocess.run([PITCH, "-source", fi, "-features", fo, "-fftsettings", "4096", "256", "4096", "4096",
                    "-algorithm", "2", "-minfreq", "40", "-maxfreq", "2000"], check=True, capture_output=True)
    subprocess.run([SINE, "-source", fi, "-frequency", fs, "-magnitude", fm, "-fftsettings", "4096", "2048", "4096",
                    "4096", "-numpeaks", "128", "128", "-order", "1", "-padding", "0"], check=True, capture_output=True)
    subprocess.run([LOUD, "-source", fi, "-features", fl, "-windowsize", "4096", "-hopsize", "2048", "-kweighting", "0",
                    "-truepeak", "0", "-padding", "0"], check=True, capture_output=True)
    return (sf.read(fo, always_2d=True)[0], sf.read(fs, always_2d=True)[0], sf.read(fm, always_2d=True)[0],
            sf.read(fl, always_2d=True)[0])


def js_buffer_mock():
    """Buffer~ finti per otto_armonici.js: X = campione, HZ/CF = intonazione, SF/SM = picchi (finestre x canali), LD."""
    return ("function outlet(){};function post(){};function arrayfromargs(a){return Array.prototype.slice.call(a);}"
            "function Task(){this.schedule=function(){};}var H=[];"
            "function col(A,c){var r=new Array(A.length);for(var i=0;i<A.length;i++)r[i]=A[i][c-1];return r;}"
            "function Buffer(n){var T=n.indexOf('_f0')>0?'f0':n.indexOf('_sf')>0?'sf':n.indexOf('_sm')>0?'sm':"
            "n.indexOf('_ld')>0?'ld':n.indexOf('_harm')>0?'harm':'x';"
            "this.framecount=function(){return T=='f0'?HZ.length:T=='sf'?SF.length:T=='sm'?SM.length:T=='ld'?LD.length:X.length;};"
            "this.channelcount=function(){return T=='sf'?SF[0].length:T=='sm'?SM[0].length:1;};"
            "this.length=function(){return X.length/SR*1000;};"
            "this.peek=function(c,s,k){if(T=='f0')return (c==1?HZ:CF).slice(s,s+k);if(T=='sf')return col(SF,c).slice(s,s+k);"
            "if(T=='sm')return col(SM,c).slice(s,s+k);if(T=='ld')return LD.slice(s,s+k);return X.slice(s,s+k);};"
            "this.poke=function(c,i,v){if(T=='harm')H=v;};this.send=function(){};}")


def carica(files, js_path=None):
    """Armonici, nota e guadagno di ogni file dallo stesso otto_armonici.js, con i dati delle analisi FluCoMa."""
    Hs, info = [], []
    for f in files:
        x, sr = sf.read(f)
        x0 = x[:, 0] if x.ndim > 1 else x
        with tempfile.TemporaryDirectory() as td:
            fi, fj = os.path.join(td, "x.wav"), os.path.join(td, "t.js")
            sf.write(fi, x0, sr, subtype="FLOAT")
            F, S, M, LD = analisi_flucoma(fi, td)
            r6 = lambda a: json.dumps(np.round(a, 6).tolist())
            js = (js_buffer_mock()
                  + f"var X={r6(x0)};var SR={sr};var HZ={r6(F[:, 0])};var CF={r6(F[:, 1])};"
                  + f"var SF={r6(S)};var SM={r6(M)};var LD={r6(LD[:, 0])};"
                  + open(js_path or os.path.join(HERE, "otto_armonici.js")).read()
                  + "\nvar __a=Date.now();carica('A','x');caricato('A');altezze('A');var __ms=Date.now()-__a;"
                  + "JSON.stringify({H:H,root:camp.A.root,gain:camp.A.gain,nf:camp.A.nf,ms:__ms});")
            open(fj, "w").write(js)
            res = subprocess.run(["osascript", "-l", "JavaScript", fj], capture_output=True, text=True)
            if res.returncode:
                raise RuntimeError(res.stderr[-800:])
            r = json.loads(res.stdout)
        Hs.append(np.array(r["H"])); info.append((r["root"], r["gain"], r["nf"]))
        print(f"  {os.path.basename(f)}: {len(x0) / sr:.1f} s, script {r['ms']} ms (JavaScriptCore)")
    L = max(len(h) for h in Hs)
    H = np.zeros((2, L))
    for k in range(2):
        H[k, :len(Hs[k])] = Hs[k]
    roots, gains, nf = (np.array([i[j] for i in info]) for j in range(3))
    return H, roots, gains, nf.astype(np.float64)


def demo(files, scl=None):
    H, roots, gains, nf = carica(files)
    name, g = N.gradi_js(scl, 2.0)
    dur = 40
    ramp = lambda a, b, t0, t1: (lambda t: a + (b - a) * np.clip((t - t0) / (t1 - t0), 0, 1))
    tt = np.arange(SR * dur) / SR
    rs = np.random.default_rng(2); scarti = rs.uniform(-0.5, 0.5, 8) * 0.35
    MD = np.array([np.clip(ramp(0.0, 1.0, 6, 26)(tt) + scarti[i], 0, 1) for i in range(8)])
    V = sintesi(params(SR * dur, freq=float(roots[0]), slop=ramp(0.0, 1.0, 4, 30), spread=0.35), g, MD, H, nf, gains, SR)
    Z = np.zeros_like(V)
    strike = lambda t: (t > 20.0).astype(float)
    Y = N.uscita(V, Z, Z, MD, N.params(N.POST, N.POST_D, SR * dur, suona=lambda t: (t < 33).astype(float), attacco=2500.0,
                                        rilascio=5000.0, satur=0.2, spread=0.35, strike=strike), SR, comp=0.0)
    base = os.path.join(HERE, "prove", "demo_otto_armonici")
    sf.write(base + "_voci.wav", Y[:8].T.astype(np.float32), SR, subtype="FLOAT")
    sf.write(base + "_mix.wav", Y[8:].T.astype(np.float32), SR, subtype="FLOAT")
    print(f"campioni {[os.path.basename(f) for f in files]}, note {np.round(roots, 1)} Hz, finestre {nf}; scala {name}")
    print(f"scritto {base}_voci.wav e _mix.wav ({dur} s)")
    print("picchi:", np.round(np.abs(Y).max(axis=1), 2))


if __name__ == "__main__":
    files = [a for a in sys.argv[2:] if not a.endswith(".scl")]
    scl = [a for a in sys.argv[2:] if a.endswith(".scl")]
    if sys.argv[1] == "demo":
        demo(files, scl[0] if scl else None)
