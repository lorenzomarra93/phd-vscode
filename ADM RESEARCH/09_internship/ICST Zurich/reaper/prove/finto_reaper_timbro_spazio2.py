"""REAPER simulato per provare timbro_spazio2.lua fuori da REAPER (Lua 5.4 vero, Python vero, audio vero:
le tracce di suoni_prova/eventi_2026-11-26). 3 dicembre 2026, versione semplice. Riusa il REAPER finto della v1.

Uso: python finto_reaper_timbro_spazio2.py   (serve lupa: vedi timbro_spazio2_LEGGIMI.md)
"""
from pathlib import Path

import numpy as np

import finto_reaper_timbro_spazio as f1

ICST = Path(__file__).resolve().parents[2]
SCRIPT = ICST / "reaper/timbro_spazio2.lua"
f1.PROG = Path(__file__).resolve().parent / "progetto_timbro_spazio2"

PAN_PAR = ["Modo", "Regola", "Forza", "Transizione", "Sensibilita", "Tenuta", "Ritardo", "Carrier", "Segui",
           "Prima sorgente", "Centro", "Peso sovrapposizione", "Peso dinamica", "Peso centroide", "Peso rumorosita"]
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
  if t == TP and p == 1 then return v, -1, 1 end
  return v, 0, 1
end
function R.GetCursorPosition() return CURSORE or 0 end
-- forma quadra (1) come in REAPER: il valore resta fino al punto dopo
local ev = R.Envelope_Evaluate
function R.Envelope_Evaluate(e, t)
  local p = e.pts
  for i = 1, #p - 1 do
    if t >= p[i][1] and t < p[i + 1][1] and p[i][3] == 1 then return 0, p[i][2] end
  end
  return ev(e, t)
