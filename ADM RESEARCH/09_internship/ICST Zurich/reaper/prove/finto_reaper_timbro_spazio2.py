"""REAPER simulato per provare timbro_spazio2.lua fuori da REAPER (Lua 5.4 vero, Python vero, audio vero:
le tracce di suoni_prova/eventi_2026-11-26). 3 dicembre 2026. Riusa il REAPER finto della v1.

Uso: python finto_reaper_timbro_spazio2.py   (serve lupa: vedi timbro_spazio2_LEGGIMI.md)
"""
from pathlib import Path

import numpy as np

import finto_reaper_timbro_spazio as f1

ICST = Path(__file__).resolve().parents[2]
SCRIPT = ICST / "reaper/timbro_spazio2.lua"
f1.PROG = Path(__file__).resolve().parent / "progetto_timbro_spazio2"

PAN_PAR = ["Modo", "Regola Distanza", "Regola Segui", "Forza", "Transizione", "Sensibilita", "Ritardo", "Carrier",
           "Prima sorgente", "Brillantezza", "Tenuta", "Categorie", "Vista"] + \
          [f"Distanza {q}" for q in range(6)] + [f"Segui {q}" for q in range(6)] + ["Cavo Distanza", "Cavo Segui"]
lua_par = "{" + ",".join(f'"{p}"' for p in PAN_PAR) + "}"
f1.PRELUDIO = f1.PRELUDIO.replace(
    'local pan_par = {"Modo","Regola","Forza","Transizione","Sensibilita","Asse X","Asse Y",\n'
    '                 "Solo l\'angolo","Prima sorgente","Brillantezza","Asse Z","Tenuta","Categorie"}',
    f"local pan_par = {lua_par}").replace(
    '"JS: Timbro e spazio (ICST 2026)"', '"JS: Timbro e spazio 2 · carrier (ICST 2026)"') + r"""
local gp = R.TrackFX_GetParam
function R.TrackFX_GetParam(t, i, p)
  local v = gp(t, i, p)
  if t == TP and p == 7 then return v, 0, 8 end
  return v, 0, 1
end
function R.GetCursorPosition() return CURSORE or 0 end
"""
assert "Timbro e spazio 2" in f1.PRELUDIO and "Cavo Segui" in f1.PRELUDIO


def leggi_ris(prog):
    import csv
    righe = [r for r in (prog / "timbro_spazio2_analisi/risultato.csv").read_text().splitlines() if not r.startswith("#")]
    return list(csv.DictReader(righe))


if __name__ == "__main__":
    P = f1.Progetto()
    NT = 4
    # base: la sorgente 1 gira su un arco (da -160 a -40 gradi in 30 s, raggio 0,8, Z 0); le altre ferme dietro
    for k in range(8):
        az = np.radians(-157.5 + 45 * k)
        P.enc_val[k * 4 + 0] = (0.8 * np.sin(az) + 1) / 2
        P.enc_val[k * 4 + 1] = (0.8 * np.cos(az) + 1) / 2
        P.enc_val[k * 4 + 2] = 0.5
    gesto = [(t, (0.8 * np.sin(np.radians(-160 + 4 * t)) + 1) / 2, (0.8 * np.cos(np.radians(-160 + 4 * t)) + 1) / 2,
              0.5 + 0.2 * np.sin(t / 3)) for t in np.arange(0, 30.01, 1.0)]
    P.envs["Multi-AmbiEncoder|0|0"] = [(t, x, 0, 0) for t, x, y, z in gesto]
    P.envs["Multi-AmbiEncoder|0|1"] = [(t, y, 0, 0) for t, x, y, z in gesto]
    P.envs["Multi-AmbiEncoder|0|2"] = [(t, z, 0, 0) for t, x, y, z in gesto]

    # cursori: modo, regola_dist, regola_segui, forza, transizione, sensibilita, ritardo, carrier, prima, brill,
    # tenuta, categorie, vista, 6 pesi Distanza, 6 pesi Segui, cavo Distanza, cavo Segui
    pan = [0, 0.8, 1.0, 1.0, 300, 0.8, 1500, 1, 1, 0, 2000, 0, 0,
           0, 1, 1, 0, 0, 0,
           1, 1, 0, 0, 0, 0,
           0, 1]

    P.lancia(SCRIPT, pan, sel=(2.0, 26.0), ntracce=NT, titolo="1. MOSTRA, carrier 1 fisso, solo Segui")
    print("  gmem serie", P.gmem.get(0), "N", P.gmem.get(1), "punti", P.gmem.get(2), "carrier al punto 0:", P.gmem.get(600000),
          " legame 2 al punto 100:", round(P.gmem.get(480000 + 100 * NT + 1, -9), 3))
    pan[0] = 1
    P.lancia(SCRIPT, pan, sel=(2.0, 26.0), ntracce=NT, titolo="2. APPLICA, carrier 1, Segui (attacco + brillantezza)")
    r = leggi_ris(f1.PROG)
    for k in (2, 3, 4):
        L = np.mean([float(x[f"legame{k}"]) for x in r])
        tau = np.mean([float(x[f"ritardo{k}"]) for x in r])
        print(f"  sorgente {k}: legame medio {L:.2f}, ritardo medio {tau:.2f} s, punti Z scritti {len(P.curva(k, 'Z'))}")
    print("  carrier 1 intatto:", P.curva(1, "X")[:3] == P.envs["Multi-AmbiEncoder|0|0"][:3])

    # 3. carrier automatizzato: 1 fino a 14 s, poi 3 (valori normalizzati 0..1 su 0..8, forma quadra)
    P.envs["Regole|0|7"] = [(0.0, 1 / 8, 1, 0), (14.0, 3 / 8, 1, 0), (30.0, 3 / 8, 1, 0)]
    pan[7] = 1  # al cursore di modifica (0 s) il cursore vale 1
    pan[25] = 1  # anche la Distanza dal carrier
    P.lancia(SCRIPT, pan, sel=(2.0, 26.0), ntracce=NT, titolo="3. carrier automatizzato 1 -> 3, Distanza e Segui dal carrier")
    r = leggi_ris(f1.PROG)
    cs = sorted({x["carrier"] for x in r})
    print("  carrier nel risultato:", cs, " punti con carrier 3:", sum(x["carrier"] == "3" for x in r))
    print("  registro:", (f1.PROG / "timbro_spazio2_analisi/registro/registro.csv").read_text().splitlines()[-1][:160])
