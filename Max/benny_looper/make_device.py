"""Costruisce "Benny Varispeed Looper.amxd": effetto audio stereo Max for Live con il looper di Benny in gen~."""
import json, os, copy

HERE = os.path.dirname(os.path.abspath(__file__))
BENNY = os.path.expanduser("~/Documents/benny-main/audio_blocks/fx.varispeed.looper.gendsp")
CODE = open(os.path.join(HERE, "looper.genexpr")).read()
BUF_SECONDS = 32

boxes, lines, n, params = {}, [], [0], {}


def add(box):
    n[0] += 1
    box["id"] = f"obj-{n[0]}"
    boxes[box["id"]] = box
    return box["id"]


def obj(x, y, text, ins, outs, types=None):
    return add({"maxclass": "newobj", "text": text, "numinlets": ins, "numoutlets": outs,
                "outlettype": types if types is not None else [""] * outs,
                "patching_rect": [x, y, 9 * len(text) + 26, 22]})


def msg(x, y, text):
    return add({"maxclass": "message", "text": text, "numinlets": 2, "numoutlets": 1, "outlettype": [""],
                "patching_rect": [x, y, 9 * len(text) + 20, 22]})


def wire(s, so, d, di):
    lines.append({"patchline": {"source": [s, so], "destination": [d, di]}})


def vo(longname, short, mn, mx, init, ptype=0, unit=1, enum=None, expo=1.0):
    v = {"parameter_longname": longname, "parameter_shortname": short, "parameter_type": ptype,
         "parameter_mmin": float(mn), "parameter_mmax": float(mx), "parameter_initial": [float(init)],
         "parameter_initial_enable": 1, "parameter_unitstyle": unit, "parameter_exponent": expo,
         "parameter_modmode": 0, "parameter_linknames": 0, "parameter_speedlim": 1.0}
    if enum:
        v["parameter_enum"] = enum
    return v


def dial(x, y, pres, longname, short, mn, mx, init, ptype=0, unit=1, expo=1.0):
    bid = add({"maxclass": "live.dial", "varname": longname, "numinlets": 1, "numoutlets": 2,
               "outlettype": ["", "float"], "patching_rect": [x, y, pres[2], pres[3]], "presentation": 1,
               "presentation_rect": pres, "parameter_enable": 1,
               "saved_attribute_attributes": {"valueof": vo(longname, short, mn, mx, init, ptype, unit, None, expo)}})
    params[bid] = [longname, short, 0]
    return bid


def textbtn(x, y, pres, longname, text, toggle=False, init=0):
    bid = add({"maxclass": "live.text", "varname": longname, "text": text, "texton": text,
               "mode": 1 if toggle else 0, "numinlets": 1, "numoutlets": 2, "outlettype": ["", ""],
               "patching_rect": [x, y, pres[2], pres[3]], "presentation": 1, "presentation_rect": pres,
               "parameter_enable": 1,
               "saved_attribute_attributes": {"valueof": vo(longname, longname, 0, 1, init, 2, 9, ["off", "on"])}})
    params[bid] = [longname, longname, 0]
    return bid


def label(text, pres, size=9.5):
    return add({"maxclass": "live.comment", "text": text, "numinlets": 1, "numoutlets": 0,
                "patching_rect": [pres[0] + 1000, pres[1], pres[2], pres[3]],
                "presentation": 1, "presentation_rect": pres, "fontsize": size})


# ---------------------------------------------------------------- buffer e due motori (L, R)
buf = obj(40, 20, f"buffer~ vsl.looper.buf {BUF_SECONDS * 1000} 2", 1, 2, ["float", "bang"])
gp = copy.deepcopy(json.load(open(BENNY))["patcher"])
for bx in gp["boxes"]:
    if bx["box"].get("maxclass") == "codebox":
        bx["box"]["code"] = CODE
gens = []
for ch in (0, 1):
    g = add({"maxclass": "newobj", "text": "gen~", "numinlets": 2, "numoutlets": 2,
             "outlettype": ["signal", "signal"], "patching_rect": [40 + ch * 220, 420, 120, 22],
             "patcher": copy.deepcopy(gp)})
    gens.append(g)
lm = obj(260, 380, "loadmess channel_p 1", 1, 1)
wire(lm, 0, gens[1], 0)

