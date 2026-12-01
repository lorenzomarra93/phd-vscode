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
   60.0,
   900.0,
   758.0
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
      900,
      600,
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
       960.0,
       720.0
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
          28.0,
          22.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-2",
         "maxclass": "codebox",
         "code": "// otto_grani.genexpr - 8 voci granulari da 4 campioni per lo studio ICST (Max 9, gen~)\n// Uscite 1-8: una voce per uscita (mono, una sorgente dell'AmbiEncoder ciascuna).\n// Uscite 9-10: mix stereo per l'ascolto.\n//\n// Campioni: buffer~ og_A, og_B, og_C, og_D (si legge il canale 1). otto_grani.js comunica quanti\n//   campioni ci sono (nsamp), in che ordine (map0..map3), la nota di ciascuno (rootA..D, Hz) e la\n//   sua frequenza di campionamento (srA..D) e il guadagno che porta ogni campione a -12 dBFS efficaci (gainA..D).\n// Grani: ogni voce ha 6 posti; un orologio con irregolarita' lancia un grano ogni grano/densita' ms.\n//   Il grano legge due campioni vicini lungo il Morph e li miscela (finestra di Hann).\n//   La velocita' di lettura porta la nota del campione all'altezza della voce, istante per istante.\n// Altezza: come otto_archi (Fondamentale, Slop con deriva e poi gradi della scala, Vibrato, Vita).\n// Spread: ogni voce si sposta lungo il Morph, la Posizione e la Brillantezza.\n\nParam morph(0, min=0, max=1);\nParam spread(0.25, min=0, max=1);\nParam bright(1, min=0, max=1);\nParam pos(0.5, min=0, max=1);\nParam scan(0, min=-1, max=1);\nParam disp(50, min=0, max=2000);\nParam grano(120, min=10, max=1000);\nParam dens(3, min=1, max=6);\nParam irr(0.3, min=0, max=1);\nParam slop(0, min=0, max=1);\nParam vib(0.2, min=0, max=1);\nParam life(0.3, min=0, max=1);\nParam freq(261.626, min=20, max=4000);\nParam suona(0, min=0, max=1);\nParam attacco(800, min=1, max=30000);\nParam rilascio(2500, min=1, max=30000);\nParam volume(0.6, min=0, max=1);\nParam larghezza(0.8, min=0, max=1);\nParam seed(1);\nParam deg1(0);\nParam deg2(0);\nParam deg3(0);\nParam deg4(0);\nParam deg5(0);\nParam deg6(0);\nParam deg7(0);\nParam deg8(0);\nParam nsamp(0, min=0, max=4);\nParam map0(0);\nParam map1(1);\nParam map2(2);\nParam map3(3);\nParam rootA(261.626);\nParam rootB(261.626);\nParam rootC(261.626);\nParam rootD(261.626);\nParam srA(48000);\nParam srB(48000);\nParam srC(48000);\nParam srD(48000);\nParam gainA(1);\nParam gainB(1);\nParam gainC(1);\nParam gainD(1);\n\nBuffer bA(\"og_A\");\nBuffer bB(\"og_B\");\nBuffer bC(\"og_C\");\nBuffer bD(\"og_D\");\n\n// voci\nData rng(8);\nData drift(8);\nData dtar(8);\nData dtim(8);\nData jit(8);\nData jtar(8);\nData jtim(8);\nData flut(8);\nData ftar(8);\nData ftim(8);\nData vph(8);\nData vrate(8);\nData toff(8);\nData poff(8);\nData eoff(8);\nData s1(8);\nData s2(8);\nData envv(8);\nData degs(8);\nData degt(8);\nData vout(8);\nData gclk(8);\n// grani: 8 voci x 6 posti\nData gage(48);\nData gdur(48);\nData gia(48);\nData gib(48);\nData gsa(48);\nData gsb(48);\nData gwb(48);\n// campioni\nData mp(4);\nData rts(4);\nData srs(4);\nData lens(4);\nData gns(4);\n\nHistory lastseed(-1);\nHistory scanpos(0);\nHistory sm_morph(0);\nHistory sm_spread(0.25);\nHistory sm_bright(1);\nHistory sm_pos(0.5);\nHistory sm_slop(0);\nHistory sm_freq(261.626);\nHistory sm_vol(0.6);\nHistory sm_wid(0.8);\n\nM = 2147483647;\nsr = samplerate;\nc30 = 1 - exp(-1 / (0.03 * sr));\nc150 = 1 - exp(-1 / (0.15 * sr));\ncdr = 1 - exp(-1 / (0.9 * sr));\ncj = 1 - exp(-1 / (0.06 * sr));\ncf = 1 - exp(-1 / (0.3 * sr));\n\n// ---------------------------------------------------------------- campioni\npoke(mp, map0, 0);\npoke(mp, map1, 1);\npoke(mp, map2, 2);\npoke(mp, map3, 3);\npoke(rts, max(rootA, 1), 0);\npoke(rts, max(rootB, 1), 1);\npoke(rts, max(rootC, 1), 2);\npoke(rts, max(rootD, 1), 3);\npoke(srs, max(srA, 1), 0);\npoke(srs, max(srB, 1), 1);\npoke(srs, max(srC, 1), 2);\npoke(srs, max(srD, 1), 3);\npoke(gns, gainA, 0);\npoke(gns, gainB, 1);\npoke(gns, gainC, 2);\npoke(gns, gainD, 3);\npoke(lens, max(dim(bA), 1), 0);\npoke(lens, max(dim(bB), 1), 1);\npoke(lens, max(dim(bC), 1), 2);\npoke(lens, max(dim(bD), 1), 3);\nns = floor(clamp(nsamp, 0, 4));\n\n// ---------------------------------------------------------------- nuovo caso\nif (seed != lastseed) {\n\tfor (i = 0; i < 8; i += 1) {\n\t\tx = (floor(abs(seed)) * 7919 + (i + 1) * 104729) % (M - 1) + 1;\n\t\tfor (w = 0; w < 4; w += 1) {\n\t\t\tx = (x * 16807) % M;\n\t\t}\n\t\tx = (x * 16807) % M;\n\t\tpoke(vrate, 4.6 + 1.2 * x / M, i);\n\t\tx = (x * 16807) % M;\n\t\tpoke(toff, x / M - 0.5, i);\n\t\tx = (x * 16807) % M;\n\t\tpoke(poff, x / M - 0.5, i);\n\t\tx = (x * 16807) % M;\n\t\tpoke(eoff, 0.6 + 0.8 * x / M, i);\n\t\tx = (x * 16807) % M;\n\t\tpoke(vph, x / M, i);\n\t\tx = (x * 16807) % M;\n\t\tpoke(gclk, x / M * 0.05 * sr, i);\n\t\tpoke(rng, x, i);\n\t\tpoke(dtim, 0, i);\n\t\tpoke(jtim, 0, i);\n\t\tpoke(ftim, 0, i);\n\t}\n\tlastseed = seed;\n}\n\n// ---------------------------------------------------------------- controlli levigati\nmo = sm_morph + (morph - sm_morph) * c30;\nsm_morph = mo;\nsp = sm_spread + (spread - sm_spread) * c30;\nsm_spread = sp;\nbr = sm_bright + (bright - sm_bright) * c30;\nsm_bright = br;\npo = sm_pos + (pos - sm_pos) * c30;\nsm_pos = po;\nsl = sm_slop + (slop - sm_slop) * c30;\nsm_slop = sl;\nfr0 = sm_freq + (freq - sm_freq) * c30;\nsm_freq = fr0;\nvo = sm_vol + (volume - sm_vol) * c30;\nsm_vol = vo;\nlw = sm_wid + (larghezza - sm_wid) * c30;\nsm_wid = lw;\n\nscp = scanpos + scan * 0.1 / sr;\nscp = scp - floor(scp);\nscanpos = scp;\n\npoke(degt, deg1, 0);\npoke(degt, deg2, 1);\npoke(degt, deg3, 2);\npoke(degt, deg4, 3);\npoke(degt, deg5, 4);\npoke(degt, deg6, 5);\npoke(degt, deg7, 6);\npoke(degt, deg8, 7);\n\nt1 = clamp(sl / 0.6, 0, 1);\namp_dr = 60 * t1 * t1 * (3 - 2 * t1);\nt2 = clamp((sl - 0.45) / 0.55, 0, 1);\nq = t2 * t2 * (3 - 2 * t2);\n\ncr = 1 - exp(-4 / (max(rilascio, 1) * 0.001 * sr));\ngdurs = max(grano * 0.001 * sr, 16);\ngnorm = 1 / sqrt(max(dens, 1));\n\ndl = 0;\ndr = 0;\nfor (i = 0; i < 8; i += 1) {\n\tx = peek(rng, i);\n\n\t// deriva lenta, instabilita' veloce, instabilita' d'ampiezza (come otto_archi)\n\ttm = peek(dtim, i) - 1;\n\tif (tm <= 0) {\n\t\tx = (x * 16807) % M;\n\t\tpoke(dtar, 2 * x / M - 1, i);\n\t\tx = (x * 16807) % M;\n\t\ttm = sr * (0.4 + 1.6 * x / M);\n\t}\n\tpoke(dtim, tm, i);\n\tdv = peek(drift, i);\n\tdv = dv + (peek(dtar, i) - dv) * cdr;\n\tpoke(drift, dv, i);\n\n\ttm = peek(jtim, i) - 1;\n\tif (tm <= 0) {\n\t\tx = (x * 16807) % M;\n\t\tpoke(jtar, 2 * x / M - 1, i);\n\t\tx = (x * 16807) % M;\n\t\ttm = sr * (0.04 + 0.08 * x / M);\n\t}\n\tpoke(jtim, tm, i);\n\tjv = peek(jit, i);\n\tjv = jv + (peek(jtar, i) - jv) * cj;\n\tpoke(jit, jv, i);\n\n\ttm = peek(ftim, i) - 1;\n\tif (tm <= 0) {\n\t\tx = (x * 16807) % M;\n\t\tpoke(ftar, 2 * x / M - 1, i);\n\t\tx = (x * 16807) % M;\n\t\ttm = sr * (0.2 + 0.6 * x / M);\n\t}\n\tpoke(ftim, tm, i);\n\tfv = peek(flut, i);\n\tfv = fv + (peek(ftar, i) - fv) * cf;\n\tpoke(flut, fv, i);\n\n\tdg = peek(degs, i);\n\tdg = dg + (peek(degt, i) - dg) * c150;\n\tpoke(degs, dg, i);\n\n\tvp = peek(vph, i) + peek(vrate, i) / sr;\n\tvp = vp - floor(vp);\n\tpoke(vph, vp, i);\n\n\tcents = (1 - q) * amp_dr * dv + q * dg + vib * 18 * sin(twopi * vp) + life * 7 * jv;\n\tf = clamp(fr0 * pow(2, cents / 1200), 1, sr * 0.45);\n\n\t// ------------------------------------------------ nuovo grano\n\tgc = peek(gclk, i) - 1;\n\tif (gc <= 0) {\n\t\tif (ns >= 1) {\n\t\t\tslot = -1;\n\t\t\tfor (k = 0; k < 6; k += 1) {\n\t\t\t\tif (slot < 0) {\n\t\t\t\t\tif (peek(gage, i * 6 + k) >= peek(gdur, i * 6 + k)) {\n\t\t\t\t\t\tslot = k;\n\t\t\t\t\t}\n\t\t\t\t}\n\t\t\t}\n\t\t\tif (slot >= 0) {\n\t\t\t\tgi = i * 6 + slot;\n\t\t\t\tm = clamp(mo + sp * peek(toff, i), 0, 1);\n\t\t\t\tia = 0;\n\t\t\t\twb = 0;\n\t\t\t\tif (ns >= 2) {\n\t\t\t\t\txx = m * (ns - 1);\n\t\t\t\t\tia = min(floor(xx), ns - 2);\n\t\t\t\t\twb = xx - ia;\n\t\t\t\t}\n\t\t\t\tsa = peek(mp, ia);\n\t\t\t\tsb = sa;\n\t\t\t\tif (ns >= 2) {\n\t\t\t\t\tsb = peek(mp, ia + 1);\n\t\t\t\t}\n\t\t\t\tx = (x * 16807) % M;\n\t\t\t\tjt = (2 * x / M - 1) * disp * 0.001;\n\t\t\t\tpr = po + sp * peek(poff, i) * 0.5 + scp;\n\t\t\t\tpr = pr - floor(pr);\n\t\t\t\tla = peek(lens, sa);\n\t\t\t\tlb = peek(lens, sb);\n\t\t\t\tpoke(gia, wrap(pr * la + jt * peek(srs, sa), 0, la), gi);\n\t\t\t\tpoke(gib, wrap(pr * lb + jt * peek(srs, sb), 0, lb), gi);\n\t\t\t\tpoke(gsa, sa, gi);\n\t\t\t\tpoke(gsb, sb, gi);\n\t\t\t\tpoke(gwb, wb, gi);\n\t\t\t\tpoke(gdur, gdurs, gi);\n\t\t\t\tpoke(gage, 0, gi);\n\t\t\t}\n\t\t}\n\t\tx = (x * 16807) % M;\n\t\tgc = gdurs / max(dens, 1) * (1 + irr * 0.9 * (2 * x / M - 1));\n\t}\n\tpoke(gclk, gc, i);\n\n\t// ------------------------------------------------ grani attivi\n\tacc = 0;\n\tfor (k = 0; k < 6; k += 1) {\n\t\tgi = i * 6 + k;\n\t\tag = peek(gage, gi);\n\t\tdu = peek(gdur, gi);\n\t\tif (ag < du) {\n\t\t\tsa = peek(gsa, gi);\n\t\t\tsb = peek(gsb, gi);\n\t\t\twb = peek(gwb, gi);\n\t\t\tja = peek(gia, gi);\n\t\t\tjb = peek(gib, gi);\n\t\t\tva = 0;\n\t\t\tif (sa < 0.5) {\n\t\t\t\tva = peek(bA, ja, 0, interp=\"linear\", boundmode=\"wrap\");\n\t\t\t}\n\t\t\telse if (sa < 1.5) {\n\t\t\t\tva = peek(bB, ja, 0, interp=\"linear\", boundmode=\"wrap\");\n\t\t\t}\n\t\t\telse if (sa < 2.5) {\n\t\t\t\tva = peek(bC, ja, 0, interp=\"linear\", boundmode=\"wrap\");\n\t\t\t}\n\t\t\telse {\n\t\t\t\tva = peek(bD, ja, 0, interp=\"linear\", boundmode=\"wrap\");\n\t\t\t}\n\t\t\tva = va * peek(gns, sa);\n\t\t\tvb = va;\n\t\t\tif (wb > 0.0001) {\n\t\t\t\tif (sb < 0.5) {\n\t\t\t\t\tvb = peek(bA, jb, 0, interp=\"linear\", boundmode=\"wrap\");\n\t\t\t\t}\n\t\t\t\telse if (sb < 1.5) {\n\t\t\t\t\tvb = peek(bB, jb, 0, interp=\"linear\", boundmode=\"wrap\");\n\t\t\t\t}\n\t\t\t\telse if (sb < 2.5) {\n\t\t\t\t\tvb = peek(bC, jb, 0, interp=\"linear\", boundmode=\"wrap\");\n\t\t\t\t}\n\t\t\t\telse {\n\t\t\t\t\tvb = peek(bD, jb, 0, interp=\"linear\", boundmode=\"wrap\");\n\t\t\t\t}\n\t\t\t\tvb = vb * peek(gns, sb);\n\t\t\t}\n\t\t\twin = 0.5 - 0.5 * cos(twopi * ag / du);\n\t\t\tacc = acc + win * mix(va, vb, wb);\n\t\t\tla = peek(lens, sa);\n\t\t\tlb = peek(lens, sb);\n\t\t\tja = ja + f / peek(rts, sa) * peek(srs, sa) / sr;\n\t\t\tjb = jb + f / peek(rts, sb) * peek(srs, sb) / sr;\n\t\t\tpoke(gia, wrap(ja, 0, la), gi);\n\t\t\tpoke(gib, wrap(jb, 0, lb), gi);\n\t\t\tpoke(gage, ag + 1, gi);\n\t\t}\n\t}\n\tsrc = acc * gnorm;\n\n\t// brillantezza: passa-basso a variabili di stato, aperto a 1\n\tfc = clamp(f * pow(2, 1 + 6.5 * br + 1.5 * sp * peek(toff, i)), 20, sr * 0.45);\n\tg = tan(pi * fc / sr);\n\ta1 = 1 / (1 + g * (g + 1.2));\n\ta2 = g * a1;\n\ta3 = g * a2;\n\tic1 = peek(s1, i);\n\tic2 = peek(s2, i);\n\tv3 = src - ic2;\n\tv1 = a1 * ic1 + a2 * v3;\n\tv2 = ic2 + a2 * ic1 + a3 * v3;\n\tpoke(s1, 2 * v1 - ic1, i);\n\tpoke(s2, 2 * v2 - ic2, i);\n\n\tev = peek(envv, i);\n\tce = cr;\n\tif (suona > ev) {\n\t\tce = 1 - exp(-4 / (max(attacco * peek(eoff, i), 1) * 0.001 * sr));\n\t}\n\tev = ev + (suona - ev) * ce;\n\tpoke(envv, ev, i);\n\n\ty = v2 * ev * dbtoa(life * 2.5 * fv) * vo;\n\tpoke(vout, y, i);\n\tth = 0.785398 + lw * (i / 7 - 0.5) * 1.570796;\n\tdl = dl + y * cos(th);\n\tdr = dr + y * sin(th);\n\tpoke(rng, x, i);\n}\n\nout1 = peek(vout, 0);\nout2 = peek(vout, 1);\nout3 = peek(vout, 2);\nout4 = peek(vout, 3);\nout5 = peek(vout, 4);\nout6 = peek(vout, 5);\nout7 = peek(vout, 6);\nout8 = peek(vout, 7);\nout9 = dl * 0.35;\nout10 = dr * 0.35;\n",
         "fontface": 0,
         "fontname": "<Monospaced>",
         "fontsize": 12.0,
         "numinlets": 0,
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
          44.0,
          900.0,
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
          660.0,
          40.0,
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
          110.0,
          660.0,
          40.0,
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
          200.0,
          660.0,
          40.0,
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
          290.0,
          660.0,
          40.0,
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
          380.0,
          660.0,
          40.0,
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
          470.0,
          660.0,
          40.0,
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
          560.0,
          660.0,
          40.0,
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
          650.0,
          660.0,
          40.0,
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
          740.0,
          660.0,
          40.0,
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
          830.0,
          660.0,
          40.0,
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
       }
      ]
     },
     "id": "obj-1"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "js otto_grani.js",
     "numinlets": 1,
     "numoutlets": 5,
     "outlettype": [
      "",
      "",
      "",
      "",
      ""
     ],
     "patching_rect": [
      900,
      800,
      158,
      22
     ],
     "id": "obj-2"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "route A B C D",
     "numinlets": 2,
     "numoutlets": 5,
     "outlettype": [
      "",
      "",
      "",
      "",
      ""
     ],
     "patching_rect": [
      900,
      840,
      134,
      22
     ],
     "id": "obj-3"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "buffer~ og_A",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "float",
      "bang"
     ],
     "patching_rect": [
      900,
      880,
      126,
      22
     ],
     "id": "obj-4"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      900,
      920,
      104,
      22
     ],
     "outlettype": [
      ""
     ],
     "text": "caricato A",
     "id": "obj-5"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "buffer~ og_B",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "float",
      "bang"
     ],
     "patching_rect": [
      1050,
      880,
      126,
      22
     ],
     "id": "obj-6"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      1050,
      920,
      104,
      22
     ],
     "outlettype": [
      ""
     ],
     "text": "caricato B",
     "id": "obj-7"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "buffer~ og_C",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "float",
      "bang"
     ],
     "patching_rect": [
      1200,
      880,
      126,
      22
     ],
     "id": "obj-8"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      1200,
      920,
      104,
      22
     ],
     "outlettype": [
      ""
     ],
     "text": "caricato C",
     "id": "obj-9"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "buffer~ og_D",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "float",
      "bang"
     ],
     "patching_rect": [
      1350,
      880,
      126,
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
      1350,
      920,
      104,
      22
     ],
     "outlettype": [
      ""
     ],
     "text": "caricato D",
     "id": "obj-11"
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
      1000,
      118,
      22
     ],
     "id": "obj-12"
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
      1000,
      118,
      22
     ],
     "id": "obj-13"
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
      1080,
      230,
      22
     ],
     "id": "obj-14"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1616,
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
     "text": "Otto grani",
     "fontsize": 20.0,
     "fontface": 1,
     "id": "obj-15"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1616,
      36,
      760,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      36,
      760,
      20
     ],
     "text": "8 voci granulari da 4 campioni · Morph fra i campioni · Slop verso la scala · una uscita per voce (studio ICST)",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-16"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1616,
      64,
      260,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      64,
      260,
      20
     ],
     "text": "TIMBRO",
     "fontsize": 12.0,
     "fontface": 1,
     "id": "obj-17"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1616,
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
     "id": "obj-18"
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
     "id": "obj-19"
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
     "id": "obj-20"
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
     "id": "obj-21"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend morph",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      40,
      180,
      134,
      22
     ],
     "id": "obj-22"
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
      210,
      182,
      22
     ],
     "id": "obj-23"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1724,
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
     "text": "A · B · C · D (i campioni caricati, in ordine)",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-24"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1616,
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
     "id": "obj-25"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      170,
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
     "id": "obj-26"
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
      170,
      20,
      134,
      22
     ],
     "id": "obj-27"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      170,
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
     "id": "obj-28"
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
      170,
      180,
      142,
      22
     ],
     "id": "obj-29"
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
      170,
      210,
      190,
      22
     ],
     "id": "obj-30"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1724,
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
     "text": "ogni voce: campione, punto di lettura e brillantezza un po' diversi",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-31"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1616,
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
     "id": "obj-32"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      300,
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
     "id": "obj-33"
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
      300,
      20,
      126,
      22
     ],
     "id": "obj-34"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      300,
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
     "id": "obj-35"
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
      300,
      180,
      142,
      22
     ],
     "id": "obj-36"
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
      300,
      210,
      190,
      22
     ],
     "id": "obj-37"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1724,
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
     "id": "obj-38"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1616,
      214,
      260,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      214,
      260,
      20
     ],
     "text": "GRANI",
     "fontsize": 12.0,
     "fontface": 1,
     "id": "obj-39"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1616,
      238,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      238,
      104,
      20
     ],
     "text": "Posizione",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-40"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      430,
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
      239,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-41"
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
      430,
      20,
      126,
      22
     ],
     "id": "obj-42"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      430,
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
      238,
      70,
      22
     ],
     "format": 6,
     "id": "obj-43"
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
      430,
      180,
      118,
      22
     ],
     "id": "obj-44"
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
      430,
      210,
      166,
      22
     ],
     "id": "obj-45"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1724,
      261,
      280,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      261,
      280,
      15
     ],
     "text": "punto di lettura nel file (0 inizio, 1 fine)",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-46"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1616,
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
     "text": "Scorrimento",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-47"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      560,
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
     "size": 2.0,
     "min": -1.0,
     "id": "obj-48"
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
      560,
      20,
      126,
      22
     ],
     "id": "obj-49"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      560,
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
     "id": "obj-50"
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
      560,
      180,
      126,
      22
     ],
     "id": "obj-51"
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
      560,
      210,
      174,
      22
     ],
     "id": "obj-52"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1724,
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
     "text": "la posizione avanza da sola (1 = un file in 10 s)",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-53"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1616,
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
     "text": "Dispersione ms",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-54"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      690,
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
     "size": 1.0,
     "min": 0.0,
     "id": "obj-55"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 0.158",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      690,
      20,
      142,
      22
     ],
     "id": "obj-56"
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
      690,
      100,
      206,
      22
     ],
     "id": "obj-57"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      690,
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
     "id": "obj-58"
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
      690,
      180,
      126,
      22
     ],
     "id": "obj-59"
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
      690,
      210,
      174,
      22
     ],
     "id": "obj-60"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1724,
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
     "text": "oscillazione casuale della posizione",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-61"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1616,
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
     "text": "Grano ms",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-62"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      820,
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
      359,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-63"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 0.54",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      820,
      20,
      134,
      22
     ],
     "id": "obj-64"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "expr 10*pow(100\\, $f1)",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      820,
      100,
      206,
      22
     ],
     "id": "obj-65"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      820,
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
      358,
      70,
      22
     ],
     "format": 6,
     "id": "obj-66"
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
      820,
      180,
      134,
      22
     ],
     "id": "obj-67"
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
      820,
      210,
      182,
      22
     ],
     "id": "obj-68"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1616,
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
     "text": "Densità",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-69"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      950,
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
     "size": 5.0,
     "min": 1.0,
     "id": "obj-70"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 3.0",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      950,
      20,
      126,
      22
     ],
     "id": "obj-71"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      950,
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
     "id": "obj-72"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend dens",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      950,
      180,
      126,
      22
     ],
     "id": "obj-73"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend param dens",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      950,
      210,
      174,
      22
     ],
     "id": "obj-74"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1724,
      409,
      280,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      409,
      280,
      15
     ],
     "text": "grani sovrapposti per voce (1-6)",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-75"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1616,
      426,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      426,
      104,
      20
     ],
     "text": "Irregolarità",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-76"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      1080,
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
      427,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-77"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 0.3",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      1080,
      20,
      126,
      22
     ],
     "id": "obj-78"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      1080,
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
      426,
      70,
      22
     ],
     "format": 6,
     "id": "obj-79"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend irr",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      1080,
      180,
      118,
      22
     ],
     "id": "obj-80"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend param irr",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      1080,
      210,
      166,
      22
     ],
     "id": "obj-81"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1616,
      460,
      260,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      460,
      260,
      20
     ],
     "text": "ALTEZZA",
     "fontsize": 12.0,
     "fontface": 1,
     "id": "obj-82"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1616,
      484,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      484,
      104,
      20
     ],
     "text": "Fondamentale Hz",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-83"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      1210,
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
      484,
      80,
      22
     ],
     "format": 6,
     "id": "obj-84"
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
      1210,
      20,
      158,
      22
     ],
     "id": "obj-85"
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
      1210,
      180,
      126,
      22
     ],
     "id": "obj-86"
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
      1210,
      210,
      174,
      22
     ],
     "id": "obj-87"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1810,
      486,
      220,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      210,
      486,
      220,
      18
     ],
     "text": "al caricamento di A prende la sua nota",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-88"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1616,
      512,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      512,
      104,
      20
     ],
     "text": "Slop",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-89"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      1340,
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
      513,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-90"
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
      1340,
      20,
      126,
      22
     ],
     "id": "obj-91"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      1340,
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
      512,
      70,
      22
     ],
     "format": 6,
     "id": "obj-92"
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
      1340,
      180,
      126,
      22
     ],
     "id": "obj-93"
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
      1340,
      210,
      174,
      22
     ],
     "id": "obj-94"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1724,
      535,
      280,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      535,
      280,
      15
     ],
     "text": "0 unisono · deriva casuale · 1 gradi della scala",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-95"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1616,
      552,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      552,
      104,
      20
     ],
     "text": "Ambito (ottave)",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-96"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      1470,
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
      553,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 4.0,
     "min": 0.0,
     "id": "obj-97"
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
      1470,
      20,
      126,
      22
     ],
     "id": "obj-98"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      1470,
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
      552,
      70,
      22
     ],
     "format": 6,
     "id": "obj-99"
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
      1470,
      240,
      142,
      22
     ],
     "id": "obj-100"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1724,
      575,
      280,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      575,
      280,
      15
     ],
     "text": "quanto si aprono le voci sulla scala",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-101"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1616,
      592,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      592,
      104,
      20
     ],
     "text": "Vibrato",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-102"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      1600,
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
      593,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-103"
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
      1600,
      20,
      126,
      22
     ],
     "id": "obj-104"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      1600,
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
      592,
      70,
      22
     ],
     "format": 6,
     "id": "obj-105"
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
      1600,
      180,
      118,
      22
     ],
     "id": "obj-106"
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
      1600,
      210,
      166,
      22
     ],
     "id": "obj-107"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1616,
      620,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      620,
      104,
      20
     ],
     "text": "Vita",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-108"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      1730,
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
      621,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-109"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 0.3",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      1730,
      20,
      126,
      22
     ],
     "id": "obj-110"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      1730,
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
      620,
      70,
      22
     ],
     "format": 6,
     "id": "obj-111"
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
      1730,
      180,
      126,
      22
     ],
     "id": "obj-112"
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
      1730,
      210,
      174,
      22
     ],
     "id": "obj-113"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2070,
      64,
      260,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      64,
      260,
      20
     ],
     "text": "CAMPIONI (nota rilevata, Hz: correggibile)",
     "fontsize": 12.0,
     "fontface": 1,
     "id": "obj-114"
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
     "id": "obj-115"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "route A B C D",
     "numinlets": 2,
     "numoutlets": 5,
     "outlettype": [
      "",
      "",
      "",
      "",
      ""
     ],
     "patching_rect": [
      1500,
      840,
      134,
      22
     ],
     "id": "obj-116"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "route A B C D",
     "numinlets": 2,
     "numoutlets": 5,
     "outlettype": [
      "",
      "",
      "",
      "",
      ""
     ],
     "patching_rect": [
      1650,
      840,
      134,
      22
     ],
     "id": "obj-117"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2070,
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
     "id": "obj-118"
    }
   },
   {
    "box": {
     "maxclass": "button",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      1860,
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
     "id": "obj-119"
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
      1860,
      100,
      158,
      22
     ],
     "id": "obj-120"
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
      1860,
      140,
      158,
      22
     ],
     "id": "obj-121"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      1860,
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
     "id": "obj-122"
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
      1860,
      270,
      118,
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
      1860,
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
     "id": "obj-124"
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
      1940,
      270,
      118,
      22
     ],
     "id": "obj-125"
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
      1860,
      360,
      158,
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
      2070,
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
     "id": "obj-127"
    }
   },
   {
    "box": {
     "maxclass": "button",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      1990,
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
     "id": "obj-128"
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
      1990,
      100,
      158,
      22
     ],
     "id": "obj-129"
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
      1990,
      140,
      158,
      22
     ],
     "id": "obj-130"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      1990,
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
     "id": "obj-131"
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
      1990,
      270,
      118,
      22
     ],
     "id": "obj-132"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      1990,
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
     "id": "obj-133"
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
      2070,
      270,
      118,
      22
     ],
     "id": "obj-134"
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
      1990,
      360,
      158,
      22
     ],
     "id": "obj-135"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2070,
      146,
      14,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      146,
      14,
      20
     ],
     "text": "C",
     "fontsize": 12.0,
     "fontface": 1,
     "id": "obj-136"
    }
   },
   {
    "box": {
     "maxclass": "button",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      2120,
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
      144,
      22,
      22
     ],
     "id": "obj-137"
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
      2120,
      100,
      158,
      22
     ],
     "id": "obj-138"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend carica C",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      2120,
      140,
      158,
      22
     ],
     "id": "obj-139"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      2120,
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
      144,
      282,
      22
     ],
     "text": "carica un file",
     "id": "obj-140"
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
      2120,
      270,
      118,
      22
     ],
     "id": "obj-141"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      2120,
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
      144,
      74,
      22
     ],
     "format": 6,
     "id": "obj-142"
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
      2200,
      270,
      118,
      22
     ],
     "id": "obj-143"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend radice C",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      2120,
      360,
      158,
      22
     ],
     "id": "obj-144"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2070,
      174,
      14,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      174,
      14,
      20
     ],
     "text": "D",
     "fontsize": 12.0,
     "fontface": 1,
     "id": "obj-145"
    }
   },
   {
    "box": {
     "maxclass": "button",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      2250,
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
      172,
      22,
      22
     ],
     "id": "obj-146"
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
      2250,
      100,
      158,
      22
     ],
     "id": "obj-147"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend carica D",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      2250,
      140,
      158,
      22
     ],
     "id": "obj-148"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      2250,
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
      172,
      282,
      22
     ],
     "text": "carica un file",
     "id": "obj-149"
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
      2250,
      270,
      118,
      22
     ],
     "id": "obj-150"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      2250,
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
      172,
      74,
      22
     ],
     "format": 6,
     "id": "obj-151"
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
      2330,
      270,
      118,
      22
     ],
     "id": "obj-152"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend radice D",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      2250,
      360,
      158,
      22
     ],
     "id": "obj-153"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2070,
      200,
      410,
      16
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      200,
      410,
      16
     ],
     "text": "Carica: il pulsante accanto alla lettera. Si legge il canale 1 del file.",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-154"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2070,
      224,
      260,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      224,
      260,
      20
     ],
     "text": "SUONO",
     "fontsize": 12.0,
     "fontface": 1,
     "id": "obj-155"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2070,
      248,
      100,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      248,
      100,
      20
     ],
     "text": "Suona",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-156"
    }
   },
   {
    "box": {
     "maxclass": "toggle",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      2380,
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
      248,
      22,
      22
     ],
     "id": "obj-157"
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
      2380,
      180,
      134,
      22
     ],
     "id": "obj-158"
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
      2380,
      210,
      182,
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
      2070,
      276,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      276,
      104,
      20
     ],
     "text": "Attacco ms",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-160"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      2510,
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
      277,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-161"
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
      2510,
      20,
      126,
      22
     ],
     "id": "obj-162"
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
      2510,
      100,
      214,
      22
     ],
     "id": "obj-163"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      2510,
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
      276,
      70,
      22
     ],
     "format": 6,
     "id": "obj-164"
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
      2510,
      180,
      150,
      22
     ],
     "id": "obj-165"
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
      2510,
      210,
      198,
      22
     ],
     "id": "obj-166"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2070,
      304,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      304,
      104,
      20
     ],
     "text": "Rilascio ms",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-167"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      2640,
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
      305,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-168"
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
      2640,
      20,
      134,
      22
     ],
     "id": "obj-169"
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
      2640,
      100,
      214,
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
      2640,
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
      304,
      70,
      22
     ],
     "format": 6,
     "id": "obj-171"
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
      2640,
      180,
      158,
      22
     ],
     "id": "obj-172"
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
      2640,
      210,
      206,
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
      2070,
      332,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      332,
      104,
      20
     ],
     "text": "Volume",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-174"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      2770,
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
      333,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-175"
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
      2770,
      20,
      126,
      22
     ],
     "id": "obj-176"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      2770,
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
      332,
      70,
      22
     ],
     "format": 6,
     "id": "obj-177"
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
      2770,
      180,
      142,
      22
     ],
     "id": "obj-178"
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
      2770,
      210,
      190,
      22
     ],
     "id": "obj-179"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2070,
      360,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      360,
      104,
      20
     ],
     "text": "Larghezza",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-180"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      2900,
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
      361,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-181"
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
      2900,
      20,
      126,
      22
     ],
     "id": "obj-182"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      2900,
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
      360,
      70,
      22
     ],
     "format": 6,
     "id": "obj-183"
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
      2900,
      180,
      166,
      22
     ],
     "id": "obj-184"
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
      2900,
      210,
      214,
      22
     ],
     "id": "obj-185"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2178,
      383,
      280,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      578,
      383,
      280,
      15
     ],
     "text": "solo il mix stereo d'ascolto",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-186"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2070,
      406,
      260,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      406,
      260,
      20
     ],
     "text": "SCALA",
     "fontsize": 12.0,
     "fontface": 1,
     "id": "obj-187"
    }
   },
   {
    "box": {
     "maxclass": "button",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      3030,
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
      430,
      22,
      22
     ],
     "id": "obj-188"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2096,
      431,
      90,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      496,
      431,
      90,
      20
     ],
     "text": "Carica .scl",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-189"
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
      3030,
      100,
      110,
      22
     ],
     "id": "obj-190"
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
      3030,
      140,
      150,
      22
     ],
     "id": "obj-191"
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
     "id": "obj-192"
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
     "id": "obj-193"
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
      430,
      286,
      22
     ],
     "text": "24-EDO",
     "id": "obj-194"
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
      458,
      406,
      22
     ],
     "text": "gradi (cent):",
     "id": "obj-195"
    }
   },
   {
    "box": {
     "maxclass": "button",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      3160,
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
      488,
      22,
      22
     ],
     "id": "obj-196"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2096,
      489,
      390,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      496,
      489,
      390,
      20
     ],
     "text": "Nuovo caso (nuove derive, scarti di timbro, posizione e attacco)",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-197"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      3160,
      100,
      96,
      22
     ],
     "outlettype": [
      ""
     ],
     "text": "nuovocaso",
     "id": "obj-198"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2070,
      522,
      260,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      522,
      260,
      20
     ],
     "text": "REGISTRA E USCITE",
     "fontsize": 12.0,
     "fontface": 1,
     "id": "obj-199"
    }
   },
   {
    "box": {
     "maxclass": "toggle",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      3290,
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
      546,
      22,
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
      2096,
      546,
      390,
      32
     ],
     "presentation": 1,
     "presentation_rect": [
      496,
      546,
      390,
      32
     ],
     "text": "Registra in registrazioni/: _voci.wav (8 canali), _mix.wav, _parametri.csv",
     "fontsize": 11.0,
     "fontface": 0,
     "id": "obj-201"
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
      3290,
      100,
      86,
      22
     ],
     "id": "obj-202"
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
      3290,
      130,
      70,
      22
     ],
     "id": "obj-203"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      3350,
      160,
      112,
      22
     ],
     "outlettype": [
      ""
     ],
     "text": "; dsp start",
     "id": "obj-204"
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
      3290,
      190,
      102,
      22
     ],
     "id": "obj-205"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      3290,
      220,
      104,
      22
     ],
     "outlettype": [
      ""
     ],
     "text": "registra 1",
     "id": "obj-206"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      3380,
      220,
      104,
      22
     ],
     "outlettype": [
      ""
     ],
     "text": "registra 0",
     "id": "obj-207"
    }
   },
   {
    "box": {
     "maxclass": "toggle",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      3420,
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
      582,
      22,
      22
     ],
     "id": "obj-208"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2096,
      583,
      390,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      496,
      583,
      390,
      20
     ],
     "text": "Uscite separate (BlackHole): voci sui canali 1–8, mix su 9–10",
     "fontsize": 11.0,
     "fontface": 0,
     "id": "obj-209"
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
      3420,
      100,
      62,
      22
     ],
     "id": "obj-210"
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
      3420,
      130,
      262,
      22
     ],
     "id": "obj-211"
    }
   },
   {
    "box": {
     "maxclass": "ezdac~",
     "numinlets": 2,
     "numoutlets": 0,
     "patching_rect": [
      700,
      1060,
      45,
      45
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      612,
      45,
      45
     ],
     "id": "obj-212"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2122,
      626,
      160,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      522,
      626,
      160,
      18
     ],
     "text": "audio: accendi qui",
     "fontsize": 11.0,
     "fontface": 0,
     "id": "obj-213"
    }
   },
   {
    "box": {
     "maxclass": "meter~",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      40,
      960,
      14,
      50
     ],
     "outlettype": [
      "float"
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      658,
      14,
      60
     ],
     "id": "obj-214"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1614,
      718,
      20,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      14,
      718,
      20,
      18
     ],
     "text": "1",
     "fontsize": 10.0,
     "fontface": 0,
     "id": "obj-215"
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
      1040,
      62,
      22
     ],
     "id": "obj-216"
    }
   },
   {
    "box": {
     "maxclass": "meter~",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      70,
      960,
      14,
      50
     ],
     "outlettype": [
      "float"
     ],
     "presentation": 1,
     "presentation_rect": [
      40,
      658,
      14,
      60
     ],
     "id": "obj-217"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1638,
      718,
      20,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      38,
      718,
      20,
      18
     ],
     "text": "2",
     "fontsize": 10.0,
     "fontface": 0,
     "id": "obj-218"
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
      1040,
      62,
      22
     ],
     "id": "obj-219"
    }
   },
   {
    "box": {
     "maxclass": "meter~",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      100,
      960,
      14,
      50
     ],
     "outlettype": [
      "float"
     ],
     "presentation": 1,
     "presentation_rect": [
      64,
      658,
      14,
      60
     ],
     "id": "obj-220"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1662,
      718,
      20,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      62,
      718,
      20,
      18
     ],
     "text": "3",
     "fontsize": 10.0,
     "fontface": 0,
     "id": "obj-221"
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
      1040,
      62,
      22
     ],
     "id": "obj-222"
    }
   },
   {
    "box": {
     "maxclass": "meter~",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      130,
      960,
      14,
      50
     ],
     "outlettype": [
      "float"
     ],
     "presentation": 1,
     "presentation_rect": [
      88,
      658,
      14,
      60
     ],
     "id": "obj-223"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1686,
      718,
      20,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      86,
      718,
      20,
      18
     ],
     "text": "4",
     "fontsize": 10.0,
     "fontface": 0,
     "id": "obj-224"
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
      1040,
      62,
      22
     ],
     "id": "obj-225"
    }
   },
   {
    "box": {
     "maxclass": "meter~",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      160,
      960,
      14,
      50
     ],
     "outlettype": [
      "float"
     ],
     "presentation": 1,
     "presentation_rect": [
      112,
      658,
      14,
      60
     ],
     "id": "obj-226"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1710,
      718,
      20,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      110,
      718,
      20,
      18
     ],
     "text": "5",
     "fontsize": 10.0,
     "fontface": 0,
     "id": "obj-227"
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
      1040,
      62,
      22
     ],
     "id": "obj-228"
    }
   },
   {
    "box": {
     "maxclass": "meter~",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      190,
      960,
      14,
      50
     ],
     "outlettype": [
      "float"
     ],
     "presentation": 1,
     "presentation_rect": [
      136,
      658,
      14,
      60
     ],
     "id": "obj-229"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1734,
      718,
      20,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      134,
      718,
      20,
      18
     ],
     "text": "6",
     "fontsize": 10.0,
     "fontface": 0,
     "id": "obj-230"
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
      1040,
      62,
      22
     ],
     "id": "obj-231"
    }
   },
   {
    "box": {
     "maxclass": "meter~",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      220,
      960,
      14,
      50
     ],
     "outlettype": [
      "float"
     ],
     "presentation": 1,
     "presentation_rect": [
      160,
      658,
      14,
      60
     ],
     "id": "obj-232"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1758,
      718,
      20,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      158,
      718,
      20,
      18
     ],
     "text": "7",
     "fontsize": 10.0,
     "fontface": 0,
     "id": "obj-233"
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
      1040,
      62,
      22
     ],
     "id": "obj-234"
    }
   },
   {
    "box": {
     "maxclass": "meter~",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      250,
      960,
      14,
      50
     ],
     "outlettype": [
      "float"
     ],
     "presentation": 1,
     "presentation_rect": [
      184,
      658,
      14,
      60
     ],
     "id": "obj-235"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1782,
      718,
      20,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      182,
      718,
      20,
      18
     ],
     "text": "8",
     "fontsize": 10.0,
     "fontface": 0,
     "id": "obj-236"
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
      1040,
      62,
      22
     ],
     "id": "obj-237"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1816,
      698,
      140,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      216,
      698,
      140,
      18
     ],
     "text": "voci (uscite 1–8)",
     "fontsize": 11.0,
     "fontface": 0,
     "id": "obj-238"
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
      940,
      110,
      22
     ],
     "id": "obj-239"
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
      970,
      62,
      22
     ],
     "id": "obj-240"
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
      1000,
      62,
      22
     ],
     "id": "obj-241"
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
      940,
      110,
      22
     ],
     "id": "obj-242"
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
      970,
      62,
      22
     ],
     "id": "obj-243"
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
      1000,
      62,
      22
     ],
     "id": "obj-244"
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
      "obj-1",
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
      "obj-3",
      0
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
      "obj-4",
      0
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
      "obj-5",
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
      "obj-2",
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
      "obj-6",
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
      "obj-7",
      0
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
      "obj-2",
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
      "obj-8",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-8",
      1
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
      "obj-9",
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
      "obj-3",
      3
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
      1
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
      "obj-2",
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
      "obj-12",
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
      "obj-13",
      0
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
      "obj-19",
      0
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
      "obj-21",
      0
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
      "obj-22",
      0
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
      "obj-1",
      0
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
      "obj-23",
      0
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
      "obj-2",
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
      "obj-26",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-26",
      0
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
      "obj-26",
      0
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
      "obj-29",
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
      "obj-26",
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
      "obj-2",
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
      "obj-35",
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
      "obj-36",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-36",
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
      "obj-33",
      0
     ],
     "destination": [
      "obj-37",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-37",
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
      "obj-42",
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
      "obj-43",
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
      "obj-44",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-44",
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
      "obj-41",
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
      "obj-2",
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
      "obj-50",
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
      "obj-51",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-51",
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
      "obj-48",
      0
     ],
     "destination": [
      "obj-52",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-52",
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
      "obj-56",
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
      "obj-55",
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
      "obj-58",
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
      "obj-59",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-59",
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
      "obj-57",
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
      "obj-2",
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
      "obj-65",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-65",
      0
     ],
     "destination": [
      "obj-66",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-65",
      0
     ],
     "destination": [
      "obj-67",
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
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-65",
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
      "obj-2",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-71",
      0
     ],
     "destination": [
      "obj-70",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-70",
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
      "obj-70",
      0
     ],
     "destination": [
      "obj-73",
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
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-70",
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
      "obj-2",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-78",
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
      "obj-79",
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
      "obj-80",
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
      "obj-1",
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
      "obj-2",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-85",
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
      "obj-86",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-86",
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
      "obj-84",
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
      "obj-2",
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
      "obj-92",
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
      "obj-93",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-93",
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
      "obj-90",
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
      "obj-2",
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
      "obj-99",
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
      "obj-100",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-100",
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
      "obj-104",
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
      "obj-103",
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
      "obj-103",
      0
     ],
     "destination": [
      "obj-106",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-106",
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
      "obj-103",
      0
     ],
     "destination": [
      "obj-107",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-107",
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
      "obj-110",
      0
     ],
     "destination": [
      "obj-109",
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
      "obj-111",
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
      "obj-1",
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
      "obj-113",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-113",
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
      "obj-2",
      1
     ],
     "destination": [
      "obj-115",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-115",
      2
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
      "obj-115",
      3
     ],
     "destination": [
      "obj-117",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-115",
      4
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
      "obj-119",
      0
     ],
     "destination": [
      "obj-120",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-120",
      0
     ],
     "destination": [
      "obj-121",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-121",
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
      "obj-116",
      0
     ],
     "destination": [
      "obj-123",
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
      "obj-117",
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
      "obj-124",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-124",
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
      "obj-2",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-128",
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
      "obj-130",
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
      "obj-2",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-116",
      1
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
      "obj-131",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-117",
      1
     ],
     "destination": [
      "obj-134",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-134",
      0
     ],
     "destination": [
      "obj-133",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-133",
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
      "obj-2",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-137",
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
      "obj-2",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-116",
      2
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
      "obj-140",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-117",
      2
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
      "obj-143",
      0
     ],
     "destination": [
      "obj-142",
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
      "obj-2",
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
      "obj-147",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-147",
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
      "obj-2",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-116",
      3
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
      "obj-150",
      0
     ],
     "destination": [
      "obj-149",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-117",
      3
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
      "obj-153",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-153",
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
      "obj-157",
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
      "obj-157",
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
      "obj-2",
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
      "obj-161",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-161",
      0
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
      "obj-163",
      0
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
      "obj-163",
      0
     ],
     "destination": [
      "obj-165",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-165",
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
      "obj-163",
      0
     ],
     "destination": [
      "obj-166",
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
      "obj-2",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-169",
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
      "obj-171",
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
      "obj-1",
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
      "obj-2",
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
      "obj-175",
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
      "obj-177",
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
      "obj-178",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-178",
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
      "obj-175",
      0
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
      "obj-2",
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
      "obj-183",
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
      "obj-184",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-184",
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
      "obj-181",
      0
     ],
     "destination": [
      "obj-185",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-185",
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
      "obj-188",
      0
     ],
     "destination": [
      "obj-190",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-190",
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
      "obj-2",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-115",
      0
     ],
     "destination": [
      "obj-192",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-115",
      1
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
      "obj-192",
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
      "obj-193",
      0
     ],
     "destination": [
      "obj-195",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-196",
      0
     ],
     "destination": [
      "obj-198",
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
      "obj-2",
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
      "obj-202",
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
      1
     ],
     "destination": [
      "obj-204",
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
      "obj-205",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-205",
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
      "obj-2",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-202",
      1
     ],
     "destination": [
      "obj-207",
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
      "obj-210",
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
      "obj-12",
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
      "obj-214",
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
      "obj-216",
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
      "obj-216",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-216",
      0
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
      "obj-1",
      1
     ],
     "destination": [
      "obj-12",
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
      "obj-217",
      0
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
      "obj-219",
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
      "obj-219",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-219",
      0
     ],
     "destination": [
      "obj-14",
      1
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
      "obj-12",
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
      "obj-220",
      0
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
      "obj-222",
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
      "obj-222",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-222",
      0
     ],
     "destination": [
      "obj-14",
      2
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
      "obj-12",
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
      "obj-223",
      0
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
      "obj-225",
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
      "obj-225",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-225",
      0
     ],
     "destination": [
      "obj-14",
      3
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
      "obj-12",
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
      "obj-226",
      0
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
      "obj-228",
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
      "obj-228",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-228",
      0
     ],
     "destination": [
      "obj-14",
      4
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
      "obj-12",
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
      "obj-229",
      0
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
      "obj-231",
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
      "obj-231",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-231",
      0
     ],
     "destination": [
      "obj-14",
      5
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
      "obj-12",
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
      "obj-232",
      0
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
      "obj-234",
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
      "obj-234",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-234",
      0
     ],
     "destination": [
      "obj-14",
      6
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
      "obj-12",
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
      "obj-235",
      0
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
      "obj-237",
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
      "obj-237",
      1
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
      "obj-14",
      7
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
      "obj-239",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-239",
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
      "obj-210",
      0
     ],
     "destination": [
      "obj-240",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-240",
      0
     ],
     "destination": [
      "obj-212",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-239",
      0
     ],
     "destination": [
      "obj-241",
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
      "obj-241",
      1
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
      "obj-14",
      8
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-239",
      0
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
      "obj-1",
      9
     ],
     "destination": [
      "obj-242",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-242",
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
      "obj-210",
      0
     ],
     "destination": [
      "obj-243",
      1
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
      "obj-212",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-242",
      0
     ],
     "destination": [
      "obj-244",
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
      "obj-244",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-244",
      0
     ],
     "destination": [
      "obj-14",
      9
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-242",
      0
     ],
     "destination": [
      "obj-13",
      1
     ]
    }
   }
  ],
  "dependency_cache": [],
  "autosave": 0
 }
}