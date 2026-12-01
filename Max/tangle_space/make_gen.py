"""Tangle Space v2: genera tangle_space.genexpr.

Ricostruzione basata sulla lezione di Tom Erbe sul Plexiphon (Perfect Circuit, 16 ottobre 2026) e sul manuale;
codice originale. Architettura per canale:
  8 linee -> filtro e diffusione nell'anello ("materiale") -> matrice a farfalla di 3 stadi di rotazioni
  (theta = 45° = somme e differenze di Hadamard; theta = 0 = percorsi tagliati) -> permutazione ciclica
  (linea i-1 -> linea i) -> retroazione con compressore (oltre il 100% = sustain) -> scrittura.
  Plexus: theta da 45° a 0. A 0° il segnale attraversa le 8 linee in serie: un'unica eco col periodo = somma.
  Ingresso e uscita passano da tutte le linee (riverbero) a una sola entrata e una sola uscita (eco).
  Couple: reti L e R identiche (a 0 il mono resta mono); la linea i di L si scambia con la i+3 di R, rotazione fino a 90°.
  Color: equalizzatore d'uscita a scaffale (inclinazione), neutro intorno alle ore 14.
  Prime riflessioni che crescono con Size, scorrelate dalla rete; nessun pre-delay.
Ogni passaggio della matrice è ortogonale, quindi la rete è stabile per ogni Plexus e Couple.
"""
import os

K = 8
# rapporti di lunghezza: ricerca combinatoria (somme di 1-3 linee e multipli 2x, 3x distanziati >= 0,21%)
RAT = [1.0, 0.986, 0.9619, 0.8778, 0.8259, 0.7355, 0.6073, 0.5484]
RSUM = sum(RAT)
PERM_SIGN = [1, -1, 1, 1, -1, 1, -1, -1]      # segni del giro ciclico
IN_SIGN = [1, -1, 1, -1, -1, 1, -1, 1]
OUT_L = [1, 1, -1, -1, 1, -1, 1, -1]
OUT_R = [1, -1, -1, 1, -1, -1, 1, 1]
RATE = [0.11, 0.17, 0.23, 0.29, 0.37, 0.43, 0.53, 0.61]
APMS = [1.13, 1.37, 1.61, 1.79, 2.03, 2.29, 2.53, 2.71]          # allpass nell'anello, ms
ER = {"L": [(0.31, 0.8), (0.47, -0.65), (0.59, 0.55), (0.73, -0.45), (0.89, 0.35), (1.0, -0.28)],
      "R": [(0.29, -0.8), (0.43, 0.65), (0.61, -0.55), (0.69, 0.45), (0.83, -0.35), (0.97, 0.28)]}
DMAX = 96000

L = []
w = L.append
w("// Tangle Space v2: rete 8x8 a farfalla, dal riverbero all'eco tagliando i percorsi.")
w("// Basato sulla lezione di Tom Erbe sul Plexiphon (2026) e sul manuale Make Noise; codice originale.")
w("// Generato da make_gen.py: non modificare a mano.")
w("")
w("onepole_lp(x, fc) { History z(0); a = 1 - exp(-twopi * clip(fc, 10, samplerate * 0.45) / samplerate); z += a * (x - z); return z; }")
w("")
for ch in "LR":
    for i in range(K):
        w(f"Delay d{ch}{i}({DMAX});")
        w(f"Delay ap{ch}{i}(4800);")
    w(f"Delay er{ch}(48000);")
w("History envc(0), grs(1), envo(0);")
w("")
for p in ["Param level(1, min=0, max=2);", "Param mixp(0.5, min=0, max=1);", "Param couple(0.3, min=0, max=1);",
          "Param plexus(0.3, min=0, max=1);", "Param sizep(0.5, min=0, max=1);", "Param diffuse(0.4, min=0, max=1);",
          "Param decayp(0.5, min=0, max=1);", "Param colorp(0.65, min=0, max=1);", "Param skew(0, min=0, max=1);",
          "Param skewmode(0, min=0, max=1);", "Param sendp(1, min=0, max=1);"]:
    w(p)
