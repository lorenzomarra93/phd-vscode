"""Genera otto_grani.maxpat: 8 voci granulari da 4 campioni (gen~ con otto_grani.genexpr incorporato),
interfaccia in Presentation Mode, uscite separate, registrazione a 8 canali + mix + registro dei parametri."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = open(os.path.join(HERE, "otto_grani.genexpr")).read()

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
    return ui("comment", pres[0] + 1600, pres[1], pres[2], pres[3], 1, 0, [], pres, text=text,
              fontsize=size, fontface=1 if bold else 0)


def wire(s, so, d, di):
    assert so < boxes[s]["numoutlets"], (boxes[s].get("text", boxes[s]["maxclass"]), so)
    assert di < boxes[d]["numinlets"], (boxes[d].get("text", boxes[d]["maxclass"]), di)
    lines.append({"patchline": {"source": [s, so], "destination": [d, di]}})


# ---------------------------------------------------------------- gen~ con il codice incorporato
gb = [{"box": {"id": "obj-1", "maxclass": "newobj", "text": "in 1", "numinlets": 0, "numoutlets": 1,
               "outlettype": [""], "patching_rect": [20.0, 14.0, 28.0, 22.0]}},
      {"box": {"id": "obj-2", "maxclass": "codebox", "code": CODE, "fontface": 0, "fontname": "<Monospaced>",
               "fontsize": 12.0, "numinlets": 0, "numoutlets": 10, "outlettype": [""] * 10,
               "patching_rect": [20.0, 44.0, 900.0, 600.0]}}]
gl = []
for k in range(10):
    gb.append({"box": {"id": f"obj-{3 + k}", "maxclass": "newobj", "text": f"out {k + 1}", "numinlets": 1,
                       "numoutlets": 0, "patching_rect": [20.0 + k * 90, 660.0, 40.0, 22.0]}})
    gl.append({"patchline": {"source": ["obj-2", k], "destination": [f"obj-{3 + k}", 0]}})
genpatcher = {"fileversion": 1, "appversion": {"major": 9, "minor": 0, "revision": 7, "architecture": "x64",
                                               "modernui": 1},
              "classnamespace": "dsp.gen", "rect": [100.0, 100.0, 960.0, 720.0], "gridsize": [15.0, 15.0],
              "boxes": gb, "lines": gl}
gen = add({"maxclass": "newobj", "text": "gen~", "numinlets": 1, "numoutlets": 10,
           "outlettype": ["signal"] * 10, "patching_rect": [40, 900, 600, 22], "patcher": genpatcher})
js = obj(900, 800, "js otto_grani.js", 1, 5)
wire(js, 0, gen, 0)

# ---------------------------------------------------------------- campioni (buffer~)
rbuf = obj(900, 840, "route A B C D", 2, 5)
wire(js, 4, rbuf, 0)
bufs = {}
for k, L in enumerate("ABCD"):
    b = obj(900 + k * 150, 880, f"buffer~ og_{L}", 1, 2, ["float", "bang"])
    wire(rbuf, k, b, 0)
    mc = msg(900 + k * 150, 920, f"caricato {L}")
    wire(b, 1, mc, 0)
    wire(mc, 0, js, 0)
    bufs[L] = b

# ---------------------------------------------------------------- uscite, meter, registrazione
rec8 = obj(40, 1000, "sfrecord~ 8", 8, 1, ["signal"])
rec2 = obj(700, 1000, "sfrecord~ 2", 2, 1, ["signal"])
wire(js, 2, rec8, 0)
wire(js, 3, rec2, 0)
dac10 = obj(40, 1080, "dac~ 1 2 3 4 5 6 7 8 9 10", 10, 0, [])

# ---------------------------------------------------------------- interfaccia: due colonne con un cursore
PX = [40]
LX, RX = 16, 470
Y = {"L": 64, "R": 64}


def header(col, text):
    x = LX if col == "L" else RX
    comment(text, [x, Y[col], 260, 20], 12.0, True)
    Y[col] += 24


def control(col, label, gen_name=None, js_name=None, rng=1.0, lo=0.0, init=0.0, expr=None, hint=None,
            flonum_only=False):
    x0 = PX[0]
    PX[0] += 130
    lx = LX if col == "L" else RX
    ly = Y[col]
    comment(label, [lx, ly, 104, 20], 12.0)
    if flonum_only:
        src = ui("flonum", x0, 60, 70, 22, 1, 2, ["", "bang"], [lx + 108, ly, 80, 22], format=6)
        wire(obj(x0, 20, f"loadmess {init}", 1, 1), 0, src, 0)
        out = src
    else:
        sl = ui("slider", x0, 60, 120, 18, 1, 1, [""], [lx + 108, ly + 1, 200, 18], floatoutput=1,
                size=float(rng), min=float(lo))
        wire(obj(x0, 20, f"loadmess {init}", 1, 1), 0, sl, 0)
        out = sl
        if expr:
            ex = obj(x0, 100, expr, 1, 1)
            wire(sl, 0, ex, 0)
            out = ex
        disp = ui("flonum", x0, 140, 70, 22, 1, 2, ["", "bang"], [lx + 314, ly, 70, 22], format=6)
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
    Y[col] += 28
    if hint:
        comment(hint, [lx + 108, ly + 23, 280, 15], 9.5)
        Y[col] += 12
    return out


comment("Otto grani", [16, 8, 300, 28], 20.0, True)
comment("8 voci granulari da 4 campioni · Morph fra i campioni · Slop verso la scala · una uscita per voce (studio ICST)",
        [16, 36, 760, 20], 12.0)

header("L", "TIMBRO")
control("L", "Morph", "morph", init=0.0, hint="A · B · C · D (i campioni caricati, in ordine)")
control("L", "Spread", "spread", init=0.25, hint="ogni voce: campione, punto di lettura e brillantezza un po' diversi")
control("L", "Brillantezza", "bright", init=1.0, hint="1 = aperto")
Y["L"] += 6
header("L", "GRANI")
control("L", "Posizione", "pos", init=0.5, hint="punto di lettura nel file (0 inizio, 1 fine)")
control("L", "Scorrimento", "scan", rng=2.0, lo=-1.0, init=0.0, hint="la posizione avanza da sola (1 = un file in 10 s)")
control("L", "Dispersione ms", "disp", init=0.158, expr="expr 2000*pow($f1\\, 2)", hint="oscillazione casuale della posizione")
control("L", "Grano ms", "grano", init=0.54, expr="expr 10*pow(100\\, $f1)")
control("L", "Densità", "dens", rng=5.0, lo=1.0, init=3.0, hint="grani sovrapposti per voce (1-6)")
control("L", "Irregolarità", "irr", init=0.3)
Y["L"] += 6
header("L", "ALTEZZA")
fond = control("L", "Fondamentale Hz", "freq", init=261.626, flonum_only=True)
comment("al caricamento di A prende la sua nota", [LX + 194, Y["L"] - 26, 220, 18], 9.5)
control("L", "Slop", "slop", init=0.0, hint="0 unisono · deriva casuale · 1 gradi della scala")
control("L", "Ambito (ottave)", js_name="ambito", rng=4.0, init=2.0, hint="quanto si aprono le voci sulla scala")
control("L", "Vibrato", "vib", init=0.2)
control("L", "Vita", "life", init=0.3)

# campioni
header("R", "CAMPIONI (nota rilevata, Hz: correggibile)")
rui = obj(1500, 800, "route scala gradi nome rad fond", 2, 6)
wire(js, 1, rui, 0)
rnome = obj(1500, 840, "route A B C D", 2, 5)
rrad = obj(1650, 840, "route A B C D", 2, 5)
wire(rui, 2, rnome, 0)
wire(rui, 3, rrad, 0)
wire(rui, 4, fond, 0)
for k, L in enumerate("ABCD"):
    y = Y["R"]
    comment(L, [RX, y + 2, 14, 20], 12.0, True)
    bt = ui("button", PX[0], 60, 22, 22, 1, 1, ["bang"], [RX + 18, y, 22, 22])
    od = obj(PX[0], 100, "opendialog sound", 1, 2, ["", "bang"])
    pc = obj(PX[0], 140, f"prepend carica {L}", 1, 1)
    wire(bt, 0, od, 0); wire(od, 0, pc, 0); wire(pc, 0, js, 0)
    nm = msg(PX[0], 300, "carica un file", [RX + 44, y, 282, 22], w=282)
    ps = obj(PX[0], 270, "prepend set", 1, 1)
    wire(rnome, k, ps, 0); wire(ps, 0, nm, 0)
    fl = ui("flonum", PX[0], 330, 70, 22, 1, 2, ["", "bang"], [RX + 332, y, 74, 22], format=6)
    ps2 = obj(PX[0] + 80, 270, "prepend set", 1, 1)
    wire(rrad, k, ps2, 0); wire(ps2, 0, fl, 0)
    pr = obj(PX[0], 360, f"prepend radice {L}", 1, 1)
    wire(fl, 0, pr, 0); wire(pr, 0, js, 0)
    PX[0] += 130
    Y["R"] += 28
comment("Carica: il pulsante accanto alla lettera. Si legge il canale 1 del file.", [RX, Y["R"], 410, 16], 9.5)
Y["R"] += 24

header("R", "SUONO")
comment("Suona", [RX, Y["R"], 100, 20], 12.0)
tg = ui("toggle", PX[0], 60, 22, 22, 1, 1, ["int"], [RX + 108, Y["R"], 22, 22])
pg = obj(PX[0], 180, "prepend suona", 1, 1)
pl = obj(PX[0], 210, "prepend param suona", 1, 1)
wire(tg, 0, pg, 0); wire(pg, 0, gen, 0); wire(tg, 0, pl, 0); wire(pl, 0, js, 0)
PX[0] += 130
Y["R"] += 28
control("R", "Attacco ms", "attacco", init=0.6, expr="expr 10*pow(2000\\, $f1)")
control("R", "Rilascio ms", "rilascio", init=0.71, expr="expr 10*pow(2000\\, $f1)")
control("R", "Volume", "volume", init=0.6)
control("R", "Larghezza", "larghezza", init=0.8, hint="solo il mix stereo d'ascolto")
Y["R"] += 6

header("R", "SCALA")
y = Y["R"]
bscl = ui("button", PX[0], 60, 22, 22, 1, 1, ["bang"], [RX, y, 22, 22])
comment("Carica .scl", [RX + 26, y + 1, 90, 20], 12.0)
od = obj(PX[0], 100, "opendialog", 1, 2, ["", "bang"])
pr = obj(PX[0], 140, "prepend readscl", 1, 1)
wire(bscl, 0, od, 0); wire(od, 0, pr, 0); wire(pr, 0, js, 0)
PX[0] += 130
ps1 = obj(1500, 880, "prepend set", 1, 1)
ps2 = obj(1620, 880, "prepend set", 1, 1)
wire(rui, 0, ps1, 0); wire(rui, 1, ps2, 0)
mscala = msg(1500, 920, "24-EDO", [RX + 120, y, 286, 22], w=286)
wire(ps1, 0, mscala, 0)
Y["R"] += 28
mgradi = msg(1620, 950, "gradi (cent):", [RX, Y["R"], 406, 22], w=406)
wire(ps2, 0, mgradi, 0)
Y["R"] += 30
bcaso = ui("button", PX[0], 60, 22, 22, 1, 1, ["bang"], [RX, Y["R"], 22, 22])
comment("Nuovo caso (nuove derive, scarti di timbro, posizione e attacco)", [RX + 26, Y["R"] + 1, 390, 20], 12.0)
mcaso = msg(PX[0], 100, "nuovocaso")
wire(bcaso, 0, mcaso, 0); wire(mcaso, 0, js, 0)
PX[0] += 130
Y["R"] += 34

header("R", "REGISTRA E USCITE")
trec = ui("toggle", PX[0], 60, 22, 22, 1, 1, ["int"], [RX, Y["R"], 22, 22])
comment("Registra in registrazioni/: _voci.wav (8 canali), _mix.wav, _parametri.csv", [RX + 26, Y["R"], 390, 32], 11.0)
sel = obj(PX[0], 100, "sel 1 0", 1, 3)
tbb = obj(PX[0], 130, "t b b", 1, 2, ["bang", "bang"])
dsp = msg(PX[0] + 60, 160, "; dsp start")
dly = obj(PX[0], 190, "delay 300", 2, 1, ["bang"])
r1 = msg(PX[0], 220, "registra 1")
r0 = msg(PX[0] + 90, 220, "registra 0")
wire(trec, 0, sel, 0); wire(sel, 0, tbb, 0); wire(tbb, 1, dsp, 0); wire(tbb, 0, dly, 0)
wire(dly, 0, r1, 0); wire(r1, 0, js, 0); wire(sel, 1, r0, 0); wire(r0, 0, js, 0)
PX[0] += 130
Y["R"] += 36
tsep = ui("toggle", PX[0], 60, 22, 22, 1, 1, ["int"], [RX, Y["R"], 22, 22])
comment("Uscite separate (BlackHole): voci sui canali 1–8, mix su 9–10", [RX + 26, Y["R"] + 1, 390, 20], 11.0)
nsep = obj(PX[0], 100, "!- 1", 2, 1, ["int"])
psep = obj(PX[0], 130, "prepend param uscite_separate", 1, 1)
wire(tsep, 0, nsep, 0); wire(tsep, 0, psep, 0); wire(psep, 0, js, 0)
PX[0] += 130
Y["R"] += 30
dac = ui("ezdac~", 700, 1060, 45, 45, 2, 0, [], [RX, Y["R"], 45, 45])
comment("audio: accendi qui", [RX + 52, Y["R"] + 14, 160, 18], 11.0)
Y["R"] += 52

# meter delle voci, sotto la colonna sinistra
ym = Y["L"] + 10
for i in range(8):
    wire(gen, i, rec8, i)
    m = ui("meter~", 40 + i * 30, 960, 14, 50, 1, 1, ["float"], [LX + i * 24, ym, 14, 60])
    wire(gen, i, m, 0)
    comment(str(i + 1), [LX - 2 + i * 24, ym + 60, 20, 18], 10.0)
    gv = obj(40 + i * 60, 1040, "*~ 0", 2, 1, ["signal"])
    wire(gen, i, gv, 0); wire(tsep, 0, gv, 1); wire(gv, 0, dac10, i)
comment("voci (uscite 1–8)", [LX + 200, ym + 40, 140, 18], 11.0)
for c in range(2):
    cl = obj(700 + c * 120, 940, "clip~ -1 1", 3, 1, ["signal"])
    wire(gen, 8 + c, cl, 0)
    sp = obj(700 + c * 120, 970, "*~ 1", 2, 1, ["signal"])
    wire(cl, 0, sp, 0); wire(nsep, 0, sp, 1); wire(sp, 0, dac, c)
    bh = obj(700 + c * 120, 1000, "*~ 0", 2, 1, ["signal"])
    wire(cl, 0, bh, 0); wire(tsep, 0, bh, 1); wire(bh, 0, dac10, 8 + c)
    wire(cl, 0, rec2, c)
H = int(max(ym + 84, Y["R"]) + 16)

# ---------------------------------------------------------------- salva
patcher = {
    "fileversion": 1,
    "appversion": {"major": 9, "minor": 0, "revision": 7, "architecture": "x64", "modernui": 1},
    "classnamespace": "box", "rect": [60.0, 60.0, 900.0, float(H)], "openinpresentation": 1,
    "default_fontsize": 12.0, "default_fontface": 0, "default_fontname": "Arial", "gridsize": [15.0, 15.0],
    "boxes": [{"box": b} for b in boxes.values()], "lines": lines, "dependency_cache": [], "autosave": 0,
}
out = os.path.join(HERE, "otto_grani.maxpat")
json.dump({"patcher": patcher}, open(out, "w"), indent=1, ensure_ascii=False)
os.makedirs(os.path.join(HERE, "registrazioni"), exist_ok=True)
print(out, len(boxes), "oggetti,", len(lines), "cavi; finestra 900 x", H)