pin = obj(40, 340, "plugin~ 1 2", 2, 2, ["signal", "signal"])
pout = obj(40, 600, "plugout~ 1 2", 2, 2, ["signal", "signal"])
wire(pin, 0, gens[0], 0); wire(pin, 1, gens[1], 0)

# dry / wet
for ch in (0, 1):
    dg = obj(40 + ch * 220, 480, "*~", 2, 1, ["signal"])
    wg = obj(120 + ch * 220, 480, "*~", 2, 1, ["signal"])
    wire(pin, ch, dg, 0); wire(gens[ch], 0, wg, 0)
    wire(dg, 0, pout, ch); wire(wg, 0, pout, ch)
    gens.append((dg, wg))
dry_line = obj(480, 520, "line~", 2, 2, ["signal", "bang"])
wet_line = obj(560, 520, "line~", 2, 2, ["signal", "bang"])
for ch in (0, 1):
    dg, wg = gens[2 + ch]
    wire(dry_line, 0, dg, 1); wire(wet_line, 0, wg, 1)

# posizione
snap = obj(40, 520, "snapshot~ 40", 2, 1, ["float"])
wire(gens[0], 1, snap, 0)
pos = add({"maxclass": "slider", "orientation": 1, "size": 1.0, "floatoutput": 1, "numinlets": 1, "numoutlets": 1,
           "outlettype": [""], "patching_rect": [40, 560, 240, 16], "presentation": 1,
           "presentation_rect": [8, 150, 300, 10], "ignoreclick": 1})
wire(snap, 0, pos, 0)


def to_gens(src, prefix, x, y):
    p = obj(x, y, f"prepend {prefix}", 1, 1)
    wire(src, 0, p, 0)
    for g in gens[:2]:
        wire(p, 0, g, 0)
    return p


# ---------------------------------------------------------------- controlli
label("Benny varispeed looper (James Holden) · ispirato a softcut · Hippocratic License 3.0", [320, 140, 260, 26], 8.5)

d_rate = dial(500, 40, [8, 8, 44, 48], "Rate", "rate", -4, 4, 1, 0, 1)
d_start = dial(560, 40, [60, 8, 44, 48], "Loop Start", "start", 0, 100, 0, 0, 5)
d_end = dial(620, 40, [112, 8, 44, 48], "Loop End", "end", 0, 100, 25, 0, 5)
d_rec = dial(680, 40, [164, 8, 44, 48], "Record", "record", 0, 1, 1, 0, 1)
d_pres = dial(740, 40, [216, 8, 44, 48], "Preserve", "preserve", 0, 1, 0, 0, 1)
d_xf = dial(800, 40, [268, 8, 44, 48], "Crossfade", "xfade", 1, 100, 10, 0, 2, 2.0)
d_dry = dial(860, 40, [320, 8, 44, 48], "Dry", "dry", 0, 1, 1, 0, 1)
d_wet = dial(920, 40, [372, 8, 44, 48], "Wet", "wet", 0, 1, 1, 0, 1)

to_gens(d_rate, "rate_p", 500, 120)
to_gens(d_rec, "rec_p", 680, 120)
to_gens(d_pres, "pres_p", 740, 150)
to_gens(d_xf, "xf_ms", 800, 120)
for d, prefix, x in ((d_start, "start_p", 560), (d_end, "end_p", 620)):
    sc = obj(x, 150, "/ 100.", 2, 1, ["float"])
    wire(d, 0, sc, 0)
    to_gens(sc, prefix, x, 180)
for d, line in ((d_dry, dry_line), (d_wet, wet_line)):
    m = msg(860 if d == d_dry else 920, 480, "$1 20")
    wire(d, 0, m, 0); wire(m, 0, line, 0)

t_loop = textbtn(500, 230, [8, 66, 52, 18], "Loop", "loop", True, 1)
t_frz = textbtn(560, 230, [64, 66, 60, 18], "Freeze", "freeze", True, 0)
to_gens(t_loop, "loop_on", 500, 270)
to_gens(t_frz, "freeze", 560, 300)

