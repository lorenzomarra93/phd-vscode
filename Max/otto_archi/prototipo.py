"""Prototipo in Python (numba) di otto_archi.genexpr, riga per riga: serve a verificare il DSP
fuori da Max e a rendere un esempio. Uso:
    python prototipo.py prove        # verifiche (forme d'onda, Slop, livelli)
    python prototipo.py demo [file.scl]  # esempio di 40 s: 8 voci + mix in prove/
"""
import sys, os, json, subprocess
import numpy as np
import soundfile as sf
from numba import njit

HERE = os.path.dirname(os.path.abspath(__file__))
SR = 48000
NAMES = ["morph", "spread", "bright", "bow", "slop", "vib", "life", "freq", "suona",
         "attacco", "rilascio", "volume", "larghezza", "seed"]
DEFAULT = dict(morph=0.6667, spread=0.25, bright=0.55, bow=0.08, slop=0.0, vib=0.25, life=0.4,
               freq=174.614, suona=0.0, attacco=1500.0, rilascio=3000.0, volume=0.5, larghezza=0.8, seed=1.0)


@njit(cache=True)
def render(P, degt_in, sr):
    # P: (14, n) parametri per campione nell'ordine di NAMES; degt_in: (8,) cent
    n = P.shape[1]
    out = np.zeros((10, n))
    M = 2147483647.0
    ph = np.zeros(8); rng = np.zeros(8)
    drift = np.zeros(8); dtar = np.zeros(8); dtim = np.zeros(8)
    jit = np.zeros(8); jtar = np.zeros(8); jtim = np.zeros(8)
    flut = np.zeros(8); ftar = np.zeros(8); ftim = np.zeros(8)
    vph = np.zeros(8); vrate = np.zeros(8); toff = np.zeros(8); eoff = np.zeros(8)
    s1 = np.zeros(8); s2 = np.zeros(8); envv = np.zeros(8); degs = np.zeros(8)
    lastseed = -1.0
    sm_morph, sm_spread, sm_bright, sm_bow = 0.6667, 0.25, 0.55, 0.08
    sm_slop, sm_freq, sm_vol, sm_wid = 0.0, 174.614, 0.5, 0.8
    c30 = 1 - np.exp(-1 / (0.03 * sr)); c150 = 1 - np.exp(-1 / (0.15 * sr))
    cdr = 1 - np.exp(-1 / (0.9 * sr)); cj = 1 - np.exp(-1 / (0.06 * sr)); cf = 1 - np.exp(-1 / (0.3 * sr))
    for t in range(n):
        morph, spread, bright, bow, slop, vib, life, freq, suona, attacco, rilascio, volume, larghezza, seed = P[:, t]
        if seed != lastseed:
            for i in range(8):
                x = (np.floor(abs(seed)) * 7919 + (i + 1) * 104729) % (M - 1) + 1
                for w in range(4):
                    x = (x * 16807) % M
                x = (x * 16807) % M; ph[i] = x / M
                x = (x * 16807) % M; vrate[i] = 4.6 + 1.2 * x / M
                x = (x * 16807) % M; toff[i] = x / M - 0.5
                x = (x * 16807) % M; eoff[i] = 0.6 + 0.8 * x / M
                x = (x * 16807) % M; vph[i] = x / M
                rng[i] = x; dtim[i] = 0; jtim[i] = 0; ftim[i] = 0
            lastseed = seed
        mo = sm_morph + (morph - sm_morph) * c30; sm_morph = mo
        sp = sm_spread + (spread - sm_spread) * c30; sm_spread = sp
        br = sm_bright + (bright - sm_bright) * c30; sm_bright = br
        bw = sm_bow + (bow - sm_bow) * c30; sm_bow = bw
        sl = sm_slop + (slop - sm_slop) * c30; sm_slop = sl
        fr0 = sm_freq + (freq - sm_freq) * c30; sm_freq = fr0
        vo = sm_vol + (volume - sm_vol) * c30; sm_vol = vo
        lw = sm_wid + (larghezza - sm_wid) * c30; sm_wid = lw
        t1 = min(max(sl / 0.6, 0.0), 1.0); amp_dr = 60 * t1 * t1 * (3 - 2 * t1)
        t2 = min(max((sl - 0.45) / 0.55, 0.0), 1.0); q = t2 * t2 * (3 - 2 * t2)
        cr = 1 - np.exp(-4 / (max(rilascio, 1.0) * 0.001 * sr))
        dl = 0.0; dr = 0.0
        for i in range(8):
            x = rng[i]
            tm = dtim[i] - 1
            if tm <= 0:
                x = (x * 16807) % M; dtar[i] = 2 * x / M - 1
                x = (x * 16807) % M; tm = sr * (0.4 + 1.6 * x / M)
            dtim[i] = tm
            dv = drift[i]; dv = dv + (dtar[i] - dv) * cdr; drift[i] = dv
            tm = jtim[i] - 1
            if tm <= 0:
                x = (x * 16807) % M; jtar[i] = 2 * x / M - 1
                x = (x * 16807) % M; tm = sr * (0.04 + 0.08 * x / M)
            jtim[i] = tm
            jv = jit[i]; jv = jv + (jtar[i] - jv) * cj; jit[i] = jv
            tm = ftim[i] - 1
            if tm <= 0:
                x = (x * 16807) % M; ftar[i] = 2 * x / M - 1
                x = (x * 16807) % M; tm = sr * (0.2 + 0.6 * x / M)
            ftim[i] = tm
            fv = flut[i]; fv = fv + (ftar[i] - fv) * cf; flut[i] = fv
            dg = degs[i]; dg = dg + (degt_in[i] - dg) * c150; degs[i] = dg
            vp = vph[i] + vrate[i] / sr; vp = vp - np.floor(vp); vph[i] = vp
            cents = (1 - q) * amp_dr * dv + q * dg + vib * 18 * np.sin(2 * np.pi * vp) + life * 7 * jv
            f = min(max(fr0 * 2 ** (cents / 1200), 1.0), sr * 0.45)
            dt = f / sr
            p = ph[i] + dt; p = p - np.floor(p); ph[i] = p
            sn = np.sin(2 * np.pi * p)
            fp = p + 0.25; fp = fp - np.floor(fp)
            tr = 1 - 2 * abs(2 * fp - 1)
            b0 = 0.0
            if p < dt:
                u = p / dt; b0 = u + u - u * u - 1
            elif p > 1 - dt:
                u = (p - 1) / dt; b0 = u * u + u + u + 1
            sw = 1 - 2 * p + b0
            p2 = p + 0.5; p2 = p2 - np.floor(p2)
            b1 = 0.0
            if p2 < dt:
                u = p2 / dt; b1 = u + u - u * u - 1
            elif p2 > 1 - dt:
                u = (p2 - 1) / dt; b1 = u * u + u + u + 1
            sq = (1.0 if p < 0.5 else -1.0) + b0 - b1
            m = min(max(mo + sp * toff[i], 0.0), 1.0)
            xx = m * 3; k = min(np.floor(xx), 2.0); fk = xx - k
            if k < 1:
                wv = sn + (tr * 1.2247 - sn) * fk
            elif k < 2:
                wv = tr * 1.2247 + (sw * 1.2247 - tr * 1.2247) * fk
            else:
                wv = sw * 1.2247 + (sq * 0.7071 - sw * 1.2247) * fk
            x = (x * 16807) % M
            nz = 2 * x / M - 1
            pm = 0.5 + 0.5 * np.cos(2 * np.pi * p); nz = nz * pm * pm
            src = wv * (1 - 0.5 * bw) + bw * 1.6 * nz
            fc = min(max(f * 2 ** (0.5 + 5.5 * br + 1.5 * sp * toff[i]), 20.0), sr * 0.45)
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
        out[8, t] = dl * 0.25; out[9, t] = dr * 0.25
    return out