w("")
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
w("// ingresso: guadagno oltre 1 con saturazione morbida, send (non tocca il mix)")
w("xL = tanh(in1 * level);")
w("xR = tanh(in2 * level);")
w("sL = xL * snd; sR = xR * snd;")
w("")
w("// materiale nell'anello: Diffuse toglie acuti e aumenta la diffusione insieme")
w("damp = 16000 * pow(1500 / 16000, dif);")
w("apg = dif * 0.6;")
w("t60 = 0.3 * pow(100, dec);                 // da 0,3 a 30 s")
w("over = (dec > 0.92) ? (dec - 0.92) * 0.6 : 0;   // oltre il 100%: sustain controllato dal compressore")
w("phs = elapsed / samplerate;")
for ch in "LR":
    w(f"// ---------------- rete {ch}")
    w(f"tot{ch} = mstosamps(5 * pow(480, sz{ch}));      // lunghezza dell'anello: da 5 ms a 2,4 s")
    w(f"th{ch} = pow(1 - p{ch}, 1.8) * (1 - p{ch} * 0.12 * sin(p{ch} * 9)) * pi * 0.25;   // curva 1,8 + irregolarità volute")
    w(f"q{ch} = p{ch};                                  // ingresso/uscita si stringono presto: grappoli leggibili")
    w(f"mod{ch} = (1 - p{ch}) * min(mstosamps(0.35), tot{ch} * 0.004);   // modulazione scalata con Size")
    w(f"aps{ch} = clip(tot{ch} / mstosamps(220), 0.05, 1);                 // allpass scalati con Size")
    w(f"apg{ch} = apg * (1 - p{ch});                                        // meno diffusione verso l'eco")
    for i in range(K):
        w(f"len{ch}{i} = max(tot{ch} * {RAT[i] / RSUM:.6f} + mod{ch} * sin(twopi * {RATE[i]} * phs + {i}), 4);")
        w(f"y{ch}{i} = d{ch}{i}.read(len{ch}{i}, interp=\"linear\");")
        w(f"y{ch}{i} = onepole_lp(y{ch}{i}, damp);")
        # allpass di Schroeder nell'anello
        w(f"v{ch}{i} = ap{ch}{i}.read(max(mstosamps({APMS[i]:.3f}) * aps{ch}, 2));")
        w(f"u{ch}{i} = y{ch}{i} + apg{ch} * v{ch}{i};")
        w(f"ap{ch}{i}.write(u{ch}{i});")
        w(f"y{ch}{i} = v{ch}{i} - apg{ch} * u{ch}{i};")
        w(f"g{ch}{i} = min(pow(10, -3 * len{ch}{i} / (t60 * samplerate)) + over, 1.15);")
    # farfalla a tre stadi
    w(f"cb{ch} = cos(th{ch}); sb{ch} = sin(th{ch});")
    cur = [f"y{ch}{i}" for i in range(K)]
    for st, span in enumerate((1, 2, 4)):
        nxt = list(cur)
        for a in range(K):
            if a & span:
                continue
            b = a + span
            w(f"m{ch}{st}_{a} = cb{ch} * {cur[a]} + sb{ch} * {cur[b]};")
            w(f"m{ch}{st}_{b} = -sb{ch} * {cur[a]} + cb{ch} * {cur[b]};")
            nxt[a], nxt[b] = f"m{ch}{st}_{a}", f"m{ch}{st}_{b}"
        cur = nxt
    # permutazione ciclica: la linea i riceve dalla i-1
    for i in range(K):
        w(f"z{ch}{i} = {PERM_SIGN[i]} * {cur[(i - 1) % K]} * g{ch}{i};")
