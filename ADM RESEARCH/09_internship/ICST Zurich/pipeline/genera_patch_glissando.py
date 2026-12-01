"""Genera la patch Max per il passaggio continuo A → B con fluid.audiotransport~.

La patch suona insieme A (clarinetto) e B (sinusoide), porta l'interpolazione da 0 a 1
con una rampa continua e registra il risultato. Va salvata nella stessa cartella dei file
A_clarinetto.wav, B_sinusoide.wav, B_sinusoide_stessa_nota.wav.

Uso: python genera_patch_glissando.py CARTELLA_PATCH CARTELLA_USCITA
"""
import json
import sys
from pathlib import Path

cartella = Path(sys.argv[1])
uscita = Path(sys.argv[2])
file_uscita = f'Macintosh HD:{uscita}/clarinetto_glissando.wav'

boxes, lines = [], []


def box(id_, cls, rect, text=None, ins=1, outs=0, outtype=None, **extra):
    b = {"id": id_, "maxclass": cls, "numinlets": ins, "numoutlets": outs,
         "patching_rect": rect}
    if outtype is not None:
        b["outlettype"] = outtype
    if text is not None:
        b["text"] = text
    b.update(extra)
    boxes.append({"box": b})


def obj(id_, text, rect, ins, outs, outtype):
    box(id_, "newobj", rect, text, ins, outs, outtype)


def msg(id_, text, rect):
    box(id_, "message", rect, text, 2, 1, [""])


def com(id_, text, rect, **extra):
    box(id_, "comment", rect, text, 1, 0, None, **extra)


def link(a, ao, b, bi):
    lines.append({"patchline": {"source": [a, ao], "destination": [b, bi]}})


# testi
com("c-titolo", "Clarinetto → sinusoide: glissando continuo con fluid.audiotransport~",
    [20, 10, 600, 24], fontsize=16)
com("c-istr", "1. Premi START: accende l'audio, suona A e B insieme, fa la rampa e registra. "
    "2. Il file va in output/clarinetto_glissando.wav (cambia il nome nel messaggio 'open' "
    "per non sovrascrivere). 3. Per la versione alla stessa nota premi prima 'B = stessa nota'.",
    [20, 40, 760, 48])

# comando di avvio e ordine degli eventi (da destra a sinistra)
box("start", "button", [20, 100, 40, 40], None, 1, 1, ["bang"])
com("c-start", "START", [65, 110, 60, 20])
# prima si accende l'audio; il file si apre 300 ms dopo, quando Max conosce già la
# frequenza di campionamento (aprendolo insieme, l'intestazione usciva sbagliata)
obj("avvio", "t b b", [20, 150, 60, 22], 1, 2, ["bang", "bang"])
link("start", 0, "avvio", 0)
msg("dsp", "; dsp start", [470, 150, 80, 22])
msg("interp0", "interpolation 0.", [360, 150, 100, 22])
link("avvio", 1, "dsp", 0)
link("avvio", 1, "interp0", 0)
obj("attesa", "delay 300", [20, 180, 70, 22], 2, 1, ["bang"])
link("avvio", 0, "attesa", 0)
obj("trig", "t b b b b", [20, 210, 300, 22], 1, 4, ["bang"] * 4)
link("attesa", 0, "trig", 0)

msg("open", f'samptype float32, open "{file_uscita}"', [470, 250, 420, 22])
link("trig", 3, "open", 0)

msg("rec1", "1", [400, 300, 30, 22])
msg("play", "start", [250, 300, 45, 22])
link("trig", 2, "rec1", 0)
link("trig", 2, "play", 0)

