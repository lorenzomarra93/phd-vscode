"""Genera flauto_spazio.maxpat: flauto dal vivo (ingressi 1-2) -> FluCoMa -> regole -> OSC agli AmbiEncoder ICST."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
SPEC = {  # newobj: (ingressi, uscite, tipi)
    "adc~": (1, 2, ["signal", "signal"]), "+~": (2, 1, ["signal"]), "*~": (2, 1, ["signal"]),
    "fluid.ampfeature~": (1, 2, ["signal", ""]), "fluid.pitch~": (1, 2, ["", ""]),
    "fluid.loudness~": (1, 2, ["", ""]), "clip~": (3, 1, ["signal"]), "peakamp~": (2, 1, ["float"]),
    "noise~": (1, 1, ["signal"]), "line~": (2, 2, ["signal", "bang"]), "prepend": (1, 1, [""]),
    "v8": (1, 2, ["", ""]), "pack": None, "udpsend": (1, 0, []), "loadmess": (1, 1, [""]),
    "route": None, "t": None, "dac~": (2, 0, []),
}
UI = {"message": (2, 1, [""]), "comment": (1, 0, []), "flonum": (1, 2, ["", "bang"]),
      "number": (1, 2, ["", "bang"]), "button": (1, 1, ["bang"]), "ezdac~": (2, 0, []),
      "meter~": (1, 1, ["float"]), "textedit": (1, 4, ["", "int", "", ""]), "slider": (1, 1, [""]),
      "panel": (1, 0, [])}


class Patch:
    def __init__(self):
        self.boxes, self.lines, self.n = {}, [], 0

    def box(self, cls, rect, text=None, pres=None, **extra):
        self.n += 1
        bid = f"obj-{self.n}"
        if cls == "newobj":
            parts = text.split()
            k = len(parts) - 1
            if parts[0] == "route":
                ins, outs, types = 2, k + 1, [""] * (k + 1)
            elif parts[0] == "t":
                ins, outs, types = 1, k, ["bang"] * k
            elif parts[0] == "pack":
                ins, outs, types = k, 1, [""]
            else:
                ins, outs, types = SPEC[parts[0]]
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
        self.boxes[bid] = b
        return bid

    def obj(self, x, y, text):
        return self.box("newobj", [x, y, 7 * len(text) + 26, 22], text)

    def wire(self, s, so, d, di):
        assert so < self.boxes[s]["numoutlets"], (self.boxes[s].get("text"), so)
        assert di < self.boxes[d]["numinlets"], (self.boxes[d].get("text"), di)
        self.lines.append({"patchline": {"source": [s, so], "destination": [d, di]}})


P = Patch()
lab = lambda text, pres, size=11.0, **kw: P.box("comment", [pres[0] + 1000, pres[1], pres[2], pres[3]], text,
                                                pres=pres, fontsize=size, **kw)

# ------------------------------------------------------------------ pannello
P.box("panel", [1000, 0, 600, 520], pres=[0, 0, 600, 520], bgcolor=[0.13, 0.13, 0.14, 1.0],
      bgfillcolor_type="color", bgfillcolor_color=[0.13, 0.13, 0.14, 1.0], background=1)
W = [0.92, 0.92, 0.92, 1.0]
G = [0.62, 0.62, 0.64, 1.0]
lab("Flauto → spazio (FluCoMa → OSC ICST)", [12, 8, 400, 22], 15.0, textcolor=W)
lab("attacco veloce = davanti · suono tenuto = dietro · acuto = in alto · grave = in basso",
    [12, 30, 500, 18], 10.0, textcolor=G)

# ------------------------------------------------------------------ audio
dac = P.box("ezdac~", [20, 20, 44, 44], pres=[12, 56, 44, 44])
lab("audio on/off\n(ingressi 1-2)", [60, 60, 100, 32], 10.0, textcolor=G)
adc = P.obj(20, 80, "adc~ 1 2")
mix = P.obj(20, 115, "+~")
half = P.obj(20, 145, "*~ 0.5")
P.wire(adc, 0, mix, 0); P.wire(adc, 1, mix, 1); P.wire(mix, 0, half, 0)
meter = P.box("meter~", [200, 145, 80, 13], pres=[160, 64, 140, 13])
lab("ingresso", [304, 60, 60, 18], 10.0, textcolor=G)

# test di latenza: raffica di rumore di 20 ms
btn = P.box("button", [300, 20, 24, 24], pres=[380, 56, 24, 24])
lab("test clic", [408, 58, 80, 18], 10.0, textcolor=G)
tbb = P.obj(300, 50, "t b b")
burst = P.box("message", [300, 80, 60, 22], "1, 0 20")
ln = P.obj(300, 110, "line~")
nz = P.obj(380, 110, "noise~")
bm = P.obj(300, 140, "*~")
inp = P.obj(20, 180, "+~")
P.wire(btn, 0, tbb, 0); P.wire(tbb, 0, burst, 0); P.wire(burst, 0, ln, 0)
P.wire(ln, 0, bm, 0); P.wire(nz, 0, bm, 1)
P.wire(half, 0, inp, 0); P.wire(bm, 0, inp, 1); P.wire(inp, 0, meter, 0)

# ------------------------------------------------------------------ analisi FluCoMa
amp = P.obj(20, 230, "fluid.ampfeature~ @fastrampup 48 @fastrampdown 48 @slowrampup 2400 @slowrampdown 2400 "
                     "@floor -70 @highpassfreq 150")
cl = P.obj(20, 260, "clip~ 0. 100.")
pk = P.obj(20, 290, "peakamp~ 5")
pa = P.obj(20, 320, "prepend att")
pit = P.obj(20, 370, "fluid.pitch~ @algorithm 2 @minfreq 200 @maxfreq 2500 @unit 1 @fftsettings 1024 256 1024")
pp = P.obj(20, 400, "prepend pitch")
lou = P.obj(20, 440, "fluid.loudness~ @windowsize 1024 @hopsize 256")
pl = P.obj(20, 470, "prepend loud")
for o in (amp, pit, lou):
    P.wire(inp, 0, o, 0)
P.wire(amp, 0, cl, 0); P.wire(cl, 0, pk, 0); P.wire(pk, 0, pa, 0)
P.wire(pit, 0, pp, 0); P.wire(lou, 0, pl, 0)

js = P.obj(20, 540, "v8 flauto_spazio.js")
for o in (pa, pp, pl):
    P.wire(o, 0, js, 0)
clm = P.box("message", [380, 50, 40, 22], "clic")
P.wire(tbb, 1, clm, 0); P.wire(clm, 0, js, 0)

# ------------------------------------------------------------------ OSC
pk4 = P.obj(20, 600, "pack i f f f")
pre = P.obj(20, 630, "prepend /icst/ambi/sourceindex/aed")
udp = P.obj(20, 660, "udpsend 127.0.0.1 9001")
P.wire(js, 0, pk4, 0); P.wire(pk4, 0, pre, 0); P.wire(pre, 0, udp, 0)
oscmon = P.box("message", [300, 660, 260, 22], "", pres=[12, 484, 576, 22])
P.wire(pre, 0, oscmon, 1)

lab("host", [12, 116, 40, 18], 10.0, textcolor=G)
host = P.box("textedit", [300, 700, 110, 22], pres=[50, 114, 110, 22], text="127.0.0.1")
hp = P.obj(300, 730, "prepend host")
P.wire(host, 0, hp, 0); P.wire(hp, 0, udp, 0)
lab("porta", [172, 116, 40, 18], 10.0, textcolor=G)
port = P.box("number", [420, 700, 60, 22], pres=[212, 114, 60, 22], minimum=1, maximum=65535)
ppo = P.obj(420, 730, "prepend port")
lm = P.obj(420, 670, "loadmess 9001")
P.wire(lm, 0, port, 0); P.wire(port, 0, ppo, 0); P.wire(ppo, 0, udp, 0)

# ------------------------------------------------------------------ parametri
params = [  # (nome, etichetta, valore, min, max, colonna, riga, intero)
    ("index", "sorgente", 1, 1, 64, 0, 0, True),
    ("thlo", "attacco da (dB)", 3, 0, 40, 0, 1, False),
    ("thhi", "attacco pieno (dB)", 12, 0, 40, 0, 2, False),
    ("release", "ritorno (ms)", 600, 10, 10000, 0, 3, False),
    ("width", "arco (-1 sx, 0 centro, 1 dx)", 0.5, -1, 1, 0, 4, False),
    ("gate", "silenzio sotto (dB)", -50, -90, 0, 0, 5, False),
    ("dist", "distanza", 1, 0.1, 4, 0, 6, False),
    ("notelo", "nota grave (MIDI)", 60, 0, 127, 1, 0, False),
    ("notehi", "nota acuta (MIDI)", 96, 0, 127, 1, 1, False),
    ("ello", "elevazione grave (°)", -20, -90, 90, 1, 2, False),
    ("elhi", "elevazione acuta (°)", 60, -90, 90, 1, 3, False),
    ("conf", "confidenza minima", 0.6, 0, 1, 1, 4, False),
    ("glide", "levigatura altezza (ms)", 80, 0, 5000, 1, 5, False),
]
lab("REGOLE", [12, 150, 200, 18], 10.0, textcolor=W)
for i, (name, text, val, mn, mx, col, row, isint) in enumerate(params):
    x0, y0 = 12 + col * 256, 172 + row * 26
    lab(text, [x0, y0 + 2, 170, 18], 10.0, textcolor=G)
    cls = "number" if isint else "flonum"
    nb = P.box(cls, [600 + col * 200, 100 + row * 60, 60, 22], pres=[x0 + 174, y0, 64, 22], minimum=mn, maximum=mx)
    lm = P.obj(600 + col * 200, 70 + row * 60, f"loadmess {val}")
    pr = P.obj(670 + col * 200, 100 + row * 60, f"prepend {name}")
    P.wire(lm, 0, nb, 0); P.wire(nb, 0, pr, 0); P.wire(pr, 0, js, 0)

# ------------------------------------------------------------------ schermo
rt = P.obj(200, 580, "route a az el d pitch loud latenza")
P.wire(js, 1, rt, 0)
lab("STATO", [12, 356, 200, 18], 10.0, textcolor=W)
shows = [("attacco 0-1", 0, 0), ("azimut °", 1, 0), ("elevazione °", 2, 0), ("distanza", 3, 0),
         ("altezza MIDI", 4, 1), ("loudness dB", 6, 1), ("latenza test (ms)", 7, 1)]
for text, outn, col in shows:
    row = [0, 1, 2, 3][outn] if outn < 4 else {4: 0, 6: 1, 7: 2}[outn]
    x0, y0 = 12 + col * 256, 378 + row * 20
    lab(text, [x0, y0 + 1, 150, 18], 10.0, textcolor=G)
    fb = P.box("flonum", [200 + outn * 70, 620, 60, 22], pres=[x0 + 174, y0, 64, 20], format=6)
    P.wire(rt, outn, fb, 0)
sl = P.box("slider", [200, 700, 20, 100], pres=[548, 382, 20, 56], size=1.0, floatoutput=1)
P.wire(rt, 0, sl, 0)
lab("davanti", [532, 364, 60, 16], 9.0, textcolor=G)
lab("dietro", [538, 440, 50, 16], 9.0, textcolor=G)
lab("ultimo messaggio OSC inviato", [12, 466, 300, 16], 9.0, textcolor=G)
cpre = P.obj(290, 590, "prepend set")
P.wire(pre, 0, cpre, 0)
P.lines = [l for l in P.lines if not (l["patchline"]["source"][0] == pre and l["patchline"]["destination"][0] == oscmon)]
P.wire(cpre, 0, oscmon, 0)

patch = {"patcher": {"fileversion": 1,
                     "appversion": {"major": 9, "minor": 0, "revision": 0, "architecture": "x64", "modernui": 1},
                     "classnamespace": "box", "rect": [60, 60, 620, 560], "gridsize": [15.0, 15.0],
                     "openinpresentation": 1, "boxes": [{"box": b} for b in P.boxes.values()], "lines": P.lines}}
json.dump(patch, open(os.path.join(HERE, "flauto_spazio.maxpat"), "w"), indent=1)
print("flauto_spazio.maxpat", len(P.boxes), "oggetti,", len(P.lines), "cavi")
