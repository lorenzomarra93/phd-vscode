"""Simulated REAPER for legame_v2_regola.lua v2.1 (8 Dec 2026): real Lua 5.4, real Python, real audio.

Audio: track1.wav / track2.wav of the 8 Dec test (Desktop/materiale per presentazione ICST).
Usage: <lupa venv>/bin/python finto_reaper_legame_v21.py
"""
import csv, math, sys
from pathlib import Path
import soundfile as sf
import lupa.lua54 as lupa

sys.path.insert(0, str(Path(__file__).resolve().parent))
import finto_reaper_legame as v1

SCRIPT = v1.ICST / "reaper/legame_v2_regola.lua"
SRC = Path("/Users/lorenzomarra/Desktop/materiale per presentazione ICST")
v1.audio[1] = sf.read(SRC / "track1.wav")[0].mean(axis=1)
v1.audio[2] = sf.read(SRC / "track2.wav")[0].mean(axis=1)
LOG = v1.PROG / "legame_v2_last_run.csv"

PAN = ["Link", "Measure", "Share", "Sensitivity", "Place A az", "Place B az", "d ov", "d sh", "link app", "az A", "az B",
       "Many", "One", "Join", "Split", "Dist A", "Dist B", "Height A", "Height B", "Taken"]
PRELUDE = (v1.PRELUDIO
           .replace("JS: Legame variabile - regola 1c (ICST 2026)", "JS: Variable link v2 - rule 1c (ICST 2026)")
           .replace('local pan_par = {"Legame","Misura","Condividono","Correzione","Percorso A","Percorso B","d sovr","d spost","legame app","az A","az B"}',
                    "local pan_par = {" + ",".join(f'"{p}"' for p in PAN) + "}")
           .replace('{nome = "VST3: AmbiEncoder_64 (ICST)", par = enc_par, val = {}}', '{nome = "VST3: AmbiEncoder_64 (ICST)", par = enc_par, val = ENC_VAL}')
           + "\nfunction R.TrackFX_SetParam(t, i, p, v) t.fx[i + 1].val[p + 1] = v return true end\n")


def enc_values(places):
    """places: [(az, r, z), (az, r, z)] for sources 1 and 2 -> encoder normalized values (X n, Y n, Z n, Gain n, Width n)."""
    val = [0.5] * 40
    for s, (az, r, z) in enumerate(places):
        val[5 * s + 0] = (r * math.sin(math.radians(az)) + 1) / 2
        val[5 * s + 1] = (r * math.cos(math.radians(az)) + 1) / 2
        val[5 * s + 2] = (z + 1) / 2
    return val


def run(name, panel, curves=None, enc=None, enc_curves=False, sel=(0.0, 32.0), answers=(), quiet=False):
    lua = lupa.LuaRuntime(unpack_returned_tuples=True)
    g = lua.globals()
    g.PY_CAMPIONI, g.PY_ESEGUI = v1.campioni, v1.esegui
    g.SEL0, g.SEL1 = sel
    g.PROGETTO = str(v1.PROG)
    g.PANNELLO_VAL = lua.table_from(panel)
    g.ENC_VAL = lua.table_from(enc or enc_values([(-30, 0.6, 0), (35, 0.6, 0)]))
    g.RISPOSTE = lua.table_from(list(answers))
    lua.execute(PRELUDE)
    for p, pts in (curves or {}).items():
        v1.curva(lua, "Regole", p, pts)
    if enc_curves:
        v1.curva(lua, "Multi-AmbiEncoder", 0, [(0, 0.1), (32, 0.1)])
    lua.execute(f"debug.getinfo = function() return {{ source = '@{SCRIPT.parent}/' }} end")
    f = lua.eval("function(src) local f, e = load(src, '@legame_v2_regola.lua') if not f then error(e) end return f end")(SCRIPT.read_text())
    f()
    print(f"===== {name}")
    if not quiet:
        print("\n".join(str(v) for v in g.CONSOLE.values()))
    rows = list(csv.DictReader(LOG.read_text().splitlines()[1:])) if LOG.exists() else []
    if LOG.exists():
        LOG.unlink()
    return rows, lua, g


def blocks(rows):
    import numpy as np
    t = np.array([float(r["time_s"]) for r in rows])
    out = []
    for a, b in [(0.5, 3.5), (4.5, 5.5), (6.5, 7.5), (8.5, 9.5), (10.5, 13.5), (14.6, 15.4), (16.6, 19.4), (21, 32)]:
        m = (t >= a) & (t <= b)
        sel = [r for r, k in zip(rows, m) if k]
        med = lambda key: float(np.median([float(r[key]) for r in sel]))
        out.append(f"  {a:4.1f}-{b:4.1f}s  s {med('similarity'):.2f}  g {med('window'):.2f}  L {med('link'):.2f}  angle {med('applied_separation'):6.1f}"
                   f"  dist A {med('dist_A'):.2f} B {med('dist_B'):.2f}")
    print("\n".join(out))


