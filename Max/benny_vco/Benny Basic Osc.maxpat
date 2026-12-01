{
 "patcher": {
  "fileversion": 1,
  "appversion": {
   "major": 8,
   "minor": 6,
   "revision": 0,
   "architecture": "x64",
   "modernui": 1
  },
  "classnamespace": "box",
  "rect": [
   100,
   100,
   1300,
   700
  ],
  "openrect": [
   0,
   0,
   0,
   169
  ],
  "openinpresentation": 1,
  "default_fontsize": 10.0,
  "default_fontface": 0,
  "default_fontname": "Arial Bold",
  "gridsize": [
   8,
   8
  ],
  "devicewidth": 0,
  "description": "Oscillatore basic osc di Benny (James Holden) come strumento",
  "boxes": [
   {
    "box": {
     "maxclass": "newobj",
     "text": "gen~",
     "numinlets": 3,
     "numoutlets": 2,
     "outlettype": [
      "signal",
      "signal"
     ],
     "patching_rect": [
      40,
      420,
      120,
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
       134.0,
       134.0,
       1061.0,
       675.0
      ],
      "gridsize": [
       15.0,
       15.0
      ],
      "boxes": [
       {
        "box": {
         "id": "obj-5",
         "maxclass": "newobj",
         "numinlets": 0,
         "numoutlets": 1,
         "outlettype": [
          ""
         ],
         "patching_rect": [
          769.0,
          14.0,
          28.0,
          22.0
         ],
         "text": "in 3"
        }
       },
       {
        "box": {
         "id": "obj-7",
         "maxclass": "newobj",
         "numinlets": 1,
         "numoutlets": 0,
         "patching_rect": [
          954.0,
          658.0,
          35.0,
          22.0
         ],
         "text": "out 2"
        }
       },
       {
        "box": {
         "id": "obj-1",
         "maxclass": "newobj",
         "numinlets": 0,
         "numoutlets": 1,
         "outlettype": [
          ""
         ],
         "patching_rect": [
          50.0,
          14.0,
          28.0,
          22.0
         ],
         "text": "in 1"
        }
       },
       {
        "box": {
         "id": "obj-2",
         "maxclass": "newobj",
         "numinlets": 0,
         "numoutlets": 1,
         "outlettype": [
          ""
         ],
         "patching_rect": [
          409.5,
          14.0,
          28.0,
          22.0
         ],
         "text": "in 2"
        }
       },
       {
        "box": {
         "code": "// Benny \"source.basic.osc\" (James Holden, Hippocratic License 3.0) estratto come oscillatore autonomo.\n// Modifiche rispetto all'originale:\n//  - i parametri arrivano come Param (prima: peek dal voice_parameter_buffer del motore di Benny);\n//  - le tabelle osc_shape_lookup e detuning sono ricreate in Data locali all'avvio\n//    con le stesse formule di code/init_functions.js e patchers/benny_engine.maxpat;\n//  - la tabella EPTR \u00e8 sostituita dalla sua formula: tanh(4 sin(pi*i/16383 - pi/2));\n//  - mtof_lookup (accordatura 12-TET a 440 Hz) sostituita da mtof().\n// La sintesi (EPTR di Ernest Meyer / yofiel.com, integratore del dente di sega) \u00e8 invariata.\n\neptr(ramp, ed1, ew1){\n\ted2 = 8192 / ed1;\n\tew2 = 1 - ew1;\n\tif (ramp <= ew1 - ed1) return -1;\n\telse if (ramp < ew1 + ed1) {\n\t\ti = clip(floor(ed2 * (ramp - ew1 + ed1)), 0, 16383);\n\t\treturn tanh(4 * sin(i * pi / 16383 - halfpi));\n\t}\n\telse if (ramp <= ew2 - ed1) return 1;\n\telse if (ramp < ew2 + ed1) {\n\t\ti = clip(floor(ed2 * (ramp - ew2 + ed1)), 0, 16383);\n\t\treturn neg(tanh(4 * sin(i * pi / 16383 - halfpi)));\n\t}\n\telse return -1;\n}\n\neptr_rect2(fc, fm, pulsewidth, sync){\n\tHistory z0; History z1; History z2; History z3; History z4;\n\tHistory zt(0); History zr(0); History t2(0); History t1(0);\n\tHistory ret(0);\n\tsr2 = 2 / samplerate;\n\tinc = fc * sr2 * (1 + fm);\n\tsnc = sync;\n\tw1 = scale(pulsewidth, 0, 1, .0025, .4975);\n\tr1 = (snc) ? 0 : wrap(inc + z0, -1, 1);\n\tz0 = r1;\n\tz1 = inc; z2 = z1; z3 = z2; z4 = z3;\n\tinc2 = interp(inc, z1, z2, z3, z4, mode=\"spline\");\n\tr2 = r1 * .5 + .5;\n\tt0 = delta(r2);\n\tif (t0 > 0) { t2 = r2 - t0 * .6666667; t1 = r2 - t0 * .3333333; }\n\telse { t2 = wrap(zt * .3333333 + zr, 0, 1); t1 = wrap(zt * .6666667 + zr, 0, 1); }\n\tzt = t0; zr = r2;\n\td1 = inc2;\n\ttt2 = eptr(t2, d1, w1); tt1 = eptr(t1, d1, w1); tt0 = eptr(r2, d1, w1);\n\tif (tt2 == tt1 && tt1 == tt0) { ret = tt0; }\n\telse if (tt2 != -1 && tt1 == -1 && tt0 != -1) { ret = -1; }\n\telse if (tt2 != 1 && tt1 == 1 && tt0 != 1) { ret = 1; }\n\telse { ret = (tt2 + tt1 + tt0) * .33333333; }\n\treturn ret;\n}\n\neptr_rect(fc, fm, pulsewidth, sync){\n\tHistory z0; History z1; History z2; History z3; History z4;\n\tHistory zt(0); History zr(0); History t2(0); History t1(0);\n\tHistory ret(0);\n\tsr2 = 2 / samplerate;\n\tinc = fc * sr2 * (1 + fm);\n\tsnc = 0;\n\tif (sync) {\n\t\tsnc = (change(fm > 0) > 0);\n\t\tif (sync == 1) fm = 0;\n\t}\n\tw1 = scale(pulsewidth, 0, 1, .0025, .4975);\n\tr1 = (snc) ? 0 : wrap(inc + z0, -1, 1);\n\tz0 = r1;\n\tz1 = inc; z2 = z1; z3 = z2; z4 = z3;\n\tinc2 = interp(inc, z1, z2, z3, z4, mode=\"spline\");\n\tr2 = r1 * .5 + .5;\n\tt0 = delta(r2);\n\tif (t0 > 0) { t2 = r2 - t0 * .6666667; t1 = r2 - t0 * .3333333; }\n\telse { t2 = wrap(zt * .3333333 + zr, 0, 1); t1 = wrap(zt * .6666667 + zr, 0, 1); }\n\tzt = t0; zr = r2;\n\td1 = inc2;\n\ttt2 = eptr(t2, d1, w1); tt1 = eptr(t1, d1, w1); tt0 = eptr(r2, d1, w1);\n\tif (tt2 == tt1 && tt1 == tt0) { ret = tt0; }\n\telse if (tt2 != -1 && tt1 == -1 && tt0 != -1) { ret = -1; }\n\telse if (tt2 != 1 && tt1 == 1 && tt0 != 1) { ret = 1; }\n\telse { ret = (tt2 + tt1 + tt0) * .33333333; }\n\treturn ret;\n}\n\nintegrator_saw(rectin, pitch, pw, sync){\n\tHistory integ(0);\n\tif (sync) {\n\t\tinteg = 0;\n\t} else {\n\t\tpws = clip(scale(pw, 0, 1, .005, .995), .005, .995);\n\t\toffset = (2 * pws - 1);\n\t\tsc = -pitch / (pws * (pws - 1) * samplerate);\n\t\tinteg = clip(integ + (rectin + offset) * sc, -1, 1);\n\t}\n\treturn integ;\n}\n\nData shape(4096, 4);\nData detuning(16384);\nHistory ready(0);\n\nHistory cursor_s(0);\nHistory cursor_p(0);\nHistory tp(60), op(0), ov(0), sha(0), sha_off(0);\n\nParam p(60, min=0, max=128);          // nota MIDI\nParam v(0, min=0, max=127);           // velocity (0 = nota rilasciata)\nParam shape_p(0, min=0, max=1);       // sin > tri > saw > pulse > sqr > tri > sin\nParam octave(0, min=-4, max=3);       // ottava (range)\nParam unstab_p(0.02, min=0, max=1);   // instabilit\u00e0 dell'altezza\nParam unstab_s(0.02, min=0, max=1);   // instabilit\u00e0 della forma\nParam detune_st(0, min=-24, max=24);  // intonazione in semitoni\nParam fmmode(0, min=0, max=3);        // 0 lin fm, 1 exp fm, 2 sync, 3 sync & fm\nParam out2mode(0, min=0, max=3);      // sub: 0 sin -1 ott, 1 rect, 2 saw, 3 rumore\nParam porta_p(0, min=0, max=1);       // portamento\nParam level(0.8, min=0, max=1);       // livello oscillatore\nParam sublevel(0, min=0, max=1);      // livello sub (uscita 2 mescolata nell'uscita 1)\n\n// --- tabelle, una volta all'avvio (stesse formule di Benny)\nif (ready == 0) {\n\tfor (i = 0; i < 4096; i += 1) {\n\t\tt = i * 6 / 4096;\n\t\ttt = floor(t);\n\t\tfr = t - tt;\n\t\ta_sin = selector(tt + 1, 1, 0, 0, 0, 0, 0);  b_sin = selector(tt + 1, 0, 0, 0, 0, 0, 1);\n\t\ta_tri = selector(tt + 1, 0, 1, 1, 0, 0, 1);  b_tri = selector(tt + 1, 1, 1, 0, 0, 1, 0);\n\t\ta_sqr = selector(tt + 1, 0, 0, 0, 1, 1, 0);  b_sqr = selector(tt + 1, 0, 0, 1, 1, 0, 0);\n\t\ta_pw  = selector(tt + 1, 0, 0, 1, 1, 0, 0);  b_pw  = selector(tt + 1, 0, 1, 1, 0, 0, 0);\n\t\tpoke(shape, a_sin * (1 - fr) + b_sin * fr, i, 0);\n\t\tpoke(shape, a_tri * (1 - fr) + b_tri * fr, i, 1);\n\t\tpoke(shape, a_sqr * (1 - fr) + b_sqr * fr, i, 2);\n\t\tpoke(shape, 0.5 + 0.48 * (a_pw * (1 - fr) + b_pw * fr), i, 3);\n\t}\n\tw = 0;\n\tfor (i = 0; i < 16384; i += 1) {\n\t\tw = noise() * 0.005 + w * 0.995;          // come \"drunk\" + filtro in benny_engine\n\t\tpoke(detuning, w, i, 0);\n\t}\n\tready = 1;\n}\n\n// --- parametri (in Benny letti dal buffer a ogni vettore)\nrange = 12 * floor(octave);\npu = unstab_p * unstab_p * unstab_p * 20;\ncr = pu / 1000;\nsu = unstab_s * unstab_s * 8;\nsrate_s = su / 4200;\nfm_n = (floor(fmmode) + 0.5) / 4;\nou2 = (floor(out2mode) + 0.5) / 4;\nexpfm = ((fm_n >= 0.25) && (fm_n < 0.5)) * 128;\nporta = mstosamps((100 * porta_p) * (100 * porta_p));\n\nif ((p != op) || ((v != ov) && (v > 0))) { tp = p; op = p; ov = v; }\n\ncursor_p = wrap(cursor_p + 0.0000005 + 0.000001 * cr);\ncursor_s = wrap(cursor_s + srate_s);\npink_s = sample(detuning, cursor_s, 0);\npink_p = sample(detuning, cursor_p, 0);\n\nsh = shape_p + su * pink_s;\nsdif = sh + sha_off - sha;\nif (sdif > 0.5) sha_off -= 1;\nif (sdif < -0.5) sha_off += 1;\nsha = in2 + slide(sh + sha_off, 5000, 5000);\nsin_l, tri_l, rec_l, pw = sample(shape, wrap(sha), 0, channels=4);\n\npitch = slide(tp, porta, porta) + (slide(pu, 100, 100) * pink_p) + range + slide(detune_st, 100, 100) + expfm * in1;\ntra = 1;\nif (pitch < 0) {\n\ttra = floor(-pitch / 12) + 1;\n\tpitch += 12 * tra;\n\ttra = pow(2, -tra);\n} else {\n\tif (pitch > 128) pitch = 128;\n}\npit = tra * mtof(pitch, 440);\n\nrec = 0; sinph = 0; saw = 0; delt = 0;\npitf = pit * (1 + in1);\nif (fm_n < 0.25) {\n\tdelt = (delta(in3 != 0) > 0);\n\trec = eptr_rect2(pit, in1, pw, delt);\n\tsinph = phasor(pitf, delt);\n\tsaw = integrator_saw(rec, pitf, pw, delt);\n} else if (fm_n < 0.5) {\n\tdelt = (delta(in3 != 0) > 0);\n\trec = eptr_rect2(pit, 0, pw, delt);\n\tsinph = phasor(pit, delt);\n\tsaw = integrator_saw(rec, pit, pw, delt);\n} else if (fm_n < 0.75) {\n\tdelt = (delta(in1 != 0) > 0) || (delta(in3 != 0) > 0);\n\trec = eptr_rect(pit, delt, pw, 1);\n\tsinph = phasor(pit, delt);\n\tsaw = integrator_saw(rec, pitf, pw, delt);\n} else {\n\tdelt = (delta(in1 != 0) > 0) || (delta(in3 != 0) > 0);\n\trec = eptr_rect(pit, in1, pw, 2);\n\tsinph = phasor(pitf, delt);\n\tsaw = integrator_saw(rec, pitf, pw, delt);\n}\n\nosc = sin_l * cycle(sinph + 0.75, index=\"phase\");\nosc += tri_l * saw + rec_l * rec;\n\nsubo = 0; sinph2 = 0;\nif (ou2 < 0.25) {\n\tif (fm_n < 0.33) sinph2 = phasor(pitf * 0.5, delt);\n\telse if (fm_n < 0.66) sinph2 = phasor(pit * 0.5, delt);\n\telse sinph2 = phasor(pitf * 0.5, delt);\n\tsubo = cycle(sinph2, index=\"phase\");\n} else if (ou2 < 0.5) {\n\tsubo = rec;\n} else if (ou2 < 0.75) {\n\tsubo = saw;\n} else {\n\tsubo = 4 * (pink_p + pink_s);\n}\n\nout1 = osc * slide(level, 1000, 1000) + subo * slide(sublevel, 1000, 1000);\nout2 = subo;\n",
         "fontface": 0,
         "fontname": "<Monospaced>",
         "fontsize": 12.0,
         "id": "obj-3",
         "maxclass": "codebox",
         "numinlets": 3,
         "numoutlets": 2,
         "outlettype": [
          "",
          ""
         ],
         "patching_rect": [
          50.0,
          44.0,
          923.0,
          590.0
         ]
        }
       },
       {
        "box": {
         "id": "obj-4",
         "maxclass": "newobj",
         "numinlets": 1,
         "numoutlets": 0,
         "patching_rect": [
          50.0,
          662.0,
          35.0,
          22.0
         ],
         "text": "out 1"
        }
       }
      ],
      "lines": [
       {
        "patchline": {
         "destination": [
          "obj-3",
          0
         ],
         "source": [
          "obj-1",
          0
         ]
        }
       },
       {
        "patchline": {
         "destination": [
          "obj-3",
          1
         ],
         "source": [
          "obj-2",
          0
         ]
        }
       },
       {
        "patchline": {
         "destination": [
          "obj-4",
          0
         ],
         "source": [
          "obj-3",
          0
         ]
        }
       },
       {
        "patchline": {
         "destination": [
          "obj-7",
          0
         ],
         "source": [
          "obj-3",
          1
         ]
        }
       },
       {
        "patchline": {
         "destination": [
          "obj-3",
          2
         ],
         "source": [
          "obj-5",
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
     "text": "midiin",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      "int"
     ],
     "patching_rect": [
      40,
      260,
      80,
      22
     ],
     "id": "obj-2"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "midiparse",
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
      40,
      290,
      107,
      22
     ],
     "id": "obj-3"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "poly 1 1",
     "numinlets": 2,
     "numoutlets": 3,
     "outlettype": [
      "int",
      "int",
      "int"
     ],
     "patching_rect": [
      40,
      320,
      98,
      22
     ],
     "id": "obj-4"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend p",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      40,
      360,
      107,
      22
     ],
     "id": "obj-5"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend v",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      140,
      360,
      107,
      22
     ],
     "id": "obj-6"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "/ 127.",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "float"
     ],
     "patching_rect": [
      240,
      360,
      80,
      22
     ],
     "id": "obj-7"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "adsr~ 5 200 0.7 300",
     "numinlets": 5,
     "numoutlets": 4,
     "outlettype": [
      "signal",
      "signal",
      "",
      ""
     ],
     "patching_rect": [
      240,
      460,
      197,
      22
     ],
     "id": "obj-8"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "*~",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "signal"
     ],
     "patching_rect": [
      40,
      500,
      44,
      22
     ],
     "id": "obj-9"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "*~ 0.5",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "signal"
     ],
     "patching_rect": [
      40,
      530,
      80,
      22
     ],
     "id": "obj-10"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "plugout~ 1 2",
     "numinlets": 2,
     "numoutlets": 2,
     "outlettype": [
      "signal",
      "signal"
     ],
     "patching_rect": [
      40,
      570,
      134,
      22
     ],
     "id": "obj-11"
    }
   },
   {
    "box": {
     "maxclass": "live.dial",
     "varname": "Shape",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      "float"
     ],
     "patching_rect": [
      400,
      40,
      44,
      48
     ],
     "presentation": 1,
     "presentation_rect": [
      8,
      14,
      44,
      48
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Shape",
       "parameter_shortname": "shape",
       "parameter_type": 0,
       "parameter_mmin": 0.0,
       "parameter_mmax": 1.0,
       "parameter_initial": [
        0.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 1,
       "parameter_exponent": 1.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0
      }
     },
     "id": "obj-12"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend shape_p",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      400,
      120,
      161,
      22
     ],
     "id": "obj-13"
    }
   },
   {
    "box": {
     "maxclass": "live.dial",
     "varname": "Octave",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      "float"
     ],
     "patching_rect": [
      460,
      40,
      44,
      48
     ],
     "presentation": 1,
     "presentation_rect": [
      60,
      14,
      44,
      48
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Octave",
       "parameter_shortname": "octave",
       "parameter_type": 1,
       "parameter_mmin": -4.0,
       "parameter_mmax": 3.0,
       "parameter_initial": [
        0.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 0,
       "parameter_exponent": 1.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0
      }
     },
     "id": "obj-14"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend octave",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      460,
      146,
      152,
      22
     ],
     "id": "obj-15"
    }
   },
   {
    "box": {
     "maxclass": "live.dial",
     "varname": "Detune",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      "float"
     ],
     "patching_rect": [
      520,
      40,
      44,
      48
     ],
     "presentation": 1,
     "presentation_rect": [
      112,
      14,
      44,
      48
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Detune",
       "parameter_shortname": "detune",
       "parameter_type": 0,
       "parameter_mmin": -24.0,
       "parameter_mmax": 24.0,
       "parameter_initial": [
        0.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 1,
       "parameter_exponent": 1.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0
      }
     },
     "id": "obj-16"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend detune_st",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      520,
      172,
      179,
      22
     ],
     "id": "obj-17"
    }
   },
   {
    "box": {
     "maxclass": "live.dial",
     "varname": "Unstable Pitch",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      "float"
     ],
     "patching_rect": [
      580,
      40,
      44,
      48
     ],
     "presentation": 1,
     "presentation_rect": [
      164,
      14,
      44,
      48
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Unstable Pitch",
       "parameter_shortname": "unst pitch",
       "parameter_type": 0,
       "parameter_mmin": 0.0,
       "parameter_mmax": 1.0,
       "parameter_initial": [
        0.02
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 1,
       "parameter_exponent": 1.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0
      }
     },
     "id": "obj-18"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend unstab_p",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      580,
      120,
      170,
      22
     ],
     "id": "obj-19"
    }
   },
   {
    "box": {
     "maxclass": "live.dial",
     "varname": "Unstable Shape",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      "float"
     ],
     "patching_rect": [
      640,
      40,
      44,
      48
     ],
     "presentation": 1,
     "presentation_rect": [
      216,
      14,
      44,
      48
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Unstable Shape",
       "parameter_shortname": "unst shape",
       "parameter_type": 0,
       "parameter_mmin": 0.0,
       "parameter_mmax": 1.0,
       "parameter_initial": [
        0.02
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 1,
       "parameter_exponent": 1.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0
      }
     },
     "id": "obj-20"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend unstab_s",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      640,
      146,
      170,
      22
     ],
     "id": "obj-21"
    }
   },
   {
    "box": {
     "maxclass": "live.dial",
     "varname": "Glide",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      "float"
     ],
     "patching_rect": [
      700,
      40,
      44,
      48
     ],
     "presentation": 1,
     "presentation_rect": [
      268,
      14,
      44,
      48
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Glide",
       "parameter_shortname": "glide",
       "parameter_type": 0,
       "parameter_mmin": 0.0,
       "parameter_mmax": 1.0,
       "parameter_initial": [
        0.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 1,
       "parameter_exponent": 1.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0
      }
     },
     "id": "obj-22"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend porta_p",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      700,
      172,
      161,
      22
     ],
     "id": "obj-23"
    }
   },
   {
    "box": {
     "maxclass": "live.comment",
     "text": "sub mode",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1220,
      8,
      70,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      320,
      8,
      70,
      14
     ],
     "fontsize": 9.5,
     "id": "obj-24"
    }
   },
   {
    "box": {
     "maxclass": "live.menu",
     "varname": "Sub Mode",
     "numinlets": 1,
     "numoutlets": 3,
     "outlettype": [
      "",
      "",
      "float"
     ],
     "patching_rect": [
      760,
      40,
      70,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      320,
      22,
      70,
      18
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Sub Mode",
       "parameter_shortname": "sub mode",
       "parameter_type": 2,
       "parameter_mmin": 0.0,
       "parameter_mmax": 3.0,
       "parameter_initial": [
        0.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 0,
       "parameter_exponent": 1.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0,
       "parameter_enum": [
        "sine -1 oct",
        "rect",
        "saw",
        "noise"
       ]
      }
     },
     "id": "obj-25"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend out2mode",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      760,
      120,
      170,
      22
     ],
     "id": "obj-26"
    }
   },
   {
    "box": {
     "maxclass": "live.dial",
     "varname": "Sub Level",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      "float"
     ],
     "patching_rect": [
      820,
      40,
      44,
      48
     ],
     "presentation": 1,
     "presentation_rect": [
      372,
      14,
      44,
      48
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Sub Level",
       "parameter_shortname": "sub",
       "parameter_type": 0,
       "parameter_mmin": 0.0,
       "parameter_mmax": 1.0,
       "parameter_initial": [
        0.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 1,
       "parameter_exponent": 1.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0
      }
     },
     "id": "obj-27"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend sublevel",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      820,
      146,
      170,
      22
     ],
     "id": "obj-28"
    }
   },
   {
    "box": {
     "maxclass": "live.dial",
     "varname": "Osc Level",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      "float"
     ],
     "patching_rect": [
      880,
      40,
      44,
      48
     ],
     "presentation": 1,
     "presentation_rect": [
      424,
      14,
      44,
      48
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Osc Level",
       "parameter_shortname": "level",
       "parameter_type": 0,
       "parameter_mmin": 0.0,
       "parameter_mmax": 1.0,
       "parameter_initial": [
        0.8
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 1,
       "parameter_exponent": 1.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0
      }
     },
     "id": "obj-29"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend level",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      880,
      172,
      143,
      22
     ],
     "id": "obj-30"
    }
   },
   {
    "box": {
     "maxclass": "live.dial",
     "varname": "Attack",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      "float"
     ],
     "patching_rect": [
      400,
      300,
      44,
      48
     ],
     "presentation": 1,
     "presentation_rect": [
      8,
      82,
      44,
      48
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Attack",
       "parameter_shortname": "attack",
       "parameter_type": 0,
       "parameter_mmin": 1.0,
       "parameter_mmax": 4000.0,
       "parameter_initial": [
        5.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 2,
       "parameter_exponent": 3.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0
      }
     },
     "id": "obj-31"
    }
   },
   {
    "box": {
     "maxclass": "live.dial",
     "varname": "Decay",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      "float"
     ],
     "patching_rect": [
      460,
      300,
      44,
      48
     ],
     "presentation": 1,
     "presentation_rect": [
      60,
      82,
      44,
      48
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Decay",
       "parameter_shortname": "decay",
       "parameter_type": 0,
       "parameter_mmin": 1.0,
       "parameter_mmax": 4000.0,
       "parameter_initial": [
        200.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 2,
       "parameter_exponent": 3.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0
      }
     },
     "id": "obj-32"
    }
   },
   {
    "box": {
     "maxclass": "live.dial",
     "varname": "Sustain",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      "float"
     ],
     "patching_rect": [
      520,
      300,
      44,
      48
     ],
     "presentation": 1,
     "presentation_rect": [
      112,
      82,
      44,
      48
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Sustain",
       "parameter_shortname": "sustain",
       "parameter_type": 0,
       "parameter_mmin": 0.0,
       "parameter_mmax": 1.0,
       "parameter_initial": [
        0.7
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 1,
       "parameter_exponent": 1.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0
      }
     },
     "id": "obj-33"
    }
   },
   {
    "box": {
     "maxclass": "live.dial",
     "varname": "Release",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      "float"
     ],
     "patching_rect": [
      580,
      300,
      44,
      48
     ],
     "presentation": 1,
     "presentation_rect": [
      164,
      82,
      44,
      48
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Release",
       "parameter_shortname": "release",
       "parameter_type": 0,
       "parameter_mmin": 1.0,
       "parameter_mmax": 8000.0,
       "parameter_initial": [
        300.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 2,
       "parameter_exponent": 3.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0
      }
     },
     "id": "obj-34"
    }
   },
   {
    "box": {
     "maxclass": "live.comment",
     "text": "Benny basic osc (James Holden) \u00b7 estratto da Lorenzo \u00b7 Hippocratic License 3.0",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1120,
      92,
      260,
      30
     ],
     "presentation": 1,
     "presentation_rect": [
      220,
      92,
      260,
      30
     ],
     "fontsize": 9.5,
     "id": "obj-35"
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
      "obj-4",
      2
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
      "obj-4",
      2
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
      "obj-5",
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
      "obj-6",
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
      "obj-7",
      0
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
      0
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
      "obj-8",
      0
     ],
     "destination": [
      "obj-9",
      1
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
      "obj-10",
      0
     ],
     "destination": [
      "obj-11",
      1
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
      "obj-1",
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
      "obj-1",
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
      "obj-17",
      0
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
      "obj-1",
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
      "obj-1",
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
      "obj-21",
      0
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
      "obj-1",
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
      "obj-1",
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
      "obj-1",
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
      "obj-28",
      0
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
      "obj-1",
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
      "obj-1",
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
      "obj-8",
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
      "obj-8",
      2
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
      "obj-8",
      3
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
      "obj-8",
      4
     ]
    }
   }
  ],
  "parameters": {
   "obj-12": [
    "Shape",
    "shape",
    0
   ],
   "obj-14": [
    "Octave",
    "octave",
    0
   ],
   "obj-16": [
    "Detune",
    "detune",
    0
   ],
   "obj-18": [
    "Unstable Pitch",
    "unst pitch",
    0
   ],
   "obj-20": [
    "Unstable Shape",
    "unst shape",
    0
   ],
   "obj-22": [
    "Glide",
    "glide",
    0
   ],
   "obj-25": [
    "Sub Mode",
    "sub mode",
    0
   ],
   "obj-27": [
    "Sub Level",
    "sub",
    0
   ],
   "obj-29": [
    "Osc Level",
    "level",
    0
   ],
   "obj-31": [
    "Attack",
    "attack",
    0
   ],
   "obj-32": [
    "Decay",
    "decay",
    0
   ],
   "obj-33": [
    "Sustain",
    "sustain",
    0
   ],
   "obj-34": [
    "Release",
    "release",
    0
   ],
   "parameterbanks": {},
   "inherited_shortname": 1
  },
  "dependency_cache": [],
  "latency": 0,
  "is_mpe": 0,
  "minimum_live_version": "",
  "minimum_max_version": "",
  "platform_compatibility": 0,
  "project": {
   "version": 1,
   "autoorganize": 0,
   "hideprojectwindow": 1,
   "showdependencies": 1,
   "autolocalize": 0,
   "contents": {
    "patchers": {}
   },
   "layout": {},
   "searchpath": {},
   "detailsvisible": 0,
   "amxdtype": 1768515945,
   "readonly": 0,
   "devpathtype": 0,
   "devpath": ".",
   "sortmode": 0,
   "viewmode": 0
  },
  "autosave": 0
 }
}