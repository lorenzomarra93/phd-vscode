"""Genera colore_comune_4.maxpat (26 novembre 2026). Uso: python genera_patch.py

Quattro ingressi (adc~ 1-4, oppure quattro file con sfplay~) -> fluid.melbands~ (24 bande, FFT 4096, hop 1024)
-> [js colore_comune.js] -> [udpsend] (OSC) + grafica.
"""
import json
from pathlib import Path

boxes, lines = [], []


def box(maxclass, rect, text=None, ni=1, no=0, ot=None, **extra):
    i = f"obj-{len(boxes) + 1}"
    b = {"id": i, "maxclass": maxclass, "numinlets": ni, "numoutlets": no, "patching_rect": rect}
    if text is not None:
        b["text"] = text
    if ot is not None:
        b["outlettype"] = ot
    b.update(extra)
    boxes.append({"box": b})
    return i


def linea(a, ao, b, bi):
    lines.append({"patchline": {"source": [a, ao], "destination": [b, bi]}})


def commento(rect, testo, **extra):
    return box("comment", rect, testo, ni=1, no=0, **extra)


commento([20, 12, 900, 22], "Colore in comune in tempo reale fra 4 suoni -> OSC  (ICST, 26 novembre 2026)",
         fontsize=16.0, fontface=1)
commento([20, 36, 1000, 34], "Stessa misura dell'analisi offline (somiglianza.py): energia per banda, soglia -60 dB, ^0,23, "
         "profilo normalizzato, somma dei minimi. Bande mel di FluCoMa al posto delle Bark. Uscita OSC: /colore/12 ... /colore/34 "
         "e /spostamento/12 ... (0..1).", linecount=2)

dac = box("ezadc~", [20, 80, 45, 45], ni=1, no=0)
commento([70, 92, 200, 20], "accendi l'audio")
adc = box("newobj", [20, 140, 230, 22], "adc~ 1 2 3 4", ni=1, no=4, ot=["signal", "signal", "signal", "signal"])
commento([260, 140, 400, 20], "ingressi 1-4 della scheda audio (oppure i file qui sotto)")

melb = []
x0 = 20
for k in range(4):
    x = x0 + k * 250
    opn = box("message", [x, 190, 40, 22], "open", ni=2, no=1, ot=[""])
    tog = box("toggle", [x + 46, 190, 24, 24], ni=1, no=1, ot=["int"], parameter_enable=0)
    lp = box("message", [x + 76, 190, 44, 22], "loop 1", ni=2, no=1, ot=[""])
    sfp = box("newobj", [x, 226, 120, 22], "sfplay~ 1", ni=2, no=2, ot=["signal", "bang"])
    commento([x + 126, 190, 110, 34], f"file di prova {k + 1}: open, poi play", linecount=2)
    linea(opn, 0, sfp, 0)
    linea(tog, 0, sfp, 0)
    linea(lp, 0, sfp, 0)
    m = box("newobj", [x, 280, 236, 22],
            "fluid.melbands~ 24 @numbands 24 @minfreq 40 @maxfreq 16000 @fftsettings 4096 1024 4096",
            ni=1, no=1, ot=["list"], linecount=3)
    m_rect_note = commento([x, 336, 230, 20], f"suono {k + 1}: 24 bande")
    linea(adc, k, m, 0)
    linea(sfp, 0, m, 0)
    melb.append(m)

js = box("newobj", [20, 380, 980, 22], "js colore_comune.js", ni=4, no=2, ot=["", ""])
for k, m in enumerate(melb):
    linea(m, 0, js, k)

# impostazioni
impost = [("liscio 1", "lisciatura 1 s (come l'offline)"), ("liscio 0.3", "piu' reattivo"), ("soglia -60", "pavimento rispetto alla banda piu' forte"),
          ("gate -70", "silenzio sotto -70 dBFS: tiene l'ultimo profilo"), ("reset", ""), ("stampa", "impostazioni nella Max Console")]
y = 430
for t, c in impost:
    mb = box("message", [20, y, 80, 22], t, ni=2, no=1, ot=[""])
    linea(mb, 0, js, 0)
    if c:
        commento([106, y, 300, 20], c)
    y += 28

# OSC
host = box("message", [480, 430, 150, 22], "host 127.0.0.1, port 9001", ni=2, no=1, ot=[""])
udp = box("newobj", [480, 470, 160, 22], "udpsend 127.0.0.1 9001", ni=1, no=0)
commento([650, 430, 360, 48], "OSC: un indirizzo per coppia, un numero 0..1. In REAPER: Preferences > Control/OSC/web, "
         "poi Learn sul parametro.", linecount=3)
linea(js, 0, udp, 0)
linea(host, 0, udp, 0)

# grafica
ms = box("multislider", [480, 520, 240, 120], ni=1, no=2, ot=["", ""], size=6, setminmax=[0.0, 1.0], setstyle=1,
         orientation=0, candicane2=[0.145, 0.629, 0.886, 1.0])
linea(js, 1, ms, 0)
unp = box("newobj", [740, 520, 260, 22], "unpack 0. 0. 0. 0. 0. 0.", ni=1, no=6, ot=["float"] * 6)
linea(js, 1, unp, 0)
for i, nome in enumerate(["1-2", "1-3", "1-4", "2-3", "2-4", "3-4"]):
    f = box("flonum", [740 + i * 44, 556, 42, 22], ni=1, no=2, ot=["", "bang"], format=6)
    linea(unp, i, f, 0)
    commento([740 + i * 44, 582, 42, 20], nome)
commento([480, 646, 520, 20], "colore in comune delle 6 coppie (1 = stesso profilo, 0 = nessuna banda in comune)")

patch = {"patcher": {
    "fileversion": 1,
    "appversion": {"major": 9, "minor": 0, "revision": 0, "architecture": "x64", "modernui": 1},
    "classnamespace": "box", "rect": [80, 80, 1060, 700], "bglocked": 0, "openinpresentation": 0,
    "default_fontsize": 12.0, "default_fontface": 0, "default_fontname": "Arial", "gridonopen": 1,
    "gridsize": [15.0, 15.0], "gridsnaponopen": 1, "objectsnaponopen": 1, "statusbarvisible": 2,
    "toolbarvisible": 1, "boxes": boxes, "lines": lines}}
out = Path(__file__).resolve().parent / "colore_comune_4.maxpat"
out.write_text(json.dumps(patch, indent=1, ensure_ascii=False))
print(f"scritto {out.name}: {len(boxes)} oggetti, {len(lines)} collegamenti")