def first_move(rows, after, before):
    """time at which the applied angle starts to change near a change of the material at `after`."""
    base = None
    for r in rows:
        t = float(r["time_s"])
        if before <= t <= after + 2:
            v = float(r["applied_separation"])
            if base is None:
                base = v
            elif abs(v - base) > 1.0:
                return t
    return None


if __name__ == "__main__":
    # panel: link, measure, share, sens(unused), place A az, place B az, 5 hidden, many, one, join, split, dist A, dist B, h A, h B, taken
    P0 = [1, 0, 0, 1, -30, 30, 0, 0, 0, 0, 0, 0.35, 0.85, 1.0, 0.3, 1, 1, 0, 0, 0]

    r, lua, g = run("1. first run: places taken from the encoder (A -30 r0.6, B +35 r0.6)", P0)
    blocks(r)
    pv = g.TP.fx[1].val
    print("  panel after the run: place A", pv[5], "B", pv[6], "dist", pv[16], pv[17], "taken", pv[20])

    # 2. places as in the 8 Dec project: +-75, distance 1, taken; times 0 to compare windows
    P = list(P0); P[4], P[5], P[19] = -75, 75, 1; P[13], P[14] = 0, 0
    r2, *_ = run("2. places +-75 r1 (as in the video), window 0.35/0.85, times 0", P, quiet=True)
    blocks(r2)

    # 3. timing: when does the angle start to move around the change at 14 s and at 20 s?
    P = list(P0); P[4], P[5], P[19] = -75, 75, 1
    r3, *_ = run("3. times join 1 s / split 0.3 s: causal", P, quiet=True)
    blocks(r3)
    def opens(rows, a, b):
        prev = None
        for x in rows:
            t = float(x["time_s"])
            if a <= t <= b:
                v = float(x["applied_separation"])
                if prev is not None and v > prev + 0.05:
                    return t
                prev = v
    print("  material starts to glide at ~13.1 s, angle starts closing at", first_move(r3, 14, 12.8))
    print("  material splits at 15.95 s, angle starts opening at", opens(r3, 15.0, 17.0))
    print("  material starts to glide at ~19.5 s, angle starts closing at", first_move(r3, 20, 19.0))

    # 4. encoder already has curves: places not taken
    run("4. encoder with curves: places not taken", P0, enc_curves=True)

    # 5. contradiction
    P = list(P0); P[0] = -1; P[4], P[5], P[19] = -75, 75, 1; P[13], P[14] = 0, 0
    r5, *_ = run("5. contradiction (Link -1)", P, quiet=True)
    blocks(r5)

    # 6. link 0: must coincide with the places
    P = list(P0); P[0] = 0; P[4], P[5], P[19] = -60, 40, 1; P[15], P[16], P[17] = 0.5, 0.8, 0.3
    r6, *_ = run("6. link 0: at the places", P, quiet=True)
    err = max(abs(float(x["az_A"]) + 60) + abs(float(x["az_B"]) - 40) + abs(float(x["dist_A"]) - 0.5) + abs(float(x["dist_B"]) - 0.8)
              + abs(float(x["height_A"]) - 0.3) for x in r6)
    print("  max error with link 0:", err)

    # 7. the 8 Dec case: encoder sources at the centre after deleting their lanes
    r7, lua7, g7 = run("7. encoder sources at the centre: not taken", P0, enc=enc_values([(0, 0.0, 0), (0, 0.0, 0)]))
    print("  panel taken flag:", g7.TP.fx[1].val[20], " dist A/B:", g7.TP.fx[1].val[16], g7.TP.fx[1].val[17])
    # 8. panel already taken with distance 0 (state left by the run of 12:25): Yes -> distances 1
    P = list(P0); P[4], P[5], P[19] = -75, 75, 1; P[15], P[16] = 0, 0
    r8, lua8, g8 = run("8. places at distance 0, answer Yes", P, answers=[6], quiet=True)
    print("  dist A/B after:", g8.TP.fx[1].val[16], g8.TP.fx[1].val[17])
    blocks(r8)
    x = v1.leggi_env(lua8, "Multi-AmbiEncoder|0|0")
    print("  encoder X 1:", len(x), "points, min", min(v for _, v in x), "max", max(v for _, v in x))
