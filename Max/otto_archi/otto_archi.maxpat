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
   80.0,
   80.0,
   780.0,
   520.0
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
      700,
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
         "code": "// otto_archi.genexpr - 8 oscillatori \"ad arco\" per lo studio ICST (Max 9, gen~)\n// Uscite 1-8: una voce per uscita (mono, una sorgente dell'AmbiEncoder ciascuna).\n// Uscite 9-10: mix stereo per l'ascolto.\n//\n// Timbro: Morph sinusoide -> triangolo -> dente di sega -> quadra (antialiasing polyBLEP);\n//   Spread sposta ogni voce lungo il Morph e la Brillantezza (timbri diversi fra le voci);\n//   Brillantezza = passa-basso a 12 dB/ott che segue l'altezza; Arco = rumore sincrono col periodo.\n// Altezza: Slop 0 = unisono; poi deriva lenta casuale per voce (come l'Osc Slop del Prophet Rev2),\n//   che cresce fino a +-60 cent; da 0,45 le voci scivolano verso i gradi della scala (deg1..deg8,\n//   in cent dalla fondamentale, calcolati da otto_archi.js); a 1 stanno esattamente sui gradi.\n// Vita: piccole instabilita' di altezza (+-7 cent, ~60 ms) e d'ampiezza (+-2,5 dB, ~0,3 s).\n// Nuovo caso (seed): nuove fasi, velocita' del vibrato, scarti di timbro e di attacco.\n\nParam morph(0.6667, min=0, max=1);\nParam spread(0.25, min=0, max=1);\nParam bright(0.55, min=0, max=1);\nParam bow(0.08, min=0, max=1);\nParam slop(0, min=0, max=1);\nParam vib(0.25, min=0, max=1);\nParam life(0.4, min=0, max=1);\nParam freq(174.614, min=20, max=2000);\nParam suona(0, min=0, max=1);\nParam attacco(1500, min=1, max=30000);\nParam rilascio(3000, min=1, max=30000);\nParam volume(0.5, min=0, max=1);\nParam larghezza(0.8, min=0, max=1);\nParam seed(1);\nParam deg1(0);\nParam deg2(0);\nParam deg3(0);\nParam deg4(0);\nParam deg5(0);\nParam deg6(0);\nParam deg7(0);\nParam deg8(0);\n\nData ph(8);\nData rng(8);\nData drift(8);\nData dtar(8);\nData dtim(8);\nData jit(8);\nData jtar(8);\nData jtim(8);\nData flut(8);\nData ftar(8);\nData ftim(8);\nData vph(8);\nData vrate(8);\nData toff(8);\nData eoff(8);\nData s1(8);\nData s2(8);\nData envv(8);\nData degs(8);\nData degt(8);\nData vout(8);\n\nHistory lastseed(-1);\nHistory sm_morph(0.6667);\nHistory sm_spread(0.25);\nHistory sm_bright(0.55);\nHistory sm_bow(0.08);\nHistory sm_slop(0);\nHistory sm_freq(174.614);\nHistory sm_vol(0.5);\nHistory sm_wid(0.8);\n\nM = 2147483647;\nsr = samplerate;\nc30 = 1 - exp(-1 / (0.03 * sr));\nc150 = 1 - exp(-1 / (0.15 * sr));\ncdr = 1 - exp(-1 / (0.9 * sr));\ncj = 1 - exp(-1 / (0.06 * sr));\ncf = 1 - exp(-1 / (0.3 * sr));\n\n// ---------------------------------------------------------------- nuovo caso\nif (seed != lastseed) {\n\tfor (i = 0; i < 8; i += 1) {\n\t\tx = (floor(abs(seed)) * 7919 + (i + 1) * 104729) % (M - 1) + 1;\n\t\tfor (w = 0; w < 4; w += 1) {\n\t\t\tx = (x * 16807) % M;\n\t\t}\n\t\tx = (x * 16807) % M;\n\t\tpoke(ph, x / M, i);\n\t\tx = (x * 16807) % M;\n\t\tpoke(vrate, 4.6 + 1.2 * x / M, i);\n\t\tx = (x * 16807) % M;\n\t\tpoke(toff, x / M - 0.5, i);\n\t\tx = (x * 16807) % M;\n\t\tpoke(eoff, 0.6 + 0.8 * x / M, i);\n\t\tx = (x * 16807) % M;\n\t\tpoke(vph, x / M, i);\n\t\tpoke(rng, x, i);\n\t\tpoke(dtim, 0, i);\n\t\tpoke(jtim, 0, i);\n\t\tpoke(ftim, 0, i);\n\t}\n\tlastseed = seed;\n}\n\n// ---------------------------------------------------------------- controlli levigati\nmo = sm_morph + (morph - sm_morph) * c30;\nsm_morph = mo;\nsp = sm_spread + (spread - sm_spread) * c30;\nsm_spread = sp;\nbr = sm_bright + (bright - sm_bright) * c30;\nsm_bright = br;\nbw = sm_bow + (bow - sm_bow) * c30;\nsm_bow = bw;\nsl = sm_slop + (slop - sm_slop) * c30;\nsm_slop = sl;\nfr0 = sm_freq + (freq - sm_freq) * c30;\nsm_freq = fr0;\nvo = sm_vol + (volume - sm_vol) * c30;\nsm_vol = vo;\nlw = sm_wid + (larghezza - sm_wid) * c30;\nsm_wid = lw;\n\npoke(degt, deg1, 0);\npoke(degt, deg2, 1);\npoke(degt, deg3, 2);\npoke(degt, deg4, 3);\npoke(degt, deg5, 4);\npoke(degt, deg6, 5);\npoke(degt, deg7, 6);\npoke(degt, deg8, 7);\n\n// Slop: ampiezza della deriva (cent) e quota verso la scala\nt1 = clamp(sl / 0.6, 0, 1);\namp_dr = 60 * t1 * t1 * (3 - 2 * t1);\nt2 = clamp((sl - 0.45) / 0.55, 0, 1);\nq = t2 * t2 * (3 - 2 * t2);\n\ncr = 1 - exp(-4 / (max(rilascio, 1) * 0.001 * sr));\n\ndl = 0;\ndr = 0;\nfor (i = 0; i < 8; i += 1) {\n\tx = peek(rng, i);\n\n\t// deriva lenta: nuovo bersaglio ogni 0,4-2 s\n\ttm = peek(dtim, i) - 1;\n\tif (tm <= 0) {\n\t\tx = (x * 16807) % M;\n\t\tpoke(dtar, 2 * x / M - 1, i);\n\t\tx = (x * 16807) % M;\n\t\ttm = sr * (0.4 + 1.6 * x / M);\n\t}\n\tpoke(dtim, tm, i);\n\tdv = peek(drift, i);\n\tdv = dv + (peek(dtar, i) - dv) * cdr;\n\tpoke(drift, dv, i);\n\n\t// instabilita' veloce dell'altezza: nuovo bersaglio ogni 40-120 ms\n\ttm = peek(jtim, i) - 1;\n\tif (tm <= 0) {\n\t\tx = (x * 16807) % M;\n\t\tpoke(jtar, 2 * x / M - 1, i);\n\t\tx = (x * 16807) % M;\n\t\ttm = sr * (0.04 + 0.08 * x / M);\n\t}\n\tpoke(jtim, tm, i);\n\tjv = peek(jit, i);\n\tjv = jv + (peek(jtar, i) - jv) * cj;\n\tpoke(jit, jv, i);\n\n\t// instabilita' dell'ampiezza: nuovo bersaglio ogni 0,2-0,8 s\n\ttm = peek(ftim, i) - 1;\n\tif (tm <= 0) {\n\t\tx = (x * 16807) % M;\n\t\tpoke(ftar, 2 * x / M - 1, i);\n\t\tx = (x * 16807) % M;\n\t\ttm = sr * (0.2 + 0.6 * x / M);\n\t}\n\tpoke(ftim, tm, i);\n\tfv = peek(flut, i);\n\tfv = fv + (peek(ftar, i) - fv) * cf;\n\tpoke(flut, fv, i);\n\n\t// grado della scala (levigato, per non saltare quando cambia l'ambito)\n\tdg = peek(degs, i);\n\tdg = dg + (peek(degt, i) - dg) * c150;\n\tpoke(degs, dg, i);\n\n\t// vibrato\n\tvp = peek(vph, i) + peek(vrate, i) / sr;\n\tvp = vp - floor(vp);\n\tpoke(vph, vp, i);\n\n\tcents = (1 - q) * amp_dr * dv + q * dg + vib * 18 * sin(twopi * vp) + life * 7 * jv;\n\tf = clamp(fr0 * pow(2, cents / 1200), 1, sr * 0.45);\n\tdt = f / sr;\n\tp = peek(ph, i) + dt;\n\tp = p - floor(p);\n\tpoke(ph, p, i);\n\n\t// forme d'onda allineate in fase (fondamentale come sin), polyBLEP sui salti\n\tsn = sin(twopi * p);\n\ttr = 1 - 2 * abs(2 * fract(p + 0.25) - 1);\n\tb0 = 0;\n\tif (p < dt) {\n\t\tu = p / dt;\n\t\tb0 = u + u - u * u - 1;\n\t}\n\telse if (p > 1 - dt) {\n\t\tu = (p - 1) / dt;\n\t\tb0 = u * u + u + u + 1;\n\t}\n\tsw = 1 - 2 * p + b0;\n\tp2 = fract(p + 0.5);\n\tb1 = 0;\n\tif (p2 < dt) {\n\t\tu = p2 / dt;\n\t\tb1 = u + u - u * u - 1;\n\t}\n\telse if (p2 > 1 - dt) {\n\t\tu = (p2 - 1) / dt;\n\t\tb1 = u * u + u + u + 1;\n\t}\n\tsq = ((p < 0.5) ? 1 : -1) + b0 - b1;\n\n\t// morph: stesso valore efficace per le quattro forme\n\tm = clamp(mo + sp * peek(toff, i), 0, 1);\n\txx = m * 3;\n\tk = min(floor(xx), 2);\n\tfk = xx - k;\n\twv = 0;\n\tif (k < 1) {\n\t\twv = mix(sn, tr * 1.2247, fk);\n\t}\n\telse if (k < 2) {\n\t\twv = mix(tr * 1.2247, sw * 1.2247, fk);\n\t}\n\telse {\n\t\twv = mix(sw * 1.2247, sq * 0.7071, fk);\n\t}\n\n\t// rumore d'arco, piu' forte nella parte del periodo in cui l'arco \"scivola\"\n\tx = (x * 16807) % M;\n\tnz = 2 * x / M - 1;\n\tpm = 0.5 + 0.5 * cos(twopi * p);\n\tnz = nz * pm * pm;\n\tsrc = wv * (1 - 0.5 * bw) + bw * 1.6 * nz;\n\n\t// brillantezza: passa-basso a variabili di stato (Simper), taglio che segue l'altezza\n\tfc = clamp(f * pow(2, 0.5 + 5.5 * br + 1.5 * sp * peek(toff, i)), 20, sr * 0.45);\n\tg = tan(pi * fc / sr);\n\ta1 = 1 / (1 + g * (g + 1.2));\n\ta2 = g * a1;\n\ta3 = g * a2;\n\tic1 = peek(s1, i);\n\tic2 = peek(s2, i);\n\tv3 = src - ic2;\n\tv1 = a1 * ic1 + a2 * v3;\n\tv2 = ic2 + a2 * ic1 + a3 * v3;\n\tpoke(s1, 2 * v1 - ic1, i);\n\tpoke(s2, 2 * v2 - ic2, i);\n\n\t// inviluppo: attacco un po' diverso per ogni voce (entrate non perfettamente insieme)\n\tev = peek(envv, i);\n\tce = cr;\n\tif (suona > ev) {\n\t\tce = 1 - exp(-4 / (max(attacco * peek(eoff, i), 1) * 0.001 * sr));\n\t}\n\tev = ev + (suona - ev) * ce;\n\tpoke(envv, ev, i);\n\n\ty = v2 * ev * dbtoa(life * 2.5 * fv) * vo;\n\tpoke(vout, y, i);\n\tth = 0.785398 + lw * (i / 7 - 0.5) * 1.570796;\n\tdl = dl + y * cos(th);\n\tdr = dr + y * sin(th);\n\tpoke(rng, x, i);\n}\n\nout1 = peek(vout, 0);\nout2 = peek(vout, 1);\nout3 = peek(vout, 2);\nout4 = peek(vout, 3);\nout5 = peek(vout, 4);\nout6 = peek(vout, 5);\nout7 = peek(vout, 6);\nout8 = peek(vout, 7);\nout9 = dl * 0.25;\nout10 = dr * 0.25;\n",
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
     "text": "js otto_archi.js",
     "numinlets": 1,
     "numoutlets": 4,
     "outlettype": [
      "",
      "",
      "",
      ""
     ],
     "patching_rect": [
      700,
      620,
      158,
      22
     ],
     "id": "obj-2"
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
      800,
      118,
      22
     ],
     "id": "obj-3"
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
      800,
      118,
      22
     ],
     "id": "obj-4"
    }
   },
   {
    "box": {
     "maxclass": "ezdac~",
     "numinlets": 2,
     "numoutlets": 0,
     "patching_rect": [
      700,
      860,
      45,
      45
     ],
     "presentation": 1,
     "presentation_rect": [
      400,
      424,
      45,
      45
     ],
     "id": "obj-5"
    }
   },
   {
    "box": {
     "maxclass": "meter~",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      40,
      740,
      14,
      50
     ],
     "outlettype": [
      "float"
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      430,
      14,
      60
     ],
     "id": "obj-6"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1414,
      490,
      20,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      14,
      490,
      20,
      18
     ],
     "text": "1",
     "fontsize": 10.0,
     "fontface": 0,
     "id": "obj-7"
    }
   },
   {
    "box": {
     "maxclass": "meter~",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      70,
      740,
      14,
      50
     ],
     "outlettype": [
      "float"
     ],
     "presentation": 1,
     "presentation_rect": [
      40,
      430,
      14,
      60
     ],
     "id": "obj-8"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1438,
      490,
      20,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      38,
      490,
      20,
      18
     ],
     "text": "2",
     "fontsize": 10.0,
     "fontface": 0,
     "id": "obj-9"
    }
   },
   {
    "box": {
     "maxclass": "meter~",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      100,
      740,
      14,
      50
     ],
     "outlettype": [
      "float"
     ],
     "presentation": 1,
     "presentation_rect": [
      64,
      430,
      14,
      60
     ],
     "id": "obj-10"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1462,
      490,
      20,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      62,
      490,
      20,
      18
     ],
     "text": "3",
     "fontsize": 10.0,
     "fontface": 0,
     "id": "obj-11"
    }
   },
   {
    "box": {
     "maxclass": "meter~",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      130,
      740,
      14,
      50
     ],
     "outlettype": [
      "float"
     ],
     "presentation": 1,
     "presentation_rect": [
      88,
      430,
      14,
      60
     ],
     "id": "obj-12"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1486,
      490,
      20,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      86,
      490,
      20,
      18
     ],
     "text": "4",
     "fontsize": 10.0,
     "fontface": 0,
     "id": "obj-13"
    }
   },
   {
    "box": {
     "maxclass": "meter~",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      160,
      740,
      14,
      50
     ],
     "outlettype": [
      "float"
     ],
     "presentation": 1,
     "presentation_rect": [
      112,
      430,
      14,
      60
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
      1510,
      490,
      20,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      110,
      490,
      20,
      18
     ],
     "text": "5",
     "fontsize": 10.0,
     "fontface": 0,
     "id": "obj-15"
    }
   },
   {
    "box": {
     "maxclass": "meter~",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      190,
      740,
      14,
      50
     ],
     "outlettype": [
      "float"
     ],
     "presentation": 1,
     "presentation_rect": [
      136,
      430,
      14,
      60
     ],
     "id": "obj-16"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1534,
      490,
      20,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      134,
      490,
      20,
      18
     ],
     "text": "6",
     "fontsize": 10.0,
     "fontface": 0,
     "id": "obj-17"
    }
   },
   {
    "box": {
     "maxclass": "meter~",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      220,
      740,
      14,
      50
     ],
     "outlettype": [
      "float"
     ],
     "presentation": 1,
     "presentation_rect": [
      160,
      430,
      14,
      60
     ],
     "id": "obj-18"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1558,
      490,
      20,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      158,
      490,
      20,
      18
     ],
     "text": "7",
     "fontsize": 10.0,
     "fontface": 0,
     "id": "obj-19"
    }
   },
   {
    "box": {
     "maxclass": "meter~",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      250,
      740,
      14,
      50
     ],
     "outlettype": [
      "float"
     ],
     "presentation": 1,
     "presentation_rect": [
      184,
      430,
      14,
      60
     ],
     "id": "obj-20"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1582,
      490,
      20,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      182,
      490,
      20,
      18
     ],
     "text": "8",
     "fontsize": 10.0,
     "fontface": 0,
     "id": "obj-21"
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
      900,
      230,
      22
     ],
     "id": "obj-22"
    }
   },
   {
    "box": {
     "maxclass": "toggle",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      1100,
      760,
      22,
      22
     ],
     "outlettype": [
      "int"
     ],
     "presentation": 1,
     "presentation_rect": [
      400,
      480,
      22,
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
      1826,
      481,
      340,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      426,
      481,
      340,
      20
     ],
     "text": "Uscite separate (BlackHole): voci sui canali 1–8, mix su 9–10",
     "fontsize": 11.0,
     "fontface": 0,
     "id": "obj-24"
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
      1100,
      800,
      62,
      22
     ],
     "id": "obj-25"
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
      1180,
      800,
      262,
      22
     ],
     "id": "obj-26"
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
      860,
      62,
      22
     ],
     "id": "obj-27"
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
      860,
      62,
      22
     ],
     "id": "obj-28"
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
      860,
      62,
      22
     ],
     "id": "obj-29"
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
      860,
      62,
      22
     ],
     "id": "obj-30"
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
      860,
      62,
      22
     ],
     "id": "obj-31"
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
      860,
      62,
      22
     ],
     "id": "obj-32"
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
      860,
      62,
      22
     ],
     "id": "obj-33"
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
      860,
      62,
      22
     ],
     "id": "obj-34"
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
      660,
      740,
      110,
      22
     ],
     "id": "obj-35"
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
      660,
      780,
      62,
      22
     ],
     "id": "obj-36"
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
      660,
      820,
      62,
      22
     ],
     "id": "obj-37"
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
      780,
      740,
      110,
      22
     ],
     "id": "obj-38"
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
      780,
      780,
      62,
      22
     ],
     "id": "obj-39"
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
      780,
      820,
      62,
      22
     ],
     "id": "obj-40"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1612,
      470,
      140,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      212,
      470,
      140,
      18
     ],
     "text": "voci (uscite 1–8)",
     "fontsize": 11.0,
     "fontface": 0,
     "id": "obj-41"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1416,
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
     "text": "Otto archi",
     "fontsize": 20.0,
     "fontface": 1,
     "id": "obj-42"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1416,
      36,
      560,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      36,
      560,
      20
     ],
     "text": "8 oscillatori · Morph · Slop verso la scala · una uscita per voce (studio ICST)",
     "fontsize": 12.0,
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
      1416,
      64,
      200,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      64,
      200,
      20
     ],
     "text": "TIMBRO",
     "fontsize": 12.0,
     "fontface": 1,
     "id": "obj-44"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1416,
      86,
      100,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      86,
      100,
      20
     ],
     "text": "Morph",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-45"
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
      120,
      87,
      180,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-46"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 0.6667",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      40,
      20,
      150,
      22
     ],
     "id": "obj-47"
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
      306,
      86,
      64,
      22
     ],
     "format": 6,
     "id": "obj-48"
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
     "id": "obj-49"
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
     "id": "obj-50"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1520,
      108,
      260,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      120,
      108,
      260,
      15
     ],
     "text": "sinusoide · triangolo · dente di sega · quadra",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-51"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1416,
      126,
      100,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      126,
      100,
      20
     ],
     "text": "Spread",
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
      120,
      127,
      180,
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
     "id": "obj-54"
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
      306,
      126,
      64,
      22
     ],
     "format": 6,
     "id": "obj-55"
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
     "id": "obj-56"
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
     "id": "obj-57"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1520,
      148,
      260,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      120,
      148,
      260,
      15
     ],
     "text": "ogni voce un timbro un po' diverso",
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
      1416,
      166,
      100,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      166,
      100,
      20
     ],
     "text": "Brillantezza",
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
      120,
      167,
      180,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-60"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 0.55",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      300,
      20,
      134,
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
      306,
      166,
      64,
      22
     ],
     "format": 6,
     "id": "obj-62"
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
     "id": "obj-63"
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
     "id": "obj-64"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1416,
      194,
      100,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      194,
      100,
      20
     ],
     "text": "Arco",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-65"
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
      120,
      195,
      180,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-66"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 0.08",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      430,
      20,
      134,
      22
     ],
     "id": "obj-67"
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
      306,
      194,
      64,
      22
     ],
     "format": 6,
     "id": "obj-68"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend bow",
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
     "id": "obj-69"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend param bow",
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
     "id": "obj-70"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1520,
      216,
      260,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      120,
      216,
      260,
      15
     ],
     "text": "rumore d'arco",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-71"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1416,
      236,
      200,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      236,
      200,
      20
     ],
     "text": "ALTEZZA",
     "fontsize": 12.0,
     "fontface": 1,
     "id": "obj-72"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1416,
      258,
      100,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      258,
      100,
      20
     ],
     "text": "Fondamentale Hz",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-73"
    }
   },
   {
    "box": {
     "maxclass": "flonum",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      560,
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
      120,
      258,
      70,
      22
     ],
     "format": 6,
     "id": "obj-74"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 174.614",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      560,
      20,
      158,
      22
     ],
     "id": "obj-75"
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
      560,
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
     "text": "prepend param freq",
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
     "id": "obj-77"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1416,
      286,
      100,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      286,
      100,
      20
     ],
     "text": "Slop",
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
      120,
      287,
      180,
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
     "text": "loadmess 0.0",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      690,
      20,
      126,
      22
     ],
     "id": "obj-80"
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
      306,
      286,
      64,
      22
     ],
     "format": 6,
     "id": "obj-81"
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
      690,
      180,
      126,
      22
     ],
     "id": "obj-82"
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
      690,
      210,
      174,
      22
     ],
     "id": "obj-83"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1520,
      308,
      260,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      120,
      308,
      260,
      15
     ],
     "text": "0 unisono · deriva casuale · 1 gradi della scala",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-84"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1416,
      326,
      100,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      326,
      100,
      20
     ],
     "text": "Ambito (ottave)",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-85"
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
      120,
      327,
      180,
      18
     ],
     "floatoutput": 1,
     "size": 4.0,
     "min": 0.0,
     "id": "obj-86"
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
      820,
      20,
      126,
      22
     ],
     "id": "obj-87"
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
      306,
      326,
      64,
      22
     ],
     "format": 6,
     "id": "obj-88"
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
      820,
      240,
      142,
      22
     ],
     "id": "obj-89"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1520,
      348,
      260,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      120,
      348,
      260,
      15
     ],
     "text": "quanto si aprono le voci sulla scala",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-90"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1416,
      366,
      100,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      366,
      100,
      20
     ],
     "text": "Vibrato",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-91"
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
      120,
      367,
      180,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-92"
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
      950,
      20,
      134,
      22
     ],
     "id": "obj-93"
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
      306,
      366,
      64,
      22
     ],
     "format": 6,
     "id": "obj-94"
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
      950,
      180,
      118,
      22
     ],
     "id": "obj-95"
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
      950,
      210,
      166,
      22
     ],
     "id": "obj-96"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1416,
      394,
      100,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      16,
      394,
      100,
      20
     ],
     "text": "Vita",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-97"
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
      120,
      395,
      180,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-98"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 0.4",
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
     "id": "obj-99"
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
      306,
      394,
      64,
      22
     ],
     "format": 6,
     "id": "obj-100"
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
      1080,
      180,
      126,
      22
     ],
     "id": "obj-101"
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
      1080,
      210,
      174,
      22
     ],
     "id": "obj-102"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1800,
      64,
      200,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      400,
      64,
      200,
      20
     ],
     "text": "SUONO",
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
      1800,
      86,
      100,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      400,
      86,
      100,
      20
     ],
     "text": "Suona",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-104"
    }
   },
   {
    "box": {
     "maxclass": "toggle",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      1210,
      60,
      22,
      22
     ],
     "outlettype": [
      "int"
     ],
     "presentation": 1,
     "presentation_rect": [
      504,
      86,
      22,
      22
     ],
     "id": "obj-105"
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
      1210,
      180,
      134,
      22
     ],
     "id": "obj-106"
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
      1210,
      210,
      182,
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
      1800,
      114,
      100,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      400,
      114,
      100,
      20
     ],
     "text": "Attacco ms",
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
      504,
      115,
      180,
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
     "text": "loadmess 0.659",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      1340,
      20,
      142,
      22
     ],
     "id": "obj-110"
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
      1340,
      100,
      214,
      22
     ],
     "id": "obj-111"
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
      690,
      114,
      64,
      22
     ],
     "format": 6,
     "id": "obj-112"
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
      1340,
      180,
      150,
      22
     ],
     "id": "obj-113"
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
      1340,
      210,
      198,
      22
     ],
     "id": "obj-114"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1800,
      142,
      100,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      400,
      142,
      100,
      20
     ],
     "text": "Rilascio ms",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-115"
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
      504,
      143,
      180,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-116"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "loadmess 0.75",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      1470,
      20,
      134,
      22
     ],
     "id": "obj-117"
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
      1470,
      100,
      214,
      22
     ],
     "id": "obj-118"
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
      690,
      142,
      64,
      22
     ],
     "format": 6,
     "id": "obj-119"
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
      1470,
      180,
      158,
      22
     ],
     "id": "obj-120"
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
      1470,
      210,
      206,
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
      1800,
      170,
      100,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      400,
      170,
      100,
      20
     ],
     "text": "Volume",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-122"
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
      504,
      171,
      180,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-123"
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
      1600,
      20,
      126,
      22
     ],
     "id": "obj-124"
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
      690,
      170,
      64,
      22
     ],
     "format": 6,
     "id": "obj-125"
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
      1600,
      180,
      142,
      22
     ],
     "id": "obj-126"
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
      1600,
      210,
      190,
      22
     ],
     "id": "obj-127"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1800,
      198,
      100,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      400,
      198,
      100,
      20
     ],
     "text": "Larghezza",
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
      504,
      199,
      180,
      18
     ],
     "floatoutput": 1,
     "size": 1.0,
     "min": 0.0,
     "id": "obj-129"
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
      1730,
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
      690,
      198,
      64,
      22
     ],
     "format": 6,
     "id": "obj-131"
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
      1730,
      180,
      166,
      22
     ],
     "id": "obj-132"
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
      1730,
      210,
      214,
      22
     ],
     "id": "obj-133"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1904,
      220,
      260,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      504,
      220,
      260,
      15
     ],
     "text": "solo il mix stereo d'ascolto",
     "fontsize": 9.5,
     "fontface": 0,
     "id": "obj-134"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1800,
      244,
      200,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      400,
      244,
      200,
      20
     ],
     "text": "SCALA",
     "fontsize": 12.0,
     "fontface": 1,
     "id": "obj-135"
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
      400,
      266,
      22,
      22
     ],
     "id": "obj-136"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1826,
      267,
      90,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      426,
      267,
      90,
      20
     ],
     "text": "Carica .scl",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-137"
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
      1860,
      100,
      110,
      22
     ],
     "id": "obj-138"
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
      1860,
      140,
      150,
      22
     ],
     "id": "obj-139"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "route scala gradi",
     "numinlets": 2,
     "numoutlets": 3,
     "outlettype": [
      "",
      "",
      ""
     ],
     "patching_rect": [
      700,
      660,
      166,
      22
     ],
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
      700,
      690,
      118,
      22
     ],
     "id": "obj-141"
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
      820,
      690,
      118,
      22
     ],
     "id": "obj-142"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      940,
      690,
      230,
      22
     ],
     "outlettype": [
      ""
     ],
     "presentation": 1,
     "presentation_rect": [
      520,
      266,
      230,
      22
     ],
     "text": "24-EDO",
     "id": "obj-143"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      940,
      720,
      350,
      22
     ],
     "outlettype": [
      ""
     ],
     "presentation": 1,
     "presentation_rect": [
      400,
      294,
      350,
      22
     ],
     "text": "gradi (cent):",
     "id": "obj-144"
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
      400,
      326,
      22,
      22
     ],
     "id": "obj-145"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1826,
      327,
      300,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      426,
      327,
      300,
      20
     ],
     "text": "Nuovo caso (nuove derive, fasi, timbri)",
     "fontsize": 12.0,
     "fontface": 0,
     "id": "obj-146"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      1990,
      100,
      96,
      22
     ],
     "outlettype": [
      ""
     ],
     "text": "nuovocaso",
     "id": "obj-147"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1800,
      360,
      200,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      400,
      360,
      200,
      20
     ],
     "text": "REGISTRA",
     "fontsize": 12.0,
     "fontface": 1,
     "id": "obj-148"
    }
   },
   {
    "box": {
     "maxclass": "toggle",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      2120,
      60,
      22,
      22
     ],
     "outlettype": [
      "int"
     ],
     "presentation": 1,
     "presentation_rect": [
      400,
      382,
      22,
      22
     ],
     "id": "obj-149"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1826,
      383,
      330,
      32
     ],
     "presentation": 1,
     "presentation_rect": [
      426,
      383,
      330,
      32
     ],
     "text": "in registrazioni/: _voci.wav (8 canali), _mix.wav, _parametri.csv",
     "fontsize": 11.0,
     "fontface": 0,
     "id": "obj-150"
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
      2120,
      100,
      86,
      22
     ],
     "id": "obj-151"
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
      2120,
      130,
      70,
      22
     ],
     "id": "obj-152"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      2180,
      160,
      112,
      22
     ],
     "outlettype": [
      ""
     ],
     "text": "; dsp start",
     "id": "obj-153"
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
      2120,
      190,
      102,
      22
     ],
     "id": "obj-154"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      2120,
      220,
      104,
      22
     ],
     "outlettype": [
      ""
     ],
     "text": "registra 1",
     "id": "obj-155"
    }
   },
   {
    "box": {
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      2210,
      220,
      104,
      22
     ],
     "outlettype": [
      ""
     ],
     "text": "registra 0",
     "id": "obj-156"
    }
   },
   {
    "box": {
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1852,
      438,
      160,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      452,
      438,
      160,
      18
     ],
     "text": "audio: accendi qui",
     "fontsize": 11.0,
     "fontface": 0,
     "id": "obj-157"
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
      2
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
      3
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
      "obj-3",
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
      "obj-6",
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
      "obj-3",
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
      "obj-8",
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
      "obj-3",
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
      "obj-10",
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
      "obj-3",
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
      "obj-12",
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
      "obj-3",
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
      "obj-14",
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
      "obj-3",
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
      "obj-16",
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
      "obj-3",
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
      "obj-18",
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
      "obj-3",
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
      "obj-20",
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
      "obj-25",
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
      "obj-27",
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
      "obj-27",
      1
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
      "obj-22",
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
      "obj-28",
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
      "obj-28",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-28",
      0
     ],
     "destination": [
      "obj-22",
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
      "obj-29",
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
      "obj-29",
      1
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
      "obj-22",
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
      "obj-30",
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
      "obj-30",
      1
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
      "obj-22",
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
      "obj-31",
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
      "obj-31",
      1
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
      "obj-22",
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
      "obj-32",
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
      "obj-32",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-32",
      0
     ],
     "destination": [
      "obj-22",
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
      "obj-33",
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
      "obj-33",
      1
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
      "obj-22",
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
      "obj-34",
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
      "obj-34",
      1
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
      "obj-22",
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
      "obj-36",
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
      "obj-36",
      1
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
      "obj-5",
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
      "obj-23",
      0
     ],
     "destination": [
      "obj-37",
      1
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
      "obj-22",
      8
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
      "obj-4",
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
      "obj-39",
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
      "obj-39",
      1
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
      "obj-5",
      1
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
      "obj-23",
      0
     ],
     "destination": [
      "obj-40",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-40",
      0
     ],
     "destination": [
      "obj-22",
      9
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
      "obj-4",
      1
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-47",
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
      "obj-48",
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
      "obj-1",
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
      "obj-50",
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
      "obj-2",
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
      "obj-2",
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
      "obj-2",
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
      "obj-68",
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
      "obj-1",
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
      "obj-2",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-75",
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
      "obj-2",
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
      "obj-79",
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
      "obj-82",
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
      "obj-79",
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
      "obj-2",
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
      "obj-88",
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
      "obj-89",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-89",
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
      "obj-93",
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
      "obj-94",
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
      "obj-95",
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
      "obj-1",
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
      "obj-2",
      0
     ]
    }
   },
   {
    "patchline": {
     "source": [
      "obj-99",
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
      "obj-100",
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
      "obj-102",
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
      "obj-2",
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
      "obj-111",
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
      "obj-113",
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
      "obj-2",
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
      "obj-119",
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
      "obj-120",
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
      "obj-2",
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
      "obj-125",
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
      "obj-1",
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
      "obj-1",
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
      "obj-2",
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
      "obj-2",
      1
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
      "obj-140",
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
      "obj-140",
      1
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
      "obj-145",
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
      "obj-2",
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
      "obj-152",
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
      "obj-153",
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
      "obj-154",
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
      "obj-2",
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
      "obj-2",
      0
     ]
    }
   }
  ],
  "dependency_cache": [],
  "autosave": 0
 }
}