# pulsanti: play dall'inizio, stop, metà, doppio, inverso, svuota buffer
b_play = textbtn(640, 230, [128, 66, 44, 18], "Play", "play")
b_stop = textbtn(700, 230, [176, 66, 44, 18], "Stop", "stop")
for b, prefix, x in ((b_play, "tr", 640), (b_stop, "stp", 700)):
    sel = obj(x, 270, "sel 1", 2, 2, ["bang", ""])
    cnt = obj(x, 300, "counter", 5, 4, ["int", "", "", "int"])
    wire(b, 0, sel, 0); wire(sel, 0, cnt, 0)
    to_gens(cnt, prefix, x, 330)

for k, (name, expr) in enumerate((("Half", "* 0.5"), ("Double", "* 2."), ("Reverse", "* -1."))):
    b = textbtn(760 + k * 60, 230, [224 + k * 48, 66, 44, 18], name, {"Half": "½", "Double": "×2", "Reverse": "rev"}[name])
    sel = obj(760 + k * 60, 270, "sel 1", 2, 2, ["bang", ""])
    store = obj(760 + k * 60, 330, "f 1.", 2, 1, ["float"])      # ultimo valore di Rate, uno per pulsante
    op = obj(760 + k * 60, 360, expr, 2, 1, ["float"])
    cl = obj(760 + k * 60, 390, "clip -4. 4.", 3, 1, ["float"])
    wire(d_rate, 0, store, 1)
    wire(b, 0, sel, 0); wire(sel, 0, store, 0); wire(store, 0, op, 0)
    wire(op, 0, cl, 0); wire(cl, 0, d_rate, 0)
b_clear = textbtn(940, 230, [372, 66, 44, 18], "Clear", "clear")
selc = obj(940, 270, "sel 1", 2, 2, ["bang", ""])
mclr = msg(940, 300, "clear")
wire(b_clear, 0, selc, 0); wire(selc, 0, mclr, 0); wire(mclr, 0, buf, 0)

label(f"buffer {BUF_SECONDS} s · start/end in % del buffer · rec 1 + preserve 0 = registra (delay lungo quanto il loop) · "
      "freeze = suona il loop fermo · preserve 0.5-0.9 = sovraincisione che sfuma", [8, 92, 410, 40], 8.5)

# ---------------------------------------------------------------- patcher e .amxd (effetto audio)
patcher = {
    "fileversion": 1, "appversion": {"major": 8, "minor": 6, "revision": 0, "architecture": "x64", "modernui": 1},
    "classnamespace": "box", "rect": [80, 80, 1500, 700], "openrect": [0, 0, 0, 169],
    "openinpresentation": 1, "default_fontsize": 10.0, "default_fontface": 0, "default_fontname": "Arial Bold",
    "gridsize": [8, 8], "devicewidth": 0, "description": "Looper a velocità variabile di Benny (James Holden)",
    "boxes": [{"box": b} for b in boxes.values()], "lines": lines,
    "parameters": dict(params, parameterbanks={}, inherited_shortname=1),
    "dependency_cache": [], "latency": 0, "is_mpe": 0, "minimum_live_version": "", "minimum_max_version": "",
    "platform_compatibility": 0,
    "project": {"version": 1, "autoorganize": 0, "hideprojectwindow": 1, "showdependencies": 1, "autolocalize": 0,
                "contents": {"patchers": {}}, "layout": {}, "searchpath": {}, "detailsvisible": 0,
                "amxdtype": int.from_bytes(b"aaaa", "big"), "readonly": 0, "devpathtype": 0, "devpath": ".",
                "sortmode": 0, "viewmode": 0},
    "autosave": 0,
}
body = json.dumps({"patcher": patcher}, separators=(",", ":")).encode("utf-8")
head = b"ampf" + (4).to_bytes(4, "little") + b"aaaa" + b"meta" + (4).to_bytes(4, "little") + bytes([0, 0, 0, 7]) \
       + b"ptch" + len(body).to_bytes(4, "little")
dev = os.path.join(HERE, "Benny Varispeed Looper.amxd")
open(dev, "wb").write(head + body)
json.dump({"patcher": patcher}, open(os.path.join(HERE, "Benny Varispeed Looper.maxpat"), "w"), indent=1)
print(dev, len(head + body), "byte;", len(boxes), "oggetti,", len(lines), "cavi,", len(params), "parametri")
