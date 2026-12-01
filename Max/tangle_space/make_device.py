"""Costruisce "Tangle Space.amxd": effetto audio stereo Max for Live (gen~), ispirato al manuale di Qu-Bit Data Bender."""
import json, os, copy

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = None
CODE = open(os.path.join(HERE, "tangle_space.genexpr")).read()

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


def dial(x, pres, longname, short, mn, mx, init, unit=1, expo=1.0):
    bid = add({"maxclass": "live.dial", "varname": longname, "numinlets": 1, "numoutlets": 2,
               "outlettype": ["", "float"], "patching_rect": [x, 40, pres[2], pres[3]], "presentation": 1,
               "presentation_rect": pres, "parameter_enable": 1,
               "saved_attribute_attributes": {"valueof": vo(longname, short, mn, mx, init, 0, unit, None, expo)}})
    params[bid] = [longname, short, 0]
    return bid


def toggle(x, pres, longname, text, texton, init=0):
    bid = add({"maxclass": "live.text", "varname": longname, "text": text, "texton": texton, "mode": 1,
               "numinlets": 1, "numoutlets": 2, "outlettype": ["", ""],
               "patching_rect": [x, 120, pres[2], pres[3]], "presentation": 1, "presentation_rect": pres,
               "parameter_enable": 1,
               "saved_attribute_attributes": {"valueof": vo(longname, longname, 0, 1, init, 2, 9, ["off", "on"])}})
    params[bid] = [longname, longname, 0]
    return bid


def menu(x, pres, longname, items, init=0):
    bid = add({"maxclass": "live.menu", "varname": longname, "numinlets": 1, "numoutlets": 3,
               "outlettype": ["", "", "float"], "patching_rect": [x, 160, pres[2], pres[3]], "presentation": 1,
               "presentation_rect": pres, "parameter_enable": 1,
               "saved_attribute_attributes": {"valueof": vo(longname, longname, 0, len(items) - 1, init, 2, 9, items)}})
    params[bid] = [longname, longname, 0]
    return bid


def label(text, pres, size=9.0):
    return add({"maxclass": "live.comment", "text": text, "numinlets": 1, "numoutlets": 0,
                "patching_rect": [pres[0] + 1200, pres[1], pres[2], pres[3]],
                "presentation": 1, "presentation_rect": pres, "fontsize": size})


# ---------------------------------------------------------------- audio
def genbox(kind, text, x, y, ins, outs):
    return {"box": {"id": "g" + kind + text.split()[1], "maxclass": "newobj", "text": text, "numinlets": ins, "numoutlets": outs,
                     "outlettype": [""] * outs, "patching_rect": [x, y, 40, 22]}}
gboxes = [genbox("i", "in 1", 20, 20, 0, 1), genbox("i", "in 2", 120, 20, 0, 1),
          genbox("o", "out 1", 20, 500, 1, 0), genbox("o", "out 2", 120, 500, 1, 0), genbox("o", "out 3", 220, 500, 1, 0),
          {"box": {"id": "gcode", "maxclass": "codebox", "code": CODE, "numinlets": 2, "numoutlets": 3,
                   "outlettype": ["", "", ""], "patching_rect": [20, 60, 700, 420], "fontface": 0, "fontsize": 12.0}}]
glines = [{"patchline": {"source": ["gi1", 0], "destination": ["gcode", 0]}},
          {"patchline": {"source": ["gi2", 0], "destination": ["gcode", 1]}},
          {"patchline": {"source": ["gcode", 0], "destination": ["go1", 0]}},
          {"patchline": {"source": ["gcode", 1], "destination": ["go2", 0]}},
          {"patchline": {"source": ["gcode", 2], "destination": ["go3", 0]}}]
gp = {"fileversion": 1, "appversion": {"major": 8, "minor": 6, "revision": 0, "architecture": "x64", "modernui": 1},
      "classnamespace": "dsp.gen", "rect": [100, 100, 760, 560], "boxes": gboxes, "lines": glines}
gen = add({"maxclass": "newobj", "text": "gen~", "numinlets": 2, "numoutlets": 3,
           "outlettype": ["signal", "signal", "signal"], "patching_rect": [40, 400, 140, 22], "patcher": gp})
