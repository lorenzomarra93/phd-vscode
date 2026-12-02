"""REAPER simulato per provare prova_P1_posizioni.lua fuori da REAPER (Lua 5.4 vero via lupa). 2 dic 2026.

Uso: python finto_reaper_prova_P1.py [1|2]   (1 = preset Octagon, 2 = Centered; serve lupa)
Controlla: parametri trovati per nome, un punto a gradino per cambio e per asse, azimut giusti per ogni
sorgente e ogni regione, regioni create (e non duplicate a un secondo lancio).
"""
import csv
import math
import sys
from pathlib import Path

import lupa.lua54 as lupa

ICST = Path(__file__).resolve().parents[2]
SCRIPT = ICST / "reaper/prova_P1_posizioni.lua"
CSV = ICST / "studio_dati/prova_P1_2026-12-02/sessione/sessione_posizioni.csv"
SCELTA = sys.argv[1] if len(sys.argv) > 1 else "1"
OFFSET = 22.5 if SCELTA == "1" else 0.0

# encoder simulato: 0 MasterGain, 1-9 distanza, poi per sorgente X, Y, Z, Gain, Mute (come l'AmbiEncoder_64)
PARAM = ["MasterGain"] + [f"Dist {i}" for i in range(1, 10)]
for s in range(1, 65):
    PARAM += [f"X {s}", f"Y {s}", f"Z {s}", f"Gain {s}", f"Mute {s}"]

env_punti = {}          # indice parametro -> lista di (t, v, forma)
regioni = []            # [num, t0, t1, nome]
console = []


class R:
    pass


def make_api(lua):
    api = lua.table()
    api["GetUserInputs"] = lambda titolo, n, cap, val: (True, SCELTA)
    api["GetUserFileNameForRead"] = lambda *a: (False, "")
    api["MB"] = lambda msg, tit, tipo: (console.append("MB: " + msg), 1)[1]
    api["CountTracks"] = lambda p: 2
    api["GetTrack"] = lambda p, i: i
    api["TrackFX_GetCount"] = lambda tr: 1
    api["TrackFX_GetFXName"] = lambda tr, i, s: (True, "VST3: AmbiEncoder_64 (ICST)" if tr == 1 else "ReaEQ")
    api["TrackFX_GetNumParams"] = lambda tr, i: len(PARAM) if tr == 1 else 10
    api["GetTrackName"] = lambda tr: (True, "MULTIENCODER_8SRC")
    api["TrackFX_GetParamName"] = lambda tr, fx, p, s: (True, PARAM[p] if tr == 1 else f"eq {p}")
    api["ShowConsoleMsg"] = lambda s: console.append(s)
    api["Undo_BeginBlock"] = lambda: None
    api["Undo_EndBlock"] = lambda *a: None
    api["PreventUIRefresh"] = lambda n: None
    api["UpdateArrange"] = lambda: None
    api["GetFXEnvelope"] = lambda tr, fx, p, crea: (env_punti.setdefault(p, []), p)[1]
    api["GetEnvelopeScalingMode"] = lambda env: 0
    api["ScaleToEnvelopeMode"] = lambda ms, v: v

    def cancella(env, a, b):
        env_punti[env][:] = [x for x in env_punti[env] if not (a <= x[0] <= b)]
    api["DeleteEnvelopePointRange"] = cancella
    api["InsertEnvelopePoint"] = lambda env, t, v, forma, tens, sel, nosort: env_punti[env].append((t, v, forma)) or True
    api["Envelope_SortPoints"] = lambda env: env_punti[env].sort(key=lambda x: x[0])

    def enum(p, i):
        if i < len(regioni):
            r = regioni[i]
            return (1, True, r[1], r[2], r[3], r[0], 0)
        return (0, False, 0, 0, "", 0, 0)
    api["EnumProjectMarkers3"] = enum

    def togli(p, num, isrgn):
        regioni[:] = [r for r in regioni if r[0] != num]
        return True
    api["DeleteProjectMarker"] = togli

    def aggiungi(p, isrgn, t0, t1, nome, idx, col):
        num = max([r[0] for r in regioni], default=0) + 1
        regioni.append([num, t0, t1, nome])
        return num
    api["AddProjectMarker2"] = aggiungi
    api["ColorToNative"] = lambda r, g, b: (b << 16) | (g << 8) | r
    return api


def lancia():
    lua = lupa.LuaRuntime(unpack_returned_tuples=True)
    lua.globals()["reaper"] = make_api(lua)
    codice = SCRIPT.read_text()
    # debug.getinfo deve dare il percorso dello script, come in REAPER
    lua.execute(f'local f = assert(load({lua.eval("string.format")("%q", codice)}, "@{SCRIPT}")); f()')


lancia()
lancia()     # secondo lancio: niente punti o regioni doppie

righe = list(csv.DictReader(open(CSV)))
errori = 0
for s in range(1, 5):
    px, py, pz = PARAM.index(f"X {s}"), PARAM.index(f"Y {s}"), PARAM.index(f"Z {s}")
    n_attesi = len(righe) + (1 if float(righe[0]["cambio_s"]) > 0 else 0)
    for p in (px, py, pz):
        if len(env_punti[p]) != n_attesi:
            print(f"ERRORE sorgente {s} param {PARAM[p]}: {len(env_punti[p])} punti, attesi {n_attesi}")
            errori += 1
        if any(f != 1 for _, _, f in env_punti[p]):
            print(f"ERRORE: punti non a gradino in {PARAM[p]}")
            errori += 1
    for r in righe:
        tc = float(r["cambio_s"])
        vx = [v for t, v, f in env_punti[px] if abs(t - tc) < 1e-9][-1]
        vy = [v for t, v, f in env_punti[py] if abs(t - tc) < 1e-9][-1]
        vz = [v for t, v, f in env_punti[pz] if abs(t - tc) < 1e-9][-1]
        x, y = 2 * vx - 1, 2 * vy - 1
        az = math.degrees(math.atan2(x, y)) % 360
        atteso = (OFFSET + 45 * int(r[f"d{s}"])) % 360
        if abs((az - atteso + 180) % 360 - 180) > 1e-6 or abs(math.hypot(x, y) - 1) > 1e-9 or abs(vz - 0.5) > 1e-12:
            print(f"ERRORE {r['regione']} sorgente {s}: azimut {az:.2f}, atteso {atteso:.2f}, raggio {math.hypot(x, y):.3f}")
            errori += 1
nomi = [r[3] for r in regioni]
if len(nomi) != len(righe) or len(set(nomi)) != len(nomi):
    print(f"ERRORE regioni: {len(nomi)} (attese {len(righe)}), doppie: {len(nomi) - len(set(nomi))}")
    errori += 1
print("".join(c for c in console if not c.startswith("MB:"))[-900:])
print(f"preset {SCELTA}: {len(righe)} cambi, {len(regioni)} regioni, errori {errori}")
sys.exit(1 if errori else 0)
