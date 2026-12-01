"""Costruisce "Bent Buffer.amxd": effetto audio stereo Max for Live (gen~), ispirato al manuale di Qu-Bit Data Bender."""
import json, os, copy

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.expanduser("~/Documents/benny-main/audio_blocks/source.basic.osc.gendsp")  # gen~ con in 1-3, out 1-2
CODE = open(os.path.join(HERE, "bent_buffer.genexpr")).read()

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
gp = copy.deepcopy(json.load(open(TEMPLATE))["patcher"])
for bx in gp["boxes"]:
    if bx["box"].get("maxclass") == "codebox":
        bx["box"]["code"] = CODE
gen = add({"maxclass": "newobj", "text": "gen~", "numinlets": 3, "numoutlets": 2, "outlettype": ["signal", "signal"],
           "patching_rect": [40, 400, 140, 22], "patcher": gp})
pin = obj(40, 330, "plugin~ 1 2", 2, 2, ["signal", "signal"])
phs = obj(200, 330, "plugphasor~", 1, 1, ["signal"])
pout = obj(40, 460, "plugout~ 1 2", 2, 2, ["signal", "signal"])
wire(pin, 0, gen, 0); wire(pin, 1, gen, 1); wire(phs, 0, gen, 2)
wire(gen, 0, pout, 0); wire(gen, 1, pout, 1)


def to_gen(src, prefix, x, y=220):
    p = obj(x, y, f"prepend {prefix}", 1, 1)
    wire(src, 0, p, 0); wire(p, 0, gen, 0)


# ---------------------------------------------------------------- pannello
W, H = 44, 48
controls = [  # (nome, breve, min, max, iniziale, unità, esponente, messaggio, colonna)
    ("Time", "time", 0, 100, 55, 5, 1.0, "time_k", 0),
    ("Repeats", "repeats", 0, 100, 0, 5, 1.0, "repeats_k", 1),
    ("Mix", "mix", 0, 100, 50, 5, 1.0, "wet", 2),
    ("Bend", "bend", 0, 100, 0, 5, 1.0, "bend_k", 3),
    ("Break", "break", 0, 100, 0, 5, 1.0, "break_k", 4),
    ("Corrupt", "corrupt", 0, 100, 0, 5, 1.0, "camt", 5),
    ("Window", "window", 0, 100, 2, 5, 1.0, "window", 6),
    ("Width", "width", 0, 100, 0, 5, 1.0, "width", 7),
]
for ln, sh, mn, mx, ini, un, ex, msg, col in controls:
    x = 8 + col * 52
    d = dial(400 + col * 70, [x, 8, W, H], ln, sh, mn, mx, ini, un, ex)
    sc = obj(400 + col * 70, 180, "/ 100.", 2, 1, ["float"])
    wire(d, 0, sc, 0)
    to_gen(sc, msg, 400 + col * 70, 210 + (col % 2) * 26)

t_sync = toggle(400, [8, 62, 44, 16], "Sync", "free", "sync")
t_mode = toggle(470, [60, 62, 44, 16], "Mode", "macro", "micro")
t_bend = toggle(610, [164, 62, 44, 16], "Bend On", "bend", "BEND")
t_break = toggle(680, [216, 62, 44, 16], "Break On", "break", "BREAK")
t_frz = toggle(540, [112, 62, 44, 16], "Freeze", "freeze", "FROZEN")
t_uni = toggle(890, [372, 62, 44, 16], "Stereo Unique", "L=R", "L≠R", 1)
m_cor = menu(750, [268, 62, 96, 16], "Corrupt Mode", ["decimate", "dropout", "destroy", "DJ filter", "vinyl"])
for b, msg, x in ((t_sync, "syncmode", 400), (t_mode, "pmode", 470), (t_bend, "bend_on", 610),
                  (t_break, "break_on", 680), (t_frz, "freeze", 540), (t_uni, "unique", 890), (m_cor, "cmode", 750)):
    to_gen(b, msg, x, 280 + (x // 70 % 2) * 26)

label("macro: Bend e Break automatici a ogni colpo di clock · micro: Bend = velocità ±3 ott (tasto = reverse), "
      "Break = sottosezione (tasto: traverse/silence) · Time: 16 s→80 Hz, in sync divisioni del beat di Live",
      [8, 84, 410, 36], 8.0)
label("Bent Buffer · ispirato a Qu-Bit Data Bender, codice originale", [8, 122, 300, 14], 8.0)

# ---------------------------------------------------------------- patcher e .amxd (effetto audio)
patcher = {
    "fileversion": 1, "appversion": {"major": 8, "minor": 6, "revision": 0, "architecture": "x64", "modernui": 1},
    "classnamespace": "box", "rect": [80, 80, 1700, 600], "openrect": [0, 0, 0, 169],
    "openinpresentation": 1, "default_fontsize": 10.0, "default_fontface": 0, "default_fontname": "Arial Bold",
    "gridsize": [8, 8], "devicewidth": 0, "description": "Buffer circuit-bent: ripetizioni, bend, break, corrupt",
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
dev = os.path.join(HERE, "Bent Buffer.amxd")
open(dev, "wb").write(head + body)
json.dump({"patcher": patcher}, open(os.path.join(HERE, "Bent Buffer.maxpat"), "w"), indent=1)
print(dev, len(head + body), "byte;", len(boxes), "oggetti,", len(lines), "cavi,", len(params), "parametri")
