"""Genera otto_archi.maxpat: 8 oscillatori (gen~ con otto_archi.genexpr incorporato), interfaccia in
Presentation Mode, uscite separate registrate in un file a 8 canali + mix stereo + registro dei parametri."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = open(os.path.join(HERE, "otto_archi.genexpr")).read()

boxes, lines, n = {}, [], [0]


def add(b):
    n[0] += 1
    b["id"] = f"obj-{n[0]}"
    boxes[b["id"]] = b
    return b["id"]


def obj(x, y, text, ins, outs, types=None):
    return add({"maxclass": "newobj", "text": text, "numinlets": ins, "numoutlets": outs,
                "outlettype": types if types is not None else [""] * outs,
                "patching_rect": [x, y, 8 * len(text) + 30, 22]})


def ui(cls, x, y, w, h, ins, outs, types, pres=None, **kw):
    b = {"maxclass": cls, "numinlets": ins, "numoutlets": outs, "patching_rect": [x, y, w, h]}
    if outs:
        b["outlettype"] = types
    if pres:
        b["presentation"] = 1
        b["presentation_rect"] = pres
    b.update(kw)
    return add(b)


def msg(x, y, text, pres=None, w=None):
    return ui("message", x, y, w or 8 * len(text) + 24, 22, 2, 1, [""], pres, text=text)


def comment(text, pres, size=12.0, bold=False):
    return ui("comment", pres[0] + 1400, pres[1], pres[2], pres[3], 1, 0, [], pres, text=text,
              fontsize=size, fontface=1 if bold else 0)


def wire(s, so, d, di):
    assert so < boxes[s]["numoutlets"], (boxes[s].get("text", boxes[s]["maxclass"]), so)
    assert di < boxes[d]["numinlets"], (boxes[d].get("text", boxes[d]["maxclass"]), di)
    lines.append({"patchline": {"source": [s, so], "destination": [d, di]}})


# ---------------------------------------------------------------- gen~ con il codice incorporato
gb = []
gl = []
gb.append({"box": {"id": "obj-1", "maxclass": "newobj", "text": "in 1", "numinlets": 0, "numoutlets": 1,
                   "outlettype": [""], "patching_rect": [20.0, 14.0, 28.0, 22.0]}})
gb.append({"box": {"id": "obj-2", "maxclass": "codebox", "code": CODE, "fontface": 0, "fontname": "<Monospaced>",
                   "fontsize": 12.0, "numinlets": 0, "numoutlets": 10, "outlettype": [""] * 10,
                   "patching_rect": [20.0, 44.0, 900.0, 600.0]}})
for k in range(10):
    gb.append({"box": {"id": f"obj-{3 + k}", "maxclass": "newobj", "text": f"out {k + 1}", "numinlets": 1,
                       "numoutlets": 0, "patching_rect": [20.0 + k * 90, 660.0, 40.0, 22.0]}})
    gl.append({"patchline": {"source": ["obj-2", k], "destination": [f"obj-{3 + k}", 0]}})
genpatcher = {"fileversion": 1, "appversion": {"major": 9, "minor": 0, "revision": 7, "architecture": "x64",
                                               "modernui": 1},
              "classnamespace": "dsp.gen", "rect": [100.0, 100.0, 960.0, 720.0], "gridsize": [15.0, 15.0],
              "boxes": gb, "lines": gl}
gen = add({"maxclass": "newobj", "text": "gen~", "numinlets": 1, "numoutlets": 10,
           "outlettype": ["signal"] * 10, "patching_rect": [40, 700, 600, 22], "patcher": genpatcher})

js = obj(700, 620, "js otto_archi.js", 1, 4)
wire(js, 0, gen, 0)

# ---------------------------------------------------------------- uscite, meter, registrazione
rec8 = obj(40, 800, "sfrecord~ 8", 8, 1, ["signal"])
rec2 = obj(700, 800, "sfrecord~ 2", 2, 1, ["signal"])
wire(js, 2, rec8, 0)
wire(js, 3, rec2, 0)
dac = ui("ezdac~", 700, 860, 45, 45, 2, 0, [], [400, 424, 45, 45])
for i in range(8):
    wire(gen, i, rec8, i)
    m = ui("meter~", 40 + i * 30, 740, 14, 50, 1, 1, ["float"], [16 + i * 24, 430, 14, 60])
    wire(gen, i, m, 0)
    comment(str(i + 1), [14 + i * 24, 490, 20, 18], 10.0)
# uscite separate (BlackHole): voci sui canali 1-8, mix su 9-10; spento: mix sui canali 1-2 (ezdac~)
dac10 = obj(40, 900, "dac~ 1 2 3 4 5 6 7 8 9 10", 10, 0, [])
tsep = ui("toggle", 1100, 760, 22, 22, 1, 1, ["int"], [400, 480, 22, 22])
comment("Uscite separate (BlackHole): voci sui canali 1–8, mix su 9–10", [426, 481, 340, 20], 11.0)
nsep = obj(1100, 800, "!- 1", 2, 1, ["int"])
psep = obj(1180, 800, "prepend param uscite_separate", 1, 1)
wire(tsep, 0, nsep, 0); wire(tsep, 0, psep, 0); wire(psep, 0, js, 0)
for i in range(8):
    gv = obj(40 + i * 60, 860, "*~ 0", 2, 1, ["signal"])
    wire(gen, i, gv, 0); wire(tsep, 0, gv, 1); wire(gv, 0, dac10, i)
for c in range(2):
    cl = obj(660 + c * 120, 740, "clip~ -1 1", 3, 1, ["signal"])
    wire(gen, 8 + c, cl, 0)
    sp = obj(660 + c * 120, 780, "*~ 1", 2, 1, ["signal"])
    wire(cl, 0, sp, 0); wire(nsep, 0, sp, 1); wire(sp, 0, dac, c)
    bh = obj(660 + c * 120, 820, "*~ 0", 2, 1, ["signal"])
    wire(cl, 0, bh, 0); wire(tsep, 0, bh, 1); wire(bh, 0, dac10, 8 + c)
    wire(cl, 0, rec2, c)
comment("voci (uscite 1–8)", [212, 470, 140, 18], 11.0)

# ---------------------------------------------------------------- interfaccia
comment("Otto archi", [16, 8, 300, 28], 20.0, True)
comment("8 oscillatori · Morph · Slop verso la scala · una uscita per voce (studio ICST)", [16, 36, 560, 20], 12.0)

px = [40]  # x di partenza nella vista di montaggio, per non sovrapporre gli oggetti


def control(label, pres_xy, gen_name=None, js_name=None, rng=1.0, init=0.0, expr=None, hint=None, flonum_only=False):
    x0 = px[0]
    px[0] += 130
    lx, ly = pres_xy
    comment(label, [lx, ly, 100, 20], 12.0)
    if flonum_only:
        src = ui("flonum", x0, 60, 70, 22, 1, 2, ["", "bang"], [lx + 104, ly, 70, 22], format=6)
        lm = obj(x0, 20, f"loadmess {init}", 1, 1)
        wire(lm, 0, src, 0)
        out = src
    else:
        sl = ui("slider", x0, 60, 120, 18, 1, 1, [""], [lx + 104, ly + 1, 180, 18], floatoutput=1, size=float(rng),
                min=0.0)
        lm = obj(x0, 20, f"loadmess {init}", 1, 1)
        wire(lm, 0, sl, 0)
        out = sl
        if expr:
            ex = obj(x0, 100, expr, 1, 1)
            wire(sl, 0, ex, 0)
            out = ex
        disp = ui("flonum", x0, 140, 70, 22, 1, 2, ["", "bang"], [lx + 290, ly, 64, 22], format=6)
        wire(out, 0, disp, 0)
    if gen_name:
        pg = obj(x0, 180, f"prepend {gen_name}", 1, 1)
        wire(out, 0, pg, 0)
        wire(pg, 0, gen, 0)
        pl = obj(x0, 210, f"prepend param {gen_name}", 1, 1)
        wire(out, 0, pl, 0)
        wire(pl, 0, js, 0)
    if js_name:
        pj = obj(x0, 240, f"prepend {js_name}", 1, 1)
        wire(out, 0, pj, 0)
        wire(pj, 0, js, 0)
    if hint:
        comment(hint, [lx + 104, ly + 22, 260, 15], 9.5)


comment("TIMBRO", [16, 64, 200, 20], 12.0, True)
control("Morph", (16, 86), "morph", init=0.6667, hint="sinusoide · triangolo · dente di sega · quadra")
control("Spread", (16, 126), "spread", init=0.25, hint="ogni voce un timbro un po' diverso")
control("Brillantezza", (16, 166), "bright", init=0.55)
control("Arco", (16, 194), "bow", init=0.08, hint="rumore d'arco")

comment("ALTEZZA", [16, 236, 200, 20], 12.0, True)
control("Fondamentale Hz", (16, 258), "freq", init=174.614, flonum_only=True)
control("Slop", (16, 286), "slop", init=0.0, hint="0 unisono · deriva casuale · 1 gradi della scala")
control("Ambito (ottave)", (16, 326), js_name="ambito", rng=4.0, init=2.0, hint="quanto si aprono le voci sulla scala")
control("Vibrato", (16, 366), "vib", init=0.25)
control("Vita", (16, 394), "life", init=0.4)

comment("SUONO", [400, 64, 200, 20], 12.0, True)
comment("Suona", [400, 86, 100, 20], 12.0)
tg = ui("toggle", px[0], 60, 22, 22, 1, 1, ["int"], [504, 86, 22, 22])
pg = obj(px[0], 180, "prepend suona", 1, 1)
pl = obj(px[0], 210, "prepend param suona", 1, 1)
wire(tg, 0, pg, 0); wire(pg, 0, gen, 0); wire(tg, 0, pl, 0); wire(pl, 0, js, 0)
px[0] += 130
control("Attacco ms", (400, 114), "attacco", init=0.659, expr="expr 10*pow(2000\\, $f1)")
control("Rilascio ms", (400, 142), "rilascio", init=0.75, expr="expr 10*pow(2000\\, $f1)")
control("Volume", (400, 170), "volume", init=0.5)
control("Larghezza", (400, 198), "larghezza", init=0.8, hint="solo il mix stereo d'ascolto")

comment("SCALA", [400, 244, 200, 20], 12.0, True)
bscl = ui("button", px[0], 60, 22, 22, 1, 1, ["bang"], [400, 266, 22, 22])
comment("Carica .scl", [426, 267, 90, 20], 12.0)
od = obj(px[0], 100, "opendialog", 1, 2, ["", "bang"])
pr = obj(px[0], 140, "prepend readscl", 1, 1)
wire(bscl, 0, od, 0); wire(od, 0, pr, 0); wire(pr, 0, js, 0)
px[0] += 130
rt = obj(700, 660, "route scala gradi", 2, 3)
wire(js, 1, rt, 0)
ps1 = obj(700, 690, "prepend set", 1, 1)
ps2 = obj(820, 690, "prepend set", 1, 1)
wire(rt, 0, ps1, 0); wire(rt, 1, ps2, 0)
mscala = msg(940, 690, "24-EDO", [520, 266, 230, 22], w=230)
mgradi = msg(940, 720, "gradi (cent):", [400, 294, 350, 22], w=350)
wire(ps1, 0, mscala, 0); wire(ps2, 0, mgradi, 0)
bcaso = ui("button", px[0], 60, 22, 22, 1, 1, ["bang"], [400, 326, 22, 22])
comment("Nuovo caso (nuove derive, fasi, timbri)", [426, 327, 300, 20], 12.0)
mcaso = msg(px[0], 100, "nuovocaso")
wire(bcaso, 0, mcaso, 0); wire(mcaso, 0, js, 0)
px[0] += 130

comment("REGISTRA", [400, 360, 200, 20], 12.0, True)
trec = ui("toggle", px[0], 60, 22, 22, 1, 1, ["int"], [400, 382, 22, 22])
comment("in registrazioni/: _voci.wav (8 canali), _mix.wav, _parametri.csv", [426, 383, 330, 32], 11.0)
sel = obj(px[0], 100, "sel 1 0", 1, 3)
tbb = obj(px[0], 130, "t b b", 1, 2, ["bang", "bang"])
dsp = msg(px[0] + 60, 160, "; dsp start")
dly = obj(px[0], 190, "delay 300", 2, 1, ["bang"])
r1 = msg(px[0], 220, "registra 1")
r0 = msg(px[0] + 90, 220, "registra 0")
wire(trec, 0, sel, 0); wire(sel, 0, tbb, 0); wire(tbb, 1, dsp, 0); wire(tbb, 0, dly, 0)
wire(dly, 0, r1, 0); wire(r1, 0, js, 0); wire(sel, 1, r0, 0); wire(r0, 0, js, 0)
comment("audio: accendi qui", [452, 438, 160, 18], 11.0)

# ---------------------------------------------------------------- salva
patcher = {
    "fileversion": 1,
    "appversion": {"major": 9, "minor": 0, "revision": 7, "architecture": "x64", "modernui": 1},
    "classnamespace": "box", "rect": [80.0, 80.0, 780.0, 520.0], "openinpresentation": 1,
    "default_fontsize": 12.0, "default_fontface": 0, "default_fontname": "Arial", "gridsize": [15.0, 15.0],
    "boxes": [{"box": b} for b in boxes.values()], "lines": lines,
    "dependency_cache": [], "autosave": 0,
}
out = os.path.join(HERE, "otto_archi.maxpat")
json.dump({"patcher": patcher}, open(out, "w"), indent=1, ensure_ascii=False)
os.makedirs(os.path.join(HERE, "registrazioni"), exist_ok=True)
print(out, len(boxes), "oggetti,", len(lines), "cavi")
