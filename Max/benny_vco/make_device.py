"""Costruisce "Benny Basic Osc.amxd": strumento Max for Live con l'oscillatore di Benny in gen~ (codice incorporato)."""
import json, os, copy

HERE = os.path.dirname(os.path.abspath(__file__))
BENNY = os.path.expanduser("~/Documents/benny-main/audio_blocks/source.basic.osc.gendsp")
CODE = open(os.path.join(HERE, "basic_osc.genexpr")).read()

boxes, lines, n = {}, [], [0]
params = {}


def add(box):
    n[0] += 1
    box["id"] = f"obj-{n[0]}"
    boxes[box["id"]] = box
    return box["id"]


def obj(x, y, text, ins, outs, types=None):
    return add({"maxclass": "newobj", "text": text, "numinlets": ins, "numoutlets": outs,
                "outlettype": types if types is not None else [""] * outs,
                "patching_rect": [x, y, 9 * len(text) + 26, 22]})


def wire(s, so, d, di):
    lines.append({"patchline": {"source": [s, so], "destination": [d, di]}})


def live_param(cls, x, y, pres, longname, short, mn, mx, init, ptype=0, unit=1, enum=None, expo=1.0):
    vo = {"parameter_longname": longname, "parameter_shortname": short, "parameter_type": ptype,
          "parameter_mmin": float(mn), "parameter_mmax": float(mx), "parameter_initial": [float(init)],
          "parameter_initial_enable": 1, "parameter_unitstyle": unit, "parameter_exponent": expo,
          "parameter_modmode": 0, "parameter_linknames": 0, "parameter_speedlim": 1.0}
    if enum:
        vo["parameter_enum"] = enum
    b = {"maxclass": cls, "varname": longname, "numinlets": 1,
         "numoutlets": 3 if cls == "live.menu" else 2,
         "outlettype": ["", "", "float"] if cls == "live.menu" else ["", "float"],
         "patching_rect": [x, y, pres[2], pres[3]], "presentation": 1, "presentation_rect": pres,
         "parameter_enable": 1, "saved_attribute_attributes": {"valueof": vo}}
    bid = add(b)
    params[bid] = [longname, short, 0]
    return bid


def label(text, pres):
    return add({"maxclass": "live.comment", "text": text, "numinlets": 1, "numoutlets": 0,
                "patching_rect": [pres[0] + 900, pres[1], pres[2], pres[3]],
                "presentation": 1, "presentation_rect": pres, "fontsize": 9.5})


# ---------------------------------------------------------------- gen~ con il codice incorporato
gp = copy.deepcopy(json.load(open(BENNY))["patcher"])
for bx in gp["boxes"]:
    if bx["box"].get("maxclass") == "codebox":
        bx["box"]["code"] = CODE
gen = add({"maxclass": "newobj", "text": "gen~", "numinlets": 3, "numoutlets": 2,
           "outlettype": ["signal", "signal"], "patching_rect": [40, 420, 120, 22], "patcher": gp})

# ---------------------------------------------------------------- MIDI e inviluppo
mi = obj(40, 260, "midiin", 1, 1, ["int"])
mp = obj(40, 290, "midiparse", 1, 8)
po = obj(40, 320, "poly 1 1", 2, 3, ["int", "int", "int"])
pp = obj(40, 360, "prepend p", 1, 1)
pv = obj(140, 360, "prepend v", 1, 1)
dv = obj(240, 360, "/ 127.", 2, 1, ["float"])
env = obj(240, 460, "adsr~ 5 200 0.7 300", 5, 4, ["signal", "signal", "", ""])
wire(mi, 0, mp, 0); wire(mp, 0, po, 0)
wire(po, 1, pp, 0); wire(po, 2, pv, 0); wire(po, 2, dv, 0)
wire(pp, 0, gen, 0); wire(pv, 0, gen, 0); wire(dv, 0, env, 0)

vca = obj(40, 500, "*~", 2, 1, ["signal"])
safe = obj(40, 530, "*~ 0.5", 2, 1, ["signal"])
out = obj(40, 570, "plugout~ 1 2", 2, 2, ["signal", "signal"])
wire(gen, 0, vca, 0); wire(env, 0, vca, 1); wire(vca, 0, safe, 0)
wire(safe, 0, out, 0); wire(safe, 0, out, 1)