w("// compressore nell'anello (tiene il sustain oltre il 100%)")
e2 = " + ".join(f"z{ch}{i} * z{ch}{i}" for ch in "LR" for i in range(K))
w(f"e2 = ({e2}) / 16;")
w("envc += ((e2 > envc) ? 0.002 : 0.00005) * (e2 - envc);")
w("rms = sqrt(envc);")
w("gr = (rms > 0.35) ? 0.35 / rms : 1;")
w("grs += (gr - grs) * ((gr < grs) ? 0.01 : 0.0003);")
w("// couple: percorsi incrociati fra le due reti (rotazione, ortogonale)")
w("ph = cpl * pi * 0.5; cc = cos(ph); ss = sin(ph);   // fino a 90°: il percorso incrociato sostituisce quello interno")
for i in range(K):                      # la linea i di L si accoppia con la linea i+3 di R: lunghezze diverse, simmetria rotta
    j = (i + 3) % K
    sgn = "" if i % 2 == 0 else "-"
    w(f"wL{i} = (cc * zL{i} + {sgn}ss * zR{j}) * grs;")
    w(f"wR{j} = (-{sgn}ss * zL{i} + cc * zR{j}) * grs;".replace("--", ""))
w("// scrittura: con plexus basso l'ingresso entra in tutte le linee, con plexus alto solo nella prima")
for ch in "LR":
    for i in range(K):
        wt = f"((1 - q{ch}) * {IN_SIGN[i]} * 0.3536" + (f" + q{ch})" if i == 0 else ")")
        w(f"d{ch}{i}.write(w{ch}{i} + s{ch} * {wt});")
w("// uscita: da tutte le linee (riverbero) a una sola uscita, la fine della catena (eco)")
for ch, sg in (("L", OUT_L), ("R", OUT_L)):            # reti identiche: a couple 0 il mono resta mono
    terms = " + ".join(f"((1 - q{ch}) * {sg[i]} * 0.3536" + (f" + q{ch})" if i == K - 1 else ")") + f" * y{ch}{i}" for i in range(K))
    w(f"wet{ch} = {terms};")
w("// prime riflessioni: crescono con Size, tempi scorrelati dalla rete, più presenti verso il riverbero")
for ch in "LR":
    w(f"er{ch}.write(s{ch});")
    w(f"ert{ch} = min(tot{ch} * 0.09, 47000);")
    taps = " + ".join(f"{g} * er{ch}.read(ert{ch} * {t})" for t, g in ER["L"])
    w(f"wet{ch} += (1 - q{ch}) * 0.25 * ({taps});")
w("// Color: equalizzatore d'uscita a scaffale, neutro a 0.65 (ore 14). Sotto: bassi su, acuti giù; sopra: il contrario, più dolce")
for ch in "LR":
    w(f"tl{ch} = (co{ch} - 0.65) / ((co{ch} < 0.65) ? 0.65 : 0.35);")
    w(f"glo{ch} = dbtoa(-12 * tl{ch});")
    w(f"ghi{ch} = dbtoa((tl{ch} > 0 ? 8 : 12) * tl{ch});")
    w(f"flo{ch} = 220 * (1 + 0.5 * tl{ch});")
    w(f"fhi{ch} = 2800 * (1 - 0.3 * tl{ch});")
    w(f"lo{ch} = onepole_lp(wet{ch}, flo{ch});")
    w(f"hi{ch} = wet{ch} - onepole_lp(wet{ch}, fhi{ch});")
    w(f"wet{ch} = wet{ch} + (glo{ch} - 1) * lo{ch} + (ghi{ch} - 1) * hi{ch};")
w("mx = slide(mixp, 1000, 1000);")
w("o1 = xL * (1 - mx) + wetL * mx;")
w("o2 = xR * (1 - mx) + wetR * mx;")
w("out1 = o1;")
w("out2 = o2;")
w("lv = max(abs(o1), abs(o2));")
w("envo = (lv > envo) ? lv : envo * 0.9995;")
w("out3 = envo;")

open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tangle_space.genexpr"), "w").write("\n".join(L) + "\n")
print(len(L), "righe")
