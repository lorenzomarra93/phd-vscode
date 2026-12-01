"""Genera otto_armonici.maxpat: gen~ di sintesi additiva (8 voci) -> gen~ d'uscita di Otto nastri (10 uscite),
interfaccia in Presentation Mode, uscite separate, registrazione a 8 canali + mix + registro dei parametri."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
LETTURA = open(os.path.join(HERE, "armonici_sintesi.genexpr")).read()
USCITA = open(os.path.join(HERE, "..", "otto_nastri", "nastri_uscita.genexpr")).read()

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
    return ui("comment", pres[0] + 1800, pres[1], pres[2], pres[3], 1, 0, [], pres, text=text,
              fontsize=size, fontface=1 if bold else 0)


def wire(s, so, d, di):
    assert so < boxes[s]["numoutlets"], (boxes[s].get("text", boxes[s]["maxclass"]), so)
    assert di < boxes[d]["numinlets"], (boxes[d].get("text", boxes[d]["maxclass"]), di)
    lines.append({"patchline": {"source": [s, so], "destination": [d, di]}})


def genbox(code, nin, nout, x, y):
    gb, gl = [], []
    k = 0
    for i in range(max(nin, 1)):
        k += 1
        gb.append({"box": {"id": f"obj-{k}", "maxclass": "newobj", "text": f"in {i + 1}", "numinlets": 0,
                           "numoutlets": 1, "outlettype": [""], "patching_rect": [20.0 + i * 40, 14.0, 34.0, 22.0]}})
    k += 1
    cb = f"obj-{k}"
    gb.append({"box": {"id": cb, "maxclass": "codebox", "code": code, "fontface": 0, "fontname": "<Monospaced>",
                       "fontsize": 12.0, "numinlets": nin, "numoutlets": nout, "outlettype": [""] * nout,
                       "patching_rect": [20.0, 50.0, 1000.0, 600.0]}})
    for i in range(nin):
        gl.append({"patchline": {"source": [f"obj-{i + 1}", 0], "destination": [cb, i]}})
    for o in range(nout):
        k += 1
        gb.append({"box": {"id": f"obj-{k}", "maxclass": "newobj", "text": f"out {o + 1}", "numinlets": 1,
                           "numoutlets": 0, "patching_rect": [20.0 + o * 60, 670.0, 44.0, 22.0]}})
        gl.append({"patchline": {"source": [cb, o], "destination": [f"obj-{k}", 0]}})
    gp = {"fileversion": 1, "appversion": {"major": 9, "minor": 0, "revision": 7, "architecture": "x64", "modernui": 1},
          "classnamespace": "dsp.gen", "rect": [100.0, 100.0, 1100.0, 740.0], "gridsize": [15.0, 15.0],
          "boxes": gb, "lines": gl}
    return add({"maxclass": "newobj", "text": "gen~", "numinlets": max(nin, 1), "numoutlets": nout,
                "outlettype": ["signal"] * nout, "patching_rect": [x, y, 900, 22], "patcher": gp})


# ---------------------------------------------------------------- catena audio
gpre = genbox(LETTURA, 0, 8, 40, 900)
gpost = genbox(USCITA, 24, 10, 40, 1100)
js = obj(1000, 800, "js otto_armonici.js", 1, 8)
wire(js, 0, gpre, 0)
wire(js, 6, gpost, 0)
for i in range(8):
    wire(gpre, i, gpost, i)

rbuf = obj(1000, 880, "route A B", 2, 3)
wire(js, 4, rbuf, 0)
rpit = obj(1400, 880, "route A B", 2, 3)
wire(js, 7, rpit, 0)
for k, L in enumerate("AB"):
    b = obj(1000 + k * 150, 920, f"buffer~ oa_{L}", 1, 2, ["float", "bang"])
    wire(rbuf, k, b, 0)
    mc = msg(1000 + k * 150, 960, f"caricato {L}")
    wire(b, 1, mc, 0)
    wire(mc, 0, js, 0)
    for j, suf in enumerate(("f0", "harm", "sf", "sm", "ld")):
        obj(1400 + k * 400, 1120 + 40 * j, f"buffer~ oa_{L}_{suf}", 1, 2, ["float", "bang"])
    # analisi in catena su un thread a parte (@blocking 0): Max non si blocca e lo script non viene richiamato
    # mentre e' ancora dentro analizza(); ogni oggetto manda bang quando ha scritto i suoi buffer~
    bp = obj(1400 + k * 400, 920, f"fluid.bufpitch~ @source oa_{L} @features oa_{L}_f0 @fftsettings 4096 256 4096 "
             f"@algorithm 2 @minfreq 40 @maxfreq 2000 @numchans 1 @blocking 0", 1, 1, ["bang"])
    bsf = obj(1400 + k * 400, 960, f"fluid.bufsinefeature~ @source oa_{L} @frequency oa_{L}_sf @magnitude oa_{L}_sm "
              f"@fftsettings 4096 2048 4096 @numpeaks 128 @order 1 @padding 0 @numchans 1 @blocking 0", 1, 1, ["bang"])
    bld = obj(1400 + k * 400, 1000, f"fluid.bufloudness~ @source oa_{L} @features oa_{L}_ld @windowsize 4096 "
              f"@hopsize 2048 @kweighting 0 @truepeak 0 @padding 0 @numchans 1 @blocking 0", 1, 1, ["bang"])
    for b_ in (bp, bsf, bld):
        boxes[b_]["patching_rect"][2] = 380
    wire(rpit, k, bp, 0)
    wire(bp, 0, bsf, 0)
    wire(bsf, 0, bld, 0)
    ma = msg(1400 + k * 400, 1040, f"altezze {L}")
    wire(bld, 0, ma, 0)
    wire(ma, 0, js, 0)

rec8 = obj(40, 1200, "sfrecord~ 8", 8, 1, ["signal"])
rec2 = obj(700, 1200, "sfrecord~ 2", 2, 1, ["signal"])
wire(js, 2, rec8, 0)
wire(js, 3, rec2, 0)
dac10 = obj(40, 1280, "dac~ 1 2 3 4 5 6 7 8 9 10", 10, 0, [])

# ---------------------------------------------------------------- interfaccia
PX = [40]
LX, RX = 16, 470
Y = {"L": 64, "R": 64}


def header(col, text):
    comment(text, [LX if col == "L" else RX, Y[col], 400, 20], 12.0, True)
    Y[col] += 24


def send(out, gens, name, x0):
    for g in gens:
        pg = obj(x0, 180 + 30 * gens.index(g), f"prepend {name}", 1, 1)
        wire(out, 0, pg, 0)
        wire(pg, 0, g, 0)
    pl = obj(x0, 250, f"prepend param {name}", 1, 1)
    wire(out, 0, pl, 0)
    wire(pl, 0, js, 0)


def control(col, label, gens=(), name=None, rng=1.0, lo=0.0, init=0.0, expr=None, hint=None, flonum_only=False,
            js_cmd=None):
    x0 = PX[0]
    PX[0] += 140
    lx = LX if col == "L" else RX
    ly = Y[col]
    comment(label, [lx, ly, 104, 20], 12.0)
    if flonum_only:
        out = ui("flonum", x0, 60, 70, 22, 1, 2, ["", "bang"], [lx + 108, ly, 80, 22], format=6)
        wire(obj(x0, 20, f"loadmess {init}", 1, 1), 0, out, 0)
    else:
        sl = ui("slider", x0, 60, 120, 18, 1, 1, [""], [lx + 108, ly + 1, 200, 18], floatoutput=1,
                size=float(rng), min=float(lo))
        wire(obj(x0, 20, f"loadmess {init}", 1, 1), 0, sl, 0)
        out = sl
        if expr:
            ex = obj(x0, 100, expr, 1, 1)
            wire(sl, 0, ex, 0)
            out = ex
        d = ui("flonum", x0, 140, 70, 22, 1, 2, ["", "bang"], [lx + 314, ly, 70, 22], format=6)
        wire(out, 0, d, 0)
    if name:
        send(out, list(gens), name, x0)
    if js_cmd:
        pj = obj(x0, 280, f"prepend {js_cmd}", 1, 1)
        wire(out, 0, pj, 0)
        wire(pj, 0, js, 0)
    Y[col] += 28
    if hint:
        comment(hint, [lx + 108, ly + 23, 280, 15], 9.5)
        Y[col] += 12
    return out


def toggle(col, label, gens, name, init=0, hint=None, x_off=108):
    x0 = PX[0]
    PX[0] += 140
    lx = LX if col == "L" else RX
    comment(label, [lx, Y[col], 104, 20], 12.0)
    tg = ui("toggle", x0, 60, 22, 22, 1, 1, ["int"], [lx + x_off, Y[col], 22, 22])
    if init:
        wire(obj(x0, 20, f"loadmess {init}", 1, 1), 0, tg, 0)
    send(tg, list(gens), name, x0)
    if hint:
        comment(hint, [lx + x_off + 28, Y[col] + 3, 260, 15], 9.5)
    Y[col] += 28
    return tg


comment("Otto armonici", [16, 8, 300, 28], 20.0, True)
comment("8 voci additive dagli armonici di due campioni · lo spettro segue il file lentamente · nessun grano"
        " · una uscita per voce", [16, 36, 860, 20], 12.0)

header("L", "TIMBRO")
control("L", "Morph", (), "morph", init=0.0, hint="dalle ampiezze degli armonici di A a quelle di B")
control("L", "Spread", (gpre, gpost), "spread", init=0.25, hint="ogni voce: morph, punto di lettura e brillantezza un po' diversi")
control("L", "Brillantezza", (gpost,), "bright", init=1.0, hint="1 = aperto")
control("L", "Saturazione", (gpost,), "satur", init=0.2)
control("L", "Armonici", (gpre,), "nharm", rng=31.0, lo=1.0, init=32.0, hint="quanti armonici suonano (1-32)")
control("L", "Aria", (gpre,), "aria", init=0.3, hint="rumore sul periodo, dosato su quello misurato nel campione")
Y["L"] += 6
header("L", "FILE")
control("L", "Posizione", (gpre,), "pos", init=0.5, hint="punto del file da cui prendere gli armonici")
control("L", "Scorrimento", (gpre,), "scan", rng=2.0, lo=-1.0, init=0.05, hint="lo spettro segue il file (1 = un file in 10 s)")
toggle("L", "Freeze", (gpre,), "freeze", hint="ferma il punto di lettura")
control("L", "Lentezza", (gpre,), "lent", init=0.583, expr="expr 0.02*pow(250\\, $f1)", hint="quanto lentamente cambiano gli armonici (0,02-5 s)")
Y["L"] += 6
header("L", "ALTEZZA")
fond = control("L", "Fondamentale Hz", (gpre,), "freq", init=261.626, flonum_only=True)
comment("al caricamento di A prende la sua nota", [LX + 194, Y["L"] - 26, 220, 18], 9.5)
control("L", "Slop", (gpre,), "slop", init=0.0, hint="0 unisono · deriva casuale · 1 gradi della scala")
control("L", "Ambito (ottave)", (), None, rng=4.0, init=2.0, js_cmd="ambito", hint="quanto si aprono le voci sulla scala")
control("L", "Vibrato", (gpre,), "vib", init=0.0)
control("L", "Vita", (gpre, gpost), "life", init=0.3, hint="ogni armonico respira: ampiezza e intonazione")
control("L", "Wow", (gpre,), "wow", init=0.1)
control("L", "Flutter", (gpre,), "flutter", init=0.05)

# campioni
header("R", "CAMPIONI (nota rilevata, Hz: correggibile)")
rui = obj(1500, 800, "route scala gradi nome rad fond", 2, 6)
wire(js, 1, rui, 0)
rnome = obj(1500, 840, "route A B", 2, 3)
rrad = obj(1650, 840, "route A B", 2, 3)
wire(rui, 2, rnome, 0)
wire(rui, 3, rrad, 0)
wire(rui, 4, fond, 0)
for k, L in enumerate("AB"):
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
    PX[0] += 140
    Y["R"] += 28
comment("Carica: il pulsante accanto alla lettera. Si legge il canale 1 del file.", [RX, Y["R"], 410, 16], 9.5)
Y["R"] += 24

header("R", "SUONO")
toggle("R", "Suona", (gpost,), "suona")
comment("Strike", [RX, Y["R"], 100, 20], 12.0)
bs = ui("button", PX[0], 60, 22, 22, 1, 1, ["bang"], [RX + 108, Y["R"], 22, 22])
ms = msg(PX[0], 100, "strike")
wire(bs, 0, ms, 0); wire(ms, 0, js, 0)
comment("riparte dal punto di lettura con un attacco", [RX + 136, Y["R"] + 3, 260, 15], 9.5)
PX[0] += 140
Y["R"] += 28
control("R", "Attacco ms", (gpost,), "attacco", init=0.6, expr="expr 10*pow(2000\\, $f1)")
control("R", "Rilascio ms", (gpost,), "rilascio", init=0.71, expr="expr 10*pow(2000\\, $f1)")
control("R", "Volume", (gpost,), "volume", init=0.7)
control("R", "Larghezza", (gpost,), "larghezza", init=0.8, hint="solo il mix stereo d'ascolto")
Y["R"] += 4

header("R", "SCALA")
y = Y["R"]
bscl = ui("button", PX[0], 60, 22, 22, 1, 1, ["bang"], [RX, y, 22, 22])
comment("Carica .scl", [RX + 26, y + 1, 90, 20], 12.0)
od = obj(PX[0], 100, "opendialog", 1, 2, ["", "bang"])
pr = obj(PX[0], 140, "prepend readscl", 1, 1)
wire(bscl, 0, od, 0); wire(od, 0, pr, 0); wire(pr, 0, js, 0)
PX[0] += 140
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
comment("Nuovo caso (nuove derive, scarti di morph, posizione e brillantezza)", [RX + 26, Y["R"] + 1, 400, 20], 12.0)
mcaso = msg(PX[0], 100, "nuovocaso")
wire(bcaso, 0, mcaso, 0); wire(mcaso, 0, js, 0)
PX[0] += 140
Y["R"] += 34

header("R", "REGISTRA E USCITE")
trec = ui("toggle", PX[0], 60, 22, 22, 1, 1, ["int"], [RX, Y["R"], 22, 22])
comment("Registra in registrazioni/: _voci.wav (8 canali), _mix.wav, _parametri.csv", [RX + 26, Y["R"], 400, 32], 11.0)
sel = obj(PX[0], 100, "sel 1 0", 1, 3)
tbb = obj(PX[0], 130, "t b b", 1, 2, ["bang", "bang"])
dsp = msg(PX[0] + 60, 160, "; dsp start")
dly = obj(PX[0], 190, "delay 300", 2, 1, ["bang"])
r1 = msg(PX[0], 220, "registra 1")
r0 = msg(PX[0] + 90, 220, "registra 0")
wire(trec, 0, sel, 0); wire(sel, 0, tbb, 0); wire(tbb, 1, dsp, 0); wire(tbb, 0, dly, 0)
wire(dly, 0, r1, 0); wire(r1, 0, js, 0); wire(sel, 1, r0, 0); wire(r0, 0, js, 0)
PX[0] += 140
Y["R"] += 36
tsep = ui("toggle", PX[0], 60, 22, 22, 1, 1, ["int"], [RX, Y["R"], 22, 22])
comment("Uscite separate (BlackHole): voci sui canali 1–8, mix su 9–10", [RX + 26, Y["R"] + 1, 400, 20], 11.0)
nsep = obj(PX[0], 100, "!- 1", 2, 1, ["int"])
psep = obj(PX[0], 130, "prepend param uscite_separate", 1, 1)
wire(tsep, 0, nsep, 0); wire(tsep, 0, psep, 0); wire(psep, 0, js, 0)
PX[0] += 140
Y["R"] += 30
dac = ui("ezdac~", 700, 1260, 45, 45, 2, 0, [], [RX, Y["R"], 45, 45])
comment("audio: accendi qui", [RX + 52, Y["R"] + 14, 160, 18], 11.0)
lbc = obj(1400, 1200, "loadbang", 1, 1, ["bang"])
met = obj(1400, 1230, "metro 500", 2, 1, ["bang"])
ads = obj(1400, 1260, "adstatus cpu", 2, 2, ["", ""])
cpu = ui("flonum", 1400, 1290, 60, 22, 1, 2, ["", "bang"], [RX + 230, Y["R"] + 12, 60, 22], format=6)
wire(lbc, 0, met, 0); wire(met, 0, ads, 0); wire(ads, 0, cpu, 0)
comment("CPU %", [RX + 294, Y["R"] + 14, 60, 18], 11.0)
Y["R"] += 52

ym = Y["L"] + 10
for i in range(8):
    wire(gpost, i, rec8, i)
    m = ui("meter~", 40 + i * 30, 1160, 14, 50, 1, 1, ["float"], [LX + i * 24, ym, 14, 60])
    wire(gpost, i, m, 0)
    comment(str(i + 1), [LX - 2 + i * 24, ym + 60, 20, 18], 10.0)
    gv = obj(40 + i * 60, 1240, "*~ 0", 2, 1, ["signal"])
    wire(gpost, i, gv, 0); wire(tsep, 0, gv, 1); wire(gv, 0, dac10, i)
comment("voci (uscite 1–8)", [LX + 200, ym + 40, 140, 18], 11.0)
for c in range(2):
    cl = obj(700 + c * 120, 1140, "clip~ -1 1", 3, 1, ["signal"])
    wire(gpost, 8 + c, cl, 0)
    sp = obj(700 + c * 120, 1170, "*~ 1", 2, 1, ["signal"])
    wire(cl, 0, sp, 0); wire(nsep, 0, sp, 1); wire(sp, 0, dac, c)
    bh = obj(700 + c * 120, 1200, "*~ 0", 2, 1, ["signal"])
    wire(cl, 0, bh, 0); wire(tsep, 0, bh, 1); wire(bh, 0, dac10, 8 + c)
    wire(cl, 0, rec2, c)
H = int(max(ym + 84, Y["R"]) + 16)

patcher = {
    "fileversion": 1,
    "appversion": {"major": 9, "minor": 0, "revision": 7, "architecture": "x64", "modernui": 1},
    "classnamespace": "box", "rect": [60.0, 40.0, 900.0, float(H)], "openinpresentation": 1,
    "default_fontsize": 12.0, "default_fontface": 0, "default_fontname": "Arial", "gridsize": [15.0, 15.0],
    "boxes": [{"box": b} for b in boxes.values()], "lines": lines, "dependency_cache": [], "autosave": 0,
}
out = os.path.join(HERE, "otto_armonici.maxpat")
json.dump({"patcher": patcher}, open(out, "w"), indent=1, ensure_ascii=False)
os.makedirs(os.path.join(HERE, "registrazioni"), exist_ok=True)
print(out, len(boxes), "oggetti,", len(lines), "cavi; finestra 900 x", H)