def params(n, **kw):
    P = np.zeros((len(NAMES), n))
    for j, nm in enumerate(NAMES):
        v = kw.get(nm, DEFAULT[nm])
        P[j] = v(np.arange(n) / SR) if callable(v) else v
    return P


def gradi_js(scl=None, amb=2.0):
    """Gradi calcolati dallo stesso otto_archi.js (JavaScriptCore)."""
    S = os.path.join(HERE, "prove", "_gradi.js")
    txt = open(scl, encoding="latin-1").read() if scl else ""
    js = ("var OUT=[];function outlet(){};function post(){};function arrayfromargs(a){return Array.prototype.slice.call(a);}"
          f"var T={json.dumps(txt)};function File(){{this.isopen=true;this.l=T.split('\\n');this.i=0;this.position=0;this.eof=this.l.length;}}"
          "File.prototype.readline=function(){this.position++;return this.l[this.i++];};File.prototype.close=function(){};"
          + open(os.path.join(HERE, "otto_archi.js")).read()
          + f"\nloadbang();{'readscl(\"x\");' if scl else ''}ambito({amb});JSON.stringify([scale.name, gradi]);")
    open(S, "w").write(js)
    r = subprocess.run(["osascript", "-l", "JavaScript", S], capture_output=True, text=True)
    name, g = json.loads(r.stdout)
    return name, np.array(g)


def f0_peak(y, fmin=60, fmax=2000):
    N = len(y)
    S = np.abs(np.fft.rfft(y * np.hanning(N), 8 * N)); f = np.fft.rfftfreq(8 * N, 1 / SR)
    b = (f > fmin) & (f < fmax)
    return f[b][np.argmax(S[b])]


