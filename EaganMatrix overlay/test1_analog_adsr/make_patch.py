"""Genera overlay_test1.maxpat (interfaccia in Presentation Mode + logica in em_overlay.js)."""
import json, os

SPEC = {  # oggetti newobj: (ingressi, uscite, tipi delle uscite)
    "loadbang": (1, 1, ["bang"]),
    "midiinfo": (2, 1, [""]),
    "t": (1, 1, [""]),
    "tosymbol": (1, 1, [""]),
    "midiout": (1, 0, []),
    "midiin": (1, 1, ["int"]),
    "prepend": (1, 1, [""]),
    "v8": (1, 2, ["", ""]),
    "route": None,
}
UI = {
    "umenu": (1, 3, ["int", "", ""]),
    "message": (2, 1, [""]),
    "comment": (1, 0, []),
    "toggle": (1, 1, ["int"]),
    "dial": (1, 1, [""]),
}

boxes, lines, n = {}, [], [0]


def box(cls, rect, text=None, pres=None, **extra):
    n[0] += 1
    bid = f"obj-{n[0]}"
    if cls == "newobj":
        name = text.split()[0]
        if name == "route":
            k = len(text.split()) - 1
            ins, outs, types = 2, k + 1, [""] * (k + 1)
        else:
            ins, outs, types = SPEC[name]
    else:
        ins, outs, types = UI[cls]
    b = {"id": bid, "maxclass": cls, "numinlets": ins, "numoutlets": outs, "patching_rect": rect}
    if types:
        b["outlettype"] = types
    if text is not None:
        b["text"] = text
    if pres:
        b["presentation"] = 1
        b["presentation_rect"] = pres
    b.update(extra)
    boxes[bid] = b
    return bid


def obj(x, y, text):
    return box("newobj", [x, y, 9 * len(text) + 24, 22], text)


def wire(src, so, dst, di):
    assert so < boxes[src]["numoutlets"], (boxes[src].get("text"), so)
    assert di < boxes[dst]["numinlets"], (boxes[dst].get("text"), di)
    lines.append({"patchline": {"source": [src, so], "destination": [dst, di]}})


def label(text, pres, size=12.0, rect=None):
    w = pres[2]
    return box("comment", rect or [pres[0] + 1500, pres[1], w, pres[3]], text, pres, fontsize=size)


# ------------------------------------------------------------- interfaccia
label("Overlay test 1  ·  Analog ADSR", [20, 15, 400, 28], 18.0)

label("MIDI out", [20, 55, 70, 20])
um_out = box("umenu", [790, 75, 260, 22], pres=[90, 55, 260, 22], items=["(premi aggiorna)"])
label("MIDI in", [20, 85, 70, 20])
um_in = box("umenu", [790, 105, 260, 22], pres=[90, 85, 260, 22], items=["(premi aggiorna)"])
b_scan = box("message", [1060, 75, 80, 22], "aggiorna", pres=[360, 55, 80, 22])

b_conn = box("message", [790, 140, 80, 22], "connect", pres=[20, 120, 80, 24])
b_ref = box("message", [880, 140, 80, 22], "refresh", pres=[110, 120, 80, 24])
b_pan = box("message", [970, 140, 70, 22], "panic", pres=[200, 120, 70, 24])
tg_v = box("toggle", [1050, 140, 22, 22], pres=[290, 121, 22, 22])
label("log anche X/Y/Z", [318, 122, 140, 20])

st = label("...", [20, 158, 600, 20], 13.0)
pr = label("preset: -", [20, 182, 300, 20])
fw = label("firmware: -", [330, 182, 140, 20])
hw = label("strumento: -", [470, 182, 160, 20])

label("WaveBank A", [20, 222, 100, 20])
wa = box("umenu", [790, 260, 140, 22], pres=[120, 222, 140, 22],
         items=["dente di sega", ",", "quadra", ",", "triangolo"])
