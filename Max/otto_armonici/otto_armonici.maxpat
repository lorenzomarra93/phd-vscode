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
   866.0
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
         "code": "// armonici_sintesi.genexpr - Otto armonici, primo gen~: sintesi additiva dagli armonici dei campioni (Max 9)\n// Uscite 1-8: le 8 voci (vanno al gen~ d'uscita, lo stesso di Otto nastri).\n//\n// Gli armonici: buffer~ oa_A_harm e oa_B_harm, scritti da otto_armonici.js: una finestra ogni 2048 campioni\n//   del file, 33 valori per finestra (ampiezze degli armonici 1..32 alla nota locale + quota di rumore).\n// Ogni voce legge le finestre nel punto Posizione + Spread * scarto della voce + scorrimento (relativo, 0..1),\n//   interpola fra due finestre e fra A e B (in dB, con il morph della voce m1..m8), e leviga le ampiezze\n//   con la Lentezza (secondi). Nessun grano: 32 oscillatori per voce (rotazione complessa, rinormalizzata),\n//   esattamente armonici della frequenza della voce (Fondamentale, Slop verso la scala, Vibrato, Wow, Flutter).\n// Vita: ogni armonico ha una piccola deriva d'ampiezza (+-3 dB) e d'intonazione (+-2 cent).\n// Aria: rumore moltiplicato per la somma degli armonici (sincrono col periodo), dosato sulla quota di rumore\n//   misurata nel campione.\n// Controllo ogni 32 campioni: frequenze, bersagli delle ampiezze, derive.\n\nParam pos(0.5, min=0, max=1);\nParam scan(0.05, min=-1, max=1);\nParam freeze(0, min=0, max=1);\nParam lent(0.5, min=0.02, max=5);\nParam nharm(32, min=1, max=32);\nParam aria(0.3, min=0, max=1);\nParam spread(0.25, min=0, max=1);\nParam slop(0, min=0, max=1);\nParam vib(0, min=0, max=1);\nParam life(0.3, min=0, max=1);\nParam wow(0.1, min=0, max=1);\nParam flutter(0.05, min=0, max=1);\nParam freq(261.626, min=20, max=4000);\nParam seed(1);\nParam strike(0);\nParam deg1(0);\nParam deg2(0);\nParam deg3(0);\nParam deg4(0);\nParam deg5(0);\nParam deg6(0);\nParam deg7(0);\nParam deg8(0);\nParam m1(0);\nParam m2(0);\nParam m3(0);\nParam m4(0);\nParam m5(0);\nParam m6(0);\nParam m7(0);\nParam m8(0);\nParam mapA(0);\nParam mapB(1);\nParam gainA(1);\nParam gainB(1);\nParam nfA(0);\nParam nfB(0);\nParam harmokA(0);\nParam harmokB(0);\nParam rootA(261.626);\nParam rootB(261.626);\nParam srA(48000);\nParam srB(48000);\n\nBuffer hA(\"oa_A_harm\");\nBuffer hB(\"oa_B_harm\");\n\n// voci\nData rng(8);\nData drift(8);\nData dtar(8);\nData dtim(8);\nData vph(8);\nData vrate(8);\nData wph(8);\nData wrate(8);\nData fph(8);\nData frate(8);\nData poff(8);\nData degs(8);\nData degt(8);\nData md(8);\nData nlev(8);\nData ntgt(8);\nData vout(8);\n// armonici: 8 voci x 32\nData amp(256);\nData tgt(256);\nData px(256);\nData py(256);\nData cw(256);\nData sw(256);\nData jit(256);\nData jtar(256);\nData jtim(256);\nData det(256);\n\nHistory lastseed(-1);\nHistory scanpos(0);\nHistory tick(0);\nHistory sm_pos(0.5);\nHistory sm_slop(0);\nHistory sm_freq(261.626);\n\nM = 2147483647;\nsr = samplerate;\nc150 = 1 - exp(-1 / (0.15 * sr / 32));\ncdr = 1 - exp(-1 / (0.9 * sr / 32));\ncj = 1 - exp(-1 / (0.5 * sr / 32));\nca = 1 - exp(-1 / (max(lent, 0.02) * sr));\n\n// ---------------------------------------------------------------- nuovo caso\nif (seed != lastseed) {\n\tfor (i = 0; i < 8; i += 1) {\n\t\tx = (floor(abs(seed)) * 7919 + (i + 1) * 104729) % (M - 1) + 1;\n\t\tfor (w = 0; w < 4; w += 1) {\n\t\t\tx = (x * 16807) % M;\n\t\t}\n\t\tx = (x * 16807) % M;\n\t\tpoke(vrate, 4.6 + 1.2 * x / M, i);\n\t\tx = (x * 16807) % M;\n\t\tpoke(vph, x / M, i);\n\t\tx = (x * 16807) % M;\n\t\tpoke(wrate, 0.3 + 0.6 * x / M, i);\n\t\tx = (x * 16807) % M;\n\t\tpoke(wph, x / M, i);\n\t\tx = (x * 16807) % M;\n\t\tpoke(frate, 6 + 4 * x / M, i);\n\t\tx = (x * 16807) % M;\n\t\tpoke(fph, x / M, i);\n\t\tx = (x * 16807) % M;\n\t\tpoke(poff, x / M - 0.5, i);\n\t\tfor (k = 0; k < 32; k += 1) {\n\t\t\tj = i * 32 + k;\n\t\t\tx = (x * 16807) % M;\n\t\t\tth0 = twopi * x / M;\n\t\t\tpoke(px, cos(th0), j);\n\t\t\tpoke(py, sin(th0), j);\n\t\t\tx = (x * 16807) % M;\n\t\t\tpoke(det, 2 * x / M - 1, j);\n\t\t\tpoke(jtim, 0, j);\n\t\t}\n\t\tpoke(rng, x, i);\n\t\tpoke(dtim, 0, i);\n\t}\n\tlastseed = seed;\n}\n\n// ---------------------------------------------------------------- controlli\nfz = freeze > 0.5;\nscp = scanpos;\nif (fz == 0) {\n\tscp = scanpos + scan * 0.1 / sr;\n\tscp = scp - floor(scp);\n}\nscanpos = scp;\n\ntk = tick + 1;\nctl = 0;\nif (tk >= 32) {\n\ttk = 0;\n\tctl = 1;\n}\ntick = tk;\n\nif (ctl > 0) {\n\tpo = sm_pos + (pos - sm_pos) * c150;\n\tsm_pos = po;\n\tsl = sm_slop + (slop - sm_slop) * c150;\n\tsm_slop = sl;\n\tfr0 = sm_freq + (freq - sm_freq) * c150;\n\tsm_freq = fr0;\n\tpoke(degt, deg1, 0);\n\tpoke(degt, deg2, 1);\n\tpoke(degt, deg3, 2);\n\tpoke(degt, deg4, 3);\n\tpoke(degt, deg5, 4);\n\tpoke(degt, deg6, 5);\n\tpoke(degt, deg7, 6);\n\tpoke(degt, deg8, 7);\n\tpoke(md, m1, 0);\n\tpoke(md, m2, 1);\n\tpoke(md, m3, 2);\n\tpoke(md, m4, 3);\n\tpoke(md, m5, 4);\n\tpoke(md, m6, 5);\n\tpoke(md, m7, 6);\n\tpoke(md, m8, 7);\n\tt1 = clamp(sl / 0.6, 0, 1);\n\tamp_dr = 60 * t1 * t1 * (3 - 2 * t1);\n\tt2 = clamp((sl - 0.45) / 0.55, 0, 1);\n\tq = t2 * t2 * (3 - 2 * t2);\n\tnh = floor(clamp(nharm, 1, 32));\n\tselA = (mapA < 0.5) ? 0 : 1;\n\tselB = (mapB < 0.5) ? 0 : 1;\n\tokA = (selA == 0) ? harmokA : harmokB;\n\tokB = (selB == 0) ? harmokA : harmokB;\n\tnfa = (selA == 0) ? nfA : nfB;\n\tnfb = (selB == 0) ? nfA : nfB;\n\tfor (i = 0; i < 8; i += 1) {\n\t\tx = peek(rng, i);\n\t\ttm = peek(dtim, i) - 32;\n\t\tif (tm <= 0) {\n\t\t\tx = (x * 16807) % M;\n\t\t\tpoke(dtar, 2 * x / M - 1, i);\n\t\t\tx = (x * 16807) % M;\n\t\t\ttm = sr * (0.4 + 1.6 * x / M);\n\t\t}\n\t\tpoke(dtim, tm, i);\n\t\tdv = peek(drift, i);\n\t\tdv = dv + (peek(dtar, i) - dv) * cdr;\n\t\tpoke(drift, dv, i);\n\t\tdg = peek(degs, i);\n\t\tdg = dg + (peek(degt, i) - dg) * c150;\n\t\tpoke(degs, dg, i);\n\t\tvp = peek(vph, i) + 32 * peek(vrate, i) / sr;\n\t\tvp = vp - floor(vp);\n\t\tpoke(vph, vp, i);\n\t\twp = peek(wph, i) + 32 * peek(wrate, i) / sr;\n\t\twp = wp - floor(wp);\n\t\tpoke(wph, wp, i);\n\t\tfp = peek(fph, i) + 32 * peek(frate, i) / sr;\n\t\tfp = fp - floor(fp);\n\t\tpoke(fph, fp, i);\n\t\tcents = (1 - q) * amp_dr * dv + q * dg + vib * 18 * sin(twopi * vp)\n\t\t\t+ wow * 25 * sin(twopi * wp) + flutter * 6 * sin(twopi * fp);\n\t\tf = clamp(fr0 * pow(2, cents / 1200), 1, sr * 0.45);\n\n\t\t// punto di lettura nelle finestre degli armonici\n\t\tpr = po + spread * peek(poff, i) * 0.5 + scp;\n\t\tpr = pr - floor(pr);\n\t\tfa = pr * max(nfa - 1, 0);\n\t\tfb = pr * max(nfb - 1, 0);\n\t\tfa0 = floor(fa);\n\t\tfb0 = floor(fb);\n\t\twa = fa - fa0;\n\t\twb = fb - fb0;\n\t\tfa1 = min(fa0 + 1, max(nfa - 1, 0));\n\t\tfb1 = min(fb0 + 1, max(nfb - 1, 0));\n\t\tmi = clamp(peek(md, i), 0, 1);\n\n\t\t// rumore misurato (ultimo valore della finestra)\n\t\tna = 0;\n\t\tnb = 0;\n\t\tif (okA > 0.5) {\n\t\t\tif (selA == 0) {\n\t\t\t\tna = mix(peek(hA, fa0 * 33 + 32), peek(hA, fa1 * 33 + 32), wa);\n\t\t\t}\n\t\t\telse {\n\t\t\t\tna = mix(peek(hB, fa0 * 33 + 32), peek(hB, fa1 * 33 + 32), wa);\n\t\t\t}\n\t\t}\n\t\tif (okB > 0.5) {\n\t\t\tif (selB == 0) {\n\t\t\t\tnb = mix(peek(hA, fb0 * 33 + 32), peek(hA, fb1 * 33 + 32), wb);\n\t\t\t}\n\t\t\telse {\n\t\t\t\tnb = mix(peek(hB, fb0 * 33 + 32), peek(hB, fb1 * 33 + 32), wb);\n\t\t\t}\n\t\t}\n\t\tpoke(ntgt, mix(na, nb, mi), i);\n\n\t\tfor (k = 0; k < 32; k += 1) {\n\t\t\tj = i * 32 + k;\n\t\t\t// deriva lenta dell'ampiezza di ogni armonico (Vita)\n\t\t\ttj = peek(jtim, j) - 32;\n\t\t\tif (tj <= 0) {\n\t\t\t\tx = (x * 16807) % M;\n\t\t\t\tpoke(jtar, 2 * x / M - 1, j);\n\t\t\t\tx = (x * 16807) % M;\n\t\t\t\ttj = sr * (0.3 + 0.9 * x / M);\n\t\t\t}\n\t\t\tpoke(jtim, tj, j);\n\t\t\tjv = peek(jit, j);\n\t\t\tjv = jv + (peek(jtar, j) - jv) * cj;\n\t\t\tpoke(jit, jv, j);\n\n\t\t\tfk = (k + 1) * f * pow(2, life * 2 * peek(det, j) / 1200);\n\t\t\tat = 0;\n\t\t\tif (k < nh && fk < sr * 0.45) {\n\t\t\t\taa = 0;\n\t\t\t\tab = 0;\n\t\t\t\tif (okA > 0.5) {\n\t\t\t\t\tif (selA == 0) {\n\t\t\t\t\t\taa = mix(peek(hA, fa0 * 33 + k), peek(hA, fa1 * 33 + k), wa);\n\t\t\t\t\t}\n\t\t\t\t\telse {\n\t\t\t\t\t\taa = mix(peek(hB, fa0 * 33 + k), peek(hB, fa1 * 33 + k), wa);\n\t\t\t\t\t}\n\t\t\t\t}\n\t\t\t\tif (okB > 0.5) {\n\t\t\t\t\tif (selB == 0) {\n\t\t\t\t\t\tab = mix(peek(hA, fb0 * 33 + k), peek(hA, fb1 * 33 + k), wb);\n\t\t\t\t\t}\n\t\t\t\t\telse {\n\t\t\t\t\t\tab = mix(peek(hB, fb0 * 33 + k), peek(hB, fb1 * 33 + k), wb);\n\t\t\t\t\t}\n\t\t\t\t}\n\t\t\t\taa = aa * gainA;\n\t\t\t\tab = ab * gainB;\n\t\t\t\tat = exp((1 - mi) * log(aa + 0.00001) + mi * log(ab + 0.00001)) - 0.00001;\n\t\t\t\tat = max(at, 0) * dbtoa(life * 3 * jv);\n\t\t\t}\n\t\t\tpoke(tgt, at, j);\n\t\t\twk = twopi * fk / sr;\n\t\t\tpoke(cw, cos(wk), j);\n\t\t\tpoke(sw, sin(wk), j);\n\t\t\t// rinormalizza l'oscillatore\n\t\t\tox = peek(px, j);\n\t\t\toy = peek(py, j);\n\t\t\trr = sqrt(ox * ox + oy * oy);\n\t\t\tif (rr > 0) {\n\t\t\t\tpoke(px, ox / rr, j);\n\t\t\t\tpoke(py, oy / rr, j);\n\t\t\t}\n\t\t}\n\t\tpoke(rng, x, i);\n\t}\n}\n\n// ---------------------------------------------------------------- sintesi\nfor (i = 0; i < 8; i += 1) {\n\ts = 0;\n\tfor (k = 0; k < 32; k += 1) {\n\t\tj = i * 32 + k;\n\t\ta = peek(amp, j);\n\t\ta = a + (peek(tgt, j) - a) * ca;\n\t\tpoke(amp, a, j);\n\t\tox = peek(px, j);\n\t\toy = peek(py, j);\n\t\tc = peek(cw, j);\n\t\tsn = peek(sw, j);\n\t\tnx = ox * c - oy * sn;\n\t\tny = ox * sn + oy * c;\n\t\tpoke(px, nx, j);\n\t\tpoke(py, ny, j);\n\t\ts = s + a * ny;\n\t}\n\tnl = peek(nlev, i);\n\tnl = nl + (peek(ntgt, i) - nl) * ca;\n\tpoke(nlev, nl, i);\n\tx = peek(rng, i);\n\tx = (x * 16807) % M;\n\tpoke(rng, x, i);\n\tnz = 2 * x / M - 1;\n\tpoke(vout, s + nz * s * aria * 2 * sqrt(max(nl, 0)), i);\n}\n\nout1 = peek(vout, 0);\nout2 = peek(vout, 1);\nout3 = peek(vout, 2);\nout4 = peek(vout, 3);\nout5 = peek(vout, 4);\nout6 = peek(vout, 5);\nout7 = peek(vout, 6);\nout8 = peek(vout, 7);\n",
         "fontface": 0,
         "fontname": "<Monospaced>",
         "fontsize": 12.0,
         "numinlets": 0,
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
     "text": "js otto_armonici.js",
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
      182,
      22
     ],
     "id": "obj-3"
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
      1400,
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
     "text": "buffer~ oa_A",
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
     "id": "obj-6"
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
     "id": "obj-7"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "buffer~ oa_A_f0",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "float",
      "bang"
     ],
     "patching_rect": [
      1400,
      1120,
      150,
      22
     ],
     "id": "obj-8"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "buffer~ oa_A_harm",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "float",
      "bang"
     ],
     "patching_rect": [
      1400,
      1160,
      166,
      22
     ],
     "id": "obj-9"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "buffer~ oa_A_sf",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "float",
      "bang"
     ],
     "patching_rect": [
      1400,
      1200,
      150,
      22
     ],
     "id": "obj-10"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "buffer~ oa_A_sm",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "float",
      "bang"
     ],
     "patching_rect": [
      1400,
      1240,
      150,
      22
     ],
     "id": "obj-11"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "buffer~ oa_A_ld",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "float",
      "bang"
     ],
     "patching_rect": [
      1400,
      1280,
      150,
      22
     ],
     "id": "obj-12"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "fluid.bufpitch~ @source oa_A @features oa_A_f0 @fftsettings 4096 256 4096 @algorithm 2 @minfreq 40 @maxfreq 2000 @numchans 1 @blocking 0",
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
     "id": "obj-13"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "fluid.bufsinefeature~ @source oa_A @frequency oa_A_sf @magnitude oa_A_sm @fftsettings 4096 2048 4096 @numpeaks 128 @order 1 @padding 0 @numchans 1 @blocking 0",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      "bang"
     ],
     "patching_rect": [
      1400,
      960,
      380,
      22
     ],
     "id": "obj-14"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "fluid.bufloudness~ @source oa_A @features oa_A_ld @windowsize 4096 @hopsize 2048 @kweighting 0 @truepeak 0 @padding 0 @numchans 1 @blocking 0",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      "bang"
     ],
     "patching_rect": [
      1400,
      1000,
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
      1400,
      1040,
      96,
      22
     ],
     "outlettype": [
      ""
     ],
     "text": "altezze A",
     "id": "obj-16"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "buffer~ oa_B",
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
     "id": "obj-17"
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
     "id": "obj-18"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "buffer~ oa_B_f0",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "float",
      "bang"
     ],
     "patching_rect": [
      1800,
      1120,
      150,
      22
     ],
     "id": "obj-19"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "buffer~ oa_B_harm",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "float",
      "bang"
     ],
     "patching_rect": [
      1800,
      1160,
      166,
      22
     ],
     "id": "obj-20"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "buffer~ oa_B_sf",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "float",
      "bang"
     ],
     "patching_rect": [
      1800,
      1200,
      150,
      22
     ],
     "id": "obj-21"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "buffer~ oa_B_sm",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "float",
      "bang"
     ],
     "patching_rect": [
      1800,
      1240,
      150,
      22
     ],
     "id": "obj-22"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "buffer~ oa_B_ld",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "float",
      "bang"
     ],
     "patching_rect": [
      1800,
      1280,
      150,
      22
     ],
     "id": "obj-23"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "fluid.bufpitch~ @source oa_B @features oa_B_f0 @fftsettings 4096 256 4096 @algorithm 2 @minfreq 40 @maxfreq 2000 @numchans 1 @blocking 0",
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
     "id": "obj-24"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "fluid.bufsinefeature~ @source oa_B @frequency oa_B_sf @magnitude oa_B_sm @fftsettings 4096 2048 4096 @numpeaks 128 @order 1 @padding 0 @numchans 1 @blocking 0",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      "bang"
     ],
     "patching_rect": [
      1800,
      960,
      380,
      22
     ],
     "id": "obj-25"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "fluid.bufloudness~ @source oa_B @features oa_B_ld @windowsize 4096 @hopsize 2048 @kweighting 0 @truepeak 0 @padding 0 @numchans 1 @blocking 0",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      "bang"
     ],
     "patching_rect": [
      1800,
      1000,
      380,
      22
     ],
     "id": "obj-26"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      1800,
      1040,
      96,
      22
     ],
     "outlettype": [
      ""
     ],
     "text": "altezze B",
     "id": "obj-27"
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
     "id": "obj-28"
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
     "id": "obj-29"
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
     "id": "obj-30"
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
     "text": "Otto armonici",
     "fontsize": 20.0,
     "fontface": 1,
     "id": "obj-31"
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
     "text": "8 voci additive dagli armonici di due campioni · lo spettro segue il file lentamente · nessun grano · una uscita per voce",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-32"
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
     "id": "obj-33"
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
     "id": "obj-34"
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
     "id": "obj-35"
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
     "id": "obj-36"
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
     "id": "obj-37"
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
     "id": "obj-38"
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
     "text": "dalle ampiezze degli armonici di A a quelle di B",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-39"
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
     "id": "obj-40"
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
     "id": "obj-41"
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
     "id": "obj-42"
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
     "id": "obj-43"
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
     "id": "obj-44"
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
     "id": "obj-45"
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
     "id": "obj-46"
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
     "id": "obj-47"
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
     "id": "obj-48"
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
     "id": "obj-49"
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
     "id": "obj-50"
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
     "id": "obj-51"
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
     "id": "obj-52"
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
     "id": "obj-53"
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
     "id": "obj-54"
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
     "id": "obj-55"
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
     "id": "obj-56"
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
     "id": "obj-57"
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
     "id": "obj-58"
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
     "id": "obj-59"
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
     "id": "obj-60"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1816,
      236,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      236,
      104,
      20
     ],
     "text": "Armonici",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-61"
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
      237,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 31.0,
     "min": 1.0,
     "id": "obj-62"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 32.0",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      600,
      20,
      134,
      22
     ],
     "id": "obj-63"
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
      236,
      70,
      22
     ],
     "format": 6,
     "id": "obj-64"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend nharm",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      600,
      180,
      134,
      22
     ],
     "id": "obj-65"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend param nharm",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      600,
      250,
      182,
      22
     ],
     "id": "obj-66"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1924,
      259,
      280,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      259,
      280,
      15
     ],
     "text": "quanti armonici suonano (1-32)",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-67"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1816,
      276,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      276,
      104,
      20
     ],
     "text": "Aria",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-68"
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
      277,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-69"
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
      740,
      20,
      126,
      22
     ],
     "id": "obj-70"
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
      276,
      70,
      22
     ],
     "format": 6,
     "id": "obj-71"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend aria",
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
     "id": "obj-72"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend param aria",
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
     "id": "obj-73"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1924,
      299,
      280,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      299,
      280,
      15
     ],
     "text": "rumore sul periodo, dosato su quello misurato nel campione",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-74"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1816,
      322,
      400,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      322,
      400,
      20
     ],
     "text": "FILE",
     "fontsize": 12.0,
     "fontface": 1,
     "id": "obj-75"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1816,
      346,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      346,
      104,
      20
     ],
     "text": "Posizione",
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
      880,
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
      347,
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
     "text": "loadmess 0.5",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      880,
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
      880,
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
      346,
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
     "text": "prepend pos",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      880,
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
     "text": "prepend param pos",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      880,
      250,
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
      1924,
      369,
      280,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      369,
      280,
      15
     ],
     "text": "punto del file da cui prendere gli armonici",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-82"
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
     "text": "Scorrimento",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-83"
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
     "size": 2.0,
     "min": -1.0,
     "id": "obj-84"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 0.05",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      1020,
      20,
      134,
      22
     ],
     "id": "obj-85"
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
     "id": "obj-86"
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
      1020,
      180,
      126,
      22
     ],
     "id": "obj-87"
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
      1020,
      250,
      174,
      22
     ],
     "id": "obj-88"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1924,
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
     "text": "lo spettro segue il file (1 = un file in 10 s)",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-89"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1816,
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
     "text": "Freeze",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-90"
    }
   },
   {
    "box": {
     "maxclass": "toggle",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      1160,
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
      426,
      22,
      22
     ],
     "id": "obj-91"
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
      1160,
      180,
      142,
      22
     ],
     "id": "obj-92"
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
      1160,
      250,
      190,
      22
     ],
     "id": "obj-93"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1952,
      429,
      260,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      152,
      429,
      260,
      15
     ],
     "text": "ferma il punto di lettura",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-94"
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
     "text": "Lentezza",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-95"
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
     "size": 1.0,
     "min": 0.0,
     "id": "obj-96"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 0.583",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      1300,
      20,
      142,
      22
     ],
     "id": "obj-97"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "expr 0.02*pow(250\\, $f1)",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      1300,
      100,
      222,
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
     "id": "obj-99"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend lent",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      1300,
      180,
      126,
      22
     ],
     "id": "obj-100"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend param lent",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      1300,
      250,
      174,
      22
     ],
     "id": "obj-101"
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
     "text": "quanto lentamente cambiano gli armonici (0,02-5 s)",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-102"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1816,
      500,
      400,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      500,
      400,
      20
     ],
     "text": "ALTEZZA",
     "fontsize": 12.0,
     "fontface": 1,
     "id": "obj-103"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1816,
      524,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      524,
      104,
      20
     ],
     "text": "Fondamentale Hz",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-104"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      1440,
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
      524,
      80,
      22
     ],
     "format": 6,
     "id": "obj-105"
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
      1440,
      20,
      158,
      22
     ],
     "id": "obj-106"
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
      1440,
      180,
      126,
      22
     ],
     "id": "obj-107"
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
      1440,
      250,
      174,
      22
     ],
     "id": "obj-108"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2010,
      526,
      220,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      210,
      526,
      220,
      18
     ],
     "text": "al caricamento di A prende la sua nota",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-109"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1816,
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
     "text": "Slop",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-110"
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
      553,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-111"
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
      1580,
      20,
      126,
      22
     ],
     "id": "obj-112"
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
      552,
      70,
      22
     ],
     "format": 6,
     "id": "obj-113"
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
      1580,
      180,
      126,
      22
     ],
     "id": "obj-114"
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
      1580,
      250,
      174,
      22
     ],
     "id": "obj-115"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1924,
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
     "text": "0 unisono · deriva casuale · 1 gradi della scala",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-116"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1816,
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
     "text": "Ambito (ottave)",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-117"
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
      593,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 4.0,
     "min": 0.0,
     "id": "obj-118"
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
      1720,
      20,
      126,
      22
     ],
     "id": "obj-119"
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
      592,
      70,
      22
     ],
     "format": 6,
     "id": "obj-120"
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
      1720,
      280,
      142,
      22
     ],
     "id": "obj-121"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1924,
      615,
      280,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      615,
      280,
      15
     ],
     "text": "quanto si aprono le voci sulla scala",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-122"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1816,
      632,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      632,
      104,
      20
     ],
     "text": "Vibrato",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-123"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      1860,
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
      633,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-124"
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
      1860,
      20,
      126,
      22
     ],
     "id": "obj-125"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      1860,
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
      632,
      70,
      22
     ],
     "format": 6,
     "id": "obj-126"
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
      1860,
      180,
      118,
      22
     ],
     "id": "obj-127"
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
      1860,
      250,
      166,
      22
     ],
     "id": "obj-128"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1816,
      660,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      660,
      104,
      20
     ],
     "text": "Vita",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-129"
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
      661,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-130"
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
      2000,
      20,
      126,
      22
     ],
     "id": "obj-131"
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
      660,
      70,
      22
     ],
     "format": 6,
     "id": "obj-132"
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
      2000,
      180,
      126,
      22
     ],
     "id": "obj-133"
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
      2000,
      210,
      126,
      22
     ],
     "id": "obj-134"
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
      2000,
      250,
      174,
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
      1924,
      683,
      280,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      124,
      683,
      280,
      15
     ],
     "text": "ogni armonico respira: ampiezza e intonazione",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-136"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1816,
      700,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      700,
      104,
      20
     ],
     "text": "Wow",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-137"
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
      701,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-138"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 0.1",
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
     "id": "obj-139"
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
      700,
      70,
      22
     ],
     "format": 6,
     "id": "obj-140"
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
      2140,
      180,
      118,
      22
     ],
     "id": "obj-141"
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
      2140,
      250,
      166,
      22
     ],
     "id": "obj-142"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1816,
      728,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      728,
      104,
      20
     ],
     "text": "Flutter",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-143"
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
      729,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-144"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 0.05",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      2280,
      20,
      134,
      22
     ],
     "id": "obj-145"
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
      728,
      70,
      22
     ],
     "format": 6,
     "id": "obj-146"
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
      2280,
      180,
      150,
      22
     ],
     "id": "obj-147"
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
      2280,
      250,
      198,
      22
     ],
     "id": "obj-148"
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
     "id": "obj-149"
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
     "id": "obj-150"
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
     "id": "obj-151"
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
     "id": "obj-152"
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
     "id": "obj-153"
    }
   },
   {
    "box": {
     "maxclass": "button",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      2420,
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
     "id": "obj-154"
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
      2420,
      100,
      158,
      22
     ],
     "id": "obj-155"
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
      2420,
      140,
      158,
      22
     ],
     "id": "obj-156"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      2420,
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
     "id": "obj-157"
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
      2420,
      270,
      118,
      22
     ],
     "id": "obj-158"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      2420,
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
     "id": "obj-159"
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
      2500,
      270,
      118,
      22
     ],
     "id": "obj-160"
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
      2420,
      360,
      158,
      22
     ],
     "id": "obj-161"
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
     "id": "obj-162"
    }
   },
   {
    "box": {
     "maxclass": "button",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      2560,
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
     "id": "obj-163"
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
      2560,
      100,
      158,
      22
     ],
     "id": "obj-164"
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
      2560,
      140,
      158,
      22
     ],
     "id": "obj-165"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      2560,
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
     "id": "obj-166"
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
      2560,
      270,
      118,
      22
     ],
     "id": "obj-167"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      2560,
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
     "id": "obj-168"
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
      2640,
      270,
      118,
      22
     ],
     "id": "obj-169"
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
      2560,
      360,
      158,
      22
     ],
     "id": "obj-170"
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
     "id": "obj-171"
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
     "text": "SUONO",
     "fontsize": 12.0,
     "fontface": 1,
     "id": "obj-172"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2270,
      192,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      192,
      104,
      20
     ],
     "text": "Suona",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-173"
    }
   },
   {
    "box": {
     "maxclass": "toggle",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      2700,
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
      192,
      22,
      22
     ],
     "id": "obj-174"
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
      2700,
      180,
      134,
      22
     ],
     "id": "obj-175"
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
      2700,
      250,
      182,
      22
     ],
     "id": "obj-176"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2270,
      220,
      100,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      220,
      100,
      20
     ],
     "text": "Strike",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-177"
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
      578,
      220,
      22,
      22
     ],
     "id": "obj-178"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      2840,
      100,
      72,
      22
     ],
     "outlettype": [
      ""
     ],
     "text": "strike",
     "id": "obj-179"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2406,
      223,
      260,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      606,
      223,
      260,
      15
     ],
     "text": "riparte dal punto di lettura con un attacco",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-180"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2270,
      248,
      104,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      248,
      104,
      20
     ],
     "text": "Attacco ms",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-181"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      2980,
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
      249,
      200,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-182"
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
      2980,
      20,
      126,
      22
     ],
     "id": "obj-183"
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
      2980,
      100,
      214,
      22
     ],
     "id": "obj-184"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      2980,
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
      248,
      70,
      22
     ],
     "format": 6,
     "id": "obj-185"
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
      2980,
      180,
      150,
      22
     ],
     "id": "obj-186"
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
      2980,
      250,
      198,
      22
     ],
     "id": "obj-187"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2270,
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
     "text": "Rilascio ms",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-188"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      3120,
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
     "id": "obj-189"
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
      3120,
      20,
      134,
      22
     ],
     "id": "obj-190"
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
      3120,
      100,
      214,
      22
     ],
     "id": "obj-191"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      3120,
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
     "id": "obj-192"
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
      3120,
      180,
      158,
      22
     ],
     "id": "obj-193"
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
      3120,
      250,
      206,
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
      2270,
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
     "text": "Volume",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-195"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      3260,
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
     "id": "obj-196"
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
      3260,
      20,
      126,
      22
     ],
     "id": "obj-197"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      3260,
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
     "id": "obj-198"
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
      3260,
      180,
      142,
      22
     ],
     "id": "obj-199"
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
      3260,
      250,
      190,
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
     "text": "Larghezza",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-201"
    }
   },
   {
    "box": {
     "maxclass": "slider",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      3400,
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
     "id": "obj-202"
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
      3400,
      20,
      126,
      22
     ],
     "id": "obj-203"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      3400,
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
     "id": "obj-204"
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
      3400,
      180,
      166,
      22
     ],
     "id": "obj-205"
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
      3400,
      250,
      214,
      22
     ],
     "id": "obj-206"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2378,
      355,
      280,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      578,
      355,
      280,
      15
     ],
     "text": "solo il mix stereo d'ascolto",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-207"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2270,
      376,
      400,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      376,
      400,
      20
     ],
     "text": "SCALA",
     "fontsize": 12.0,
     "fontface": 1,
     "id": "obj-208"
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
      470,
      400,
      22,
      22
     ],
     "id": "obj-209"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2296,
      401,
      90,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      496,
      401,
      90,
      20
     ],
     "text": "Carica .scl",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-210"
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
      3540,
      100,
      110,
      22
     ],
     "id": "obj-211"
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
      3540,
      140,
      150,
      22
     ],
     "id": "obj-212"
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
     "id": "obj-213"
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
     "id": "obj-214"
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
      400,
      286,
      22
     ],
     "text": "24-EDO",
     "id": "obj-215"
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
      428,
      406,
      22
     ],
     "text": "gradi (cent):",
     "id": "obj-216"
    }
   },
   {
    "box": {
     "maxclass": "button",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      3680,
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
      458,
      22,
      22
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
      2296,
      459,
      400,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      496,
      459,
      400,
      20
     ],
     "text": "Nuovo caso (nuove derive, scarti di morph, posizione e brillantezza)",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-218"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      3680,
      100,
      96,
      22
     ],
     "outlettype": [
      ""
     ],
     "text": "nuovocaso",
     "id": "obj-219"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2270,
      492,
      400,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      470,
      492,
      400,
      20
     ],
     "text": "REGISTRA E USCITE",
     "fontsize": 12.0,
     "fontface": 1,
     "id": "obj-220"
    }
   },
   {
    "box": {
     "maxclass": "toggle",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      3820,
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
      516,
      22,
      22
     ],
     "id": "obj-221"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2296,
      516,
      400,
      32
     ],
     "presentation": 1,
     "presentation_rect": [
      496,
      516,
      400,
      32
     ],
     "text": "Registra in registrazioni/: _voci.wav (8 canali), _mix.wav, _parametri.csv",
     "fontsize": 11.0,
     "fontface": 0,
     "id": "obj-222"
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
      3820,
      100,
      86,
      22
     ],
     "id": "obj-223"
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
      3820,
      130,
      70,
      22
     ],
     "id": "obj-224"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      3880,
      160,
      112,
      22
     ],
     "outlettype": [
      ""
     ],
     "text": "; dsp start",
     "id": "obj-225"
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
      3820,
      190,
      102,
      22
     ],
     "id": "obj-226"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      3820,
      220,
      104,
      22
     ],
     "outlettype": [
      ""
     ],
     "text": "registra 1",
     "id": "obj-227"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      3910,
      220,
      104,
      22
     ],
     "outlettype": [
      ""
     ],
     "text": "registra 0",
     "id": "obj-228"
    }
   },
   {
    "box": {
     "maxclass": "toggle",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      3960,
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
      552,
      22,
      22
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
      2296,
      553,
      400,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      496,
      553,
      400,
      20
     ],
     "text": "Uscite separate (BlackHole): voci sui canali 1–8, mix su 9–10",
     "fontsize": 11.0,
     "fontface": 0,
     "id": "obj-230"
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
      3960,
      100,
      62,
      22
     ],
     "id": "obj-231"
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
      3960,
      130,
      262,
      22
     ],
     "id": "obj-232"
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
      582,
      45,
      45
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
      2322,
      596,
      160,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      522,
      596,
      160,
      18
     ],
     "text": "audio: accendi qui",
     "fontsize": 11.0,
     "fontface": 0,
     "id": "obj-234"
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
     "id": "obj-235"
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
     "id": "obj-236"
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
     "id": "obj-237"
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
      594,
      60,
      22
     ],
     "format": 6,
     "id": "obj-238"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2564,
      596,
      60,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      764,
      596,
      60,
      18
     ],
     "text": "CPU %",
     "fontsize": 11.0,
     "fontface": 0,
     "id": "obj-239"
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
      766,
      14,
      60
     ],
     "id": "obj-240"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1814,
      826,
      20,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      14,
      826,
      20,
      18
     ],
     "text": "1",
     "fontsize": 10.0,
     "fontface": 0,
     "id": "obj-241"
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
     "id": "obj-242"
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
      766,
      14,
      60
     ],
     "id": "obj-243"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1838,
      826,
      20,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      38,
      826,
      20,
      18
     ],
     "text": "2",
     "fontsize": 10.0,
     "fontface": 0,
     "id": "obj-244"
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
     "id": "obj-245"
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
      766,
      14,
      60
     ],
     "id": "obj-246"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1862,
      826,
      20,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      62,
      826,
      20,
      18
     ],
     "text": "3",
     "fontsize": 10.0,
     "fontface": 0,
     "id": "obj-247"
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
     "id": "obj-248"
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
      766,
      14,
      60
     ],
     "id": "obj-249"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1886,
      826,
      20,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      86,
      826,
      20,
      18
     ],
     "text": "4",
     "fontsize": 10.0,
     "fontface": 0,
     "id": "obj-250"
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
     "id": "obj-251"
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
      766,
      14,
      60
     ],
     "id": "obj-252"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1910,
      826,
      20,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      110,
      826,
      20,
      18
     ],
     "text": "5",
     "fontsize": 10.0,
     "fontface": 0,
     "id": "obj-253"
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
     "id": "obj-254"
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
      766,
      14,
      60
     ],
     "id": "obj-255"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1934,
      826,
      20,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      134,
      826,
      20,
      18
     ],
     "text": "6",
     "fontsize": 10.0,
     "fontface": 0,
     "id": "obj-256"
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
     "id": "obj-257"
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
      766,
      14,
      60
     ],
     "id": "obj-258"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1958,
      826,
      20,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      158,
      826,
      20,
      18
     ],
     "text": "7",
     "fontsize": 10.0,
     "fontface": 0,
     "id": "obj-259"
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
     "id": "obj-260"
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
      766,
      14,
      60
     ],
     "id": "obj-261"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1982,
      826,
      20,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      182,
      826,
      20,
      18
     ],
     "text": "8",
     "fontsize": 10.0,
     "fontface": 0,
     "id": "obj-262"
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
     "id": "obj-263"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      2016,
      806,
      140,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      216,
      806,
      140,
      18
     ],
     "text": "voci (uscite 1–8)",
     "fontsize": 11.0,
     "fontface": 0,
     "id": "obj-264"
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
     "id": "obj-265"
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
     "id": "obj-266"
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
     "id": "obj-267"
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
     "id": "obj-268"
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
     "id": "obj-269"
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
     "id": "obj-270"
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
      "obj-1",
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
      "obj-3",
      4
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
      "obj-3",
      7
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
      "obj-4",
      0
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
      "obj-3",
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
      "obj-14",
      0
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
      "obj-4",
      1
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
      "obj-17",
      1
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
      "obj-18",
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
      "obj-25",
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
      "obj-3",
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
      "obj-3",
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
      "obj-36",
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
      "obj-37",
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
      "obj-3",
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
      "obj-41",
      0
     ],
     "destination": [
      "obj-46",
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
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-50",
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
      "obj-51",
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
      "obj-49",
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
      "obj-3",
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
      "obj-58",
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
      "obj-3",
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
      "obj-62",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-62",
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
      "obj-62",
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
      "obj-1",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-62",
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
      "obj-66",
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
      "obj-70",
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
      "obj-71",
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
      "obj-1",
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
      "obj-3",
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
      "obj-3",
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
      "obj-88",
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
      "obj-3",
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
      "obj-92",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-92",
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
      "obj-91",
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
      "obj-3",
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
      "obj-96",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-96",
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
      "obj-99",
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
      "obj-1",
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
      "obj-3",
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
      "obj-1",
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
      "obj-3",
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
      "obj-113",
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
      "obj-114",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-114",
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
      "obj-111",
      0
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
      "obj-119",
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
      "obj-120",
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
      "obj-3",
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
      "obj-124",
      0
     ],
     "destination": [
      "obj-127",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-127",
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
      "obj-124",
      0
     ],
     "destination": [
      "obj-128",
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
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-131",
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
      "obj-132",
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
      "obj-1",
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
      "obj-2",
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
      "obj-3",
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
      "obj-140",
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
      "obj-1",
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
      "obj-3",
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
      "obj-146",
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
      "obj-1",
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
      "obj-150",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-150",
      2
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
      "obj-150",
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
      "obj-150",
      4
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
      "obj-154",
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
      "obj-156",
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
      "obj-3",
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
      "obj-157",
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
      "obj-160",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-160",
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
      "obj-164",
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
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-151",
      1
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
      "obj-166",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-152",
      1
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
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-174",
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
      "obj-2",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-174",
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
      "obj-3",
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
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-183",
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
      "obj-185",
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
      "obj-186",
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
      "obj-2",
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
      "obj-187",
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
      "obj-190",
      0
     ],
     "destination": [
      "obj-189",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-189",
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
      "obj-192",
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
      "obj-197",
      0
     ],
     "destination": [
      "obj-196",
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
      "obj-196",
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
      "obj-196",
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
      "obj-203",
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
      "obj-204",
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
      "obj-2",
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
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-209",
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
      "obj-212",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-212",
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
      "obj-150",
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
      "obj-150",
      1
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
      "obj-214",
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
      "obj-217",
      0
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
      "obj-219",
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
      "obj-224",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-224",
      1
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
      "obj-224",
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
      "obj-227",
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
      "obj-3",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-223",
      1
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
      "obj-228",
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
      "obj-229",
      0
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
      "obj-229",
      0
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
      "obj-232",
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
      "obj-237",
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
      "obj-238",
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
      "obj-28",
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
      "obj-240",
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
      "obj-242",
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
      "obj-242",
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
      "obj-30",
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
      "obj-28",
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
      "obj-243",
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
      "obj-245",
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
      "obj-245",
      1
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
      "obj-30",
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
      "obj-28",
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
      "obj-246",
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
      "obj-248",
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
      "obj-248",
      1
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
      "obj-30",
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
      "obj-28",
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
      "obj-249",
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
      "obj-251",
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
      "obj-251",
      1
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
      "obj-30",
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
      "obj-28",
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
      "obj-252",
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
      "obj-254",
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
      "obj-254",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-254",
      0
     ],
     "destination": [
      "obj-30",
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
      "obj-28",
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
      "obj-255",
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
      "obj-257",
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
      "obj-257",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-257",
      0
     ],
     "destination": [
      "obj-30",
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
      "obj-28",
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
      "obj-258",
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
      "obj-260",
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
      "obj-260",
      1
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
      "obj-30",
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
      "obj-28",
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
      "obj-261",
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
      "obj-263",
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
      "obj-263",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-263",
      0
     ],
     "destination": [
      "obj-30",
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
      "obj-265",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-265",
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
      "obj-231",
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
      "obj-233",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-265",
      0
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
      "obj-229",
      0
     ],
     "destination": [
      "obj-267",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-267",
      0
     ],
     "destination": [
      "obj-30",
      8
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-265",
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
      "obj-2",
      9
     ],
     "destination": [
      "obj-268",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-268",
      0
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
      "obj-231",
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
      "obj-233",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-268",
      0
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
      "obj-229",
      0
     ],
     "destination": [
      "obj-270",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-270",
      0
     ],
     "destination": [
      "obj-30",
      9
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-268",
      0
     ],
     "destination": [
      "obj-29",
      1
     ]
    }
   }
  ],
  "dependency_cache": [],
  "autosave": 0
 }
}