obj("hold", "delay 500", [140, 250, 70, 22], 2, 1, ["bang"])
msg("rampa", "0., 1. 4500", [140, 280, 90, 22])
obj("line", "line 0. 5", [140, 310, 80, 22], 3, 2, ["", "bang"])
box("valore", "flonum", [140, 340, 70, 22], None, 1, 2, ["", "bang"], format=6)
msg("setinterp", "interpolation $1", [140, 370, 110, 22])
link("trig", 1, "hold", 0)
link("hold", 0, "rampa", 0)
link("rampa", 0, "line", 0)
link("line", 0, "valore", 0)
link("valore", 0, "setinterp", 0)
com("c-rampa", "tenuta su A 500 ms, poi rampa di 4500 ms (modificabile)", [235, 280, 220, 34])

obj("fine", "delay 5524", [20, 250, 80, 22], 2, 1, ["bang"])
msg("stop", "stop", [20, 280, 40, 22])
msg("rec0", "0", [70, 280, 30, 22])
link("trig", 0, "fine", 0)
link("fine", 0, "stop", 0)
link("fine", 0, "rec0", 0)

# sorgenti
obj("bufA", "buffer~ A A_clarinetto.wav", [560, 330, 190, 22], 1, 2, ["float", "bang"])
obj("bufB", "buffer~ B B_sinusoide.wav", [560, 365, 190, 22], 1, 2, ["float", "bang"])
msg("Bnota", "replace B_sinusoide_stessa_nota.wav", [770, 330, 230, 22])
msg("Btua", "replace B_sinusoide.wav", [770, 365, 160, 22])
com("c-B", "B = stessa nota / B = tua sinusoide", [770, 395, 230, 20])
link("Bnota", 0, "bufB", 0)
link("Btua", 0, "bufB", 0)

obj("playA", "play~ A", [250, 400, 60, 22], 1, 2, ["signal", "bang"])
obj("playB", "play~ B", [330, 400, 60, 22], 1, 2, ["signal", "bang"])
link("play", 0, "playA", 0)
link("play", 0, "playB", 0)
link("stop", 0, "playA", 0)
link("stop", 0, "playB", 0)

obj("at", "fluid.audiotransport~ @maxfftsize 16384 @fftsettings 4096 256 16384",
    [140, 450, 430, 22], 2, 2, ["signal", ""])
# tre impostazioni da confrontare: salto piccolo = aggiornamenti frequenti,
# FFT più grande della finestra = passi d'altezza più fini (meno scalini nei gravi)
msg("fft1", "fftsettings 4096 1024 4096", [600, 490, 190, 22])
msg("fft2", "fftsettings 4096 256 16384", [600, 515, 190, 22])
msg("fft3", "fftsettings 8192 256 16384", [600, 540, 190, 22])
com("c-fft2", "prima (a scalini) / liscia (predefinita) / più morbida, attacchi più sfumati",
    [795, 500, 220, 48])
for m in ("fft1", "fft2", "fft3"):
    link(m, 0, "at", 0)
link("setinterp", 0, "at", 0)
link("interp0", 0, "at", 0)
link("playA", 0, "at", 0)
link("playB", 0, "at", 1)
com("c-fft", "salto 256 e FFT 16384: glissando senza scalini",
    [580, 450, 300, 34])

obj("gain", "*~ 0.8", [140, 500, 50, 22], 2, 1, ["signal"])
link("at", 0, "gain", 0)
obj("rec", "sfrecord~ 1", [400, 540, 80, 22], 1, 1, ["signal"])
link("gain", 0, "rec", 0)
link("open", 0, "rec", 0)
link("rec1", 0, "rec", 0)
link("rec0", 0, "rec", 0)
box("dac", "ezdac~", [140, 540, 45, 45], None, 2, 0, [])
link("gain", 0, "dac", 0)
link("gain", 0, "dac", 1)

patch = {"patcher": {
    "fileversion": 1,
    "appversion": {"major": 9, "minor": 0, "revision": 0, "architecture": "x64", "modernui": 1},
    "classnamespace": "box",
    "rect": [80, 80, 1040, 640],
    "default_fontsize": 12.0,
    "boxes": boxes,
    "lines": lines,
}}
out = cartella / "glissando_audiotransport.maxpat"
out.write_text(json.dumps(patch, indent=1, ensure_ascii=False))
print(out)