label("WaveBank B", [300, 222, 100, 20])
wb = box("umenu", [940, 260, 140, 22], pres=[400, 222, 140, 22],
         items=["dente di sega", ",", "quadra", ",", "triangolo"])

dials, labs = [], []
for i in range(6):
    x = 20 + i * 100
    labs.append(label(["i", "ii", "iii", "iv", "v", "vi"][i], [x, 265, 95, 20]))
    dials.append(box("dial", [790 + i * 70, 330, 50, 50], pres=[x + 10, 288, 60, 60],
                     size=16257.0, floatoutput=0))
label("le etichette arrivano dal testo di controllo del preset dopo 'connect'", [20, 360, 600, 20], 11.0)

# ------------------------------------------------------------- logica
lb = obj(20, 420, "loadbang")
mi_out = obj(20, 460, "midiinfo")
t_in = obj(150, 460, "t -1")
mi_in = obj(150, 500, "midiinfo")
wire(lb, 0, mi_out, 0); wire(lb, 0, t_in, 0); wire(t_in, 0, mi_in, 1)
wire(b_scan, 0, mi_out, 0); wire(b_scan, 0, t_in, 0)
wire(mi_out, 0, um_out, 0); wire(mi_in, 0, um_in, 0)

ts_out = obj(20, 540, "tosymbol")
ts_in = obj(150, 540, "tosymbol")
wire(um_out, 1, ts_out, 0); wire(um_in, 1, ts_in, 0)
mo = obj(20, 640, "midiout")
mid = obj(150, 580, "midiin")
wire(ts_out, 0, mo, 0); wire(ts_in, 0, mid, 0)

v8 = obj(300, 620, "v8 em_overlay.js")
wire(mid, 0, v8, 0)
wire(v8, 0, mo, 0)
pp_o = obj(20, 580, "prepend portout")
pp_i = obj(300, 540, "prepend portin")
wire(ts_out, 0, pp_o, 0); wire(pp_o, 0, v8, 0)
wire(ts_in, 0, pp_i, 0); wire(pp_i, 0, v8, 0)
for b in (b_conn, b_ref, b_pan):
    wire(b, 0, v8, 0)
pv = obj(1050, 175, "prepend verbosity")
wire(tg_v, 0, pv, 0); wire(pv, 0, v8, 0)
pwa = obj(790, 295, "prepend waveA")
pwb = obj(940, 295, "prepend waveB")
wire(wa, 0, pwa, 0); wire(pwa, 0, v8, 0)
wire(wb, 0, pwb, 0); wire(pwb, 0, v8, 0)
for i, d in enumerate(dials):
    pm = obj(790 + i * 70, 395 + (i % 2) * 26, f"prepend macro {i + 1}")
    wire(d, 0, pm, 0); wire(pm, 0, v8, 0)

keys = ["status", "preset", "fw", "hw"] + [f"lab{i}" for i in range(1, 7)] + \
       [f"dial{i}" for i in range(1, 7)] + ["waveA", "waveB"]
rt = obj(300, 680, "route " + " ".join(keys))
wire(v8, 1, rt, 0)
targets = [st, pr, fw, hw] + labs + dials + [wa, wb]
for k, (key, tgt) in enumerate(zip(keys, targets)):
    ps = obj(300 + (k % 6) * 120, 720 + (k // 6) * 30, "prepend set")
    wire(rt, k, ps, 0); wire(ps, 0, tgt, 0)

patch = {"patcher": {
    "fileversion": 1,
    "appversion": {"major": 9, "minor": 0, "revision": 0, "architecture": "x64", "modernui": 1},
    "classnamespace": "box",
    "rect": [80.0, 80.0, 660.0, 420.0],
    "openinpresentation": 1,
    "gridsize": [15.0, 15.0],
    "boxes": [{"box": b} for b in boxes.values()],
    "lines": lines,
}}
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "overlay_test1.maxpat")
json.dump(patch, open(out, "w"), indent=1)
print(len(boxes), "oggetti,", len(lines), "cavi ->", out)