# ---------------------------------------------------------------- parametri
W, H = 44, 48
specs = [  # (classe, nome lungo, breve, min, max, iniziale, tipo, unità, enum, messaggio gen, esponente)
    ("live.dial", "Shape", "shape", 0, 1, 0, 0, 1, None, "shape_p", 1.0),
    ("live.dial", "Octave", "octave", -4, 3, 0, 1, 0, None, "octave", 1.0),
    ("live.dial", "Detune", "detune", -24, 24, 0, 0, 1, None, "detune_st", 1.0),
    ("live.dial", "Unstable Pitch", "unst pitch", 0, 1, 0.02, 0, 1, None, "unstab_p", 1.0),
    ("live.dial", "Unstable Shape", "unst shape", 0, 1, 0.02, 0, 1, None, "unstab_s", 1.0),
    ("live.dial", "Glide", "glide", 0, 1, 0, 0, 1, None, "porta_p", 1.0),
    ("live.menu", "Sub Mode", "sub mode", 0, 3, 0, 2, 0, ["sine -1 oct", "rect", "saw", "noise"], "out2mode", 1.0),
    ("live.dial", "Sub Level", "sub", 0, 1, 0, 0, 1, None, "sublevel", 1.0),
    ("live.dial", "Osc Level", "level", 0, 1, 0.8, 0, 1, None, "level", 1.0),
]
for k, (cls, ln, sh, mn, mx, ini, pt, un, en, msg, ex) in enumerate(specs):
    x = 8 + k * 52
    pres = [x, 22, 70, 18] if cls == "live.menu" else [x, 14, W, H]
    if cls == "live.menu":
        label("sub mode", [x, 8, 70, 14])
    d = live_param(cls, 400 + k * 60, 40, pres, ln, sh, mn, mx, ini, pt, un, en, ex)
    pm = obj(400 + k * 60, 120 + (k % 3) * 26, f"prepend {msg}", 1, 1)
    wire(d, 0, pm, 0); wire(pm, 0, gen, 0)

for k, (ln, sh, mn, mx, ini, inlet) in enumerate([("Attack", "attack", 1, 4000, 5, 1), ("Decay", "decay", 1, 4000, 200, 2),
                                                  ("Sustain", "sustain", 0, 1, 0.7, 3), ("Release", "release", 1, 8000, 300, 4)]):
    x = 8 + k * 52
    unit = 1 if ln == "Sustain" else 2
    d = live_param("live.dial", 400 + k * 60, 300, [x, 82, W, H], ln, sh, mn, mx, ini, 0, unit, None,
                   1.0 if ln == "Sustain" else 3.0)
    wire(d, 0, env, inlet)
label("Benny basic osc (James Holden) · estratto da Lorenzo · Hippocratic License 3.0", [220, 92, 260, 30])

# ---------------------------------------------------------------- patcher e .amxd
patcher = {
    "fileversion": 1, "appversion": {"major": 8, "minor": 6, "revision": 0, "architecture": "x64", "modernui": 1},
    "classnamespace": "box", "rect": [100, 100, 1300, 700], "openrect": [0, 0, 0, 169],
    "openinpresentation": 1, "default_fontsize": 10.0, "default_fontface": 0, "default_fontname": "Arial Bold",
    "gridsize": [8, 8], "devicewidth": 0, "description": "Oscillatore basic osc di Benny (James Holden) come strumento",
    "boxes": [{"box": b} for b in boxes.values()], "lines": lines,
    "parameters": dict(params, parameterbanks={}, inherited_shortname=1),
    "dependency_cache": [], "latency": 0, "is_mpe": 0, "minimum_live_version": "", "minimum_max_version": "",
    "platform_compatibility": 0,
    "project": {"version": 1, "autoorganize": 0, "hideprojectwindow": 1, "showdependencies": 1, "autolocalize": 0,
                "contents": {"patchers": {}}, "layout": {}, "searchpath": {}, "detailsvisible": 0,
                "amxdtype": 1768515945, "readonly": 0, "devpathtype": 0, "devpath": ".", "sortmode": 0, "viewmode": 0},
    "autosave": 0,
}
body = json.dumps({"patcher": patcher}, separators=(",", ":")).encode("utf-8")
head = b"ampf" + (4).to_bytes(4, "little") + b"iiii" + b"meta" + (4).to_bytes(4, "little") + bytes([0, 0, 0, 7]) \
       + b"ptch" + len(body).to_bytes(4, "little")
dev = os.path.join(HERE, "Benny Basic Osc.amxd")
open(dev, "wb").write(head + body)
json.dump({"patcher": patcher}, open(os.path.join(HERE, "Benny Basic Osc.maxpat"), "w"), indent=1)
print(dev, len(head + body), "byte;", len(boxes), "oggetti,", len(lines), "cavi,", len(params), "parametri")