pin = obj(40, 330, "plugin~ 1 2", 2, 2, ["signal", "signal"])
pout = obj(40, 460, "plugout~ 1 2", 2, 2, ["signal", "signal"])
wire(pin, 0, gen, 0); wire(pin, 1, gen, 1)
wire(gen, 0, pout, 0); wire(gen, 1, pout, 1)
meter = add({"maxclass": "live.meter~", "numinlets": 1, "numoutlets": 1, "outlettype": ["list"],
             "patching_rect": [220, 460, 10, 60], "presentation": 1, "presentation_rect": [474, 8, 8, 110]})
wire(gen, 2, meter, 0)


def to_gen(src, prefix, x, y=220):
    p = obj(x, y, f"prepend {prefix}", 1, 1)
    wire(src, 0, p, 0); wire(p, 0, gen, 0)


# ---------------------------------------------------------------- pannello
W, H = 44, 48
controls = [  # (nome, breve, min, max, iniziale, unità, esponente, messaggio, colonna)
    ("Level", "level", 0, 200, 100, 5, 1.0, "level", 0),
    ("Mix", "mix", 0, 100, 50, 5, 1.0, "mixp", 1),
    ("Couple", "couple", 0, 100, 30, 5, 1.0, "couple", 2),
    ("Plexus", "plexus", 0, 100, 30, 5, 1.0, "plexus", 3),
    ("Size", "size", 0, 100, 50, 5, 1.0, "sizep", 4),
    ("Diffuse", "diffuse", 0, 100, 40, 5, 1.0, "diffuse", 5),
    ("Decay", "decay", 0, 100, 50, 5, 1.0, "decayp", 6),
    ("Color", "color", 0, 100, 65, 5, 1.0, "colorp", 7),
    ("Skew", "skew", 0, 100, 0, 5, 1.0, "skew", 8),
]
for ln, sh, mn, mx, ini, un, ex, msg, col in controls:
    x = 8 + col * 52
    d = dial(400 + col * 70, [x, 8, W, H], ln, sh, mn, mx, ini, un, ex)
    sc = obj(400 + col * 70, 180, "/ 100.", 2, 1, ["float"])
    wire(d, 0, sc, 0)
    to_gen(sc, msg, 400 + col * 70, 210 + (col % 2) * 26)

t_send = toggle(400, [8, 62, 60, 16], "Send", "send off", "SEND", 1)
t_skm = toggle(470, [424, 62, 44, 16], "Skew Mode", "inverse", "tandem", 0)
to_gen(t_send, "sendp", 400, 290)
to_gen(t_skm, "skewmode", 470, 316)

label("Plexus: basso = rete 8x8 intrecciata (riverbero), alto = percorsi tagliati, le 8 linee in serie (un'eco) · "
      "Size: anello da 20 ms a 2,4 s · Decay al massimo: sustain · Diffuse: materiale (toglie acuti e diffonde) · "
      "Color: EQ d'uscita, neutro a 65% · Send: cosa entra nella rete", [72, 62, 350, 44], 8.0)
label("Tangle Space v2 · dalla lezione di Tom Erbe e dal manuale del Plexiphon, codice originale", [8, 122, 420, 14], 8.0)

# ---------------------------------------------------------------- patcher e .amxd (effetto audio)
patcher = {
    "fileversion": 1, "appversion": {"major": 8, "minor": 6, "revision": 0, "architecture": "x64", "modernui": 1},
    "classnamespace": "box", "rect": [80, 80, 1700, 600], "openrect": [0, 0, 0, 169],
    "openinpresentation": 1, "default_fontsize": 10.0, "default_fontface": 0, "default_fontname": "Arial Bold",
    "gridsize": [8, 8], "devicewidth": 0, "description": "Rete di ritardi dal riverbero all'eco multi-tap",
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
dev = os.path.join(HERE, "Tangle Space.amxd")
open(dev, "wb").write(head + body)
json.dump({"patcher": patcher}, open(os.path.join(HERE, "Tangle Space.maxpat"), "w"), indent=1)
print(dev, len(head + body), "byte;", len(boxes), "oggetti,", len(lines), "cavi,", len(params), "parametri")
