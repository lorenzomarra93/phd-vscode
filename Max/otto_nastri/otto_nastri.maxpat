{
 "patcher": {
  "fileversion": 1,
  "appversion": {
   "major": 9,
   "minor": 0,
   "revision": 7,
   "architecture": "x64",
   "modernui": 1
  },
  "classnamespace": "box",
  "rect": [
   60.0,
   40.0,
   900.0,
   998.0
  ],
  "openinpresentation": 1,
  "default_fontsize": 12.0,
  "default_fontface": 0,
  "default_fontname": "Arial",
  "gridsize": [
   15.0,
   15.0
  ],
  "boxes": [
   {
    "box": {
     "maxclass": "newobj",
     "text": "gen~",
     "numinlets": 1,
     "numoutlets": 16,
     "outlettype": [
      "signal",
      "signal",
      "signal",
      "signal",
      "signal",
      "signal",
      "signal",
      "signal",
      "signal",
      "signal",
      "signal",
      "signal",
      "signal",
      "signal",
      "signal",
      "signal"
     ],
     "patching_rect": [
      40,
      900,
      900,
      22
     ],
     "patcher": {
      "fileversion": 1,
      "appversion": {
       "major": 9,
       "minor": 0,
       "revision": 7,
       "architecture": "x64",
       "modernui": 1
      },
      "classnamespace": "dsp.gen",
      "rect": [
       100.0,
       100.0,
       1100.0,
       740.0
      ],
      "gridsize": [
       15.0,
       15.0
      ],
      "boxes": [
       {
        "box": {
         "id": "obj-1",
         "maxclass": "newobj",
         "text": "in 1",
         "numinlets": 0,
         "numoutlets": 1,
         "outlettype": [
          ""
         ],
         "patching_rect": [
          20.0,
          14.0,
          34.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-2",
         "maxclass": "codebox",
         "code": "// nastri_lettura.genexpr - Otto nastri, primo gen~: lettura dei due file con grani lunghi (Max 9)\n// Uscite 1-8: flusso A delle voci 1-8; uscite 9-16: flusso B delle voci 1-8.\n// Ogni coppia A/B va in un fluid.audiotransport~, che fa il passaggio fra gli spettri.\n//\n// Grani lunghi alla Arbhar: 1-4 grani sovrapposti per voce (Intensita'), 0,1-4 s (Grano),\n//   dissolvenze morbide (Forma: 0 = Hann, 1 = quasi rettangolare con dissolvenze brevi);\n//   ogni grano legge A e B nello stesso punto relativo, cosi' i due flussi restano allineati.\n// Varispeed: la velocita' di lettura porta la nota di ciascun file all'altezza della voce\n//   (Fondamentale, Slop verso la scala, Vibrato, Vita, Wow e Flutter del nastro).\n// Grani in fase: un grano nuovo parte dal punto in cui il grano precedente della voce e' in fase con lui\n//   (prima un numero intero di periodi, poi la giuntura cercata WSOLA entro mezzo periodo: Verhelst e Roelands 1993)\n//   (spostato di un numero intero di periodi del campione, period = sr del file / nota del file), cosi' le\n//   dissolvenze si sommano come un nastro continuo e non si cancellano; somma normalizzata sulle finestre.\n// Livella: ogni grano misura il proprio volume (inseguitore di ~80 ms sul segnale letto, prima della finestra)\n//   e viene corretto verso il livello comune dei campioni (-12 dBFS), fra -12 e +12 dB: i saltelli dovuti al\n//   volume del file che cresce e cala dentro il tratto letto spariscono. Il grano nuovo parte dalla misura\n//   del grano precedente della voce. 0 = nessuna correzione.\n//   Poi la somma dei grani: il suo volume (inseguitore di ~50 ms) e' riportato a quello atteso, la media dei\n//   volumi dei grani pesata dalle finestre, fra -6 e +6 dB. Corregge i cali nelle dissolvenze quando due\n//   grani non sono davvero in fase (intonazione del file che si muove, vibrato).\n// Appiattisci: ogni grano legge alla velocita' che porta la nota LOCALE del file (traccia in cent rispetto alla\n//   nota del file, buffer~ on_A_f0 / on_B_f0, da fluid.bufpitch~ ripulita da otto_nastri.js, una finestra ogni\n//   hopf0 campioni) all'altezza della voce: i grani sovrapposti escono alla stessa frequenza e non battono fra\n//   loro (con un'intonazione che deriva di +-20 cent i battimenti davano saltelli di 2,5 dB a ogni grano).\n// Freeze: la posizione si ferma (niente scorrimento ne' dispersione).\n// Strike: i grani in corso si chiudono in 20 ms e ne parte uno nuovo con un attacco di 5 ms.\n\nParam pos(0.5, min=0, max=1);\nParam scan(0, min=-1, max=1);\nParam freeze(0, min=0, max=1);\nParam disp(0, min=0, max=2000);\nParam grano(1500, min=100, max=4000);\nParam intens(2, min=1, max=4);\nParam forma(0.6, min=0, max=1);\nParam spread(0.25, min=0, max=1);\nParam slop(0, min=0, max=1);\nParam vib(0, min=0, max=1);\nParam life(0.15, min=0, max=1);\nParam wow(0.2, min=0, max=1);\nParam flutter(0.15, min=0, max=1);\nParam freq(261.626, min=20, max=4000);\nParam seed(1);\nParam strike(0);\nParam deg1(0);\nParam deg2(0);\nParam deg3(0);\nParam deg4(0);\nParam deg5(0);\nParam deg6(0);\nParam deg7(0);\nParam deg8(0);\nParam mapA(0);\nParam mapB(1);\nParam rootA(261.626);\nParam rootB(261.626);\nParam srA(48000);\nParam srB(48000);\nParam gainA(1);\nParam gainB(1);\nParam livella(0.7, min=0, max=1);\nParam appiatt(1, min=0, max=1);\nParam f0okA(0);\nParam f0okB(0);\nParam hopf0(256);\n\nBuffer bA(\"on_A\");\nBuffer bB(\"on_B\");\nBuffer fA(\"on_A_f0\");\nBuffer fB(\"on_B_f0\");\n\nData rng(8);\nData drift(8);\nData dtar(8);\nData dtim(8);\nData jit(8);\nData jtar(8);\nData jtim(8);\nData vph(8);\nData vrate(8);\nData wph(8);\nData wrate(8);\nData fph(8);\nData frate(8);\nData poff(8);\nData degs(8);\nData degt(8);\nData gclk(8);\nData glast(8);\nData oa(8);\nData ob(8);\n// grani: 8 voci x 6 posti\nData gage(48);\nData gdur(48);\nData gfi(48);\nData gfo(48);\nData gia(48);\nData gib(48);\nData gea(48);\nData geb(48);\nData poa(8);\nData pob(8);\nData gca(8);\nData gcb(8);\nData rts(2);\nData srs(2);\nData lens(2);\nData gns(2);\nData mps(2);\n\nHistory lastseed(-1);\nHistory laststrike(0);\nHistory scanpos(0);\nHistory sm_pos(0.5);\nHistory sm_slop(0);\nHistory sm_freq(261.626);\n\nM = 2147483647;\nsr = samplerate;\nc30 = 1 - exp(-1 / (0.03 * sr));\nc150 = 1 - exp(-1 / (0.15 * sr));\ncl80 = 1 - exp(-1 / (0.08 * sr));\ncl50 = 1 - exp(-1 / (0.05 * sr));\ncdr = 1 - exp(-1 / (0.9 * sr));\ncj = 1 - exp(-1 / (0.06 * sr));\n\npoke(mps, mapA, 0);\npoke(mps, mapB, 1);\npoke(rts, max(rootA, 1), 0);\npoke(rts, max(rootB, 1), 1);\npoke(srs, max(srA, 1), 0);\npoke(srs, max(srB, 1), 1);\npoke(lens, max(dim(bA), 1), 0);\npoke(lens, max(dim(bB), 1), 1);\npoke(gns, gainA, 0);\npoke(gns, gainB, 1);\n\n// ---------------------------------------------------------------- nuovo caso\nif (seed != lastseed) {\n\tfor (i = 0; i < 8; i += 1) {\n\t\tx = (floor(abs(seed)) * 7919 + (i + 1) * 104729) % (M - 1) + 1;\n\t\tfor (w = 0; w < 4; w += 1) {\n\t\t\tx = (x * 16807) % M;\n\t\t}\n\t\tx = (x * 16807) % M;\n\t\tpoke(vrate, 4.6 + 1.2 * x / M, i);\n\t\tx = (x * 16807) % M;\n\t\tpoke(vph, x / M, i);\n\t\tx = (x * 16807) % M;\n\t\tpoke(wrate, 0.3 + 0.6 * x / M, i);\n\t\tx = (x * 16807) % M;\n\t\tpoke(wph, x / M, i);\n\t\tx = (x * 16807) % M;\n\t\tpoke(frate, 6 + 4 * x / M, i);\n\t\tx = (x * 16807) % M;\n\t\tpoke(fph, x / M, i);\n\t\tx = (x * 16807) % M;\n\t\tpoke(poff, x / M - 0.5, i);\n\t\tx = (x * 16807) % M;\n\t\tpoke(gclk, x / M * 0.2 * sr, i);\n\t\tpoke(glast, -1, i);\n\t\tpoke(gca, 1, i);\n\t\tpoke(gcb, 1, i);\n\t\tpoke(rng, x, i);\n\t\tpoke(dtim, 0, i);\n\t\tpoke(jtim, 0, i);\n\t}\n\tlastseed = seed;\n}\n\n// ---------------------------------------------------------------- controlli\npo = sm_pos + (pos - sm_pos) * c30;\nsm_pos = po;\nsl = sm_slop + (slop - sm_slop) * c30;\nsm_slop = sl;\nfr0 = sm_freq + (freq - sm_freq) * c30;\nsm_freq = fr0;\nfz = freeze > 0.5;\nscp = scanpos;\nif (fz == 0) {\n\tscp = scanpos + scan * 0.1 / sr;\n\tscp = scp - floor(scp);\n}\nscanpos = scp;\ndsp_ms = (fz == 0) ? disp : 0;\n\npoke(degt, deg1, 0);\npoke(degt, deg2, 1);\npoke(degt, deg3, 2);\npoke(degt, deg4, 3);\npoke(degt, deg5, 4);\npoke(degt, deg6, 5);\npoke(degt, deg7, 6);\npoke(degt, deg8, 7);\n\nt1 = clamp(sl / 0.6, 0, 1);\namp_dr = 60 * t1 * t1 * (3 - 2 * t1);\nt2 = clamp((sl - 0.45) / 0.55, 0, 1);\nq = t2 * t2 * (3 - 2 * t2);\n\ngdurs = clamp(grano, 100, 4000) * 0.001 * sr;\nffrac = 0.5 - 0.45 * clamp(forma, 0, 1);\nfos = max(gdurs * ffrac, 0.005 * sr);\ninten = clamp(intens, 1, 4);\npasso = max((gdurs - fos) / inten, 0.01 * sr);\n\n// strike: chiude i grani in corso in 20 ms e fa ripartire subito tutte le voci\ncolpo = 0;\nif (strike != laststrike) {\n\tcolpo = 1;\n\tlaststrike = strike;\n\tfor (j = 0; j < 48; j += 1) {\n\t\tag = peek(gage, j);\n\t\tdu = peek(gdur, j);\n\t\tif (ag < du) {\n\t\t\tfo2 = min(0.02 * sr, du - ag);\n\t\t\tpoke(gfo, fo2, j);\n\t\t\tpoke(gdur, ag + fo2, j);\n\t\t}\n\t}\n}\n\nfor (i = 0; i < 8; i += 1) {\n\tx = peek(rng, i);\n\n\t// deriva lenta (Slop) e instabilita' veloce (Vita)\n\ttm = peek(dtim, i) - 1;\n\tif (tm <= 0) {\n\t\tx = (x * 16807) % M;\n\t\tpoke(dtar, 2 * x / M - 1, i);\n\t\tx = (x * 16807) % M;\n\t\ttm = sr * (0.4 + 1.6 * x / M);\n\t}\n\tpoke(dtim, tm, i);\n\tdv = peek(drift, i);\n\tdv = dv + (peek(dtar, i) - dv) * cdr;\n\tpoke(drift, dv, i);\n\ttm = peek(jtim, i) - 1;\n\tif (tm <= 0) {\n\t\tx = (x * 16807) % M;\n\t\tpoke(jtar, 2 * x / M - 1, i);\n\t\tx = (x * 16807) % M;\n\t\ttm = sr * (0.04 + 0.08 * x / M);\n\t}\n\tpoke(jtim, tm, i);\n\tjv = peek(jit, i);\n\tjv = jv + (peek(jtar, i) - jv) * cj;\n\tpoke(jit, jv, i);\n\n\tdg = peek(degs, i);\n\tdg = dg + (peek(degt, i) - dg) * c150;\n\tpoke(degs, dg, i);\n\n\tvp = peek(vph, i) + peek(vrate, i) / sr;\n\tvp = vp - floor(vp);\n\tpoke(vph, vp, i);\n\twp = peek(wph, i) + peek(wrate, i) / sr;\n\twp = wp - floor(wp);\n\tpoke(wph, wp, i);\n\tfp = peek(fph, i) + peek(frate, i) / sr;\n\tfp = fp - floor(fp);\n\tpoke(fph, fp, i);\n\n\tcents = (1 - q) * amp_dr * dv + q * dg + vib * 18 * sin(twopi * vp) + life * 7 * jv\n\t\t+ wow * 25 * sin(twopi * wp) + flutter * 6 * sin(twopi * fp);\n\tf = clamp(fr0 * pow(2, cents / 1200), 1, sr * 0.45);\n\n\t// ------------------------------------------------ nuovo grano\n\tgc = peek(gclk, i) - 1;\n\tif (colpo > 0) {\n\t\tgc = 0;\n\t}\n\tif (gc <= 0) {\n\t\tslot = -1;\n\t\tfor (k = 0; k < 6; k += 1) {\n\t\t\tif (slot < 0) {\n\t\t\t\tif (peek(gage, i * 6 + k) >= peek(gdur, i * 6 + k)) {\n\t\t\t\t\tslot = k;\n\t\t\t\t}\n\t\t\t}\n\t\t}\n\t\tif (slot >= 0) {\n\t\t\tgi = i * 6 + slot;\n\t\t\tx = (x * 16807) % M;\n\t\t\tjt = (2 * x / M - 1) * dsp_ms * 0.001;\n\t\t\tpr = po + spread * peek(poff, i) * 0.5 + scp;\n\t\t\tpr = pr - floor(pr);\n\t\t\tla = peek(lens, 0);\n\t\t\tlb = peek(lens, 1);\n\t\t\tta = wrap(pr * la + jt * peek(srs, 0), 0, la);\n\t\t\ttb = wrap(pr * lb + jt * peek(srs, 1), 0, lb);\n\t\t\tgl = peek(glast, i);\n\t\t\tif (colpo == 0 && gl >= 0) {\n\t\t\t\tif (peek(gage, gl) < peek(gdur, gl)) {\n\t\t\t\t\tra0 = peek(gia, gl);\n\t\t\t\t\trb0 = peek(gib, gl);\n\t\t\t\t\tcza = 0;\n\t\t\t\t\tczb = 0;\n\t\t\t\t\tif (peek(mps, 0) < 0.5) {\n\t\t\t\t\t\tif (f0okA > 0.5) {\n\t\t\t\t\t\t\tcza = peek(fA, ra0 / hopf0, 0, interp=\"linear\", boundmode=\"clamp\");\n\t\t\t\t\t\t}\n\t\t\t\t\t}\n\t\t\t\t\telse {\n\t\t\t\t\t\tif (f0okB > 0.5) {\n\t\t\t\t\t\t\tcza = peek(fB, ra0 / hopf0, 0, interp=\"linear\", boundmode=\"clamp\");\n\t\t\t\t\t\t}\n\t\t\t\t\t}\n\t\t\t\t\tif (peek(mps, 1) < 0.5) {\n\t\t\t\t\t\tif (f0okA > 0.5) {\n\t\t\t\t\t\t\tczb = peek(fA, rb0 / hopf0, 0, interp=\"linear\", boundmode=\"clamp\");\n\t\t\t\t\t\t}\n\t\t\t\t\t}\n\t\t\t\t\telse {\n\t\t\t\t\t\tif (f0okB > 0.5) {\n\t\t\t\t\t\t\tczb = peek(fB, rb0 / hopf0, 0, interp=\"linear\", boundmode=\"clamp\");\n\t\t\t\t\t\t}\n\t\t\t\t\t}\n\t\t\t\t\tpa = peek(srs, 0) / (peek(rts, 0) * pow(2, cza / 1200));\n\t\t\t\t\tpb = peek(srs, 1) / (peek(rts, 1) * pow(2, czb / 1200));\n\t\t\t\t\tda = ta - ra0;\n\t\t\t\t\tda = da - la * floor(da / la + 0.5);\n\t\t\t\t\tdb = tb - rb0;\n\t\t\t\t\tdb = db - lb * floor(db / lb + 0.5);\n\t\t\t\t\tta = wrap(ra0 + pa * floor(da / pa + 0.5), 0, la);\n\t\t\t\t\ttb = wrap(rb0 + pb * floor(db / pb + 0.5), 0, lb);\n\t\t\t\t\t// giuntura cercata (WSOLA): entro mezzo periodo, il punto la cui forma d'onda somiglia di piu'\n\t\t\t\t\t// a quella che il grano in corso sta per leggere (correlazione su un periodo, passo 2 campioni)\n\t\t\t\t\tfor (st2 = 0; st2 < 2; st2 += 1) {\n\t\t\t\t\t\tpp = (st2 == 0) ? pa : pb;\n\t\t\t\t\t\tr0 = (st2 == 0) ? ra0 : rb0;\n\t\t\t\t\t\tt0 = (st2 == 0) ? ta : tb;\n\t\t\t\t\t\tbsel = peek(mps, st2);\n\t\t\t\t\t\tll = min(floor(pp), 1200);\n\t\t\t\t\t\thalf = floor(pp * 0.5);\n\t\t\t\t\t\tbest = t0;\n\t\t\t\t\t\tbestc = -1000000;\n\t\t\t\t\t\tfor (cc = -half; cc <= half; cc += 2) {\n\t\t\t\t\t\t\tnum = 0;\n\t\t\t\t\t\t\ten = 0;\n\t\t\t\t\t\t\tfor (jj = 0; jj < ll; jj += 2) {\n\t\t\t\t\t\t\t\t// dichiarate prima dell'if: in GenExpr una variabile nata in un ramo non esiste fuori\n\t\t\t\t\t\t\t\tx1 = 0;\n\t\t\t\t\t\t\t\tx2 = 0;\n\t\t\t\t\t\t\t\tif (bsel < 0.5) {\n\t\t\t\t\t\t\t\t\tx1 = peek(bA, r0 + jj, 0, boundmode=\"wrap\");\n\t\t\t\t\t\t\t\t\tx2 = peek(bA, t0 + cc + jj, 0, boundmode=\"wrap\");\n\t\t\t\t\t\t\t\t}\n\t\t\t\t\t\t\t\telse {\n\t\t\t\t\t\t\t\t\tx1 = peek(bB, r0 + jj, 0, boundmode=\"wrap\");\n\t\t\t\t\t\t\t\t\tx2 = peek(bB, t0 + cc + jj, 0, boundmode=\"wrap\");\n\t\t\t\t\t\t\t\t}\n\t\t\t\t\t\t\t\tnum = num + x1 * x2;\n\t\t\t\t\t\t\t\ten = en + x2 * x2;\n\t\t\t\t\t\t\t}\n\t\t\t\t\t\t\tsc = num / sqrt(en + 0.000000000001);\n\t\t\t\t\t\t\tif (sc > bestc) {\n\t\t\t\t\t\t\t\tbestc = sc;\n\t\t\t\t\t\t\t\tbest = t0 + cc;\n\t\t\t\t\t\t\t}\n\t\t\t\t\t\t}\n\t\t\t\t\t\tif (st2 == 0) {\n\t\t\t\t\t\t\tta = wrap(best, 0, la);\n\t\t\t\t\t\t}\n\t\t\t\t\t\telse {\n\t\t\t\t\t\t\ttb = wrap(best, 0, lb);\n\t\t\t\t\t\t}\n\t\t\t\t\t}\n\t\t\t\t}\n\t\t\t}\n\t\t\tpoke(gia, ta, gi);\n\t\t\tpoke(gib, tb, gi);\n\t\t\tia0 = 0.0625 / max(peek(gns, 0) * peek(gns, 0), 0.000001);\n\t\t\tib0 = 0.0625 / max(peek(gns, 1) * peek(gns, 1), 0.000001);\n\t\t\tif (gl >= 0) {\n\t\t\t\tia0 = peek(gea, gl);\n\t\t\t\tib0 = peek(geb, gl);\n\t\t\t}\n\t\t\tpoke(gea, ia0, gi);\n\t\t\tpoke(geb, ib0, gi);\n\t\t\tpoke(glast, gi, i);\n\t\t\tpoke(gdur, gdurs, gi);\n\t\t\tpoke(gfo, fos, gi);\n\t\t\tpoke(gfi, (colpo > 0) ? 0.005 * sr : fos, gi);\n\t\t\tpoke(gage, 0, gi);\n\t\t}\n\t\tgc = passo;\n\t}\n\tpoke(gclk, gc, i);\n\n\t// ------------------------------------------------ grani attivi: due flussi, A e B\n\tsa = 0;\n\tsb = 0;\n\tws = 0;\n\tda = 0;\n\tdb = 0;\n\tfor (k = 0; k < 6; k += 1) {\n\t\tgi = i * 6 + k;\n\t\tag = peek(gage, gi);\n\t\tdu = peek(gdur, gi);\n\t\tif (ag < du) {\n\t\t\tja = peek(gia, gi);\n\t\t\tjb = peek(gib, gi);\n\t\t\tva = 0;\n\t\t\tvb = 0;\n\t\t\tif (peek(mps, 0) < 0.5) {\n\t\t\t\tva = peek(bA, ja, 0, interp=\"linear\", boundmode=\"wrap\");\n\t\t\t}\n\t\t\telse {\n\t\t\t\tva = peek(bB, ja, 0, interp=\"linear\", boundmode=\"wrap\");\n\t\t\t}\n\t\t\tif (peek(mps, 1) < 0.5) {\n\t\t\t\tvb = peek(bA, jb, 0, interp=\"linear\", boundmode=\"wrap\");\n\t\t\t}\n\t\t\telse {\n\t\t\t\tvb = peek(bB, jb, 0, interp=\"linear\", boundmode=\"wrap\");\n\t\t\t}\n\t\t\tui = clamp(ag / max(peek(gfi, gi), 1), 0, 1);\n\t\t\tuo = clamp((du - ag) / max(peek(gfo, gi), 1), 0, 1);\n\t\t\twi = sin(halfpi * ui);\n\t\t\two = sin(halfpi * uo);\n\t\t\twg = wi * wi * wo * wo;\n\t\t\tqa = peek(gea, gi) + (va * va - peek(gea, gi)) * cl80;\n\t\t\tqb = peek(geb, gi) + (vb * vb - peek(geb, gi)) * cl80;\n\t\t\tpoke(gea, qa, gi);\n\t\t\tpoke(geb, qb, gi);\n\t\t\tla_g = clamp(0.25 / max(peek(gns, 0), 0.000001) / sqrt(max(qa, 0.0000000001)), 0.25, 4);\n\t\t\tlb_g = clamp(0.25 / max(peek(gns, 1), 0.000001) / sqrt(max(qb, 0.0000000001)), 0.25, 4);\n\t\t\tka = mix(1, la_g, livella);\n\t\t\tkb = mix(1, lb_g, livella);\n\t\t\tsa = sa + wg * va * ka;\n\t\t\tsb = sb + wg * vb * kb;\n\t\t\tda = da + wg * sqrt(qa) * ka;\n\t\t\tdb = db + wg * sqrt(qb) * kb;\n\t\t\tws = ws + wg;\n\t\t\tcla = 0;\n\t\t\tclb = 0;\n\t\t\tif (peek(mps, 0) < 0.5) {\n\t\t\t\tif (f0okA > 0.5) {\n\t\t\t\t\tcla = peek(fA, ja / hopf0, 0, interp=\"linear\", boundmode=\"clamp\");\n\t\t\t\t}\n\t\t\t}\n\t\t\telse {\n\t\t\t\tif (f0okB > 0.5) {\n\t\t\t\t\tcla = peek(fB, ja / hopf0, 0, interp=\"linear\", boundmode=\"clamp\");\n\t\t\t\t}\n\t\t\t}\n\t\t\tif (peek(mps, 1) < 0.5) {\n\t\t\t\tif (f0okA > 0.5) {\n\t\t\t\t\tclb = peek(fA, jb / hopf0, 0, interp=\"linear\", boundmode=\"clamp\");\n\t\t\t\t}\n\t\t\t}\n\t\t\telse {\n\t\t\t\tif (f0okB > 0.5) {\n\t\t\t\t\tclb = peek(fB, jb / hopf0, 0, interp=\"linear\", boundmode=\"clamp\");\n\t\t\t\t}\n\t\t\t}\n\t\t\tra = f / (peek(rts, 0) * pow(2, cla * appiatt / 1200)) * peek(srs, 0) / sr;\n\t\t\trb = f / (peek(rts, 1) * pow(2, clb * appiatt / 1200)) * peek(srs, 1) / sr;\n\t\t\tpoke(gia, wrap(ja + ra, 0, peek(lens, 0)), gi);\n\t\t\tpoke(gib, wrap(jb + rb, 0, peek(lens, 1)), gi);\n\t\t\tpoke(gage, ag + 1, gi);\n\t\t}\n\t}\n\tnrm = 1 / max(ws, 0.25);\n\tya = sa * nrm;\n\tyb = sb * nrm;\n\tpa2 = peek(poa, i) + (ya * ya - peek(poa, i)) * cl50;\n\tpb2 = peek(pob, i) + (yb * yb - peek(pob, i)) * cl50;\n\tpoke(poa, pa2, i);\n\tpoke(pob, pb2, i);\n\tca = 1;\n\tcb = 1;\n\tif (ws > 0.05 && pa2 > 0.0000000001) {\n\t\tca = clamp(da * nrm / sqrt(pa2), 0.5, 2);\n\t}\n\tif (ws > 0.05 && pb2 > 0.0000000001) {\n\t\tcb = clamp(db * nrm / sqrt(pb2), 0.5, 2);\n\t}\n\tga2 = peek(gca, i) + (mix(1, ca, livella) - peek(gca, i)) * cl50;\n\tgb2 = peek(gcb, i) + (mix(1, cb, livella) - peek(gcb, i)) * cl50;\n\tpoke(gca, ga2, i);\n\tpoke(gcb, gb2, i);\n\tpoke(oa, ya * ga2 * peek(gns, 0), i);\n\tpoke(ob, yb * gb2 * peek(gns, 1), i);\n\tpoke(rng, x, i);\n}\n\nout1 = peek(oa, 0);\nout2 = peek(oa, 1);\nout3 = peek(oa, 2);\nout4 = peek(oa, 3);\nout5 = peek(oa, 4);\nout6 = peek(oa, 5);\nout7 = peek(oa, 6);\nout8 = peek(oa, 7);\nout9 = peek(ob, 0);\nout10 = peek(ob, 1);\nout11 = peek(ob, 2);\nout12 = peek(ob, 3);\nout13 = peek(ob, 4);\nout14 = peek(ob, 5);\nout15 = peek(ob, 6);\nout16 = peek(ob, 7);\n",
         "fontface": 0,
         "fontname": "<Monospaced>",
         "fontsize": 12.0,
         "numinlets": 0,
         "numoutlets": 16,
         "outlettype": [
          "",
          "",
          "",
          "",
          "",
          "",
          "",
          "",
          "",
          "",
          "",
          "",
          "",
          "",
          "",
          ""
         ],
         "patching_rect": [
          20.0,
          50.0,
          1000.0,
          600.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-3",
         "maxclass": "newobj",
         "text": "out 1",
         "numinlets": 1,
         "numoutlets": 0,
         "patching_rect": [
          20.0,
          670.0,
          44.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-4",
         "maxclass": "newobj",
         "text": "out 2",
         "numinlets": 1,
         "numoutlets": 0,
         "patching_rect": [
          80.0,
          670.0,
          44.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-5",
         "maxclass": "newobj",
         "text": "out 3",
         "numinlets": 1,
         "numoutlets": 0,
         "patching_rect": [
          140.0,
          670.0,
          44.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-6",
         "maxclass": "newobj",
         "text": "out 4",
         "numinlets": 1,
         "numoutlets": 0,
         "patching_rect": [
          200.0,
          670.0,
          44.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-7",
         "maxclass": "newobj",
         "text": "out 5",
         "numinlets": 1,
         "numoutlets": 0,
         "patching_rect": [
          260.0,
          670.0,
          44.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-8",
         "maxclass": "newobj",
         "text": "out 6",
         "numinlets": 1,
         "numoutlets": 0,
         "patching_rect": [
          320.0,
          670.0,
          44.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-9",
         "maxclass": "newobj",
         "text": "out 7",
         "numinlets": 1,
         "numoutlets": 0,
         "patching_rect": [
          380.0,
          670.0,
          44.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-10",
         "maxclass": "newobj",
         "text": "out 8",
         "numinlets": 1,
         "numoutlets": 0,
         "patching_rect": [
          440.0,
          670.0,
          44.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-11",
         "maxclass": "newobj",
         "text": "out 9",
         "numinlets": 1,
         "numoutlets": 0,
         "patching_rect": [
          500.0,
          670.0,
          44.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-12",
         "maxclass": "newobj",
         "text": "out 10",
         "numinlets": 1,
         "numoutlets": 0,
         "patching_rect": [
          560.0,
          670.0,
          44.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-13",
         "maxclass": "newobj",
         "text": "out 11",
         "numinlets": 1,
         "numoutlets": 0,
         "patching_rect": [
          620.0,
          670.0,
          44.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-14",
         "maxclass": "newobj",
         "text": "out 12",
         "numinlets": 1,
         "numoutlets": 0,
         "patching_rect": [
          680.0,
          670.0,
          44.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-15",
         "maxclass": "newobj",
         "text": "out 13",
         "numinlets": 1,
         "numoutlets": 0,
         "patching_rect": [
          740.0,
          670.0,
          44.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-16",
         "maxclass": "newobj",
         "text": "out 14",
         "numinlets": 1,
         "numoutlets": 0,
         "patching_rect": [
          800.0,
          670.0,
          44.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-17",
         "maxclass": "newobj",
         "text": "out 15",
         "numinlets": 1,
         "numoutlets": 0,
         "patching_rect": [
          860.0,
          670.0,
          44.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-18",
         "maxclass": "newobj",
         "text": "out 16",
         "numinlets": 1,
         "numoutlets": 0,
         "patching_rect": [
          920.0,
          670.0,
          44.0,
          22.0
         ]
        }
       }
      ],
      "lines": [
       {
        "patchline": {
         "source": [
          "obj-2",
          0
         ],
         "destination": [
          "obj-3",
          0
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-2",
          1
         ],
         "destination": [
          "obj-4",
          0
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-2",
          2
         ],
         "destination": [
          "obj-5",
          0
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-2",
          3
         ],
         "destination": [
          "obj-6",
          0
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-2",
          4
         ],
         "destination": [
          "obj-7",
          0
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-2",
          5
         ],
         "destination": [
          "obj-8",
          0
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-2",
          6
         ],
         "destination": [
          "obj-9",
          0
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-2",
          7
         ],
         "destination": [
          "obj-10",
          0
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-2",
          8
         ],
         "destination": [
          "obj-11",
          0
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-2",
          9
         ],
         "destination": [
          "obj-12",
          0
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-2",
          10
         ],
         "destination": [
          "obj-13",
          0
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-2",
          11
         ],
         "destination": [
          "obj-14",
          0
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-2",
          12
         ],
         "destination": [
          "obj-15",
          0
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-2",
          13
         ],
         "destination": [
          "obj-16",
          0
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-2",
          14
         ],
         "destination": [
          "obj-17",
          0
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-2",
          15
         ],
         "destination": [
          "obj-18",
          0
         ]
        }
       }
      ]
     },
     "id": "obj-1"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "gen~",
     "numinlets": 24,
     "numoutlets": 10,
     "outlettype": [
      "signal",
      "signal",
      "signal",
      "signal",
      "signal",
      "signal",
      "signal",
      "signal",
      "signal",
      "signal"
     ],
     "patching_rect": [
      40,
      1100,
      900,
      22
     ],
     "patcher": {
      "fileversion": 1,
      "appversion": {
       "major": 9,
       "minor": 0,
       "revision": 7,
       "architecture": "x64",
       "modernui": 1
      },
      "classnamespace": "dsp.gen",
      "rect": [
       100.0,
       100.0,
       1100.0,
       740.0
      ],
      "gridsize": [
       15.0,
       15.0
      ],
      "boxes": [
       {
        "box": {
         "id": "obj-1",
         "maxclass": "newobj",
         "text": "in 1",
         "numinlets": 0,
         "numoutlets": 1,
         "outlettype": [
          ""
         ],
         "patching_rect": [
          20.0,
          14.0,
          34.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-2",
         "maxclass": "newobj",
         "text": "in 2",
         "numinlets": 0,
         "numoutlets": 1,
         "outlettype": [
          ""
         ],
         "patching_rect": [
          60.0,
          14.0,
          34.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-3",
         "maxclass": "newobj",
         "text": "in 3",
         "numinlets": 0,
         "numoutlets": 1,
         "outlettype": [
          ""
         ],
         "patching_rect": [
          100.0,
          14.0,
          34.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-4",
         "maxclass": "newobj",
         "text": "in 4",
         "numinlets": 0,
         "numoutlets": 1,
         "outlettype": [
          ""
         ],
         "patching_rect": [
          140.0,
          14.0,
          34.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-5",
         "maxclass": "newobj",
         "text": "in 5",
         "numinlets": 0,
         "numoutlets": 1,
         "outlettype": [
          ""
         ],
         "patching_rect": [
          180.0,
          14.0,
          34.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-6",
         "maxclass": "newobj",
         "text": "in 6",
         "numinlets": 0,
         "numoutlets": 1,
         "outlettype": [
          ""
         ],
         "patching_rect": [
          220.0,
          14.0,
          34.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-7",
         "maxclass": "newobj",
         "text": "in 7",
         "numinlets": 0,
         "numoutlets": 1,
         "outlettype": [
          ""
         ],
         "patching_rect": [
          260.0,
          14.0,
          34.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-8",
         "maxclass": "newobj",
         "text": "in 8",
         "numinlets": 0,
         "numoutlets": 1,
         "outlettype": [
          ""
         ],
         "patching_rect": [
          300.0,
          14.0,
          34.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-9",
         "maxclass": "newobj",
         "text": "in 9",
         "numinlets": 0,
         "numoutlets": 1,
         "outlettype": [
          ""
         ],
         "patching_rect": [
          340.0,
          14.0,
          34.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-10",
         "maxclass": "newobj",
         "text": "in 10",
         "numinlets": 0,
         "numoutlets": 1,
         "outlettype": [
          ""
         ],
         "patching_rect": [
          380.0,
          14.0,
          34.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-11",
         "maxclass": "newobj",
         "text": "in 11",
         "numinlets": 0,
         "numoutlets": 1,
         "outlettype": [
          ""
         ],
         "patching_rect": [
          420.0,
          14.0,
          34.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-12",
         "maxclass": "newobj",
         "text": "in 12",
         "numinlets": 0,
         "numoutlets": 1,
         "outlettype": [
          ""
         ],
         "patching_rect": [
          460.0,
          14.0,
          34.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-13",
         "maxclass": "newobj",
         "text": "in 13",
         "numinlets": 0,
         "numoutlets": 1,
         "outlettype": [
          ""
         ],
         "patching_rect": [
          500.0,
          14.0,
          34.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-14",
         "maxclass": "newobj",
         "text": "in 14",
         "numinlets": 0,
         "numoutlets": 1,
         "outlettype": [
          ""
         ],
         "patching_rect": [
          540.0,
          14.0,
          34.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-15",
         "maxclass": "newobj",
         "text": "in 15",
         "numinlets": 0,
         "numoutlets": 1,
         "outlettype": [
          ""
         ],
         "patching_rect": [
          580.0,
          14.0,
          34.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-16",
         "maxclass": "newobj",
         "text": "in 16",
         "numinlets": 0,
         "numoutlets": 1,
         "outlettype": [
          ""
         ],
         "patching_rect": [
          620.0,
          14.0,
          34.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-17",
         "maxclass": "newobj",
         "text": "in 17",
         "numinlets": 0,
         "numoutlets": 1,
         "outlettype": [
          ""
         ],
         "patching_rect": [
          660.0,
          14.0,
          34.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-18",
         "maxclass": "newobj",
         "text": "in 18",
         "numinlets": 0,
         "numoutlets": 1,
         "outlettype": [
          ""
         ],
         "patching_rect": [
          700.0,
          14.0,
          34.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-19",
         "maxclass": "newobj",
         "text": "in 19",
         "numinlets": 0,
         "numoutlets": 1,
         "outlettype": [
          ""
         ],
         "patching_rect": [
          740.0,
          14.0,
          34.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-20",
         "maxclass": "newobj",
         "text": "in 20",
         "numinlets": 0,
         "numoutlets": 1,
         "outlettype": [
          ""
         ],
         "patching_rect": [
          780.0,
          14.0,
          34.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-21",
         "maxclass": "newobj",
         "text": "in 21",
         "numinlets": 0,
         "numoutlets": 1,
         "outlettype": [
          ""
         ],
         "patching_rect": [
          820.0,
          14.0,
          34.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-22",
         "maxclass": "newobj",
         "text": "in 22",
         "numinlets": 0,
         "numoutlets": 1,
         "outlettype": [
          ""
         ],
         "patching_rect": [
          860.0,
          14.0,
          34.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-23",
         "maxclass": "newobj",
         "text": "in 23",
         "numinlets": 0,
         "numoutlets": 1,
         "outlettype": [
          ""
         ],
         "patching_rect": [
          900.0,
          14.0,
          34.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-24",
         "maxclass": "newobj",
         "text": "in 24",
         "numinlets": 0,
         "numoutlets": 1,
         "outlettype": [
          ""
         ],
         "patching_rect": [
          940.0,
          14.0,
          34.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-25",
         "maxclass": "codebox",
         "code": "// nastri_uscita.genexpr - Otto nastri, secondo gen~: dopo i fluid.audiotransport~ (Max 9)\n// Ingressi 1-8: le 8 voci, gia' passate fra gli spettri di A e B; 9-16: flussi A; 17-24: flussi B.\n// Compensazione: il trasporto ottimo perde livello a meta' passaggio (-4,5 dB a 0,5, -7 dB a 0,75, misurati);\n//   per ogni voce il livello d'uscita segue quello atteso fra A e B (interpolato in dB secondo il morph\n//   della voce, m1..m8 da otto_nastri.js), con una correzione lenta (~0,3 s) fra -6 e +12 dB.\n// Uscite 1-8: una voce per uscita (mono, una sorgente dell'AmbiEncoder ciascuna); 9-10: mix stereo.\n//\n// Brillantezza: passa-basso a 12 dB/ottava, 200 Hz - 20 kHz (lo Spread lo sposta per voce).\n// Saturazione: tanh morbida con il livello compensato, come un nastro spinto.\n// Inviluppo: Suona, Attacco, Rilascio; Strike apre in 5 ms con un accento che si spegne in ~0,25 s\n//   (se Suona e' spento, Strike suona una volta e poi si spegne con il Rilascio).\n// Vita: piccola instabilita' d'ampiezza per voce.\n\nParam bright(1, min=0, max=1);\nParam spread(0.25, min=0, max=1);\nParam satur(0.2, min=0, max=1);\nParam life(0.15, min=0, max=1);\nParam suona(0, min=0, max=1);\nParam attacco(800, min=1, max=30000);\nParam rilascio(2500, min=1, max=30000);\nParam volume(0.7, min=0, max=1);\nParam larghezza(0.8, min=0, max=1);\nParam seed(1);\nParam strike(0);\nParam comp(1, min=0, max=1);\nParam m1(0);\nParam m2(0);\nParam m3(0);\nParam m4(0);\nParam m5(0);\nParam m6(0);\nParam m7(0);\nParam m8(0);\n\nData rng(8);\nData boff(8);\nData eoff(8);\nData flut(8);\nData ftar(8);\nData ftim(8);\nData s1(8);\nData s2(8);\nData envv(8);\nData colpo(8);\nData vout(8);\nData xd(8);\nData xad(8);\nData xbd(8);\nData ea(8);\nData eb(8);\nData eo(8);\nData gk(8);\nData md(8);\n\nHistory lastseed(-1);\nHistory laststrike(0);\nHistory acc(0);\nHistory sm_bright(1);\nHistory sm_sat(0.2);\nHistory sm_vol(0.7);\nHistory sm_wid(0.8);\n\nM = 2147483647;\nsr = samplerate;\nc30 = 1 - exp(-1 / (0.03 * sr));\ncf = 1 - exp(-1 / (0.3 * sr));\ncacc = exp(-1 / (0.25 * sr));\nce3 = 1 - exp(-1 / (0.3 * sr));\ncg = 1 - exp(-1 / (0.2 * sr));\npoke(xd, in1, 0);\npoke(xd, in2, 1);\npoke(xd, in3, 2);\npoke(xd, in4, 3);\npoke(xd, in5, 4);\npoke(xd, in6, 5);\npoke(xd, in7, 6);\npoke(xd, in8, 7);\npoke(xad, in9, 0);\npoke(xad, in10, 1);\npoke(xad, in11, 2);\npoke(xad, in12, 3);\npoke(xad, in13, 4);\npoke(xad, in14, 5);\npoke(xad, in15, 6);\npoke(xad, in16, 7);\npoke(xbd, in17, 0);\npoke(xbd, in18, 1);\npoke(xbd, in19, 2);\npoke(xbd, in20, 3);\npoke(xbd, in21, 4);\npoke(xbd, in22, 5);\npoke(xbd, in23, 6);\npoke(xbd, in24, 7);\npoke(md, m1, 0);\npoke(md, m2, 1);\npoke(md, m3, 2);\npoke(md, m4, 3);\npoke(md, m5, 4);\npoke(md, m6, 5);\npoke(md, m7, 6);\npoke(md, m8, 7);\n\nif (seed != lastseed) {\n\tfor (i = 0; i < 8; i += 1) {\n\t\tx = (floor(abs(seed)) * 6151 + (i + 1) * 92821) % (M - 1) + 1;\n\t\tfor (w = 0; w < 4; w += 1) {\n\t\t\tx = (x * 16807) % M;\n\t\t}\n\t\tx = (x * 16807) % M;\n\t\tpoke(boff, x / M - 0.5, i);\n\t\tx = (x * 16807) % M;\n\t\tpoke(eoff, 0.6 + 0.8 * x / M, i);\n\t\tpoke(rng, x, i);\n\t\tpoke(ftim, 0, i);\n\t\tpoke(gk, 1, i);\n\t}\n\tlastseed = seed;\n}\n\nac = acc * cacc;\nif (strike != laststrike) {\n\tlaststrike = strike;\n\tac = 0.6;\n\tfor (i = 0; i < 8; i += 1) {\n\t\tpoke(colpo, 1, i);\n\t}\n}\nacc = ac;\n\nbr = sm_bright + (bright - sm_bright) * c30;\nsm_bright = br;\nst = sm_sat + (satur - sm_sat) * c30;\nsm_sat = st;\nvo = sm_vol + (volume - sm_vol) * c30;\nsm_vol = vo;\nlw = sm_wid + (larghezza - sm_wid) * c30;\nsm_wid = lw;\n\ncr = 1 - exp(-4 / (max(rilascio, 1) * 0.001 * sr));\nc5 = 1 - exp(-4 / (0.005 * sr));\ndrive = 1 + 9 * st * st;\n\ndl = 0;\ndr = 0;\nfor (i = 0; i < 8; i += 1) {\n\tx = peek(rng, i);\n\txin = peek(xd, i);\n\txa = peek(xad, i);\n\txb = peek(xbd, i);\n\te1 = peek(ea, i) + (xa * xa - peek(ea, i)) * ce3;\n\te2 = peek(eb, i) + (xb * xb - peek(eb, i)) * ce3;\n\te3 = peek(eo, i) + (xin * xin - peek(eo, i)) * ce3;\n\tpoke(ea, e1, i);\n\tpoke(eb, e2, i);\n\tpoke(eo, e3, i);\n\tmi = clamp(peek(md, i), 0, 1);\n\tgt = 1;\n\tif (comp > 0.5 && e1 > 0.0000001 && e2 > 0.0000001 && e3 > 0.0000001) {\n\t\tatteso = pow(sqrt(e1), 1 - mi) * pow(sqrt(e2), mi);\n\t\tgt = clamp(atteso / sqrt(e3), 0.5, 4);\n\t}\n\tgv = peek(gk, i) + (gt - peek(gk, i)) * cg;\n\tpoke(gk, gv, i);\n\txin = xin * gv;\n\n\t// instabilita' d'ampiezza (Vita)\n\ttm = peek(ftim, i) - 1;\n\tif (tm <= 0) {\n\t\tx = (x * 16807) % M;\n\t\tpoke(ftar, 2 * x / M - 1, i);\n\t\tx = (x * 16807) % M;\n\t\ttm = sr * (0.2 + 0.6 * x / M);\n\t}\n\tpoke(ftim, tm, i);\n\tfv = peek(flut, i);\n\tfv = fv + (peek(ftar, i) - fv) * cf;\n\tpoke(flut, fv, i);\n\n\t// brillantezza\n\tfc = clamp(200 * pow(100, clamp(br + 0.3 * spread * peek(boff, i), 0, 1)), 20, sr * 0.45);\n\tg = tan(pi * fc / sr);\n\ta1 = 1 / (1 + g * (g + 1.2));\n\ta2 = g * a1;\n\ta3 = g * a2;\n\tic1 = peek(s1, i);\n\tic2 = peek(s2, i);\n\tv3 = xin - ic2;\n\tv1 = a1 * ic1 + a2 * v3;\n\tv2 = ic2 + a2 * ic1 + a3 * v3;\n\tpoke(s1, 2 * v1 - ic1, i);\n\tpoke(s2, 2 * v2 - ic2, i);\n\ty = (br > 0.995) ? xin : v2;\n\n\t// saturazione morbida: tanh con il guadagno scelto perche' un picco di 0,3 resti 0,3 (a 0 e' lineare)\n\tys = tanh(drive * y) / tanh(drive * 0.3) * 0.3;\n\ty = mix(y, ys, st);\n\n\t// inviluppo con Strike\n\tev = peek(envv, i);\n\tcp = peek(colpo, i);\n\ttarget = max(suona, cp);\n\tce = cr;\n\tif (target > ev) {\n\t\tce = (cp > 0) ? c5 : 1 - exp(-4 / (max(attacco * peek(eoff, i), 1) * 0.001 * sr));\n\t}\n\tev = ev + (target - ev) * ce;\n\tif (cp > 0) {\n\t\tif (ev > 0.98) {\n\t\t\tpoke(colpo, 0, i);\n\t\t}\n\t}\n\tpoke(envv, ev, i);\n\n\tyo = y * ev * (1 + ac) * dbtoa(life * 2.5 * fv) * vo;\n\tpoke(vout, yo, i);\n\tth = 0.785398 + lw * (i / 7 - 0.5) * 1.570796;\n\tdl = dl + yo * cos(th);\n\tdr = dr + yo * sin(th);\n\tpoke(rng, x, i);\n}\n\nout1 = peek(vout, 0);\nout2 = peek(vout, 1);\nout3 = peek(vout, 2);\nout4 = peek(vout, 3);\nout5 = peek(vout, 4);\nout6 = peek(vout, 5);\nout7 = peek(vout, 6);\nout8 = peek(vout, 7);\nout9 = dl * 0.35;\nout10 = dr * 0.35;\n",
         "fontface": 0,
         "fontname": "<Monospaced>",
         "fontsize": 12.0,
         "numinlets": 24,
         "numoutlets": 10,
         "outlettype": [
          "",
          "",
          "",
          "",
          "",
          "",
          "",
          "",
          "",
          ""
         ],
         "patching_rect": [
          20.0,
          50.0,
          1000.0,
          600.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-26",
         "maxclass": "newobj",
         "text": "out 1",
         "numinlets": 1,
         "numoutlets": 0,
         "patching_rect": [
          20.0,
          670.0,
          44.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-27",
         "maxclass": "newobj",
         "text": "out 2",
         "numinlets": 1,
         "numoutlets": 0,
         "patching_rect": [
          80.0,
          670.0,
          44.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-28",
         "maxclass": "newobj",
         "text": "out 3",
         "numinlets": 1,
         "numoutlets": 0,
         "patching_rect": [
          140.0,
          670.0,
          44.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-29",
         "maxclass": "newobj",
         "text": "out 4",
         "numinlets": 1,
         "numoutlets": 0,
         "patching_rect": [
          200.0,
          670.0,
          44.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-30",
         "maxclass": "newobj",
         "text": "out 5",
         "numinlets": 1,
         "numoutlets": 0,
         "patching_rect": [
          260.0,
          670.0,
          44.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-31",
         "maxclass": "newobj",
         "text": "out 6",
         "numinlets": 1,
         "numoutlets": 0,
         "patching_rect": [
          320.0,
          670.0,
          44.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-32",
         "maxclass": "newobj",
         "text": "out 7",
         "numinlets": 1,
         "numoutlets": 0,
         "patching_rect": [
          380.0,
          670.0,
          44.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-33",
         "maxclass": "newobj",
         "text": "out 8",
         "numinlets": 1,
         "numoutlets": 0,
         "patching_rect": [
          440.0,
          670.0,
          44.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-34",
         "maxclass": "newobj",
         "text": "out 9",
         "numinlets": 1,
         "numoutlets": 0,
         "patching_rect": [
          500.0,
          670.0,
          44.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-35",
         "maxclass": "newobj",
         "text": "out 10",
         "numinlets": 1,
         "numoutlets": 0,
         "patching_rect": [
          560.0,
          670.0,
          44.0,
          22.0
         ]
        }
       }
      ],
      "lines": [
       {
        "patchline": {
         "source": [
          "obj-1",
          0
         ],
         "destination": [
          "obj-25",
          0
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-2",
          0
         ],
         "destination": [
          "obj-25",
          1
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-3",
          0
         ],
         "destination": [
          "obj-25",
          2
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-4",
          0
         ],
         "destination": [
          "obj-25",
          3
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-5",
          0
         ],
         "destination": [
          "obj-25",
          4
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-6",
          0
         ],
         "destination": [
          "obj-25",
          5
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-7",
          0
         ],
         "destination": [
          "obj-25",
          6
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-8",
          0
         ],
         "destination": [
          "obj-25",
          7
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-9",
          0
         ],
         "destination": [
          "obj-25",
          8
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-10",
          0
         ],
         "destination": [
          "obj-25",
          9
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-11",
          0
         ],
         "destination": [
          "obj-25",
          10
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-12",
          0
         ],
         "destination": [
          "obj-25",
          11
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-13",
          0
         ],
         "destination": [
          "obj-25",
          12
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-14",
          0
         ],
         "destination": [
          "obj-25",
          13
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-15",
          0
         ],
         "destination": [
          "obj-25",
          14
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-16",
          0
         ],
         "destination": [
          "obj-25",
          15
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-17",
          0
         ],
         "destination": [
          "obj-25",
          16
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-18",
          0
         ],
         "destination": [
          "obj-25",
          17
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-19",
          0
         ],
         "destination": [
          "obj-25",
          18
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-20",
          0
         ],
         "destination": [
          "obj-25",
          19
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-21",
          0
         ],
         "destination": [
          "obj-25",
          20
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-22",
          0
         ],
         "destination": [
          "obj-25",
          21
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-23",
          0
         ],
         "destination": [
          "obj-25",
          22
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-24",
          0
         ],
         "destination": [
          "obj-25",
          23
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-25",
          0
         ],
         "destination": [
          "obj-26",
          0
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-25",
          1
         ],
         "destination": [
          "obj-27",
          0
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-25",
          2
         ],
         "destination": [
          "obj-28",
          0
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-25",
          3
         ],
         "destination": [
          "obj-29",
          0
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-25",
          4
         ],
         "destination": [
          "obj-30",
          0
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-25",
          5
         ],
         "destination": [
          "obj-31",
          0
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-25",
          6
         ],
         "destination": [
          "obj-32",
          0
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-25",
          7
         ],
         "destination": [
          "obj-33",
          0
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-25",
          8
         ],
         "destination": [
          "obj-34",
          0
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "obj-25",
          9
         ],
         "destination": [
          "obj-35",
          0
         ]
        }
       }
      ]
     },
     "id": "obj-2"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "js otto_nastri.js",
     "numinlets": 1,
     "numoutlets": 8,
     "outlettype": [
      "",
      "",
      "",
      "",
      "",
      "",
      "",
      ""
     ],
     "patching_rect": [
      1000,
      800,
      166,
      22
     ],
     "id": "obj-3"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "poly~ nastri_trasporto 8 @parallel 1",
     "numinlets": 16,
     "numoutlets": 8,
     "outlettype": [
      "signal",
      "signal",
      "signal",
      "signal",
      "signal",
      "signal",
      "signal",
      "signal"
     ],
     "patching_rect": [
      40,
      1000,
      318,
      22
     ],
     "id": "obj-4"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "route A B",
     "numinlets": 2,
     "numoutlets": 3,
     "outlettype": [
      "",
      "",
      ""
     ],
     "patching_rect": [
      1000,
      880,
      102,
      22
     ],
     "id": "obj-5"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "route A B",
     "numinlets": 2,
     "numoutlets": 3,
     "outlettype": [
      "",
      "",
      ""
     ],
     "patching_rect": [
      1400,
      880,
      102,
      22
     ],
     "id": "obj-6"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "buffer~ on_A",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "float",
      "bang"
     ],
     "patching_rect": [
      1000,
      920,
      126,
      22
     ],
     "id": "obj-7"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      1000,
      960,
      104,
      22
     ],
     "outlettype": [
      ""
     ],
     "text": "caricato A",
     "id": "obj-8"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "buffer~ on_A_f0",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "float",
      "bang"
     ],
     "patching_rect": [
      1400,
      1000,
      150,
      22
     ],
     "id": "obj-9"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "fluid.bufpitch~ @source on_A @features on_A_f0 @fftsettings 4096 256 4096 @algorithm 2 @minfreq 40 @maxfreq 2000 @numchans 1 @blocking 0",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      "bang"
     ],
     "patching_rect": [
      1400,
      920,
      380,
      22
     ],
     "id": "obj-10"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      1400,
      960,
      96,
      22
     ],
     "outlettype": [
      ""
     ],
     "text": "altezze A",
     "id": "obj-11"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "buffer~ on_B",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "float",
      "bang"
     ],
     "patching_rect": [
      1150,
      920,
      126,
      22
     ],
     "id": "obj-12"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      1150,
      960,
      104,
      22
     ],
     "outlettype": [
      ""
     ],
     "text": "caricato B",
     "id": "obj-13"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "buffer~ on_B_f0",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "float",
      "bang"
     ],
     "patching_rect": [
      1800,
      1000,
      150,
      22
     ],
     "id": "obj-14"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "fluid.bufpitch~ @source on_B @features on_B_f0 @fftsettings 4096 256 4096 @algorithm 2 @minfreq 40 @maxfreq 2000 @numchans 1 @blocking 0",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      "bang"
     ],
     "patching_rect": [
      1800,
      920,
      380,
      22
     ],
     "id": "obj-15"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      1800,
      960,
      96,
      22
     ],
     "outlettype": [
      ""
     ],
     "text": "altezze B",
     "id": "obj-16"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "sfrecord~ 8",
     "numinlets": 8,
     "numoutlets": 1,
     "outlettype": [
      "signal"
     ],
     "patching_rect": [
      40,
      1200,
      118,
      22
     ],
     "id": "obj-17"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "sfrecord~ 2",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "signal"
     ],
     "patching_rect": [
      700,
      1200,
      118,
      22
     ],
     "id": "obj-18"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "dac~ 1 2 3 4 5 6 7 8 9 10",
     "numinlets": 10,
     "numoutlets": 0,
     "outlettype": [],
     "patching_rect": [
      40,
      1280,
      230,
      22
     ],
     "id": "obj-19"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1816,
      8,
      300,
      28
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      8,
      300,
      28
     ],
     "text": "Otto nastri",
     "fontsize": 20.0,
     "fontface": 1,
     "id": "obj-20"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1816,
      36,
      860,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      36,
      860,
      20
     ],
     "text": "8 voci da due campioni · grani lunghi in fase, varispeed · passaggio fra gli spettri (FluCoMa audiotransport) · una uscita per voce",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-21"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1816,
      64,
      400,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      64,
      400,
      20
     ],
     "text": "TIMBRO",
     "fontsize": 12.0,
     "fontface": 1,
     "id": "obj-22"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1816,
      88,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      88,
      104,
      20
     ],
     "text": "Morph",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-23"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      40,
      60,
      120,
      18
     ],
     "outlettype": [
      ""
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      89,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-24"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 0.0",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      40,
      20,
      126,
      22
     ],
     "id": "obj-25"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      40,
      140,
      70,
      22
     ],
     "outlettype": [
      "",
      "bang"
     ],
     "presentation": 1,
     "presentation_rect": [
      330,
      88,
      70,
      22
     ],
     "format": 6,
     "id": "obj-26"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend param morph",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      40,
      250,
      182,
      22
     ],
     "id": "obj-27"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1924,
      111,
      280,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      111,
      280,
      15
     ],
     "text": "dallo spettro di A a quello di B (trasporto ottimo)",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-28"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1816,
      128,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      128,
      104,
      20
     ],
     "text": "Spread",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-29"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      180,
      60,
      120,
      18
     ],
     "outlettype": [
      ""
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      129,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-30"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 0.25",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      180,
      20,
      134,
      22
     ],
     "id": "obj-31"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      180,
      140,
      70,
      22
     ],
     "outlettype": [
      "",
      "bang"
     ],
     "presentation": 1,
     "presentation_rect": [
      330,
      128,
      70,
      22
     ],
     "format": 6,
     "id": "obj-32"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend spread",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      180,
      180,
      142,
      22
     ],
     "id": "obj-33"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend spread",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      180,
      210,
      142,
      22
     ],
     "id": "obj-34"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend param spread",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      180,
      250,
      190,
      22
     ],
     "id": "obj-35"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1924,
      151,
      280,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      151,
      280,
      15
     ],
     "text": "ogni voce: morph, punto di lettura e brillantezza un po' diversi",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-36"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1816,
      168,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      168,
      104,
      20
     ],
     "text": "Brillantezza",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-37"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      320,
      60,
      120,
      18
     ],
     "outlettype": [
      ""
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      169,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-38"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 1.0",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      320,
      20,
      126,
      22
     ],
     "id": "obj-39"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      320,
      140,
      70,
      22
     ],
     "outlettype": [
      "",
      "bang"
     ],
     "presentation": 1,
     "presentation_rect": [
      330,
      168,
      70,
      22
     ],
     "format": 6,
     "id": "obj-40"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend bright",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      320,
      180,
      142,
      22
     ],
     "id": "obj-41"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend param bright",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      320,
      250,
      190,
      22
     ],
     "id": "obj-42"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1924,
      191,
      280,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      191,
      280,
      15
     ],
     "text": "1 = aperto",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-43"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1816,
      208,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      208,
      104,
      20
     ],
     "text": "Saturazione",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-44"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      460,
      60,
      120,
      18
     ],
     "outlettype": [
      ""
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      209,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-45"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 0.2",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      460,
      20,
      126,
      22
     ],
     "id": "obj-46"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      460,
      140,
      70,
      22
     ],
     "outlettype": [
      "",
      "bang"
     ],
     "presentation": 1,
     "presentation_rect": [
      330,
      208,
      70,
      22
     ],
     "format": 6,
     "id": "obj-47"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend satur",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      460,
      180,
      134,
      22
     ],
     "id": "obj-48"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend param satur",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      460,
      250,
      182,
      22
     ],
     "id": "obj-49"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1924,
      231,
      280,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      231,
      280,
      15
     ],
     "text": "nastro spinto",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-50"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1816,
      254,
      400,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      254,
      400,
      20
     ],
     "text": "NASTRO",
     "fontsize": 12.0,
     "fontface": 1,
     "id": "obj-51"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1816,
      278,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      278,
      104,
      20
     ],
     "text": "Posizione",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-52"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      600,
      60,
      120,
      18
     ],
     "outlettype": [
      ""
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      279,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-53"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 0.5",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      600,
      20,
      126,
      22
     ],
     "id": "obj-54"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      600,
      140,
      70,
      22
     ],
     "outlettype": [
      "",
      "bang"
     ],
     "presentation": 1,
     "presentation_rect": [
      330,
      278,
      70,
      22
     ],
     "format": 6,
     "id": "obj-55"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend pos",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      600,
      180,
      118,
      22
     ],
     "id": "obj-56"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend param pos",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      600,
      250,
      166,
      22
     ],
     "id": "obj-57"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1924,
      301,
      280,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      301,
      280,
      15
     ],
     "text": "punto di lettura nei file (0 inizio, 1 fine)",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-58"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1816,
      318,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      318,
      104,
      20
     ],
     "text": "Scorrimento",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-59"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      740,
      60,
      120,
      18
     ],
     "outlettype": [
      ""
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      319,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 2.0,
     "min": -1.0,
     "id": "obj-60"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 0.0",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      740,
      20,
      126,
      22
     ],
     "id": "obj-61"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      740,
      140,
      70,
      22
     ],
     "outlettype": [
      "",
      "bang"
     ],
     "presentation": 1,
     "presentation_rect": [
      330,
      318,
      70,
      22
     ],
     "format": 6,
     "id": "obj-62"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend scan",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      740,
      180,
      126,
      22
     ],
     "id": "obj-63"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend param scan",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      740,
      250,
      174,
      22
     ],
     "id": "obj-64"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1924,
      341,
      280,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      341,
      280,
      15
     ],
     "text": "la testina avanza da sola (1 = un file in 10 s)",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-65"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1816,
      358,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      358,
      104,
      20
     ],
     "text": "Freeze",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-66"
    }
   },
   {
    "box": {
     "maxclass": "toggle",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      880,
      60,
      22,
      22
     ],
     "outlettype": [
      "int"
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      358,
      22,
      22
     ],
     "id": "obj-67"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend freeze",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      880,
      180,
      142,
      22
     ],
     "id": "obj-68"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend param freeze",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      880,
      250,
      190,
      22
     ],
     "id": "obj-69"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1952,
      361,
      260,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      152,
      361,
      260,
      15
     ],
     "text": "ferma la posizione",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-70"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1816,
      386,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      386,
      104,
      20
     ],
     "text": "Dispersione ms",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-71"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      1020,
      60,
      120,
      18
     ],
     "outlettype": [
      ""
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      387,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-72"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 0.0",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      1020,
      20,
      126,
      22
     ],
     "id": "obj-73"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "expr 2000*pow($f1\\, 2)",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      1020,
      100,
      206,
      22
     ],
     "id": "obj-74"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      1020,
      140,
      70,
      22
     ],
     "outlettype": [
      "",
      "bang"
     ],
     "presentation": 1,
     "presentation_rect": [
      330,
      386,
      70,
      22
     ],
     "format": 6,
     "id": "obj-75"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend disp",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      1020,
      180,
      126,
      22
     ],
     "id": "obj-76"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend param disp",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      1020,
      250,
      174,
      22
     ],
     "id": "obj-77"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1816,
      414,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      414,
      104,
      20
     ],
     "text": "Grano ms",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-78"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      1160,
      60,
      120,
      18
     ],
     "outlettype": [
      ""
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      415,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-79"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 0.734",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      1160,
      20,
      142,
      22
     ],
     "id": "obj-80"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "expr 100*pow(40\\, $f1)",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      1160,
      100,
      206,
      22
     ],
     "id": "obj-81"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      1160,
      140,
      70,
      22
     ],
     "outlettype": [
      "",
      "bang"
     ],
     "presentation": 1,
     "presentation_rect": [
      330,
      414,
      70,
      22
     ],
     "format": 6,
     "id": "obj-82"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend grano",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      1160,
      180,
      134,
      22
     ],
     "id": "obj-83"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend param grano",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      1160,
      250,
      182,
      22
     ],
     "id": "obj-84"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1924,
      437,
      280,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      437,
      280,
      15
     ],
     "text": "100-4000 ms",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-85"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1816,
      454,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      454,
      104,
      20
     ],
     "text": "Intensità",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-86"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      1300,
      60,
      120,
      18
     ],
     "outlettype": [
      ""
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      455,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 3.0,
     "min": 1.0,
     "id": "obj-87"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 2.0",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      1300,
      20,
      126,
      22
     ],
     "id": "obj-88"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      1300,
      140,
      70,
      22
     ],
     "outlettype": [
      "",
      "bang"
     ],
     "presentation": 1,
     "presentation_rect": [
      330,
      454,
      70,
      22
     ],
     "format": 6,
     "id": "obj-89"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend intens",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      1300,
      180,
      142,
      22
     ],
     "id": "obj-90"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend param intens",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      1300,
      250,
      190,
      22
     ],
     "id": "obj-91"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1924,
      477,
      280,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      477,
      280,
      15
     ],
     "text": "grani sovrapposti per voce (1-4)",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-92"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1816,
      494,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      494,
      104,
      20
     ],
     "text": "Forma",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-93"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      1440,
      60,
      120,
      18
     ],
     "outlettype": [
      ""
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      495,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-94"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 0.6",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      1440,
      20,
      126,
      22
     ],
     "id": "obj-95"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      1440,
      140,
      70,
      22
     ],
     "outlettype": [
      "",
      "bang"
     ],
     "presentation": 1,
     "presentation_rect": [
      330,
      494,
      70,
      22
     ],
     "format": 6,
     "id": "obj-96"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend forma",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      1440,
      180,
      134,
      22
     ],
     "id": "obj-97"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend param forma",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      1440,
      250,
      182,
      22
     ],
     "id": "obj-98"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1924,
      517,
      280,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      517,
      280,
      15
     ],
     "text": "0 dissolvenze lunghe · 1 quasi un taglio di nastro",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-99"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1816,
      534,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      534,
      104,
      20
     ],
     "text": "Appiattisci",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-100"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      1580,
      60,
      120,
      18
     ],
     "outlettype": [
      ""
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      535,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-101"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 1.0",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      1580,
      20,
      126,
      22
     ],
     "id": "obj-102"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      1580,
      140,
      70,
      22
     ],
     "outlettype": [
      "",
      "bang"
     ],
     "presentation": 1,
     "presentation_rect": [
      330,
      534,
      70,
      22
     ],
     "format": 6,
     "id": "obj-103"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend appiatt",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      1580,
      180,
      150,
      22
     ],
     "id": "obj-104"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend param appiatt",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      1580,
      250,
      198,
      22
     ],
     "id": "obj-105"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1924,
      557,
      280,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      557,
      280,
      15
     ],
     "text": "toglie le oscillazioni d'intonazione del file: i grani non battono",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-106"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1816,
      574,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      574,
      104,
      20
     ],
     "text": "Livella",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-107"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      1720,
      60,
      120,
      18
     ],
     "outlettype": [
      ""
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      575,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-108"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 0.7",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      1720,
      20,
      126,
      22
     ],
     "id": "obj-109"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      1720,
      140,
      70,
      22
     ],
     "outlettype": [
      "",
      "bang"
     ],
     "presentation": 1,
     "presentation_rect": [
      330,
      574,
      70,
      22
     ],
     "format": 6,
     "id": "obj-110"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend livella",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      1720,
      180,
      150,
      22
     ],
     "id": "obj-111"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend param livella",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      1720,
      250,
      198,
      22
     ],
     "id": "obj-112"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1924,
      597,
      280,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      597,
      280,
      15
     ],
     "text": "tiene costante il volume dei grani e della loro somma",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-113"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1816,
      620,
      400,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      620,
      400,
      20
     ],
     "text": "ALTEZZA",
     "fontsize": 12.0,
     "fontface": 1,
     "id": "obj-114"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1816,
      644,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      644,
      104,
      20
     ],
     "text": "Fondamentale Hz",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-115"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      1860,
      60,
      70,
      22
     ],
     "outlettype": [
      "",
      "bang"
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      644,
      80,
      22
     ],
     "format": 6,
     "id": "obj-116"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 261.626",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      1860,
      20,
      158,
      22
     ],
     "id": "obj-117"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend freq",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      1860,
      180,
      126,
      22
     ],
     "id": "obj-118"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend param freq",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      1860,
      250,
      174,
      22
     ],
     "id": "obj-119"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2010,
      646,
      220,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      210,
      646,
      220,
      18
     ],
     "text": "al caricamento di A prende la sua nota",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-120"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1816,
      672,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      672,
      104,
      20
     ],
     "text": "Slop",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-121"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      2000,
      60,
      120,
      18
     ],
     "outlettype": [
      ""
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      673,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-122"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 0.0",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      2000,
      20,
      126,
      22
     ],
     "id": "obj-123"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      2000,
      140,
      70,
      22
     ],
     "outlettype": [
      "",
      "bang"
     ],
     "presentation": 1,
     "presentation_rect": [
      330,
      672,
      70,
      22
     ],
     "format": 6,
     "id": "obj-124"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend slop",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      2000,
      180,
      126,
      22
     ],
     "id": "obj-125"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend param slop",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      2000,
      250,
      174,
      22
     ],
     "id": "obj-126"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1924,
      695,
      280,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      695,
      280,
      15
     ],
     "text": "0 unisono · deriva casuale · 1 gradi della scala",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-127"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1816,
      712,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      712,
      104,
      20
     ],
     "text": "Ambito (ottave)",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-128"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      2140,
      60,
      120,
      18
     ],
     "outlettype": [
      ""
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      713,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 4.0,
     "min": 0.0,
     "id": "obj-129"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 2.0",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      2140,
      20,
      126,
      22
     ],
     "id": "obj-130"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      2140,
      140,
      70,
      22
     ],
     "outlettype": [
      "",
      "bang"
     ],
     "presentation": 1,
     "presentation_rect": [
      330,
      712,
      70,
      22
     ],
     "format": 6,
     "id": "obj-131"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend ambito",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      2140,
      280,
      142,
      22
     ],
     "id": "obj-132"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1924,
      735,
      280,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      735,
      280,
      15
     ],
     "text": "quanto si aprono le voci sulla scala",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-133"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1816,
      752,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      752,
      104,
      20
     ],
     "text": "Vibrato",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-134"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      2280,
      60,
      120,
      18
     ],
     "outlettype": [
      ""
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      753,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-135"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 0.0",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      2280,
      20,
      126,
      22
     ],
     "id": "obj-136"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      2280,
      140,
      70,
      22
     ],
     "outlettype": [
      "",
      "bang"
     ],
     "presentation": 1,
     "presentation_rect": [
      330,
      752,
      70,
      22
     ],
     "format": 6,
     "id": "obj-137"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend vib",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      2280,
      180,
      118,
      22
     ],
     "id": "obj-138"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend param vib",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      2280,
      250,
      166,
      22
     ],
     "id": "obj-139"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1816,
      780,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      780,
      104,
      20
     ],
     "text": "Vita",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-140"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      2420,
      60,
      120,
      18
     ],
     "outlettype": [
      ""
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      781,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-141"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 0.15",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      2420,
      20,
      134,
      22
     ],
     "id": "obj-142"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      2420,
      140,
      70,
      22
     ],
     "outlettype": [
      "",
      "bang"
     ],
     "presentation": 1,
     "presentation_rect": [
      330,
      780,
      70,
      22
     ],
     "format": 6,
     "id": "obj-143"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend life",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      2420,
      180,
      126,
      22
     ],
     "id": "obj-144"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend life",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      2420,
      210,
      126,
      22
     ],
     "id": "obj-145"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend param life",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      2420,
      250,
      174,
      22
     ],
     "id": "obj-146"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1816,
      808,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      808,
      104,
      20
     ],
     "text": "Wow",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-147"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      2560,
      60,
      120,
      18
     ],
     "outlettype": [
      ""
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      809,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-148"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 0.2",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      2560,
      20,
      126,
      22
     ],
     "id": "obj-149"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      2560,
      140,
      70,
      22
     ],
     "outlettype": [
      "",
      "bang"
     ],
     "presentation": 1,
     "presentation_rect": [
      330,
      808,
      70,
      22
     ],
     "format": 6,
     "id": "obj-150"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend wow",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      2560,
      180,
      118,
      22
     ],
     "id": "obj-151"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend param wow",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      2560,
      250,
      166,
      22
     ],
     "id": "obj-152"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1924,
      831,
      280,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      831,
      280,
      15
     ],
     "text": "oscillazione lenta della velocità (0,3-0,9 Hz)",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-153"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1816,
      848,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      848,
      104,
      20
     ],
     "text": "Flutter",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-154"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      2700,
      60,
      120,
      18
     ],
     "outlettype": [
      ""
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      849,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-155"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 0.15",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      2700,
      20,
      134,
      22
     ],
     "id": "obj-156"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      2700,
      140,
      70,
      22
     ],
     "outlettype": [
      "",
      "bang"
     ],
     "presentation": 1,
     "presentation_rect": [
      330,
      848,
      70,
      22
     ],
     "format": 6,
     "id": "obj-157"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend flutter",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      2700,
      180,
      150,
      22
     ],
     "id": "obj-158"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend param flutter",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      2700,
      250,
      198,
      22
     ],
     "id": "obj-159"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1924,
      871,
      280,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      871,
      280,
      15
     ],
     "text": "oscillazione veloce della velocità (6-10 Hz)",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-160"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2270,
      64,
      400,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      64,
      400,
      20
     ],
     "text": "CAMPIONI (nota rilevata, Hz: correggibile)",
     "fontsize": 12.0,
     "fontface": 1,
     "id": "obj-161"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "route scala gradi nome rad fond",
     "numinlets": 2,
     "numoutlets": 6,
     "outlettype": [
      "",
      "",
      "",
      "",
      "",
      ""
     ],
     "patching_rect": [
      1500,
      800,
      278,
      22
     ],
     "id": "obj-162"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "route A B",
     "numinlets": 2,
     "numoutlets": 3,
     "outlettype": [
      "",
      "",
      ""
     ],
     "patching_rect": [
      1500,
      840,
      102,
      22
     ],
     "id": "obj-163"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "route A B",
     "numinlets": 2,
     "numoutlets": 3,
     "outlettype": [
      "",
      "",
      ""
     ],
     "patching_rect": [
      1650,
      840,
      102,
      22
     ],
     "id": "obj-164"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2270,
      90,
      14,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      90,
      14,
      20
     ],
     "text": "A",
     "fontsize": 12.0,
     "fontface": 1,
     "id": "obj-165"
    }
   },
   {
    "box": {
     "maxclass": "button",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      2840,
      60,
      22,
      22
     ],
     "outlettype": [
      "bang"
     ],
     "presentation": 1,
     "presentation_rect": [
      488,
      88,
      22,
      22
     ],
     "id": "obj-166"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "opendialog sound",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      "bang"
     ],
     "patching_rect": [
      2840,
      100,
      158,
      22
     ],
     "id": "obj-167"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend carica A",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      2840,
      140,
      158,
      22
     ],
     "id": "obj-168"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      2840,
      300,
      282,
      22
     ],
     "outlettype": [
      ""
     ],
     "presentation": 1,
     "presentation_rect": [
      514,
      88,
      282,
      22
     ],
     "text": "carica un file",
     "id": "obj-169"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend set",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      2840,
      270,
      118,
      22
     ],
     "id": "obj-170"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      2840,
      330,
      70,
      22
     ],
     "outlettype": [
      "",
      "bang"
     ],
     "presentation": 1,
     "presentation_rect": [
      802,
      88,
      74,
      22
     ],
     "format": 6,
     "id": "obj-171"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend set",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      2920,
      270,
      118,
      22
     ],
     "id": "obj-172"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend radice A",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      2840,
      360,
      158,
      22
     ],
     "id": "obj-173"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2270,
      118,
      14,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      118,
      14,
      20
     ],
     "text": "B",
     "fontsize": 12.0,
     "fontface": 1,
     "id": "obj-174"
    }
   },
   {
    "box": {
     "maxclass": "button",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      2980,
      60,
      22,
      22
     ],
     "outlettype": [
      "bang"
     ],
     "presentation": 1,
     "presentation_rect": [
      488,
      116,
      22,
      22
     ],
     "id": "obj-175"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "opendialog sound",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      "bang"
     ],
     "patching_rect": [
      2980,
      100,
      158,
      22
     ],
     "id": "obj-176"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend carica B",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      2980,
      140,
      158,
      22
     ],
     "id": "obj-177"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      2980,
      300,
      282,
      22
     ],
     "outlettype": [
      ""
     ],
     "presentation": 1,
     "presentation_rect": [
      514,
      116,
      282,
      22
     ],
     "text": "carica un file",
     "id": "obj-178"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend set",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      2980,
      270,
      118,
      22
     ],
     "id": "obj-179"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      2980,
      330,
      70,
      22
     ],
     "outlettype": [
      "",
      "bang"
     ],
     "presentation": 1,
     "presentation_rect": [
      802,
      116,
      74,
      22
     ],
     "format": 6,
     "id": "obj-180"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend set",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      3060,
      270,
      118,
      22
     ],
     "id": "obj-181"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend radice B",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      2980,
      360,
      158,
      22
     ],
     "id": "obj-182"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2270,
      144,
      410,
      16
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      144,
      410,
      16
     ],
     "text": "Carica: il pulsante accanto alla lettera. Si legge il canale 1 del file.",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-183"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2270,
      168,
      400,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      168,
      400,
      20
     ],
     "text": "PASSAGGIO FRA GLI SPETTRI",
     "fontsize": 12.0,
     "fontface": 1,
     "id": "obj-184"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2270,
      194,
      40,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      194,
      40,
      20
     ],
     "text": "FFT",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-185"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      3120,
      60,
      112,
      22
     ],
     "outlettype": [
      ""
     ],
     "presentation": 1,
     "presentation_rect": [
      514,
      192,
      112,
      22
     ],
     "text": "fft 1024 256 2048",
     "id": "obj-186"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      3120,
      90,
      112,
      22
     ],
     "outlettype": [
      ""
     ],
     "presentation": 1,
     "presentation_rect": [
      634,
      192,
      112,
      22
     ],
     "text": "fft 2048 512 4096",
     "id": "obj-187"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      3120,
      120,
      112,
      22
     ],
     "outlettype": [
      ""
     ],
     "presentation": 1,
     "presentation_rect": [
      754,
      192,
      112,
      22
     ],
     "text": "fft 4096 1024 8192",
     "id": "obj-188"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2314,
      216,
      360,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      514,
      216,
      360,
      15
     ],
     "text": "piccola = più nitida, grande = più liscia",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-189"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2270,
      234,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      234,
      104,
      20
     ],
     "text": "Compensa",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-190"
    }
   },
   {
    "box": {
     "maxclass": "toggle",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      3260,
      60,
      22,
      22
     ],
     "outlettype": [
      "int"
     ],
     "presentation": 1,
     "presentation_rect": [
      578,
      234,
      22,
      22
     ],
     "id": "obj-191"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 1",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      3260,
      20,
      110,
      22
     ],
     "id": "obj-192"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend comp",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      3260,
      180,
      126,
      22
     ],
     "id": "obj-193"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend param comp",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      3260,
      250,
      174,
      22
     ],
     "id": "obj-194"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2406,
      237,
      260,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      606,
      237,
      260,
      15
     ],
     "text": "riporta il livello perso a metà passaggio",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-195"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2270,
      266,
      400,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      266,
      400,
      20
     ],
     "text": "SUONO",
     "fontsize": 12.0,
     "fontface": 1,
     "id": "obj-196"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2270,
      290,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      290,
      104,
      20
     ],
     "text": "Suona",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-197"
    }
   },
   {
    "box": {
     "maxclass": "toggle",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      3400,
      60,
      22,
      22
     ],
     "outlettype": [
      "int"
     ],
     "presentation": 1,
     "presentation_rect": [
      578,
      290,
      22,
      22
     ],
     "id": "obj-198"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend suona",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      3400,
      180,
      134,
      22
     ],
     "id": "obj-199"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend param suona",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      3400,
      250,
      182,
      22
     ],
     "id": "obj-200"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2270,
      318,
      100,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      318,
      100,
      20
     ],
     "text": "Strike",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-201"
    }
   },
   {
    "box": {
     "maxclass": "button",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      3540,
      60,
      22,
      22
     ],
     "outlettype": [
      "bang"
     ],
     "presentation": 1,
     "presentation_rect": [
      578,
      318,
      22,
      22
     ],
     "id": "obj-202"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      3540,
      100,
      72,
      22
     ],
     "outlettype": [
      ""
     ],
     "text": "strike",
     "id": "obj-203"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2406,
      321,
      260,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      606,
      321,
      260,
      15
     ],
     "text": "riparte dal punto di lettura con un attacco",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-204"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2270,
      346,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      346,
      104,
      20
     ],
     "text": "Attacco ms",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-205"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      3680,
      60,
      120,
      18
     ],
     "outlettype": [
      ""
     ],
     "presentation": 1,
     "presentation_rect": [
      578,
      347,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-206"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 0.6",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      3680,
      20,
      126,
      22
     ],
     "id": "obj-207"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "expr 10*pow(2000\\, $f1)",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      3680,
      100,
      214,
      22
     ],
     "id": "obj-208"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      3680,
      140,
      70,
      22
     ],
     "outlettype": [
      "",
      "bang"
     ],
     "presentation": 1,
     "presentation_rect": [
      784,
      346,
      70,
      22
     ],
     "format": 6,
     "id": "obj-209"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend attacco",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      3680,
      180,
      150,
      22
     ],
     "id": "obj-210"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend param attacco",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      3680,
      250,
      198,
      22
     ],
     "id": "obj-211"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2270,
      374,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      374,
      104,
      20
     ],
     "text": "Rilascio ms",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-212"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      3820,
      60,
      120,
      18
     ],
     "outlettype": [
      ""
     ],
     "presentation": 1,
     "presentation_rect": [
      578,
      375,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-213"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 0.71",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      3820,
      20,
      134,
      22
     ],
     "id": "obj-214"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "expr 10*pow(2000\\, $f1)",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      3820,
      100,
      214,
      22
     ],
     "id": "obj-215"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      3820,
      140,
      70,
      22
     ],
     "outlettype": [
      "",
      "bang"
     ],
     "presentation": 1,
     "presentation_rect": [
      784,
      374,
      70,
      22
     ],
     "format": 6,
     "id": "obj-216"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend rilascio",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      3820,
      180,
      158,
      22
     ],
     "id": "obj-217"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend param rilascio",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      3820,
      250,
      206,
      22
     ],
     "id": "obj-218"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2270,
      402,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      402,
      104,
      20
     ],
     "text": "Volume",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-219"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      3960,
      60,
      120,
      18
     ],
     "outlettype": [
      ""
     ],
     "presentation": 1,
     "presentation_rect": [
      578,
      403,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-220"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 0.7",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      3960,
      20,
      126,
      22
     ],
     "id": "obj-221"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      3960,
      140,
      70,
      22
     ],
     "outlettype": [
      "",
      "bang"
     ],
     "presentation": 1,
     "presentation_rect": [
      784,
      402,
      70,
      22
     ],
     "format": 6,
     "id": "obj-222"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend volume",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      3960,
      180,
      142,
      22
     ],
     "id": "obj-223"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend param volume",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      3960,
      250,
      190,
      22
     ],
     "id": "obj-224"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2270,
      430,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      430,
      104,
      20
     ],
     "text": "Larghezza",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-225"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      4100,
      60,
      120,
      18
     ],
     "outlettype": [
      ""
     ],
     "presentation": 1,
     "presentation_rect": [
      578,
      431,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-226"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 0.8",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      4100,
      20,
      126,
      22
     ],
     "id": "obj-227"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      4100,
      140,
      70,
      22
     ],
     "outlettype": [
      "",
      "bang"
     ],
     "presentation": 1,
     "presentation_rect": [
      784,
      430,
      70,
      22
     ],
     "format": 6,
     "id": "obj-228"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend larghezza",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      4100,
      180,
      166,
      22
     ],
     "id": "obj-229"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend param larghezza",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      4100,
      250,
      214,
      22
     ],
     "id": "obj-230"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2378,
      453,
      280,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      578,
      453,
      280,
      15
     ],
     "text": "solo il mix stereo d'ascolto",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-231"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2270,
      474,
      400,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      474,
      400,
      20
     ],
     "text": "SCALA",
     "fontsize": 12.0,
     "fontface": 1,
     "id": "obj-232"
    }
   },
   {
    "box": {
     "maxclass": "button",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      4240,
      60,
      22,
      22
     ],
     "outlettype": [
      "bang"
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      498,
      22,
      22
     ],
     "id": "obj-233"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2296,
      499,
      90,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      496,
      499,
      90,
      20
     ],
     "text": "Carica .scl",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-234"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "opendialog",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      "bang"
     ],
     "patching_rect": [
      4240,
      100,
      110,
      22
     ],
     "id": "obj-235"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend readscl",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      4240,
      140,
      150,
      22
     ],
     "id": "obj-236"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend set",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      1500,
      880,
      118,
      22
     ],
     "id": "obj-237"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend set",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      1620,
      880,
      118,
      22
     ],
     "id": "obj-238"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      1500,
      920,
      286,
      22
     ],
     "outlettype": [
      ""
     ],
     "presentation": 1,
     "presentation_rect": [
      590,
      498,
      286,
      22
     ],
     "text": "24-EDO",
     "id": "obj-239"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      1620,
      950,
      406,
      22
     ],
     "outlettype": [
      ""
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      526,
      406,
      22
     ],
     "text": "gradi (cent):",
     "id": "obj-240"
    }
   },
   {
    "box": {
     "maxclass": "button",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      4380,
      60,
      22,
      22
     ],
     "outlettype": [
      "bang"
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      556,
      22,
      22
     ],
     "id": "obj-241"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2296,
      557,
      400,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      496,
      557,
      400,
      20
     ],
     "text": "Nuovo caso (nuove derive, scarti di morph, posizione e brillantezza)",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-242"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      4380,
      100,
      96,
      22
     ],
     "outlettype": [
      ""
     ],
     "text": "nuovocaso",
     "id": "obj-243"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2270,
      590,
      400,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      590,
      400,
      20
     ],
     "text": "REGISTRA E USCITE",
     "fontsize": 12.0,
     "fontface": 1,
     "id": "obj-244"
    }
   },
   {
    "box": {
     "maxclass": "toggle",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      4520,
      60,
      22,
      22
     ],
     "outlettype": [
      "int"
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      614,
      22,
      22
     ],
     "id": "obj-245"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2296,
      614,
      400,
      32
     ],
     "presentation": 1,
     "presentation_rect": [
      496,
      614,
      400,
      32
     ],
     "text": "Registra in registrazioni/: _voci.wav (8 canali), _mix.wav, _parametri.csv",
     "fontsize": 11.0,
     "fontface": 0,
     "id": "obj-246"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "sel 1 0",
     "numinlets": 1,
     "numoutlets": 3,
     "outlettype": [
      "",
      "",
      ""
     ],
     "patching_rect": [
      4520,
      100,
      86,
      22
     ],
     "id": "obj-247"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "t b b",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "bang",
      "bang"
     ],
     "patching_rect": [
      4520,
      130,
      70,
      22
     ],
     "id": "obj-248"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      4580,
      160,
      112,
      22
     ],
     "outlettype": [
      ""
     ],
     "text": "; dsp start",
     "id": "obj-249"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "delay 300",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "bang"
     ],
     "patching_rect": [
      4520,
      190,
      102,
      22
     ],
     "id": "obj-250"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      4520,
      220,
      104,
      22
     ],
     "outlettype": [
      ""
     ],
     "text": "registra 1",
     "id": "obj-251"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      4610,
      220,
      104,
      22
     ],
     "outlettype": [
      ""
     ],
     "text": "registra 0",
     "id": "obj-252"
    }
   },
   {
    "box": {
     "maxclass": "toggle",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      4660,
      60,
      22,
      22
     ],
     "outlettype": [
      "int"
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      650,
      22,
      22
     ],
     "id": "obj-253"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2296,
      651,
      400,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      496,
      651,
      400,
      20
     ],
     "text": "Uscite separate (BlackHole): voci sui canali 1–8, mix su 9–10",
     "fontsize": 11.0,
     "fontface": 0,
     "id": "obj-254"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "!- 1",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "int"
     ],
     "patching_rect": [
      4660,
      100,
      62,
      22
     ],
     "id": "obj-255"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend param uscite_separate",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      4660,
      130,
      262,
      22
     ],
     "id": "obj-256"
    }
   },
   {
    "box": {
     "maxclass": "ezdac~",
     "numinlets": 2,
     "numoutlets": 0,
     "patching_rect": [
      700,
      1260,
      45,
      45
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      680,
      45,
      45
     ],
     "id": "obj-257"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2322,
      694,
      160,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      522,
      694,
      160,
      18
     ],
     "text": "audio: accendi qui",
     "fontsize": 11.0,
     "fontface": 0,
     "id": "obj-258"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadbang",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      "bang"
     ],
     "patching_rect": [
      1400,
      1200,
      94,
      22
     ],
     "id": "obj-259"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "metro 500",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "bang"
     ],
     "patching_rect": [
      1400,
      1230,
      102,
      22
     ],
     "id": "obj-260"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "adstatus cpu",
     "numinlets": 2,
     "numoutlets": 2,
     "outlettype": [
      "",
      ""
     ],
     "patching_rect": [
      1400,
      1260,
      126,
      22
     ],
     "id": "obj-261"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      1400,
      1290,
      60,
      22
     ],
     "outlettype": [
      "",
      "bang"
     ],
     "presentation": 1,
     "presentation_rect": [
      700,
      692,
      60,
      22
     ],
     "format": 6,
     "id": "obj-262"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2564,
      694,
      60,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      764,
      694,
      60,
      18
     ],
     "text": "CPU %",
     "fontsize": 11.0,
     "fontface": 0,
     "id": "obj-263"
    }
   },
   {
    "box": {
     "maxclass": "meter~",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      40,
      1160,
      14,
      50
     ],
     "outlettype": [
      "float"
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      898,
      14,
      60
     ],
     "id": "obj-264"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1814,
      958,
      20,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      14,
      958,
      20,
      18
     ],
     "text": "1",
     "fontsize": 10.0,
     "fontface": 0,
     "id": "obj-265"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "*~ 0",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "signal"
     ],
     "patching_rect": [
      40,
      1240,
      62,
      22
     ],
     "id": "obj-266"
    }
   },
   {
    "box": {
     "maxclass": "meter~",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      70,
      1160,
      14,
      50
     ],
     "outlettype": [
      "float"
     ],
     "presentation": 1,
     "presentation_rect": [
      40,
      898,
      14,
      60
     ],
     "id": "obj-267"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1838,
      958,
      20,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      38,
      958,
      20,
      18
     ],
     "text": "2",
     "fontsize": 10.0,
     "fontface": 0,
     "id": "obj-268"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "*~ 0",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "signal"
     ],
     "patching_rect": [
      100,
      1240,
      62,
      22
     ],
     "id": "obj-269"
    }
   },
   {
    "box": {
     "maxclass": "meter~",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      100,
      1160,
      14,
      50
     ],
     "outlettype": [
      "float"
     ],
     "presentation": 1,
     "presentation_rect": [
      64,
      898,
      14,
      60
     ],
     "id": "obj-270"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1862,
      958,
      20,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      62,
      958,
      20,
      18
     ],
     "text": "3",
     "fontsize": 10.0,
     "fontface": 0,
     "id": "obj-271"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "*~ 0",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "signal"
     ],
     "patching_rect": [
      160,
      1240,
      62,
      22
     ],
     "id": "obj-272"
    }
   },
   {
    "box": {
     "maxclass": "meter~",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      130,
      1160,
      14,
      50
     ],
     "outlettype": [
      "float"
     ],
     "presentation": 1,
     "presentation_rect": [
      88,
      898,
      14,
      60
     ],
     "id": "obj-273"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1886,
      958,
      20,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      86,
      958,
      20,
      18
     ],
     "text": "4",
     "fontsize": 10.0,
     "fontface": 0,
     "id": "obj-274"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "*~ 0",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "signal"
     ],
     "patching_rect": [
      220,
      1240,
      62,
      22
     ],
     "id": "obj-275"
    }
   },
   {
    "box": {
     "maxclass": "meter~",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      160,
      1160,
      14,
      50
     ],
     "outlettype": [
      "float"
     ],
     "presentation": 1,
     "presentation_rect": [
      112,
      898,
      14,
      60
     ],
     "id": "obj-276"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1910,
      958,
      20,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      110,
      958,
      20,
      18
     ],
     "text": "5",
     "fontsize": 10.0,
     "fontface": 0,
     "id": "obj-277"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "*~ 0",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "signal"
     ],
     "patching_rect": [
      280,
      1240,
      62,
      22
     ],
     "id": "obj-278"
    }
   },
   {
    "box": {
     "maxclass": "meter~",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      190,
      1160,
      14,
      50
     ],
     "outlettype": [
      "float"
     ],
     "presentation": 1,
     "presentation_rect": [
      136,
      898,
      14,
      60
     ],
     "id": "obj-279"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1934,
      958,
      20,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      134,
      958,
      20,
      18
     ],
     "text": "6",
     "fontsize": 10.0,
     "fontface": 0,
     "id": "obj-280"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "*~ 0",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "signal"
     ],
     "patching_rect": [
      340,
      1240,
      62,
      22
     ],
     "id": "obj-281"
    }
   },
   {
    "box": {
     "maxclass": "meter~",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      220,
      1160,
      14,
      50
     ],
     "outlettype": [
      "float"
     ],
     "presentation": 1,
     "presentation_rect": [
      160,
      898,
      14,
      60
     ],
     "id": "obj-282"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1958,
      958,
      20,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      158,
      958,
      20,
      18
     ],
     "text": "7",
     "fontsize": 10.0,
     "fontface": 0,
     "id": "obj-283"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "*~ 0",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "signal"
     ],
     "patching_rect": [
      400,
      1240,
      62,
      22
     ],
     "id": "obj-284"
    }
   },
   {
    "box": {
     "maxclass": "meter~",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      250,
      1160,
      14,
      50
     ],
     "outlettype": [
      "float"
     ],
     "presentation": 1,
     "presentation_rect": [
      184,
      898,
      14,
      60
     ],
     "id": "obj-285"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1982,
      958,
      20,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      182,
      958,
      20,
      18
     ],
     "text": "8",
     "fontsize": 10.0,
     "fontface": 0,
     "id": "obj-286"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "*~ 0",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "signal"
     ],
     "patching_rect": [
      460,
      1240,
      62,
      22
     ],
     "id": "obj-287"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2016,
      938,
      140,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      216,
      938,
      140,
      18
     ],
     "text": "voci (uscite 1–8)",
     "fontsize": 11.0,
     "fontface": 0,
     "id": "obj-288"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "clip~ -1 1",
     "numinlets": 3,
     "numoutlets": 1,
     "outlettype": [
      "signal"
     ],
     "patching_rect": [
      700,
      1140,
      110,
      22
     ],
     "id": "obj-289"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "*~ 1",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "signal"
     ],
     "patching_rect": [
      700,
      1170,
      62,
      22
     ],
     "id": "obj-290"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "*~ 0",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "signal"
     ],
     "patching_rect": [
      700,
      1200,
      62,
      22
     ],
     "id": "obj-291"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "clip~ -1 1",
     "numinlets": 3,
     "numoutlets": 1,
     "outlettype": [
      "signal"
     ],
     "patching_rect": [
      820,
      1140,
      110,
      22
     ],
     "id": "obj-292"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "*~ 1",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "signal"
     ],
     "patching_rect": [
      820,
      1170,
      62,
      22
     ],
     "id": "obj-293"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "*~ 0",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "signal"
     ],
     "patching_rect": [
      820,
      1200,
      62,
      22
     ],
     "id": "obj-294"
    }
   }
  ],
  "lines": [
   {
    "patchline": {
     "source": [
      "obj-3",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-3",
      6
     ],
     "destination": [
      "obj-2",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-3",
      5
     ],
     "destination": [
      "obj-4",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-1",
      0
     ],
     "destination": [
      "obj-4",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-1",
      8
     ],
     "destination": [
      "obj-4",
      8
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-4",
      0
     ],
     "destination": [
      "obj-2",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-1",
      0
     ],
     "destination": [
      "obj-2",
      8
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-1",
      8
     ],
     "destination": [
      "obj-2",
      16
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-1",
      1
     ],
     "destination": [
      "obj-4",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-1",
      9
     ],
     "destination": [
      "obj-4",
      9
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-4",
      1
     ],
     "destination": [
      "obj-2",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-1",
      1
     ],
     "destination": [
      "obj-2",
      9
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-1",
      9
     ],
     "destination": [
      "obj-2",
      17
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-1",
      2
     ],
     "destination": [
      "obj-4",
      2
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-1",
      10
     ],
     "destination": [
      "obj-4",
      10
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-4",
      2
     ],
     "destination": [
      "obj-2",
      2
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-1",
      2
     ],
     "destination": [
      "obj-2",
      10
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-1",
      10
     ],
     "destination": [
      "obj-2",
      18
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-1",
      3
     ],
     "destination": [
      "obj-4",
      3
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-1",
      11
     ],
     "destination": [
      "obj-4",
      11
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-4",
      3
     ],
     "destination": [
      "obj-2",
      3
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-1",
      3
     ],
     "destination": [
      "obj-2",
      11
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-1",
      11
     ],
     "destination": [
      "obj-2",
      19
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-1",
      4
     ],
     "destination": [
      "obj-4",
      4
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-1",
      12
     ],
     "destination": [
      "obj-4",
      12
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-4",
      4
     ],
     "destination": [
      "obj-2",
      4
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-1",
      4
     ],
     "destination": [
      "obj-2",
      12
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-1",
      12
     ],
     "destination": [
      "obj-2",
      20
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-1",
      5
     ],
     "destination": [
      "obj-4",
      5
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-1",
      13
     ],
     "destination": [
      "obj-4",
      13
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-4",
      5
     ],
     "destination": [
      "obj-2",
      5
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-1",
      5
     ],
     "destination": [
      "obj-2",
      13
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-1",
      13
     ],
     "destination": [
      "obj-2",
      21
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-1",
      6
     ],
     "destination": [
      "obj-4",
      6
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-1",
      14
     ],
     "destination": [
      "obj-4",
      14
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-4",
      6
     ],
     "destination": [
      "obj-2",
      6
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-1",
      6
     ],
     "destination": [
      "obj-2",
      14
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-1",
      14
     ],
     "destination": [
      "obj-2",
      22
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-1",
      7
     ],
     "destination": [
      "obj-4",
      7
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-1",
      15
     ],
     "destination": [
      "obj-4",
      15
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-4",
      7
     ],
     "destination": [
      "obj-2",
      7
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-1",
      7
     ],
     "destination": [
      "obj-2",
      15
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-1",
      15
     ],
     "destination": [
      "obj-2",
      23
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-3",
      4
     ],
     "destination": [
      "obj-5",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-3",
      7
     ],
     "destination": [
      "obj-6",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-5",
      0
     ],
     "destination": [
      "obj-7",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-7",
      1
     ],
     "destination": [
      "obj-8",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-8",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-6",
      0
     ],
     "destination": [
      "obj-10",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-10",
      0
     ],
     "destination": [
      "obj-11",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-11",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-5",
      1
     ],
     "destination": [
      "obj-12",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-12",
      1
     ],
     "destination": [
      "obj-13",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-13",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-6",
      1
     ],
     "destination": [
      "obj-15",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-15",
      0
     ],
     "destination": [
      "obj-16",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-16",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-3",
      2
     ],
     "destination": [
      "obj-17",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-3",
      3
     ],
     "destination": [
      "obj-18",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-25",
      0
     ],
     "destination": [
      "obj-24",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-24",
      0
     ],
     "destination": [
      "obj-26",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-24",
      0
     ],
     "destination": [
      "obj-27",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-27",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-31",
      0
     ],
     "destination": [
      "obj-30",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-30",
      0
     ],
     "destination": [
      "obj-32",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-30",
      0
     ],
     "destination": [
      "obj-33",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-33",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-30",
      0
     ],
     "destination": [
      "obj-34",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-34",
      0
     ],
     "destination": [
      "obj-2",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-30",
      0
     ],
     "destination": [
      "obj-35",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-35",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-39",
      0
     ],
     "destination": [
      "obj-38",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-38",
      0
     ],
     "destination": [
      "obj-40",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-38",
      0
     ],
     "destination": [
      "obj-41",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-41",
      0
     ],
     "destination": [
      "obj-2",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-38",
      0
     ],
     "destination": [
      "obj-42",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-42",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-46",
      0
     ],
     "destination": [
      "obj-45",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-45",
      0
     ],
     "destination": [
      "obj-47",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-45",
      0
     ],
     "destination": [
      "obj-48",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-48",
      0
     ],
     "destination": [
      "obj-2",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-45",
      0
     ],
     "destination": [
      "obj-49",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-49",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-54",
      0
     ],
     "destination": [
      "obj-53",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-53",
      0
     ],
     "destination": [
      "obj-55",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-53",
      0
     ],
     "destination": [
      "obj-56",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-56",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-53",
      0
     ],
     "destination": [
      "obj-57",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-57",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-61",
      0
     ],
     "destination": [
      "obj-60",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-60",
      0
     ],
     "destination": [
      "obj-62",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-60",
      0
     ],
     "destination": [
      "obj-63",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-63",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-60",
      0
     ],
     "destination": [
      "obj-64",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-64",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-67",
      0
     ],
     "destination": [
      "obj-68",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-68",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-67",
      0
     ],
     "destination": [
      "obj-69",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-69",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-73",
      0
     ],
     "destination": [
      "obj-72",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-72",
      0
     ],
     "destination": [
      "obj-74",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-74",
      0
     ],
     "destination": [
      "obj-75",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-74",
      0
     ],
     "destination": [
      "obj-76",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-76",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-74",
      0
     ],
     "destination": [
      "obj-77",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-77",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-80",
      0
     ],
     "destination": [
      "obj-79",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-79",
      0
     ],
     "destination": [
      "obj-81",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-81",
      0
     ],
     "destination": [
      "obj-82",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-81",
      0
     ],
     "destination": [
      "obj-83",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-83",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-81",
      0
     ],
     "destination": [
      "obj-84",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-84",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-88",
      0
     ],
     "destination": [
      "obj-87",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-87",
      0
     ],
     "destination": [
      "obj-89",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-87",
      0
     ],
     "destination": [
      "obj-90",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-90",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-87",
      0
     ],
     "destination": [
      "obj-91",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-91",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-95",
      0
     ],
     "destination": [
      "obj-94",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-94",
      0
     ],
     "destination": [
      "obj-96",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-94",
      0
     ],
     "destination": [
      "obj-97",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-97",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-94",
      0
     ],
     "destination": [
      "obj-98",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-98",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-102",
      0
     ],
     "destination": [
      "obj-101",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-101",
      0
     ],
     "destination": [
      "obj-103",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-101",
      0
     ],
     "destination": [
      "obj-104",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-104",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-101",
      0
     ],
     "destination": [
      "obj-105",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-105",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-109",
      0
     ],
     "destination": [
      "obj-108",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-108",
      0
     ],
     "destination": [
      "obj-110",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-108",
      0
     ],
     "destination": [
      "obj-111",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-111",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-108",
      0
     ],
     "destination": [
      "obj-112",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-112",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-117",
      0
     ],
     "destination": [
      "obj-116",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-116",
      0
     ],
     "destination": [
      "obj-118",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-118",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-116",
      0
     ],
     "destination": [
      "obj-119",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-119",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-123",
      0
     ],
     "destination": [
      "obj-122",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-122",
      0
     ],
     "destination": [
      "obj-124",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-122",
      0
     ],
     "destination": [
      "obj-125",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-125",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-122",
      0
     ],
     "destination": [
      "obj-126",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-126",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-130",
      0
     ],
     "destination": [
      "obj-129",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-129",
      0
     ],
     "destination": [
      "obj-131",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-129",
      0
     ],
     "destination": [
      "obj-132",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-132",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-136",
      0
     ],
     "destination": [
      "obj-135",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-135",
      0
     ],
     "destination": [
      "obj-137",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-135",
      0
     ],
     "destination": [
      "obj-138",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-138",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-135",
      0
     ],
     "destination": [
      "obj-139",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-139",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-142",
      0
     ],
     "destination": [
      "obj-141",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-141",
      0
     ],
     "destination": [
      "obj-143",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-141",
      0
     ],
     "destination": [
      "obj-144",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-144",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-141",
      0
     ],
     "destination": [
      "obj-145",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-145",
      0
     ],
     "destination": [
      "obj-2",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-141",
      0
     ],
     "destination": [
      "obj-146",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-146",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-149",
      0
     ],
     "destination": [
      "obj-148",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-148",
      0
     ],
     "destination": [
      "obj-150",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-148",
      0
     ],
     "destination": [
      "obj-151",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-151",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-148",
      0
     ],
     "destination": [
      "obj-152",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-152",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-156",
      0
     ],
     "destination": [
      "obj-155",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-155",
      0
     ],
     "destination": [
      "obj-157",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-155",
      0
     ],
     "destination": [
      "obj-158",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-158",
      0
     ],
     "destination": [
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-155",
      0
     ],
     "destination": [
      "obj-159",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-159",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-3",
      1
     ],
     "destination": [
      "obj-162",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-162",
      2
     ],
     "destination": [
      "obj-163",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-162",
      3
     ],
     "destination": [
      "obj-164",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-162",
      4
     ],
     "destination": [
      "obj-116",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-166",
      0
     ],
     "destination": [
      "obj-167",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-167",
      0
     ],
     "destination": [
      "obj-168",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-168",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-163",
      0
     ],
     "destination": [
      "obj-170",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-170",
      0
     ],
     "destination": [
      "obj-169",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-164",
      0
     ],
     "destination": [
      "obj-172",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-172",
      0
     ],
     "destination": [
      "obj-171",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-171",
      0
     ],
     "destination": [
      "obj-173",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-173",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-175",
      0
     ],
     "destination": [
      "obj-176",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-176",
      0
     ],
     "destination": [
      "obj-177",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-177",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-163",
      1
     ],
     "destination": [
      "obj-179",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-179",
      0
     ],
     "destination": [
      "obj-178",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-164",
      1
     ],
     "destination": [
      "obj-181",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-181",
      0
     ],
     "destination": [
      "obj-180",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-180",
      0
     ],
     "destination": [
      "obj-182",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-182",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-186",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-187",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-188",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-192",
      0
     ],
     "destination": [
      "obj-191",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-191",
      0
     ],
     "destination": [
      "obj-193",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-193",
      0
     ],
     "destination": [
      "obj-2",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-191",
      0
     ],
     "destination": [
      "obj-194",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-194",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-198",
      0
     ],
     "destination": [
      "obj-199",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-199",
      0
     ],
     "destination": [
      "obj-2",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-198",
      0
     ],
     "destination": [
      "obj-200",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-200",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-202",
      0
     ],
     "destination": [
      "obj-203",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-203",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-207",
      0
     ],
     "destination": [
      "obj-206",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-206",
      0
     ],
     "destination": [
      "obj-208",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-208",
      0
     ],
     "destination": [
      "obj-209",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-208",
      0
     ],
     "destination": [
      "obj-210",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-210",
      0
     ],
     "destination": [
      "obj-2",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-208",
      0
     ],
     "destination": [
      "obj-211",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-211",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-214",
      0
     ],
     "destination": [
      "obj-213",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-213",
      0
     ],
     "destination": [
      "obj-215",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-215",
      0
     ],
     "destination": [
      "obj-216",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-215",
      0
     ],
     "destination": [
      "obj-217",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-217",
      0
     ],
     "destination": [
      "obj-2",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-215",
      0
     ],
     "destination": [
      "obj-218",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-218",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-221",
      0
     ],
     "destination": [
      "obj-220",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-220",
      0
     ],
     "destination": [
      "obj-222",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-220",
      0
     ],
     "destination": [
      "obj-223",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-223",
      0
     ],
     "destination": [
      "obj-2",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-220",
      0
     ],
     "destination": [
      "obj-224",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-224",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-227",
      0
     ],
     "destination": [
      "obj-226",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-226",
      0
     ],
     "destination": [
      "obj-228",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-226",
      0
     ],
     "destination": [
      "obj-229",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-229",
      0
     ],
     "destination": [
      "obj-2",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-226",
      0
     ],
     "destination": [
      "obj-230",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-230",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-233",
      0
     ],
     "destination": [
      "obj-235",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-235",
      0
     ],
     "destination": [
      "obj-236",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-236",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-162",
      0
     ],
     "destination": [
      "obj-237",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-162",
      1
     ],
     "destination": [
      "obj-238",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-237",
      0
     ],
     "destination": [
      "obj-239",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-238",
      0
     ],
     "destination": [
      "obj-240",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-241",
      0
     ],
     "destination": [
      "obj-243",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-243",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-245",
      0
     ],
     "destination": [
      "obj-247",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-247",
      0
     ],
     "destination": [
      "obj-248",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-248",
      1
     ],
     "destination": [
      "obj-249",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-248",
      0
     ],
     "destination": [
      "obj-250",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-250",
      0
     ],
     "destination": [
      "obj-251",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-251",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-247",
      1
     ],
     "destination": [
      "obj-252",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-252",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-253",
      0
     ],
     "destination": [
      "obj-255",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-253",
      0
     ],
     "destination": [
      "obj-256",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-256",
      0
     ],
     "destination": [
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-259",
      0
     ],
     "destination": [
      "obj-260",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-260",
      0
     ],
     "destination": [
      "obj-261",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-261",
      0
     ],
     "destination": [
      "obj-262",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-2",
      0
     ],
     "destination": [
      "obj-17",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-2",
      0
     ],
     "destination": [
      "obj-264",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-2",
      0
     ],
     "destination": [
      "obj-266",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-253",
      0
     ],
     "destination": [
      "obj-266",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-266",
      0
     ],
     "destination": [
      "obj-19",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-2",
      1
     ],
     "destination": [
      "obj-17",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-2",
      1
     ],
     "destination": [
      "obj-267",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-2",
      1
     ],
     "destination": [
      "obj-269",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-253",
      0
     ],
     "destination": [
      "obj-269",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-269",
      0
     ],
     "destination": [
      "obj-19",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-2",
      2
     ],
     "destination": [
      "obj-17",
      2
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-2",
      2
     ],
     "destination": [
      "obj-270",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-2",
      2
     ],
     "destination": [
      "obj-272",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-253",
      0
     ],
     "destination": [
      "obj-272",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-272",
      0
     ],
     "destination": [
      "obj-19",
      2
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-2",
      3
     ],
     "destination": [
      "obj-17",
      3
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-2",
      3
     ],
     "destination": [
      "obj-273",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-2",
      3
     ],
     "destination": [
      "obj-275",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-253",
      0
     ],
     "destination": [
      "obj-275",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-275",
      0
     ],
     "destination": [
      "obj-19",
      3
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-2",
      4
     ],
     "destination": [
      "obj-17",
      4
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-2",
      4
     ],
     "destination": [
      "obj-276",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-2",
      4
     ],
     "destination": [
      "obj-278",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-253",
      0
     ],
     "destination": [
      "obj-278",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-278",
      0
     ],
     "destination": [
      "obj-19",
      4
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-2",
      5
     ],
     "destination": [
      "obj-17",
      5
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-2",
      5
     ],
     "destination": [
      "obj-279",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-2",
      5
     ],
     "destination": [
      "obj-281",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-253",
      0
     ],
     "destination": [
      "obj-281",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-281",
      0
     ],
     "destination": [
      "obj-19",
      5
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-2",
      6
     ],
     "destination": [
      "obj-17",
      6
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-2",
      6
     ],
     "destination": [
      "obj-282",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-2",
      6
     ],
     "destination": [
      "obj-284",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-253",
      0
     ],
     "destination": [
      "obj-284",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-284",
      0
     ],
     "destination": [
      "obj-19",
      6
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-2",
      7
     ],
     "destination": [
      "obj-17",
      7
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-2",
      7
     ],
     "destination": [
      "obj-285",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-2",
      7
     ],
     "destination": [
      "obj-287",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-253",
      0
     ],
     "destination": [
      "obj-287",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-287",
      0
     ],
     "destination": [
      "obj-19",
      7
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-2",
      8
     ],
     "destination": [
      "obj-289",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-289",
      0
     ],
     "destination": [
      "obj-290",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-255",
      0
     ],
     "destination": [
      "obj-290",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-290",
      0
     ],
     "destination": [
      "obj-257",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-289",
      0
     ],
     "destination": [
      "obj-291",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-253",
      0
     ],
     "destination": [
      "obj-291",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-291",
      0
     ],
     "destination": [
      "obj-19",
      8
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-289",
      0
     ],
     "destination": [
      "obj-18",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-2",
      9
     ],
     "destination": [
      "obj-292",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-292",
      0
     ],
     "destination": [
      "obj-293",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-255",
      0
     ],
     "destination": [
      "obj-293",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-293",
      0
     ],
     "destination": [
      "obj-257",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-292",
      0
     ],
     "destination": [
      "obj-294",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-253",
      0
     ],
     "destination": [
      "obj-294",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-294",
      0
     ],
     "destination": [
      "obj-19",
      9
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-292",
      0
     ],
     "destination": [
      "obj-18",
      1
     ]
    }
   }
  ],
  "dependency_cache": [],
  "autosave": 0
 }
}