end
-- senza selezione temporale, nemmeno tracce selezionate (prova del ripiego)
local cst = R.CountSelectedTracks
function R.CountSelectedTracks(p) if SEL1 - SEL0 < 0.01 then return 0 end return cst(p) end
"""
assert "Timbro e spazio 2" in f1.PRELUDIO and "Peso rumorosita" in f1.PRELUDIO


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

    # cursori: modo, regola, forza, transizione, sensibilita, tenuta, ritardo, carrier, segui, prima, centro,
    # pesi: sovrapposizione, dinamica, centroide/f0, rumorosita
    pan = [0, 0.8, 1.0, 300, 0.8, 2000, 1500, 1, 0, 1, 0, 1, 0, 0, 0]

    P.lancia(SCRIPT, pan, sel=(2.0, 26.0), ntracce=NT, titolo="1. MOSTRA, carrier spento, solo sovrapposizione")
    print("  gmem serie", P.gmem.get(0), "N", P.gmem.get(1), "stati", P.gmem.get(5), "carrier al punto 0:", P.gmem.get(600000),
          " ov 1-2 allo stato 0:", round(P.gmem.get(700000 + 0 * 64 + 0 * 8 + 1, -9), 3))

    pan[0] = 1
    pan[12] = 1  # spina anche sulla dinamica
    P.lancia(SCRIPT, pan, sel=(2.0, 26.0), ntracce=NT, titolo="2. APPLICA, carrier spento, sovrapposizione + dinamica")
    r = leggi_ris(f1.PROG)
    print("  scarto medio per sorgente:", [round(np.mean([float(x[f"scarto{k}"]) for x in r]), 3) for k in range(1, NT + 1)])

    pan[8] = 1  # segui il carrier 1
    P.lancia(SCRIPT, pan, sel=(2.0, 26.0), ntracce=NT, titolo="3. APPLICA, segui il carrier 1, ritardo massimo 1,5 s")
    r = leggi_ris(f1.PROG)
    for k in (2, 3, 4):
        L = np.mean([float(x[f"legame{k}"]) for x in r])
        tau = np.mean([float(x[f"ritardo{k}"]) for x in r])
        print(f"  sorgente {k}: legame medio {L:.2f}, ritardo medio {tau:.2f} s, punti Z scritti {len(P.curva(k, 'Z'))}")
    print("  carrier 1 intatto:", P.curva(1, "X")[:3] == P.envs["Multi-AmbiEncoder|0|0"][:3])

    # 4. carrier automatizzato: 1 fino a 14 s, poi 3 (valori normalizzati 0..1 su 0..8, forma quadra), f0 al posto del centroide
    P.envs["Regole|0|7"] = [(0.0, 1 / 8, 1, 0), (14.0, 3 / 8, 1, 0), (30.0, 3 / 8, 1, 0)]
    pan[10] = 1
    P.lancia(SCRIPT, pan, sel=(2.0, 26.0), ntracce=NT, titolo="4. carrier automatizzato 1 -> 3, f0")
    r = leggi_ris(f1.PROG)
    print("  carrier nel risultato:", sorted({x["carrier"] for x in r}), " punti con carrier 3:", sum(x["carrier"] == "3" for x in r))

    # 5. nessuna selezione (come dal pulsante CALCOLA senza selezione): usa tempo e tracce dell'ultimo calcolo
    P.lancia(SCRIPT, pan, sel=(0.0, 0.0), ntracce=NT, titolo="5. senza selezione: ripiego sull'ultimo calcolo")
    print("  serie", P.gmem.get(0), "N", P.gmem.get(1), "t0", P.gmem.get(3), "t1", P.gmem.get(13))
    print("  registro:", (f1.PROG / "timbro_spazio2_analisi/registro/registro_semplice.csv").read_text().splitlines()[-1][:160])

    # 6.-8. (v2.2, 7 dic) Regola automatizzata da +1 a -1 fra 2 e 26 s: il risultato deve passare da accordo a contraddizione
    def guadagno(r):
        n = len(r)
        d = [float(x["accordo_finale"]) - float(x["accordo_base"]) for x in r]
        return round(float(np.mean(d[: n // 3])), 3), round(float(np.mean(d[-n // 3:])), 3)

    pan[8] = 0
    pan[1] = 0.8
    P.envs.pop("Regole|0|1", None)
    P.lancia(SCRIPT, pan, sel=(2.0, 26.0), ntracce=NT, titolo="6a. riferimento: Regola fissa +0,8, nessuna automazione")
    print("  guadagno d'accordo (primo terzo, ultimo terzo):", guadagno(leggi_ris(f1.PROG)))

    f1.PRELUDIO += "\nCURSORE = 20\n"
    P.envs["Regole|0|1"] = [(2.0, 1.0, 0, 0), (26.0, 0.0, 0, 0)]      # normalizzati: +1 -> -1
    pan[1] = -0.5                                                       # il cursore a 20 s vale -0,5
    P.lancia(SCRIPT, pan, sel=(2.0, 26.0), ntracce=NT, titolo="6b. Regola automatizzata +1 -> -1 (valori normalizzati), carrier spento")
    print("  guadagno d'accordo (primo terzo, ultimo terzo):", guadagno(leggi_ris(f1.PROG)))
    print("  regola.csv:", (f1.PROG / "timbro_spazio2_analisi/regola.csv").read_text().splitlines()[1:3], "...")

    P.envs["Regole|0|1"] = [(2.0, 1.0, 0, 0), (26.0, -1.0, 0, 0)]     # valori veri
    P.lancia(SCRIPT, pan, sel=(2.0, 26.0), ntracce=NT, titolo="7. stessa curva in valori veri (-1..1)")
    print("  guadagno d'accordo (primo terzo, ultimo terzo):", guadagno(leggi_ris(f1.PROG)))

    pan[8] = 1
    P.envs["Regole|0|7"] = [(0.0, 1 / 8, 1, 0), (30.0, 1 / 8, 1, 0)]
    P.lancia(SCRIPT, pan, sel=(2.0, 26.0), ntracce=NT, titolo="8. curva della Regola con il carrier 1 acceso")
    r = leggi_ris(f1.PROG)
    print("  guadagno d'accordo (primo terzo, ultimo terzo):", guadagno(r))
    print("  registro:", (f1.PROG / "timbro_spazio2_analisi/registro/registro_semplice.csv").read_text().splitlines()[0][-40:],
          "|", (f1.PROG / "timbro_spazio2_analisi/registro/registro_semplice.csv").read_text().splitlines()[-1][-60:])

