"""Genera tangle_space.genexpr: rete di ritardi in retroazione che passa con continuità dal riverbero all'eco multi-tap.
Ispirato alla descrizione del manuale di Make Noise Soundhack Plexiphon; algoritmo e codice originali.

Per canale: 8 linee. plexus p in [0,1]:
  linee attive kf = 8 - 7p (dissolvenza continua);  intreccio e = 1 - p (matrice di Householder parziale);
  rapporti di lunghezza: da insieme "riverbero" (sparsi, quasi primi) a insieme "eco" (i+1)/kf (tap equispaziati).
Couple: rotazione fra rete L e rete R (0 = due mono, 1 = 45°, tutto intrecciato), ortogonale quindi stabile.
"""
import os

K = 8
REV = [1.000, 0.857, 0.733, 0.661, 0.581, 0.513, 0.457, 0.411]
SIGN = [1, -1, 1, -1, -1, 1, -1, 1]
RATE = [0.11, 0.17, 0.23, 0.29, 0.37, 0.43, 0.53, 0.61]
AP = [4.7, 3.6, 12.7, 9.3]                     # diffusori d'ingresso, ms
DMAX = 384000

L = []
w = L.append
w("// Tangle Space: rete di ritardi in retroazione, dal riverbero all'eco multi-tap.")
w("// Ispirato al manuale di Make Noise Soundhack Plexiphon (comportamento descritto); codice originale.")
w("// Generato da make_gen.py: non modificare a mano.")
w("")
w("onepole_lp(x, fc) { History z(0); a = 1 - exp(-twopi * min(fc, samplerate * 0.45) / samplerate); z += a * (x - z); return z; }")
w("onepole_hp(x, fc) { History z(0); a = 1 - exp(-twopi * fc / samplerate); z += a * (x - z); return x - z; }")
w("")
for ch in "LR":
    for i in range(K):
        w(f"Delay d{ch}{i}({DMAX});")
    for j in range(len(AP)):
        w(f"Delay a{ch}{j}(9600);")
w("History phs(0);")
for ch in "LR":
    for i in range(K):
        w(f"History fb{ch}{i}(0);")
w("History envL(0), envR(0);")
w("")
w("Param level(1, min=0, max=2);")
w("Param mixp(0.5, min=0, max=1);")
w("Param couple(0.3, min=0, max=1);")
w("Param plexus(0.3, min=0, max=1);")
w("Param sizep(0.5, min=0, max=1);")
w("Param diffuse(0.4, min=0, max=1);")
w("Param decayp(0.5, min=0, max=1);")
w("Param colorp(0.6, min=0, max=1);")
w("Param skew(0, min=0, max=1);")
w("Param skewmode(0, min=0, max=1);   // 0 inverso (L e R in direzioni opposte), 1 tandem")
w("Param sendp(1, min=0, max=1);")
w("")
w("// parametri lisciati e skew")
w("sk = slide(skew, 2000, 2000) * 0.3;")
w("skR = (skewmode > 0.5) ? sk : -sk;")
for ch, s in (("L", "sk"), ("R", "skR")):
    w(f"p{ch} = clip(slide(plexus, 2000, 2000) + {s}, 0, 1);")
    w(f"sz{ch} = clip(slide(sizep, 4000, 4000) + {s}, 0, 1);")
    w(f"co{ch} = clip(slide(colorp, 2000, 2000) + {s}, 0, 1);")
w("dif = slide(diffuse, 2000, 2000);")
w("dec = slide(decayp, 2000, 2000);")
w("cpl = slide(couple, 2000, 2000);")
w("snd = slide(sendp, 200, 200);")
w("")
w("// ingresso: livello con saturazione morbida, send, diffusori allpass (prime riflessioni)")
w("xL = tanh(in1 * level) * snd;")
w("xR = tanh(in2 * level) * snd;")
w("g_ap = dif * 0.7;")
for ch in "LR":
    for j, ms in enumerate(AP):
        dly = f"{ms * (1.0 if ch == 'L' else 1.07):.2f}"
        w(f"v{ch}{j} = a{ch}{j}.read(mstosamps({dly}));")
        w(f"u{ch}{j} = x{ch} + g_ap * v{ch}{j};")
        w(f"a{ch}{j}.write(u{ch}{j});")
        w(f"x{ch} = v{ch}{j} - g_ap * u{ch}{j};")
