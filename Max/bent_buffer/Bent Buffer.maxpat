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
   80,
   80,
   1700,
   600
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
  "description": "Buffer circuit-bent: ripetizioni, bend, break, corrupt",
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
      400,
      140,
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
         "code": "// Bent Buffer: buffer \"circuit-bent\" per Max for Live.\n// Ispirato al comportamento descritto nel manuale di Qu-Bit Data Bender (fw 1.4.5); codice scritto da zero.\n// in1/in2 = audio L/R, in3 = fase del beat di Live (plugphasor~). out1/out2 = audio L/R.\n\n// ------------------------------------------------------------------ utilit\u00e0\nuni() { return (noise() + 1) * 0.5; }\n\n// scelte casuali a ogni colpo di clock (modo Macro)\ndecide(b, b_on, k, k_on, rbase) {\n\tspd = 1; stop = 0; slew = 0; rep = rbase; selfrac = 0; sil = 0;\n\tif (b_on > 0.5 && b > 0 && uni() < b) {\n\t\tne = 1 + (b > 0.17) + (b > 0.33) + (b > 0.5);\n\t\tev = floor(uni() * ne);\n\t\tif (ev == 0) spd = -1;                                   // reverse\n\t\telse if (ev == 1) spd = (uni() < 0.5) ? 0.5 : 2;         // un'ottava\n\t\telse if (ev == 2) spd = selector(floor(uni() * 4) + 1, 0.25, 0.5, 2, 4);   // due ottave\n\t\telse stop = 1;                                           // tape stop\n\t\tif (b > 0.67) slew = (uni() < 0.5);                      // glissando fra le velocit\u00e0\n\t\tif (b > 0.83 && uni() < 0.5) spd = -spd;                 // tutto insieme\n\t}\n\tif (k_on > 0.5 && k > 0 && uni() < k) {\n\t\tne = 1 + (k > 0.17) + (k > 0.33) + (k > 0.5) + (k > 0.67);\n\t\tev = floor(uni() * ne);\n\t\tif (ev == 0) rep = rbase * 2;                            // due sottosezioni\n\t\telse if (ev == 1) selfrac = uni();                       // salto\n\t\telse if (ev == 2) { rep = rbase * (2 + floor(uni() * 4)); selfrac = uni(); }   // pi\u00f9 sottosezioni\n\t\telse if (ev == 3) sil = uni() * 0.9;                     // silenzio\n\t\telse rep = 16 + floor(uni() * 112);                      // velocit\u00e0 audio\n\t\tif (k > 0.83) { selfrac = uni(); sil = max(sil, uni() * 0.5); }\n\t}\n\treturn spd, stop, slew, rep, selfrac, sil;\n}\n\n// lettore di un canale\nengine(tick, T, seg, ch, rbase, mode, bk, bon, kk, kon, win, d_spd, d_stop, d_slew, d_rep, d_sel, d_sil) {\n\tHistory t(0), rp(0), spd(1), spd0(1), tcur(48000), segc(0), lastrep(-1);\n\tHistory m_spd(1), m_stop(0), m_slew(0), m_rep(1), m_sel(0), m_sil(0);\n\tif (tick) {\n\t\tt = 0; tcur = max(T, 64); segc = seg; lastrep = -1;\n\t\tm_spd = d_spd; m_stop = d_stop; m_slew = d_slew; m_rep = d_rep; m_sel = d_sel; m_sil = d_sil;\n\t\tspd0 = spd;\n\t}\n\tR = 1; target = 1; sel = 0; sil = 0; stp = 0; slw = 0;\n\tif (mode < 0.5) {                                            // Macro\n\t\tR = max(rbase, m_rep);\n\t\ttarget = m_spd; stp = m_stop; slw = m_slew;\n\t\tsel = clip(floor(m_sel * R), 0, R - 1);\n\t\tsil = m_sil;\n\t} else {                                                     // Micro\n\t\tR = rbase;\n\t\ttarget = pow(2, bk * 6 - 3) * ((bon > 0.5) ? -1 : 1);   // velocit\u00e0 \u00b13 ottave, reverse\n\t\tif (kon < 0.5) sel = clip(floor(kk * R), 0, R - 1);      // traverse\n\t\telse sil = kk * 0.9;                                     // silence\n\t}\n\tsublen = tcur / R;\n\trepidx = floor(t / sublen);\n\tif (repidx != lastrep) {                                     // nuova ripetizione: la testina riparte\n\t\tlastrep = repidx;\n\t\trp = (target >= 0) ? 0 : sublen - 1;\n\t}\n\tif (stp > 0.5) spd = spd0 * max(0, 1 - t / tcur) * ((target < 0) ? -1 : 1);\n\telse if (slw > 0.5) spd = spd + (target - spd) * (1 / max(sublen * 0.25, 1));\n\telse spd = target;\n\trp += spd;\n\tif (rp >= sublen) rp -= sublen;\n\tif (rp < 0) rp += sublen;\n\tidx = segc + sel * sublen + rp;\n\ttrep = t - repidx * sublen;\n\tactive = sublen * (1 - sil);\n\tenv = 0;\n\tif (trep < active) {\n\t\tph = trep / active;\n\t\tf = max(win * 0.5, 0.0005);\n\t\tee = clip(min(ph, 1 - ph) / f, 0, 1);\n\t\tenv = 0.5 - 0.5 * cos(ee * pi);\n\t}\n\tt += 1;\n\treturn idx, env;\n}\n\n// fine catena \"Corrupt\"\ncorrupt(x, mode, amt) {\n\tHistory hold(0), cnt(0), drop(0), dlen(0), dg(1), ic1(0), ic2(0), lp1(0), hp1(0), lp2(0), click(0);\n\tif (amt <= 0.001) return x;\n\ty = x;\n\tif (mode < 0.5) {                                            // Decimate: riduzione di bit e di campionamento\n\t\tds = 1 + floor(amt * amt * 40);\n\t\tcnt += 1;\n\t\tif (cnt >= ds) { cnt = 0; hold = x; }\n\t\tbits = 16 - amt * 13;\n\t\tq = pow(2, bits - 1);\n\t\ty = floor(hold * q + 0.5) / q + noise() * amt * 0.004;\n\t} else if (mode < 1.5) {                                     // Dropout: meno e lunghi a sinistra, tanti e corti a destra\n\t\tif (drop <= 0) {\n\t\t\trt = 0.3 + amt * 20;\n\t\t\tif (uni() < rt / samplerate) { drop = 1; dlen = samplerate * (0.6 - amt * 0.55) * (0.3 + 0.7 * uni()); }\n\t\t} else {\n\t\t\tdlen -= 1;\n\t\t\tif (dlen <= 0) drop = 0;\n\t\t}\n\t\tdg += ((drop > 0 ? 0 : 1) - dg) * 0.01;\n\t\ty = x * dg;\n\t} else if (mode < 2.5) {                                     // Destroy: saturazione morbida poi clip duro\n\t\tif (amt < 0.5) {\n\t\t\td = 1 + amt * 2 * 6;\n\t\t\ty = tanh(x * d) / tanh(d);\n\t\t} else {\n\t\t\td = 1 + (amt - 0.5) * 2 * 60;\n\t\t\ty = clip(x * d, -1, 1);\n\t\t\ty = (y > 0 ? 1 : -1) * pow(abs(y), 0.6);\n\t\t}\n\t} else if (mode < 3.5) {                                     // DJ filter: passa-basso sotto met\u00e0, passa-alto sopra\n\t\tfc = 20000; hp = 0;\n\t\tif (amt < 0.5) fc = 20000 * pow(80 / 20000, (0.5 - amt) * 2);\n\t\telse { hp = 1; fc = 20 * pow(8000 / 20, (amt - 0.5) * 2); }\n\t\tif (abs(amt - 0.5) < 0.01) return x;\n\t\tg = tan(pi * min(fc, samplerate * 0.45) / samplerate);\n\t\tkq = 1 / 1.6;\n\t\ta1 = 1 / (1 + g * (g + kq)); a2 = g * a1; a3 = g * a2;\n\t\tv3 = x - ic2;\n\t\tv1 = a1 * ic1 + a2 * v3;\n\t\tv2 = ic2 + a2 * ic1 + a3 * v3;\n\t\tic1 = 2 * v1 - ic1; ic2 = 2 * v2 - ic2;\n\t\ty = hp ? (x - kq * v1 - v2) : v2;\n\t} else {                                                     // Vinyl: polvere, crepitii, colore\n\t\tif (uni() < (2 + amt * 40) / samplerate) click = (uni() - 0.5) * 2 * (0.2 + amt * 0.8);\n\t\tclick *= 0.6;\n\t\tdust = noise() * amt * amt * 0.02;\n\t\tcl = 20000 * pow(2500 / 20000, amt);                     // passa-basso che scende fino a 2,5 kHz\n\t\tch = 20 + amt * amt * 280;                               // passa-alto che sale fino a 300 Hz\n\t\ta = 1 - exp(-twopi * cl / samplerate);\n\t\tb = 1 - exp(-twopi * ch / samplerate);\n\t\tlp1 += a * (x + dust + click - lp1);\n\t\thp1 += b * (lp1 - hp1);\n\t\ty = lp1 - hp1;\n\t}\n\treturn y;\n}\n\n// ------------------------------------------------------------------ stato globale\nData buf(2880000, 2);                 // 60 s a 48 kHz, stereo\nHistory w(0), cnt(0), beats(0), lastph(0), lastslot(-1), spb(24000);\nHistory seg(0), T(48000), mixs(0.5);\nHistory dL_spd(1), dL_stop(0), dL_slew(0), dL_rep(1), dL_sel(0), dL_sil(0);\nHistory dR_spd(1), dR_stop(0), dR_slew(0), dR_rep(1), dR_sel(0), dR_sil(0);\n\nParam time_k(0.55, min=0, max=1);     // tempo: 16 s ... 80 Hz (libero) o divisioni del beat (sync)\nParam syncmode(0, min=0, max=1);\nParam repeats_k(0, min=0, max=1);\nParam wet(0.5, min=0, max=1);\nParam pmode(0, min=0, max=1);         // 0 Macro, 1 Micro\nParam bend_k(0, min=0, max=1);\nParam bend_on(0, min=0, max=1);       // Macro: attiva; Micro: reverse\nParam break_k(0, min=0, max=1);\nParam break_on(0, min=0, max=1);      // Macro: attiva; Micro: 0 traverse, 1 silence\nParam cmode(0, min=0, max=4);         // 0 decimate, 1 dropout, 2 destroy, 3 DJ filter, 4 vinyl\nParam camt(0, min=0, max=1);\nParam freeze(0, min=0, max=1);\nParam window(0.02, min=0, max=1);\nParam width(0, min=0, max=1);\nParam unique(1, min=0, max=1);        // casualit\u00e0 diversa per i due canali\n\nN = dim(buf);\n\n// scrittura continua (ferma in freeze)\nif (freeze < 0.5) {\n\tpoke(buf, in1, w, 0);\n\tpoke(buf, in2, w, 1);\n\tw = wrap(w + 1, 0, N);\n}\n\n// clock\ntick = 0;\nrbase = 1 + floor(repeats_k * repeats_k * 31);\nif (syncmode < 0.5) {\n\tT = floor(samplerate * 16 * pow(1 / 1280, time_k));\n\tcnt += 1;\n\tif (cnt >= T) { cnt = 0; tick = 1; }\n} else {\n\tph = in3;\n\td = ph - lastph;\n\tif (d < -0.5) beats += 1;\n\telse if (d > 0 && d < 0.5) spb = spb + (1 / d - spb) * 0.001;\n\tlastph = ph;\n\tdv = selector(floor(time_k * 8.999) + 1, 16, 8, 4, 2, 1, 0.5, 0.33333333, 0.25, 0.125);\n\tslot = floor((beats + ph) / dv);\n\tif (slot != lastslot) { lastslot = slot; tick = 1; }\n\tT = floor(dv * spb);\n}\nif (tick) {\n\tseg = wrap(w - T, 0, N);\n\tdL_spd, dL_stop, dL_slew, dL_rep, dL_sel, dL_sil = decide(bend_k, bend_on, break_k, break_on, rbase);\n\tif (unique > 0.5) {\n\t\tdR_spd, dR_stop, dR_slew, dR_rep, dR_sel, dR_sil = decide(bend_k, bend_on, break_k, break_on, rbase);\n\t} else {\n\t\tdR_spd = dL_spd; dR_stop = dL_stop; dR_slew = dL_slew; dR_rep = dL_rep; dR_sel = dL_sel; dR_sil = dL_sil;\n\t}\n}\n\niL, eL = engine(tick, T, seg, 0, rbase, pmode, bend_k, bend_on, break_k, break_on, window, dL_spd, dL_stop, dL_slew, dL_rep, dL_sel, dL_sil);\niR, eR = engine(tick, T, seg, 1, rbase, pmode, bend_k, bend_on, break_k, break_on, window, dR_spd, dR_stop, dR_slew, dR_rep, dR_sel, dR_sil);\nwl = peek(buf, wrap(iL, 0, N), 0, interp=\"linear\") * eL;\nwr = peek(buf, wrap(iR, 0, N), 1, interp=\"linear\") * eR;\n\nwl = corrupt(wl, cmode, camt);\nwr = corrupt(wr, cmode, camt);\n\n// allargamento stereo (mid/side)\nm = (wl + wr) * 0.5;\ns = (wl - wr) * 0.5 * (1 + width * 2);\nwl = m + s; wr = m - s;\n\n// mix; con mix tutto dry, freeze porta tutto wet (come sul modulo)\nmx = (freeze > 0.5 && wet < 0.001) ? 1 : wet;\nmixs += (mx - mixs) * 0.001;\nout1 = in1 * (1 - mixs) + wl * mixs;\nout2 = in2 * (1 - mixs) + wr * mixs;\n",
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
     "text": "plugin~ 1 2",
     "numinlets": 2,
     "numoutlets": 2,
     "outlettype": [
      "signal",
      "signal"
     ],
     "patching_rect": [
      40,
      330,
      125,
      22
     ],
     "id": "obj-2"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "plugphasor~",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      "signal"
     ],
     "patching_rect": [
      200,
      330,
      125,
      22
     ],
     "id": "obj-3"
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
      460,
      134,
      22
     ],
     "id": "obj-4"
    }
   },
   {
    "box": {
     "maxclass": "live.dial",
     "varname": "Time",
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
      8,
      44,
      48
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Time",
       "parameter_shortname": "time",
       "parameter_type": 0,
       "parameter_mmin": 0.0,
       "parameter_mmax": 100.0,
       "parameter_initial": [
        55.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 5,
       "parameter_exponent": 1.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0
      }
     },
     "id": "obj-5"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "/ 100.",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "float"
     ],
     "patching_rect": [
      400,
      180,
      80,
      22
     ],
     "id": "obj-6"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend time_k",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      400,
      210,
      152,
      22
     ],
     "id": "obj-7"
    }
   },
   {
    "box": {
     "maxclass": "live.dial",
     "varname": "Repeats",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      "float"
     ],
     "patching_rect": [
      470,
      40,
      44,
      48
     ],
     "presentation": 1,
     "presentation_rect": [
      60,
      8,
      44,
      48
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Repeats",
       "parameter_shortname": "repeats",
       "parameter_type": 0,
       "parameter_mmin": 0.0,
       "parameter_mmax": 100.0,
       "parameter_initial": [
        0.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 5,
       "parameter_exponent": 1.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0
      }
     },
     "id": "obj-8"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "/ 100.",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "float"
     ],
     "patching_rect": [
      470,
      180,
      80,
      22
     ],
     "id": "obj-9"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend repeats_k",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      470,
      236,
      179,
      22
     ],
     "id": "obj-10"
    }
   },
   {
    "box": {
     "maxclass": "live.dial",
     "varname": "Mix",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      "float"
     ],
     "patching_rect": [
      540,
      40,
      44,
      48
     ],
     "presentation": 1,
     "presentation_rect": [
      112,
      8,
      44,
      48
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Mix",
       "parameter_shortname": "mix",
       "parameter_type": 0,
       "parameter_mmin": 0.0,
       "parameter_mmax": 100.0,
       "parameter_initial": [
        50.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 5,
       "parameter_exponent": 1.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0
      }
     },
     "id": "obj-11"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "/ 100.",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "float"
     ],
     "patching_rect": [
      540,
      180,
      80,
      22
     ],
     "id": "obj-12"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend wet",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      540,
      210,
      125,
      22
     ],
     "id": "obj-13"
    }
   },
   {
    "box": {
     "maxclass": "live.dial",
     "varname": "Bend",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      "float"
     ],
     "patching_rect": [
      610,
      40,
      44,
      48
     ],
     "presentation": 1,
     "presentation_rect": [
      164,
      8,
      44,
      48
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Bend",
       "parameter_shortname": "bend",
       "parameter_type": 0,
       "parameter_mmin": 0.0,
       "parameter_mmax": 100.0,
       "parameter_initial": [
        0.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 5,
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
     "text": "/ 100.",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "float"
     ],
     "patching_rect": [
      610,
      180,
      80,
      22
     ],
     "id": "obj-15"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend bend_k",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      610,
      236,
      152,
      22
     ],
     "id": "obj-16"
    }
   },
   {
    "box": {
     "maxclass": "live.dial",
     "varname": "Break",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      "float"
     ],
     "patching_rect": [
      680,
      40,
      44,
      48
     ],
     "presentation": 1,
     "presentation_rect": [
      216,
      8,
      44,
      48
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Break",
       "parameter_shortname": "break",
       "parameter_type": 0,
       "parameter_mmin": 0.0,
       "parameter_mmax": 100.0,
       "parameter_initial": [
        0.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 5,
       "parameter_exponent": 1.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0
      }
     },
     "id": "obj-17"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "/ 100.",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "float"
     ],
     "patching_rect": [
      680,
      180,
      80,
      22
     ],
     "id": "obj-18"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend break_k",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      680,
      210,
      161,
      22
     ],
     "id": "obj-19"
    }
   },
   {
    "box": {
     "maxclass": "live.dial",
     "varname": "Corrupt",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      "float"
     ],
     "patching_rect": [
      750,
      40,
      44,
      48
     ],
     "presentation": 1,
     "presentation_rect": [
      268,
      8,
      44,
      48
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Corrupt",
       "parameter_shortname": "corrupt",
       "parameter_type": 0,
       "parameter_mmin": 0.0,
       "parameter_mmax": 100.0,
       "parameter_initial": [
        0.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 5,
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
     "text": "/ 100.",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "float"
     ],
     "patching_rect": [
      750,
      180,
      80,
      22
     ],
     "id": "obj-21"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend camt",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      750,
      236,
      134,
      22
     ],
     "id": "obj-22"
    }
   },
   {
    "box": {
     "maxclass": "live.dial",
     "varname": "Window",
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
      320,
      8,
      44,
      48
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Window",
       "parameter_shortname": "window",
       "parameter_type": 0,
       "parameter_mmin": 0.0,
       "parameter_mmax": 100.0,
       "parameter_initial": [
        2.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 5,
       "parameter_exponent": 1.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0
      }
     },
     "id": "obj-23"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "/ 100.",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "float"
     ],
     "patching_rect": [
      820,
      180,
      80,
      22
     ],
     "id": "obj-24"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend window",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      820,
      210,
      152,
      22
     ],
     "id": "obj-25"
    }
   },
   {
    "box": {
     "maxclass": "live.dial",
     "varname": "Width",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      "float"
     ],
     "patching_rect": [
      890,
      40,
      44,
      48
     ],
     "presentation": 1,
     "presentation_rect": [
      372,
      8,
      44,
      48
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Width",
       "parameter_shortname": "width",
       "parameter_type": 0,
       "parameter_mmin": 0.0,
       "parameter_mmax": 100.0,
       "parameter_initial": [
        0.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 5,
       "parameter_exponent": 1.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0
      }
     },
     "id": "obj-26"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "/ 100.",
     "numinlets": 2,
     "numoutlets": 1,
     "outlettype": [
      "float"
     ],
     "patching_rect": [
      890,
      180,
      80,
      22
     ],
     "id": "obj-27"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend width",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      890,
      236,
      143,
      22
     ],
     "id": "obj-28"
    }
   },
   {
    "box": {
     "maxclass": "live.text",
     "varname": "Sync",
     "text": "free",
     "texton": "sync",
     "mode": 1,
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      ""
     ],
     "patching_rect": [
      400,
      120,
      44,
      16
     ],
     "presentation": 1,
     "presentation_rect": [
      8,
      62,
      44,
      16
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Sync",
       "parameter_shortname": "Sync",
       "parameter_type": 2,
       "parameter_mmin": 0.0,
       "parameter_mmax": 1.0,
       "parameter_initial": [
        0.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 9,
       "parameter_exponent": 1.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0,
       "parameter_enum": [
        "off",
        "on"
       ]
      }
     },
     "id": "obj-29"
    }
   },
   {
    "box": {
     "maxclass": "live.text",
     "varname": "Mode",
     "text": "macro",
     "texton": "micro",
     "mode": 1,
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      ""
     ],
     "patching_rect": [
      470,
      120,
      44,
      16
     ],
     "presentation": 1,
     "presentation_rect": [
      60,
      62,
      44,
      16
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Mode",
       "parameter_shortname": "Mode",
       "parameter_type": 2,
       "parameter_mmin": 0.0,
       "parameter_mmax": 1.0,
       "parameter_initial": [
        0.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 9,
       "parameter_exponent": 1.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0,
       "parameter_enum": [
        "off",
        "on"
       ]
      }
     },
     "id": "obj-30"
    }
   },
   {
    "box": {
     "maxclass": "live.text",
     "varname": "Bend On",
     "text": "bend",
     "texton": "BEND",
     "mode": 1,
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      ""
     ],
     "patching_rect": [
      610,
      120,
      44,
      16
     ],
     "presentation": 1,
     "presentation_rect": [
      164,
      62,
      44,
      16
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Bend On",
       "parameter_shortname": "Bend On",
       "parameter_type": 2,
       "parameter_mmin": 0.0,
       "parameter_mmax": 1.0,
       "parameter_initial": [
        0.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 9,
       "parameter_exponent": 1.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0,
       "parameter_enum": [
        "off",
        "on"
       ]
      }
     },
     "id": "obj-31"
    }
   },
   {
    "box": {
     "maxclass": "live.text",
     "varname": "Break On",
     "text": "break",
     "texton": "BREAK",
     "mode": 1,
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      ""
     ],
     "patching_rect": [
      680,
      120,
      44,
      16
     ],
     "presentation": 1,
     "presentation_rect": [
      216,
      62,
      44,
      16
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Break On",
       "parameter_shortname": "Break On",
       "parameter_type": 2,
       "parameter_mmin": 0.0,
       "parameter_mmax": 1.0,
       "parameter_initial": [
        0.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 9,
       "parameter_exponent": 1.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0,
       "parameter_enum": [
        "off",
        "on"
       ]
      }
     },
     "id": "obj-32"
    }
   },
   {
    "box": {
     "maxclass": "live.text",
     "varname": "Freeze",
     "text": "freeze",
     "texton": "FROZEN",
     "mode": 1,
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      ""
     ],
     "patching_rect": [
      540,
      120,
      44,
      16
     ],
     "presentation": 1,
     "presentation_rect": [
      112,
      62,
      44,
      16
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Freeze",
       "parameter_shortname": "Freeze",
       "parameter_type": 2,
       "parameter_mmin": 0.0,
       "parameter_mmax": 1.0,
       "parameter_initial": [
        0.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 9,
       "parameter_exponent": 1.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0,
       "parameter_enum": [
        "off",
        "on"
       ]
      }
     },
     "id": "obj-33"
    }
   },
   {
    "box": {
     "maxclass": "live.text",
     "varname": "Stereo Unique",
     "text": "L=R",
     "texton": "L\u2260R",
     "mode": 1,
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      ""
     ],
     "patching_rect": [
      890,
      120,
      44,
      16
     ],
     "presentation": 1,
     "presentation_rect": [
      372,
      62,
      44,
      16
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Stereo Unique",
       "parameter_shortname": "Stereo Unique",
       "parameter_type": 2,
       "parameter_mmin": 0.0,
       "parameter_mmax": 1.0,
       "parameter_initial": [
        1.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 9,
       "parameter_exponent": 1.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0,
       "parameter_enum": [
        "off",
        "on"
       ]
      }
     },
     "id": "obj-34"
    }
   },
   {
    "box": {
     "maxclass": "live.menu",
     "varname": "Corrupt Mode",
     "numinlets": 1,
     "numoutlets": 3,
     "outlettype": [
      "",
      "",
      "float"
     ],
     "patching_rect": [
      750,
      160,
      96,
      16
     ],
     "presentation": 1,
     "presentation_rect": [
      268,
      62,
      96,
      16
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Corrupt Mode",
       "parameter_shortname": "Corrupt Mode",
       "parameter_type": 2,
       "parameter_mmin": 0.0,
       "parameter_mmax": 4.0,
       "parameter_initial": [
        0.0
       ],
       "parameter_initial_enable": 1,
       "parameter_unitstyle": 9,
       "parameter_exponent": 1.0,
       "parameter_modmode": 0,
       "parameter_linknames": 0,
       "parameter_speedlim": 1.0,
       "parameter_enum": [
        "decimate",
        "dropout",
        "destroy",
        "DJ filter",
        "vinyl"
       ]
      }
     },
     "id": "obj-35"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend syncmode",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      400,
      306,
      170,
      22
     ],
     "id": "obj-36"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend pmode",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      470,
      280,
      143,
      22
     ],
     "id": "obj-37"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend bend_on",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      610,
      280,
      161,
      22
     ],
     "id": "obj-38"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend break_on",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      680,
      306,
      170,
      22
     ],
     "id": "obj-39"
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
      540,
      306,
      152,
      22
     ],
     "id": "obj-40"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend unique",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      890,
      280,
      152,
      22
     ],
     "id": "obj-41"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend cmode",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      750,
      280,
      143,
      22
     ],
     "id": "obj-42"
    }
   },
   {
    "box": {
     "maxclass": "live.comment",
     "text": "macro: Bend e Break automatici a ogni colpo di clock \u00b7 micro: Bend = velocit\u00e0 \u00b13 ott (tasto = reverse), Break = sottosezione (tasto: traverse/silence) \u00b7 Time: 16 s\u219280 Hz, in sync divisioni del beat di Live",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1208,
      84,
      410,
      36
     ],
     "presentation": 1,
     "presentation_rect": [
      8,
      84,
      410,
      36
     ],
     "fontsize": 8.0,
     "id": "obj-43"
    }
   },
   {
    "box": {
     "maxclass": "live.comment",
     "text": "Bent Buffer \u00b7 ispirato a Qu-Bit Data Bender, codice originale",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1208,
      122,
      300,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      8,
      122,
      300,
      14
     ],
     "fontsize": 8.0,
     "id": "obj-44"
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
      1
     ],
     "destination": [
      "obj-1",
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
      "obj-1",
      2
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
      "obj-5",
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
      "obj-8",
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
      "obj-1",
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
      "obj-12",
      0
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
      "obj-1",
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
      "obj-23",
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
      "obj-30",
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
      "obj-1",
      0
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
      "obj-39",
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
      "obj-40",
      0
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
      "obj-1",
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
      "obj-1",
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
      "obj-1",
      0
     ]
    }
   }
  ],
  "parameters": {
   "obj-5": [
    "Time",
    "time",
    0
   ],
   "obj-8": [
    "Repeats",
    "repeats",
    0
   ],
   "obj-11": [
    "Mix",
    "mix",
    0
   ],
   "obj-14": [
    "Bend",
    "bend",
    0
   ],
   "obj-17": [
    "Break",
    "break",
    0
   ],
   "obj-20": [
    "Corrupt",
    "corrupt",
    0
   ],
   "obj-23": [
    "Window",
    "window",
    0
   ],
   "obj-26": [
    "Width",
    "width",
    0
   ],
   "obj-29": [
    "Sync",
    "Sync",
    0
   ],
   "obj-30": [
    "Mode",
    "Mode",
    0
   ],
   "obj-31": [
    "Bend On",
    "Bend On",
    0
   ],
   "obj-32": [
    "Break On",
    "Break On",
    0
   ],
   "obj-33": [
    "Freeze",
    "Freeze",
    0
   ],
   "obj-34": [
    "Stereo Unique",
    "Stereo Unique",
    0
   ],
   "obj-35": [
    "Corrupt Mode",
    "Corrupt Mode",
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
   "amxdtype": 1633771873,
   "readonly": 0,
   "devpathtype": 0,
   "devpath": ".",
   "sortmode": 0,
   "viewmode": 0
  },
  "autosave": 0
 }
}