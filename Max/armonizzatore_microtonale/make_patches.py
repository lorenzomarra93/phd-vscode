"""Genera harmo_voice.maxpat (una voce di pitch shift stereo) e armonizzatore.maxpat (interfaccia)."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
SPEC = {  # newobj: (ingressi, uscite, tipi)
    "in": (0, 1, [""]), "in~": (1, 1, ["signal"]), "out~": (1, 0, []),
    "route": None, "t": None, "f": (2, 1, ["float"]), "expr": (2, 1, [""]),
    "line~": (2, 2, ["signal", "bang"]), "phasor~": (2, 1, ["signal"]),
    "*~": (2, 1, ["signal"]), "+~": (2, 1, ["signal"]), "!-~": (2, 1, ["signal"]),
    "wrap~": (1, 1, ["signal"]), "cycle~": (2, 1, ["signal"]),
    "tapin~": (2, 1, ["tapconnect"]), "tapout~": (2, 2, ["signal", "signal"]),
    "loadbang": (1, 1, ["bang"]), "loadmess": (1, 1, [""]),
    "adc~": (1, 2, ["signal", "signal"]), "poly~": (2, 2, ["signal", "signal"]),
    "fzero~": (1, 3, ["", "", ""]), "prepend": (1, 1, [""]), "v8": (1, 2, ["", ""]),
    "opendialog": (1, 2, ["", "bang"]),
}
UI = {"message": (2, 1, [""]), "comment": (1, 0, []), "toggle": (1, 1, ["int"]),
      "number": (1, 2, ["", "bang"]), "flonum": (1, 2, ["", "bang"]), "umenu": (1, 3, ["int", "", ""]),
      "ezdac~": (2, 0, []), "meter~": (1, 1, ["float"]), "textedit": (1, 4, ["", "int", "", ""]),
      "dropfile": (1, 2, ["", ""]), "scope~": (2, 0, [])}


class Patch:
    def __init__(self):
        self.boxes, self.lines, self.n = {}, [], 0

    def box(self, cls, rect, text=None, pres=None, **extra):
        self.n += 1
        bid = f"obj-{self.n}"
        if cls == "newobj":
            parts = text.split()
            if parts[0] in ("route", "t"):
                k = len(parts) - 1
                ins, outs = (2 if parts[0] == "route" else 1), (k + 1 if parts[0] == "route" else k)
                types = [""] * outs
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
        return self.box("newobj", [x, y, 9 * len(text) + 26, 22], text)

    def wire(self, s, so, d, di):
        assert so < self.boxes[s]["numoutlets"], (self.boxes[s].get("text"), so)
        assert di < self.boxes[d]["numinlets"], (self.boxes[d].get("text"), di)
        self.lines.append({"patchline": {"source": [s, so], "destination": [d, di]}})

    def save(self, name, rect, presentation=False):
        p = {"patcher": {"fileversion": 1,
                         "appversion": {"major": 9, "minor": 0, "revision": 0, "architecture": "x64", "modernui": 1},
                         "classnamespace": "box", "rect": rect, "gridsize": [15.0, 15.0],
                         "openinpresentation": 1 if presentation else 0,
                         "boxes": [{"box": b} for b in self.boxes.values()], "lines": self.lines}}
        json.dump(p, open(os.path.join(HERE, name), "w"), indent=1)
        print(name, len(self.boxes), "oggetti,", len(self.lines), "cavi")


# =============================================================== voce
# Pitch shifter a linea di ritardo con due letture incrociate (finestra di Hann complementare).
# rapporto r -> frequenza del dente di sega f = (1 - r) * 1000 / W   (W = finestra in ms)
V = Patch()
c = V.box("comment", [20, 10, 560, 20], "voce dell'armonizzatore: pitch shift stereo a doppia lettura (W = finestra, ms)")
inm = V.obj(20, 40, "in 1")
rt = V.obj(20, 75, "route ratio gain win")
lb = V.obj(330, 40, "loadbang")
m50 = V.box("message", [330, 75, 40, 22], "50")
V.wire(inm, 0, rt, 0); V.wire(lb, 0, m50, 0)

tr = V.obj(20, 115, "t f f")
fr = V.obj(120, 150, "f 1.")
tw = V.obj(250, 115, "t b f")
V.wire(rt, 0, tr, 0); V.wire(tr, 1, fr, 1)
V.wire(rt, 2, tw, 0); V.wire(m50, 0, tw, 0)
ex = V.obj(20, 190, "expr (1.-$f1)*1000./$f2")
V.wire(tr, 0, ex, 0); V.wire(tw, 1, ex, 1); V.wire(tw, 0, fr, 0); V.wire(fr, 0, ex, 0)
mf = V.box("message", [20, 225, 60, 22], "$1 20")
lf = V.obj(20, 260, "line~")
ph = V.obj(20, 295, "phasor~")
V.wire(ex, 0, mf, 0); V.wire(mf, 0, lf, 0); V.wire(lf, 0, ph, 0)

# ritardi delle due letture
w1 = V.obj(20, 340, "*~ 50.")
o1 = V.obj(20, 375, "+~ 3.")
h = V.obj(150, 340, "+~ 0.5")
wr = V.obj(150, 375, "wrap~")
w2 = V.obj(150, 410, "*~ 50.")
o2 = V.obj(150, 445, "+~ 3.")
V.wire(ph, 0, w1, 0); V.wire(w1, 0, o1, 0)
V.wire(ph, 0, h, 0); V.wire(h, 0, wr, 0); V.wire(wr, 0, w2, 0); V.wire(w2, 0, o2, 0)
V.wire(tw, 1, w1, 1); V.wire(tw, 1, w2, 1)

# finestre: wa = 0.5 - 0.5 cos(2 pi p), wb = 1 - wa
cy = V.obj(300, 340, "cycle~ 0.")
ma = V.obj(300, 375, "*~ -0.5")
pa = V.obj(300, 410, "+~ 0.5")
wb = V.obj(300, 445, "!-~ 1.")
V.wire(ph, 0, cy, 1); V.wire(cy, 0, ma, 0); V.wire(ma, 0, pa, 0); V.wire(pa, 0, wb, 0)

# guadagno della voce
mg = V.box("message", [450, 115, 60, 22], "$1 30")
lg = V.obj(450, 150, "line~")
V.wire(rt, 1, mg, 0); V.wire(mg, 0, lg, 0)

for ch, x in ((1, 450), (2, 750)):
    i = V.obj(x, 230, f"in~ {ch}")
    ti = V.obj(x, 265, "tapin~ 250")
    to = V.obj(x, 500, "tapout~ 10 10")
    V.wire(i, 0, ti, 0); V.wire(ti, 0, to, 0)
    V.wire(o1, 0, to, 0); V.wire(o2, 0, to, 1)
    a = V.obj(x, 540, "*~")
    b = V.obj(x + 70, 540, "*~")
    V.wire(to, 0, a, 0); V.wire(pa, 0, a, 1)
    V.wire(to, 1, b, 0); V.wire(wb, 0, b, 1)
    g = V.obj(x, 580, "*~")
    V.wire(a, 0, g, 0); V.wire(b, 0, g, 0); V.wire(lg, 0, g, 1)
    o = V.obj(x, 620, f"out~ {ch}")
    V.wire(g, 0, o, 0)
V.save("harmo_voice.maxpat", [60, 60, 1000, 700])

# =============================================================== patch principale
P = Patch()
def lab(text, pres, size=12.0):
    return P.box("comment", [pres[0] + 2100, pres[1], pres[2], pres[3]], text, pres, fontsize=size)

lab("Armonizzatore microtonale  ·  stereo", [20, 12, 420, 28], 18.0)
dac = P.box("ezdac~", [40, 860, 45, 45], pres=[560, 10, 45, 45])
lab("audio on/off", [612, 24, 90, 20], 11.0)

# --- scala
lab("SCALA", [20, 55, 60, 20], 12.0)
b_open = P.box("message", [1320, 100, 90, 22], "apri .scl…", pres=[20, 78, 90, 22])
od = P.obj(1320, 135, "opendialog")
drop = P.box("dropfile", [1420, 100, 150, 40], pres=[118, 78, 150, 22])
lab("← o trascina qui il file", [272, 79, 160, 20], 11.0)
b12 = P.box("message", [1580, 100, 60, 22], "edo 12", pres=[440, 78, 60, 22])
b24 = P.box("message", [1650, 100, 60, 22], "edo 24", pres=[506, 78, 60, 22])
b31 = P.box("message", [1720, 100, 60, 22], "edo 31", pres=[572, 78, 60, 22])
txt = P.box("textedit", [1320, 170, 300, 110], pres=[20, 108, 400, 110], outputmode=1, lines=8)
b_use = P.box("message", [1630, 170, 120, 22], "usa testo incollato", pres=[428, 108, 140, 22])
scl_info = lab("scala: -", [20, 224, 620, 20])
scl_cents = lab("gradi: -", [20, 244, 620, 20], 11.0)

# --- modo, tonica, finestra, soglia
lab("modo", [20, 276, 50, 20])
um = P.box("umenu", [1320, 300, 220, 22], pres=[70, 276, 220, 22],
           items=["intervallo fisso", ",", "segue la scala (riconosce la nota)"])
lab("1/1 (Hz)", [300, 276, 60, 20])
fl_ton = P.box("flonum", [1550, 300, 70, 22], pres=[360, 276, 70, 22])
lab("finestra ms", [440, 276, 80, 20])
nb_win = P.box("number", [1630, 300, 50, 22], pres=[520, 276, 50, 22], minimum=10, maximum=200)
lab("soglia", [580, 276, 50, 20])
fl_gate = P.box("flonum", [1690, 300, 60, 22], pres=[630, 276, 60, 22])
pitch_info = lab("flauto: -", [20, 302, 620, 20])

# --- 8 voci
lab("ACCORDO: 8 voci (attiva il tasto, scegli di quanti gradi della scala sale o scende)", [20, 334, 620, 20])
tgs, nbs, labs = [], [], []
for k in range(8):
    y = 358 + k * 26
    tgs.append(P.box("toggle", [1320 + k * 60, 400, 22, 22], pres=[20, y, 22, 22]))
    lab(f"voce {k + 1}", [48, y + 2, 60, 20])
    nbs.append(P.box("number", [1320 + k * 60, 430, 50, 22], pres=[110, y, 50, 22], minimum=-64, maximum=64))
    labs.append(lab("-", [168, y + 2, 300, 20], 11.0))

# --- livelli
lab("dry", [480, 358, 40, 20]); fl_dry = P.box("flonum", [1320, 480, 60, 22], pres=[520, 358, 60, 22])
lab("armonie", [480, 384, 60, 20]); fl_har = P.box("flonum", [1390, 480, 60, 22], pres=[540, 384, 60, 22])
lab("in", [480, 420, 30, 20]); lab("out", [560, 420, 30, 20])
mi = [P.box("meter~", [1460 + i * 30, 480, 14, 80], pres=[505 + i * 18, 420, 14, 120]) for i in range(2)]
mo = [P.box("meter~", [1540 + i * 30, 480, 14, 80], pres=[590 + i * 18, 420, 14, 120]) for i in range(2)]
lab("alza l'ingresso finché 'in' si muove bene; 'soglia' evita che il fiato cambi nota", [20, 572, 620, 20], 11.0)

# --- audio
adc = P.obj(40, 620, "adc~ 1 2")
poly = P.obj(40, 720, "poly~ harmo_voice 8")
P.wire(adc, 0, poly, 0); P.wire(adc, 1, poly, 1)
for i in range(2):
    P.wire(adc, i, mi[i], 0)
sum_ = P.obj(300, 660, "+~")
half = P.obj(300, 690, "*~ 0.5")
fz = P.obj(300, 720, "fzero~ @freqmin 150 @freqmax 4000")
P.wire(adc, 0, sum_, 0); P.wire(adc, 1, sum_, 1); P.wire(sum_, 0, half, 0); P.wire(half, 0, fz, 0)
pp = P.obj(300, 760, "prepend pitch")
pa = P.obj(480, 760, "prepend amp")
P.wire(fz, 0, pp, 0); P.wire(fz, 1, pa, 0)

v8 = P.obj(600, 820, "v8 harmonizer.js")
P.wire(pp, 0, v8, 0); P.wire(pa, 0, v8, 0)
P.wire(v8, 0, poly, 0)

# dry e armonie
md = P.box("message", [40, 760, 60, 22], "$1 30"); ld = P.obj(40, 790, "line~")
mh = P.box("message", [150, 760, 60, 22], "$1 30"); lh = P.obj(150, 790, "line~")
P.wire(fl_dry, 0, md, 0); P.wire(md, 0, ld, 0); P.wire(fl_har, 0, mh, 0); P.wire(mh, 0, lh, 0)
for i in range(2):
    dg = P.obj(40 + i * 60, 830, "*~")
    hg = P.obj(160 + i * 60, 830, "*~")
    P.wire(adc, i, dg, 0); P.wire(ld, 0, dg, 1)
    P.wire(poly, i, hg, 0); P.wire(lh, 0, hg, 1)
    P.wire(dg, 0, dac, i); P.wire(hg, 0, dac, i)
    P.wire(dg, 0, mo[i], 0); P.wire(hg, 0, mo[i], 0)
lmd = P.obj(1320, 520, "loadmess 1.")
lmh = P.obj(1400, 520, "loadmess 0.8")
P.wire(lmd, 0, fl_dry, 0); P.wire(lmh, 0, fl_har, 0)

# comandi verso v8
P.wire(b_open, 0, od, 0)
pr = P.obj(1320, 140 + 30, "prepend readscl")
P.wire(od, 0, pr, 0); P.wire(drop, 0, pr, 0); P.wire(pr, 0, v8, 0)
for b in (b12, b24, b31):
    P.wire(b, 0, v8, 0)
P.wire(b_use, 0, txt, 0)
pt = P.obj(1630, 290, "prepend scltext")
P.wire(txt, 0, pt, 0); P.wire(pt, 0, v8, 0)
for obj_, cmd in ((um, "setmode"), (fl_ton, "settonic"), (nb_win, "setwin"), (fl_gate, "setgate")):
    p_ = P.obj(1320, 600 + len(P.lines) % 7 * 2, f"prepend {cmd}")
    P.wire(obj_, 0, p_, 0); P.wire(p_, 0, v8, 0)
for k in range(8):
    pv = P.obj(1320 + k * 90, 650, f"prepend voice {k + 1}")
    ps = P.obj(1320 + k * 90, 680, f"prepend step {k + 1}")
    P.wire(tgs[k], 0, pv, 0); P.wire(pv, 0, v8, 0)
    P.wire(nbs[k], 0, ps, 0); P.wire(ps, 0, v8, 0)

# aggiornamenti dell'interfaccia
keys = ["scale", "cents", "pitch", "tonic", "win", "gate"] + [f"lab{k}" for k in range(1, 9)] + [f"step{k}" for k in range(1, 9)]
targets = [scl_info, scl_cents, pitch_info, fl_ton, nb_win, fl_gate] + labs + nbs
rt = P.obj(600, 860, "route " + " ".join(keys))
P.wire(v8, 1, rt, 0)
for k, tgt in enumerate(targets):
    s = P.obj(600 + (k % 8) * 100, 900 + (k // 8) * 30, "prepend set")
    P.wire(rt, k, s, 0); P.wire(s, 0, tgt, 0)

P.save("armonizzatore.maxpat", [60, 60, 720, 610], presentation=True)