w("")
w("phs = wrap(phs + 1 / samplerate, 0, 1000);")
for ch in "LR":
    w(f"// ---- rete {ch}")
    w(f"kf{ch} = 8 - 7 * p{ch};")
    w(f"e{ch} = 1 - p{ch};")
    w(f"base{ch} = mstosamps(8 * pow(250, sz{ch}));             // da 8 ms a 2 s")
    w(f"t60{ch} = 0.25 * pow(160, dec);                          // da 0,25 s a 40 s")
    w(f"sup{ch} = (dec > 0.96) ? (1 + (dec - 0.96) * 0.75) : 0; // oltre l'infinito")
    w(f"mod{ch} = (1 - p{ch}) * mstosamps(0.6);")
    # colore: sotto 0.6 scurisce, sopra schiarisce
    w(f"lpf{ch} = (co{ch} < 0.6) ? 18000 * pow(500 / 18000, (0.6 - co{ch}) / 0.6) : 18000;")
    w(f"hpf{ch} = (co{ch} > 0.6) ? 20 * pow(2500 / 20, (co{ch} - 0.6) / 0.4) : 20;")
    w(f"lpf{ch} = lpf{ch} * (1 - 0.6 * dif);                     // diffuse ammorbidisce")
    for i in range(K):
        r = f"(({REV[i]}) * (1 - p{ch}) + ({i + 1} / kf{ch}) * p{ch})"
        w(f"act{ch}{i} = clip(kf{ch} - {i}, 0, 1);")
        w(f"len{ch}{i} = max(base{ch} * {r} + mod{ch} * sin(twopi * {RATE[i]} * phs + {i}), 2);")
        w(f"y{ch}{i} = d{ch}{i}.read(len{ch}{i}, interp=\"linear\");")
        w(f"y{ch}{i} = onepole_hp(onepole_lp(y{ch}{i}, lpf{ch}), hpf{ch});")
        w(f"g{ch}{i} = (sup{ch} > 0) ? sup{ch} : pow(10, -3 * len{ch}{i} / (t60{ch} * samplerate));")
    # Householder parziale sulle linee attive: f = y - (2e / sum(a^2)) a (a . y)
    dot = " + ".join(f"act{ch}{i} * y{ch}{i}" for i in range(K))
    nrm = " + ".join(f"act{ch}{i} * act{ch}{i}" for i in range(K))
    w(f"dt{ch} = {dot};")
    w(f"nrm{ch} = max({nrm}, 1);")
    for i in range(K):
        w(f"f{ch}{i} = (y{ch}{i} - (2 * e{ch} / nrm{ch}) * act{ch}{i} * dt{ch}) * g{ch}{i} * act{ch}{i};")
w("// ---- couple: rotazione fra le due reti (ortogonale)")
w("th = cpl * pi * 0.25; cth = cos(th); sth = sin(th);")
for i in range(K):
    w(f"cL{i} = cth * fL{i} + sth * fR{i};")
    w(f"cR{i} = -sth * fL{i} + cth * fR{i};")
w("// ---- scrittura: retroazione + ingresso, saturazione morbida nell'anello")
for ch in "LR":
    inj = f"x{ch} / sqrt(kf{ch})"
    for i in range(K):
        w(f"d{ch}{i}.write(tanh(c{ch}{i} + {SIGN[i]} * {inj} * act{ch}{i}));")
w("// ---- uscita")
for ch in "LR":
    s = " + ".join(f"{SIGN[(i + (3 if ch == 'R' else 0)) % K]} * y{ch}{i} * act{ch}{i}" for i in range(K))
    w(f"wet{ch} = ({s}) / sqrt(kf{ch});")
w("mx = slide(mixp, 1000, 1000);")
w("o1 = in1 * (1 - mx) + wetL * mx;")
w("o2 = in2 * (1 - mx) + wetR * mx;")
w("out1 = o1;")
w("out2 = o2;")
w("// inviluppo dell'uscita (come la CV Out del modulo)")
w("lv = max(abs(o1), abs(o2));")
w("envL = (lv > envL) ? lv : envL * 0.9995;")
w("out3 = envL;")

open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tangle_space.genexpr"), "w").write("\n".join(L) + "\n")
print(len(L), "righe")