def prove():
    os.makedirs(os.path.join(HERE, "prove"), exist_ok=True)
    ok = True
    n = SR * 2
    still = dict(suona=1.0, attacco=1.0, vib=0.0, life=0.0, bow=0.0, spread=0.0, bright=1.0, freq=220.0)
    print("1) forme d'onda (voce 1, 220 Hz, senza instabilita'): armonici 1..6 in dB")
    for nm, mv in [("sinusoide", 0.0), ("triangolo", 1 / 3), ("dente di sega", 2 / 3), ("quadra", 1.0)]:
        o = render(params(n, morph=mv, **still), np.zeros(8), SR)
        y = o[0, SR // 2:]
        S = np.abs(np.fft.rfft(y * np.hanning(len(y)))); f = np.fft.rfftfreq(len(y), 1 / SR)
        h = [20 * np.log10(S[np.argmin(abs(f - 220 * k))] + 1e-9) for k in range(1, 7)]
        h = np.array(h) - h[0]
        rms = np.sqrt((y ** 2).mean())
        print(f"   {nm:14s} " + " ".join(f"{v:6.1f}" for v in h) + f"   RMS {20*np.log10(rms):5.1f} dB")
        if nm == "quadra" and not (h[1] < -40 and h[3] < -40 and abs(h[2] + 9.5) < 1.5):
            ok = False; print("   !! la quadra non ha solo armonici dispari 1/n")
        if nm == "dente di sega" and not abs(h[1] + 6.0) < 1.0:
            ok = False; print("   !! il dente di sega non scende di 6 dB al 2° armonico")
    print("2) Slop (8 voci, 174,6 Hz, gradi 24-EDO ambito 2): altezza di ogni voce in cent dalla fondamentale")
    name, g = gradi_js(None, 2.0)
    print(f"   scala {name}, gradi attesi: {np.round(g).astype(int)}")
    for s in [0.0, 0.15, 0.3, 0.6, 1.0]:
        o = render(params(SR * 4, slop=s, suona=1.0, attacco=50.0, vib=0.0, life=0.0, morph=0.0, bright=0.2), g, SR)
        c = [1200 * np.log2(f0_peak(o[i, SR * 2:], 40, 2000) / 174.614) for i in range(8)]
        print(f"   slop {s:4.2f}: " + " ".join(f"{v:7.1f}" for v in c))
        if s == 1.0 and np.max(np.abs(np.array(c) - g)) > 3:
            ok = False; print("   !! con slop 1 le voci non stanno sui gradi")
        if s == 0.0 and np.max(np.abs(c)) > 1:
            ok = False; print("   !! con slop 0 le voci non sono all'unisono")
    print("3) livelli con tutti i controlli al massimo (rumore, vita, vibrato, larghezza 0 = mono)")
    o = render(params(SR * 6, suona=1.0, attacco=10.0, morph=1.0, bright=1.0, bow=1.0, life=1.0, vib=1.0,
                      spread=1.0, volume=1.0, larghezza=0.0), np.zeros(8), SR)
    pk = np.abs(o).max(axis=1)
    print(f"   picchi voci {np.round(pk[:8], 2)}  mix {np.round(pk[8:], 2)}  NaN: {np.isnan(o).any()}")
    if np.isnan(o).any() or pk[:8].max() > 4:
        ok = False
    print("VERIFICHE:", "tutte superate" if ok else "QUALCOSA NON TORNA")


def demo(scl=None):
    os.makedirs(os.path.join(HERE, "prove"), exist_ok=True)
    name, g = gradi_js(scl, 2.0)
    dur = 40
    ramp = lambda a, b, t0, t1: (lambda t: a + (b - a) * np.clip((t - t0) / (t1 - t0), 0, 1))
    P = params(SR * dur, suona=lambda t: (t < 33).astype(float), attacco=2500.0, rilascio=5000.0,
               slop=ramp(0.0, 1.0, 4, 30), morph=ramp(0.0, 0.6667, 0, 14), spread=0.35, bright=0.5,
               bow=0.1, life=0.45, vib=0.3, volume=0.6, larghezza=0.9)
    o = render(P, g, SR)
    base = os.path.join(HERE, "prove", "demo_otto_archi")
    sf.write(base + "_voci.wav", o[:8].T.astype(np.float32), SR, subtype="FLOAT")
    sf.write(base + "_mix.wav", o[8:].T.astype(np.float32), SR, subtype="FLOAT")
    print(f"scala {name}; gradi {np.round(g, 1)}")
    print(f"scritto {base}_voci.wav (8 canali) e {base}_mix.wav (stereo), {dur} s")
    print("percorso: Morph sinusoide -> dente di sega in 14 s; Slop 0 -> 1 fra 4 e 30 s; rilascio da 33 s")


if __name__ == "__main__":
    if sys.argv[1] == "prove":
        prove()
    else:
        demo(sys.argv[2] if len(sys.argv) > 2 else None)
