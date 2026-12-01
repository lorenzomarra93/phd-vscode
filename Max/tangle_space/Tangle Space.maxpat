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
  "description": "Rete di ritardi dal riverbero all'eco multi-tap",
  "boxes": [
   {
    "box": {
     "maxclass": "newobj",
     "text": "gen~",
     "numinlets": 2,
     "numoutlets": 3,
     "outlettype": [
      "signal",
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
       "major": 8,
       "minor": 6,
       "revision": 0,
       "architecture": "x64",
       "modernui": 1
      },
      "classnamespace": "dsp.gen",
      "rect": [
       100,
       100,
       760,
       560
      ],
      "boxes": [
       {
        "box": {
         "id": "gi1",
         "maxclass": "newobj",
         "text": "in 1",
         "numinlets": 0,
         "numoutlets": 1,
         "outlettype": [
          ""
         ],
         "patching_rect": [
          20,
          20,
          40,
          22
         ]
        }
       },
       {
        "box": {
         "id": "gi2",
         "maxclass": "newobj",
         "text": "in 2",
         "numinlets": 0,
         "numoutlets": 1,
         "outlettype": [
          ""
         ],
         "patching_rect": [
          120,
          20,
          40,
          22
         ]
        }
       },
       {
        "box": {
         "id": "go1",
         "maxclass": "newobj",
         "text": "out 1",
         "numinlets": 1,
         "numoutlets": 0,
         "outlettype": [],
         "patching_rect": [
          20,
          500,
          40,
          22
         ]
        }
       },
       {
        "box": {
         "id": "go2",
         "maxclass": "newobj",
         "text": "out 2",
         "numinlets": 1,
         "numoutlets": 0,
         "outlettype": [],
         "patching_rect": [
          120,
          500,
          40,
          22
         ]
        }
       },
       {
        "box": {
         "id": "go3",
         "maxclass": "newobj",
         "text": "out 3",
         "numinlets": 1,
         "numoutlets": 0,
         "outlettype": [],
         "patching_rect": [
          220,
          500,
          40,
          22
         ]
        }
       },
       {
        "box": {
         "id": "gcode",
         "maxclass": "codebox",
         "code": "// Tangle Space v2: rete 8x8 a farfalla, dal riverbero all'eco tagliando i percorsi.\n// Basato sulla lezione di Tom Erbe sul Plexiphon (2026) e sul manuale Make Noise; codice originale.\n// Generato da make_gen.py: non modificare a mano.\n\nonepole_lp(x, fc) { History z(0); a = 1 - exp(-twopi * clip(fc, 10, samplerate * 0.45) / samplerate); z += a * (x - z); return z; }\n\nDelay dL0(96000);\nDelay apL0(4800);\nDelay dL1(96000);\nDelay apL1(4800);\nDelay dL2(96000);\nDelay apL2(4800);\nDelay dL3(96000);\nDelay apL3(4800);\nDelay dL4(96000);\nDelay apL4(4800);\nDelay dL5(96000);\nDelay apL5(4800);\nDelay dL6(96000);\nDelay apL6(4800);\nDelay dL7(96000);\nDelay apL7(4800);\nDelay erL(48000);\nDelay dR0(96000);\nDelay apR0(4800);\nDelay dR1(96000);\nDelay apR1(4800);\nDelay dR2(96000);\nDelay apR2(4800);\nDelay dR3(96000);\nDelay apR3(4800);\nDelay dR4(96000);\nDelay apR4(4800);\nDelay dR5(96000);\nDelay apR5(4800);\nDelay dR6(96000);\nDelay apR6(4800);\nDelay dR7(96000);\nDelay apR7(4800);\nDelay erR(48000);\nHistory envc(0), grs(1), envo(0);\n\nParam level(1, min=0, max=2);\nParam mixp(0.5, min=0, max=1);\nParam couple(0.3, min=0, max=1);\nParam plexus(0.3, min=0, max=1);\nParam sizep(0.5, min=0, max=1);\nParam diffuse(0.4, min=0, max=1);\nParam decayp(0.5, min=0, max=1);\nParam colorp(0.65, min=0, max=1);\nParam skew(0, min=0, max=1);\nParam skewmode(0, min=0, max=1);\nParam sendp(1, min=0, max=1);\n\nsk = slide(skew, 2000, 2000) * 0.3;\nskR = (skewmode > 0.5) ? sk : -sk;\npL = clip(slide(plexus, 2000, 2000) + sk, 0, 1);\nszL = clip(slide(sizep, 4000, 4000) + sk, 0, 1);\ncoL = clip(slide(colorp, 2000, 2000) + sk, 0, 1);\npR = clip(slide(plexus, 2000, 2000) + skR, 0, 1);\nszR = clip(slide(sizep, 4000, 4000) + skR, 0, 1);\ncoR = clip(slide(colorp, 2000, 2000) + skR, 0, 1);\ndif = slide(diffuse, 2000, 2000);\ndec = slide(decayp, 2000, 2000);\ncpl = slide(couple, 2000, 2000);\nsnd = slide(sendp, 200, 200);\n\n// ingresso: guadagno oltre 1 con saturazione morbida, send (non tocca il mix)\nxL = tanh(in1 * level);\nxR = tanh(in2 * level);\nsL = xL * snd; sR = xR * snd;\n\n// materiale nell'anello: Diffuse toglie acuti e aumenta la diffusione insieme\ndamp = 16000 * pow(1500 / 16000, dif);\napg = dif * 0.6;\nt60 = 0.3 * pow(100, dec);                 // da 0,3 a 30 s\nover = (dec > 0.92) ? (dec - 0.92) * 0.6 : 0;   // oltre il 100%: sustain controllato dal compressore\nphs = elapsed / samplerate;\n// ---------------- rete L\ntotL = mstosamps(5 * pow(480, szL));      // lunghezza dell'anello: da 5 ms a 2,4 s\nthL = pow(1 - pL, 1.8) * (1 - pL * 0.12 * sin(pL * 9)) * pi * 0.25;   // curva 1,8 + irregolarit\u00e0 volute\nqL = pL;                                  // ingresso/uscita si stringono presto: grappoli leggibili\nmodL = (1 - pL) * min(mstosamps(0.35), totL * 0.004);   // modulazione scalata con Size\napsL = clip(totL / mstosamps(220), 0.05, 1);                 // allpass scalati con Size\napgL = apg * (1 - pL);                                        // meno diffusione verso l'eco\nlenL0 = max(totL * 0.152840 + modL * sin(twopi * 0.11 * phs + 0), 4);\nyL0 = dL0.read(lenL0, interp=\"linear\");\nyL0 = onepole_lp(yL0, damp);\nvL0 = apL0.read(max(mstosamps(1.130) * apsL, 2));\nuL0 = yL0 + apgL * vL0;\napL0.write(uL0);\nyL0 = vL0 - apgL * uL0;\ngL0 = min(pow(10, -3 * lenL0 / (t60 * samplerate)) + over, 1.15);\nlenL1 = max(totL * 0.150700 + modL * sin(twopi * 0.17 * phs + 1), 4);\nyL1 = dL1.read(lenL1, interp=\"linear\");\nyL1 = onepole_lp(yL1, damp);\nvL1 = apL1.read(max(mstosamps(1.370) * apsL, 2));\nuL1 = yL1 + apgL * vL1;\napL1.write(uL1);\nyL1 = vL1 - apgL * uL1;\ngL1 = min(pow(10, -3 * lenL1 / (t60 * samplerate)) + over, 1.15);\nlenL2 = max(totL * 0.147017 + modL * sin(twopi * 0.23 * phs + 2), 4);\nyL2 = dL2.read(lenL2, interp=\"linear\");\nyL2 = onepole_lp(yL2, damp);\nvL2 = apL2.read(max(mstosamps(1.610) * apsL, 2));\nuL2 = yL2 + apgL * vL2;\napL2.write(uL2);\nyL2 = vL2 - apgL * uL2;\ngL2 = min(pow(10, -3 * lenL2 / (t60 * samplerate)) + over, 1.15);\nlenL3 = max(totL * 0.134163 + modL * sin(twopi * 0.29 * phs + 3), 4);\nyL3 = dL3.read(lenL3, interp=\"linear\");\nyL3 = onepole_lp(yL3, damp);\nvL3 = apL3.read(max(mstosamps(1.790) * apsL, 2));\nuL3 = yL3 + apgL * vL3;\napL3.write(uL3);\nyL3 = vL3 - apgL * uL3;\ngL3 = min(pow(10, -3 * lenL3 / (t60 * samplerate)) + over, 1.15);\nlenL4 = max(totL * 0.126230 + modL * sin(twopi * 0.37 * phs + 4), 4);\nyL4 = dL4.read(lenL4, interp=\"linear\");\nyL4 = onepole_lp(yL4, damp);\nvL4 = apL4.read(max(mstosamps(2.030) * apsL, 2));\nuL4 = yL4 + apgL * vL4;\napL4.write(uL4);\nyL4 = vL4 - apgL * uL4;\ngL4 = min(pow(10, -3 * lenL4 / (t60 * samplerate)) + over, 1.15);\nlenL5 = max(totL * 0.112414 + modL * sin(twopi * 0.43 * phs + 5), 4);\nyL5 = dL5.read(lenL5, interp=\"linear\");\nyL5 = onepole_lp(yL5, damp);\nvL5 = apL5.read(max(mstosamps(2.290) * apsL, 2));\nuL5 = yL5 + apgL * vL5;\napL5.write(uL5);\nyL5 = vL5 - apgL * uL5;\ngL5 = min(pow(10, -3 * lenL5 / (t60 * samplerate)) + over, 1.15);\nlenL6 = max(totL * 0.092820 + modL * sin(twopi * 0.53 * phs + 6), 4);\nyL6 = dL6.read(lenL6, interp=\"linear\");\nyL6 = onepole_lp(yL6, damp);\nvL6 = apL6.read(max(mstosamps(2.530) * apsL, 2));\nuL6 = yL6 + apgL * vL6;\napL6.write(uL6);\nyL6 = vL6 - apgL * uL6;\ngL6 = min(pow(10, -3 * lenL6 / (t60 * samplerate)) + over, 1.15);\nlenL7 = max(totL * 0.083817 + modL * sin(twopi * 0.61 * phs + 7), 4);\nyL7 = dL7.read(lenL7, interp=\"linear\");\nyL7 = onepole_lp(yL7, damp);\nvL7 = apL7.read(max(mstosamps(2.710) * apsL, 2));\nuL7 = yL7 + apgL * vL7;\napL7.write(uL7);\nyL7 = vL7 - apgL * uL7;\ngL7 = min(pow(10, -3 * lenL7 / (t60 * samplerate)) + over, 1.15);\ncbL = cos(thL); sbL = sin(thL);\nmL0_0 = cbL * yL0 + sbL * yL1;\nmL0_1 = -sbL * yL0 + cbL * yL1;\nmL0_2 = cbL * yL2 + sbL * yL3;\nmL0_3 = -sbL * yL2 + cbL * yL3;\nmL0_4 = cbL * yL4 + sbL * yL5;\nmL0_5 = -sbL * yL4 + cbL * yL5;\nmL0_6 = cbL * yL6 + sbL * yL7;\nmL0_7 = -sbL * yL6 + cbL * yL7;\nmL1_0 = cbL * mL0_0 + sbL * mL0_2;\nmL1_2 = -sbL * mL0_0 + cbL * mL0_2;\nmL1_1 = cbL * mL0_1 + sbL * mL0_3;\nmL1_3 = -sbL * mL0_1 + cbL * mL0_3;\nmL1_4 = cbL * mL0_4 + sbL * mL0_6;\nmL1_6 = -sbL * mL0_4 + cbL * mL0_6;\nmL1_5 = cbL * mL0_5 + sbL * mL0_7;\nmL1_7 = -sbL * mL0_5 + cbL * mL0_7;\nmL2_0 = cbL * mL1_0 + sbL * mL1_4;\nmL2_4 = -sbL * mL1_0 + cbL * mL1_4;\nmL2_1 = cbL * mL1_1 + sbL * mL1_5;\nmL2_5 = -sbL * mL1_1 + cbL * mL1_5;\nmL2_2 = cbL * mL1_2 + sbL * mL1_6;\nmL2_6 = -sbL * mL1_2 + cbL * mL1_6;\nmL2_3 = cbL * mL1_3 + sbL * mL1_7;\nmL2_7 = -sbL * mL1_3 + cbL * mL1_7;\nzL0 = 1 * mL2_7 * gL0;\nzL1 = -1 * mL2_0 * gL1;\nzL2 = 1 * mL2_1 * gL2;\nzL3 = 1 * mL2_2 * gL3;\nzL4 = -1 * mL2_3 * gL4;\nzL5 = 1 * mL2_4 * gL5;\nzL6 = -1 * mL2_5 * gL6;\nzL7 = -1 * mL2_6 * gL7;\n// ---------------- rete R\ntotR = mstosamps(5 * pow(480, szR));      // lunghezza dell'anello: da 5 ms a 2,4 s\nthR = pow(1 - pR, 1.8) * (1 - pR * 0.12 * sin(pR * 9)) * pi * 0.25;   // curva 1,8 + irregolarit\u00e0 volute\nqR = pR;                                  // ingresso/uscita si stringono presto: grappoli leggibili\nmodR = (1 - pR) * min(mstosamps(0.35), totR * 0.004);   // modulazione scalata con Size\napsR = clip(totR / mstosamps(220), 0.05, 1);                 // allpass scalati con Size\napgR = apg * (1 - pR);                                        // meno diffusione verso l'eco\nlenR0 = max(totR * 0.152840 + modR * sin(twopi * 0.11 * phs + 0), 4);\nyR0 = dR0.read(lenR0, interp=\"linear\");\nyR0 = onepole_lp(yR0, damp);\nvR0 = apR0.read(max(mstosamps(1.130) * apsR, 2));\nuR0 = yR0 + apgR * vR0;\napR0.write(uR0);\nyR0 = vR0 - apgR * uR0;\ngR0 = min(pow(10, -3 * lenR0 / (t60 * samplerate)) + over, 1.15);\nlenR1 = max(totR * 0.150700 + modR * sin(twopi * 0.17 * phs + 1), 4);\nyR1 = dR1.read(lenR1, interp=\"linear\");\nyR1 = onepole_lp(yR1, damp);\nvR1 = apR1.read(max(mstosamps(1.370) * apsR, 2));\nuR1 = yR1 + apgR * vR1;\napR1.write(uR1);\nyR1 = vR1 - apgR * uR1;\ngR1 = min(pow(10, -3 * lenR1 / (t60 * samplerate)) + over, 1.15);\nlenR2 = max(totR * 0.147017 + modR * sin(twopi * 0.23 * phs + 2), 4);\nyR2 = dR2.read(lenR2, interp=\"linear\");\nyR2 = onepole_lp(yR2, damp);\nvR2 = apR2.read(max(mstosamps(1.610) * apsR, 2));\nuR2 = yR2 + apgR * vR2;\napR2.write(uR2);\nyR2 = vR2 - apgR * uR2;\ngR2 = min(pow(10, -3 * lenR2 / (t60 * samplerate)) + over, 1.15);\nlenR3 = max(totR * 0.134163 + modR * sin(twopi * 0.29 * phs + 3), 4);\nyR3 = dR3.read(lenR3, interp=\"linear\");\nyR3 = onepole_lp(yR3, damp);\nvR3 = apR3.read(max(mstosamps(1.790) * apsR, 2));\nuR3 = yR3 + apgR * vR3;\napR3.write(uR3);\nyR3 = vR3 - apgR * uR3;\ngR3 = min(pow(10, -3 * lenR3 / (t60 * samplerate)) + over, 1.15);\nlenR4 = max(totR * 0.126230 + modR * sin(twopi * 0.37 * phs + 4), 4);\nyR4 = dR4.read(lenR4, interp=\"linear\");\nyR4 = onepole_lp(yR4, damp);\nvR4 = apR4.read(max(mstosamps(2.030) * apsR, 2));\nuR4 = yR4 + apgR * vR4;\napR4.write(uR4);\nyR4 = vR4 - apgR * uR4;\ngR4 = min(pow(10, -3 * lenR4 / (t60 * samplerate)) + over, 1.15);\nlenR5 = max(totR * 0.112414 + modR * sin(twopi * 0.43 * phs + 5), 4);\nyR5 = dR5.read(lenR5, interp=\"linear\");\nyR5 = onepole_lp(yR5, damp);\nvR5 = apR5.read(max(mstosamps(2.290) * apsR, 2));\nuR5 = yR5 + apgR * vR5;\napR5.write(uR5);\nyR5 = vR5 - apgR * uR5;\ngR5 = min(pow(10, -3 * lenR5 / (t60 * samplerate)) + over, 1.15);\nlenR6 = max(totR * 0.092820 + modR * sin(twopi * 0.53 * phs + 6), 4);\nyR6 = dR6.read(lenR6, interp=\"linear\");\nyR6 = onepole_lp(yR6, damp);\nvR6 = apR6.read(max(mstosamps(2.530) * apsR, 2));\nuR6 = yR6 + apgR * vR6;\napR6.write(uR6);\nyR6 = vR6 - apgR * uR6;\ngR6 = min(pow(10, -3 * lenR6 / (t60 * samplerate)) + over, 1.15);\nlenR7 = max(totR * 0.083817 + modR * sin(twopi * 0.61 * phs + 7), 4);\nyR7 = dR7.read(lenR7, interp=\"linear\");\nyR7 = onepole_lp(yR7, damp);\nvR7 = apR7.read(max(mstosamps(2.710) * apsR, 2));\nuR7 = yR7 + apgR * vR7;\napR7.write(uR7);\nyR7 = vR7 - apgR * uR7;\ngR7 = min(pow(10, -3 * lenR7 / (t60 * samplerate)) + over, 1.15);\ncbR = cos(thR); sbR = sin(thR);\nmR0_0 = cbR * yR0 + sbR * yR1;\nmR0_1 = -sbR * yR0 + cbR * yR1;\nmR0_2 = cbR * yR2 + sbR * yR3;\nmR0_3 = -sbR * yR2 + cbR * yR3;\nmR0_4 = cbR * yR4 + sbR * yR5;\nmR0_5 = -sbR * yR4 + cbR * yR5;\nmR0_6 = cbR * yR6 + sbR * yR7;\nmR0_7 = -sbR * yR6 + cbR * yR7;\nmR1_0 = cbR * mR0_0 + sbR * mR0_2;\nmR1_2 = -sbR * mR0_0 + cbR * mR0_2;\nmR1_1 = cbR * mR0_1 + sbR * mR0_3;\nmR1_3 = -sbR * mR0_1 + cbR * mR0_3;\nmR1_4 = cbR * mR0_4 + sbR * mR0_6;\nmR1_6 = -sbR * mR0_4 + cbR * mR0_6;\nmR1_5 = cbR * mR0_5 + sbR * mR0_7;\nmR1_7 = -sbR * mR0_5 + cbR * mR0_7;\nmR2_0 = cbR * mR1_0 + sbR * mR1_4;\nmR2_4 = -sbR * mR1_0 + cbR * mR1_4;\nmR2_1 = cbR * mR1_1 + sbR * mR1_5;\nmR2_5 = -sbR * mR1_1 + cbR * mR1_5;\nmR2_2 = cbR * mR1_2 + sbR * mR1_6;\nmR2_6 = -sbR * mR1_2 + cbR * mR1_6;\nmR2_3 = cbR * mR1_3 + sbR * mR1_7;\nmR2_7 = -sbR * mR1_3 + cbR * mR1_7;\nzR0 = 1 * mR2_7 * gR0;\nzR1 = -1 * mR2_0 * gR1;\nzR2 = 1 * mR2_1 * gR2;\nzR3 = 1 * mR2_2 * gR3;\nzR4 = -1 * mR2_3 * gR4;\nzR5 = 1 * mR2_4 * gR5;\nzR6 = -1 * mR2_5 * gR6;\nzR7 = -1 * mR2_6 * gR7;\n// compressore nell'anello (tiene il sustain oltre il 100%)\ne2 = (zL0 * zL0 + zL1 * zL1 + zL2 * zL2 + zL3 * zL3 + zL4 * zL4 + zL5 * zL5 + zL6 * zL6 + zL7 * zL7 + zR0 * zR0 + zR1 * zR1 + zR2 * zR2 + zR3 * zR3 + zR4 * zR4 + zR5 * zR5 + zR6 * zR6 + zR7 * zR7) / 16;\nenvc += ((e2 > envc) ? 0.002 : 0.00005) * (e2 - envc);\nrms = sqrt(envc);\ngr = (rms > 0.35) ? 0.35 / rms : 1;\ngrs += (gr - grs) * ((gr < grs) ? 0.01 : 0.0003);\n// couple: percorsi incrociati fra le due reti (rotazione, ortogonale)\nph = cpl * pi * 0.5; cc = cos(ph); ss = sin(ph);   // fino a 90\u00b0: il percorso incrociato sostituisce quello interno\nwL0 = (cc * zL0 + ss * zR3) * grs;\nwR3 = (-ss * zL0 + cc * zR3) * grs;\nwL1 = (cc * zL1 + -ss * zR4) * grs;\nwR4 = (ss * zL1 + cc * zR4) * grs;\nwL2 = (cc * zL2 + ss * zR5) * grs;\nwR5 = (-ss * zL2 + cc * zR5) * grs;\nwL3 = (cc * zL3 + -ss * zR6) * grs;\nwR6 = (ss * zL3 + cc * zR6) * grs;\nwL4 = (cc * zL4 + ss * zR7) * grs;\nwR7 = (-ss * zL4 + cc * zR7) * grs;\nwL5 = (cc * zL5 + -ss * zR0) * grs;\nwR0 = (ss * zL5 + cc * zR0) * grs;\nwL6 = (cc * zL6 + ss * zR1) * grs;\nwR1 = (-ss * zL6 + cc * zR1) * grs;\nwL7 = (cc * zL7 + -ss * zR2) * grs;\nwR2 = (ss * zL7 + cc * zR2) * grs;\n// scrittura: con plexus basso l'ingresso entra in tutte le linee, con plexus alto solo nella prima\ndL0.write(wL0 + sL * ((1 - qL) * 1 * 0.3536 + qL));\ndL1.write(wL1 + sL * ((1 - qL) * -1 * 0.3536));\ndL2.write(wL2 + sL * ((1 - qL) * 1 * 0.3536));\ndL3.write(wL3 + sL * ((1 - qL) * -1 * 0.3536));\ndL4.write(wL4 + sL * ((1 - qL) * -1 * 0.3536));\ndL5.write(wL5 + sL * ((1 - qL) * 1 * 0.3536));\ndL6.write(wL6 + sL * ((1 - qL) * -1 * 0.3536));\ndL7.write(wL7 + sL * ((1 - qL) * 1 * 0.3536));\ndR0.write(wR0 + sR * ((1 - qR) * 1 * 0.3536 + qR));\ndR1.write(wR1 + sR * ((1 - qR) * -1 * 0.3536));\ndR2.write(wR2 + sR * ((1 - qR) * 1 * 0.3536));\ndR3.write(wR3 + sR * ((1 - qR) * -1 * 0.3536));\ndR4.write(wR4 + sR * ((1 - qR) * -1 * 0.3536));\ndR5.write(wR5 + sR * ((1 - qR) * 1 * 0.3536));\ndR6.write(wR6 + sR * ((1 - qR) * -1 * 0.3536));\ndR7.write(wR7 + sR * ((1 - qR) * 1 * 0.3536));\n// uscita: da tutte le linee (riverbero) a una sola uscita, la fine della catena (eco)\nwetL = ((1 - qL) * 1 * 0.3536) * yL0 + ((1 - qL) * 1 * 0.3536) * yL1 + ((1 - qL) * -1 * 0.3536) * yL2 + ((1 - qL) * -1 * 0.3536) * yL3 + ((1 - qL) * 1 * 0.3536) * yL4 + ((1 - qL) * -1 * 0.3536) * yL5 + ((1 - qL) * 1 * 0.3536) * yL6 + ((1 - qL) * -1 * 0.3536 + qL) * yL7;\nwetR = ((1 - qR) * 1 * 0.3536) * yR0 + ((1 - qR) * 1 * 0.3536) * yR1 + ((1 - qR) * -1 * 0.3536) * yR2 + ((1 - qR) * -1 * 0.3536) * yR3 + ((1 - qR) * 1 * 0.3536) * yR4 + ((1 - qR) * -1 * 0.3536) * yR5 + ((1 - qR) * 1 * 0.3536) * yR6 + ((1 - qR) * -1 * 0.3536 + qR) * yR7;\n// prime riflessioni: crescono con Size, tempi scorrelati dalla rete, pi\u00f9 presenti verso il riverbero\nerL.write(sL);\nertL = min(totL * 0.09, 47000);\nwetL += (1 - qL) * 0.25 * (0.8 * erL.read(ertL * 0.31) + -0.65 * erL.read(ertL * 0.47) + 0.55 * erL.read(ertL * 0.59) + -0.45 * erL.read(ertL * 0.73) + 0.35 * erL.read(ertL * 0.89) + -0.28 * erL.read(ertL * 1.0));\nerR.write(sR);\nertR = min(totR * 0.09, 47000);\nwetR += (1 - qR) * 0.25 * (0.8 * erR.read(ertR * 0.31) + -0.65 * erR.read(ertR * 0.47) + 0.55 * erR.read(ertR * 0.59) + -0.45 * erR.read(ertR * 0.73) + 0.35 * erR.read(ertR * 0.89) + -0.28 * erR.read(ertR * 1.0));\n// Color: equalizzatore d'uscita a scaffale, neutro a 0.65 (ore 14). Sotto: bassi su, acuti gi\u00f9; sopra: il contrario, pi\u00f9 dolce\ntlL = (coL - 0.65) / ((coL < 0.65) ? 0.65 : 0.35);\ngloL = dbtoa(-12 * tlL);\nghiL = dbtoa((tlL > 0 ? 8 : 12) * tlL);\nfloL = 220 * (1 + 0.5 * tlL);\nfhiL = 2800 * (1 - 0.3 * tlL);\nloL = onepole_lp(wetL, floL);\nhiL = wetL - onepole_lp(wetL, fhiL);\nwetL = wetL + (gloL - 1) * loL + (ghiL - 1) * hiL;\ntlR = (coR - 0.65) / ((coR < 0.65) ? 0.65 : 0.35);\ngloR = dbtoa(-12 * tlR);\nghiR = dbtoa((tlR > 0 ? 8 : 12) * tlR);\nfloR = 220 * (1 + 0.5 * tlR);\nfhiR = 2800 * (1 - 0.3 * tlR);\nloR = onepole_lp(wetR, floR);\nhiR = wetR - onepole_lp(wetR, fhiR);\nwetR = wetR + (gloR - 1) * loR + (ghiR - 1) * hiR;\nmx = slide(mixp, 1000, 1000);\no1 = xL * (1 - mx) + wetL * mx;\no2 = xR * (1 - mx) + wetR * mx;\nout1 = o1;\nout2 = o2;\nlv = max(abs(o1), abs(o2));\nenvo = (lv > envo) ? lv : envo * 0.9995;\nout3 = envo;\n",
         "numinlets": 2,
         "numoutlets": 3,
         "outlettype": [
          "",
          "",
          ""
         ],
         "patching_rect": [
          20,
          60,
          700,
          420
         ],
         "fontface": 0,
         "fontsize": 12.0
        }
       }
      ],
      "lines": [
       {
        "patchline": {
         "source": [
          "gi1",
          0
         ],
         "destination": [
          "gcode",
          0
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "gi2",
          0
         ],
         "destination": [
          "gcode",
          1
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "gcode",
          0
         ],
         "destination": [
          "go1",
          0
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "gcode",
          1
         ],
         "destination": [
          "go2",
          0
         ]
        }
       },
       {
        "patchline": {
         "source": [
          "gcode",
          2
         ],
         "destination": [
          "go3",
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
     "id": "obj-3"
    }
   },
   {
    "box": {
     "maxclass": "live.meter~",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      "list"
     ],
     "patching_rect": [
      220,
      460,
      10,
      60
     ],
     "presentation": 1,
     "presentation_rect": [
      474,
      8,
      8,
      110
     ],
     "id": "obj-4"
    }
   },
   {
    "box": {
     "maxclass": "live.dial",
     "varname": "Level",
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
       "parameter_longname": "Level",
       "parameter_shortname": "level",
       "parameter_type": 0,
       "parameter_mmin": 0.0,
       "parameter_mmax": 200.0,
       "parameter_initial": [
        100.0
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
     "text": "prepend level",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      400,
      210,
      143,
      22
     ],
     "id": "obj-7"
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
     "text": "prepend mixp",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      470,
      236,
      134,
      22
     ],
     "id": "obj-10"
    }
   },
   {
    "box": {
     "maxclass": "live.dial",
     "varname": "Couple",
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
       "parameter_longname": "Couple",
       "parameter_shortname": "couple",
       "parameter_type": 0,
       "parameter_mmin": 0.0,
       "parameter_mmax": 100.0,
       "parameter_initial": [
        30.0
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
     "text": "prepend couple",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      540,
      210,
      152,
      22
     ],
     "id": "obj-13"
    }
   },
   {
    "box": {
     "maxclass": "live.dial",
     "varname": "Plexus",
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
       "parameter_longname": "Plexus",
       "parameter_shortname": "plexus",
       "parameter_type": 0,
       "parameter_mmin": 0.0,
       "parameter_mmax": 100.0,
       "parameter_initial": [
        30.0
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
     "text": "prepend plexus",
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
     "varname": "Size",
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
       "parameter_longname": "Size",
       "parameter_shortname": "size",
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
     "text": "prepend sizep",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      680,
      210,
      143,
      22
     ],
     "id": "obj-19"
    }
   },
   {
    "box": {
     "maxclass": "live.dial",
     "varname": "Diffuse",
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
       "parameter_longname": "Diffuse",
       "parameter_shortname": "diffuse",
       "parameter_type": 0,
       "parameter_mmin": 0.0,
       "parameter_mmax": 100.0,
       "parameter_initial": [
        40.0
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
     "text": "prepend diffuse",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      750,
      236,
      161,
      22
     ],
     "id": "obj-22"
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
       "parameter_longname": "Decay",
       "parameter_shortname": "decay",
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
     "text": "prepend decayp",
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
     "varname": "Color",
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
       "parameter_longname": "Color",
       "parameter_shortname": "color",
       "parameter_type": 0,
       "parameter_mmin": 0.0,
       "parameter_mmax": 100.0,
       "parameter_initial": [
        65.0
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
     "text": "prepend colorp",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      890,
      236,
      152,
      22
     ],
     "id": "obj-28"
    }
   },
   {
    "box": {
     "maxclass": "live.dial",
     "varname": "Skew",
     "numinlets": 1,
     "numoutlets": 2,
     "outlettype": [
      "",
      "float"
     ],
     "patching_rect": [
      960,
      40,
      44,
      48
     ],
     "presentation": 1,
     "presentation_rect": [
      424,
      8,
      44,
      48
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Skew",
       "parameter_shortname": "skew",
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
     "id": "obj-29"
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
      960,
      180,
      80,
      22
     ],
     "id": "obj-30"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend skew",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      960,
      210,
      134,
      22
     ],
     "id": "obj-31"
    }
   },
   {
    "box": {
     "maxclass": "live.text",
     "varname": "Send",
     "text": "send off",
     "texton": "SEND",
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
      60,
      16
     ],
     "presentation": 1,
     "presentation_rect": [
      8,
      62,
      60,
      16
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Send",
       "parameter_shortname": "Send",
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
     "id": "obj-32"
    }
   },
   {
    "box": {
     "maxclass": "live.text",
     "varname": "Skew Mode",
     "text": "inverse",
     "texton": "tandem",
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
      424,
      62,
      44,
      16
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_longname": "Skew Mode",
       "parameter_shortname": "Skew Mode",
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
     "maxclass": "newobj",
     "text": "prepend sendp",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      400,
      290,
      143,
      22
     ],
     "id": "obj-34"
    }
   },
   {
    "box": {
     "maxclass": "newobj",
     "text": "prepend skewmode",
     "numinlets": 1,
     "numoutlets": 1,
     "outlettype": [
      ""
     ],
     "patching_rect": [
      470,
      316,
      170,
      22
     ],
     "id": "obj-35"
    }
   },
   {
    "box": {
     "maxclass": "live.comment",
     "text": "Plexus: basso = rete 8x8 intrecciata (riverbero), alto = percorsi tagliati, le 8 linee in serie (un'eco) \u00b7 Size: anello da 20 ms a 2,4 s \u00b7 Decay al massimo: sustain \u00b7 Diffuse: materiale (toglie acuti e diffonde) \u00b7 Color: EQ d'uscita, neutro a 65% \u00b7 Send: cosa entra nella rete",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1272,
      62,
      350,
      44
     ],
     "presentation": 1,
     "presentation_rect": [
      72,
      62,
      350,
      44
     ],
     "fontsize": 8.0,
     "id": "obj-36"
    }
   },
   {
    "box": {
     "maxclass": "live.comment",
     "text": "Tangle Space v2 \u00b7 dalla lezione di Tom Erbe e dal manuale del Plexiphon, codice originale",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      1208,
      122,
      420,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      8,
      122,
      420,
      14
     ],
     "fontsize": 8.0,
     "id": "obj-37"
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
      2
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
      "obj-31",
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
      "obj-1",
      0
     ]
    }
   }
  ],
  "parameters": {
   "obj-5": [
    "Level",
    "level",
    0
   ],
   "obj-8": [
    "Mix",
    "mix",
    0
   ],
   "obj-11": [
    "Couple",
    "couple",
    0
   ],
   "obj-14": [
    "Plexus",
    "plexus",
    0
   ],
   "obj-17": [
    "Size",
    "size",
    0
   ],
   "obj-20": [
    "Diffuse",
    "diffuse",
    0
   ],
   "obj-23": [
    "Decay",
    "decay",
    0
   ],
   "obj-26": [
    "Color",
    "color",
    0
   ],
   "obj-29": [
    "Skew",
    "skew",
    0
   ],
   "obj-32": [
    "Send",
    "Send",
    0
   ],
   "obj-33": [
    "Skew Mode",
    "Skew Mode",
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