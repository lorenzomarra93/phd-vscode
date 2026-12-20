"""REAPER simulato per provare timbro_spazio3.lua fuori da REAPER (Lua 5.4 vero, Python vero, audio vero:
le tracce di suoni_prova/eventi_2026-11-26). 8 dicembre 2026. Riusa il REAPER finto della v1.

Uso: python finto_reaper_timbro_spazio3.py   (serve lupa: vedi timbro_spazio3_LEGGIMI.md)
"""
import csv
import math
from pathlib import Path

import numpy as np

import finto_reaper_timbro_spazio as f1

ICST = Path(__file__).resolve().parents[2]
SCRIPT = ICST / "reaper/timbro_spazio3.lua"
f1.PROG = Path(__file__).resolve().parent / "progetto_timbro_spazio3"
CART = f1.PROG / "timbro_spazio3_analisi"

PAN_PAR = ["Modo", "Modulo 1", "Forza 1", "Asse X", "Asse Y", "Asse Z", "Verso X", "Verso Y", "Verso Z",
           "Neutro X", "Neutro Y", "Neutro Z", "Brillantezza", "Modulo 2", "Regola", "Forza 2", "Sensibilita",
           "Unione", "Separazione", "Segui", "Carrier", "Ritardo", "Prima sorgente"] + [f"Escursione {k}" for k in range(1, 9)] + ["Rilascio",
           "Modulo 3", "Regola 3", "Forza 3", "Sensibilita 3", "Unione 3", "Separazione 3", "Finestra 3",
           "Mappa", "Calibrazione", "Lisciatura", "Rotazione", "Quota", "Relativa 2", "Relativa 3"]   # v3g, 20 dic
lua_par = "{" + ",".join(f'"{p}"' for p in PAN_PAR) + "}"
f1.PRELUDIO = f1.PRELUDIO.replace(
    'local pan_par = {"Modo","Regola","Forza","Transizione","Sensibilita","Asse X","Asse Y",\n'
    '                 "Solo l\'angolo","Prima sorgente","Brillantezza","Asse Z","Tenuta","Categorie"}',
    f"local pan_par = {lua_par}").replace(
    '"JS: Timbro e spazio (ICST 2026)"', '"JS: Timbro e spazio 3 (ICST 2026)"') + r"""
local gp = R.TrackFX_GetParam
function R.TrackFX_GetParam(t, i, p)
  local v = gp(t, i, p)
  if t == TP and p == 20 then return v, 0, 8 end
  if t == TP and p == 14 then return v, -1, 1 end
  return v, 0, 1
end
function R.GetCursorPosition() return CURSORE or 0 end
local ev = R.Envelope_Evaluate
function R.Envelope_Evaluate(e, t)
  local p = e.pts
  for i = 1, #p - 1 do
    if t >= p[i][1] and t < p[i + 1][1] and p[i][3] == 1 then return 0, p[i][2] end
  end
  return ev(e, t)
end
local cst = R.CountSelectedTracks
function R.CountSelectedTracks(p) if SEL1 - SEL0 < 0.01 then return 0 end return cst(p) end
-- tasto del pannello come lo passa l'ascoltatore: modo 0 = Preview, 1 = WRITE, -1 = lanciato da Actions
if PANNELLO_VAL[1] >= 0 then TIMBRO3_TASTO = PANNELLO_VAL[1] end
"""
assert "Timbro e spazio 3" in f1.PRELUDIO and "Escursione 8" in f1.PRELUDIO

#        modo m1 forza1 ax ay az vx vy vz  nx   ny   nz  brill m2 regola forza2 sens unione sep segui carr rit  prima
PAN0 = [0, 1, 1.0, 0, 1, 2, 0, 0, 0, 0.5, 0.5, 0.5, 0, 1, 1.0, 1.0, 0.6, 1.0, 0.3, 0, 1, 1500, 1] + [0.5] * 8 + [150, 0, 1.0, 1.0, 0.5, 0.3, 0.3, 0.5] + [0, 0, 0.0, 90, 60, 0, 0]
I = {n: i for i, n in enumerate(["modo", "m1", "forza1", "ax", "ay", "az", "vx", "vy", "vz", "nx", "ny", "nz", "brill",
                                  "m2", "regola", "forza2", "sens", "unione", "sep", "segui", "carrier", "ritardo", "prima"])}
I.update({f"esc{k}": 22 + k for k in range(1, 9)})
I["ril"] = 31
I.update({n: 32 + i for i, n in enumerate(["m3", "regola3", "forza3", "sens3", "unione3", "sep3", "fin3"])})
I.update({n: 39 + i for i, n in enumerate(["mappa", "cal", "liscio1", "az_max", "el_max", "rel2", "rel3"])})


def pan(**kw):
    p = list(PAN0)
    for k, v in kw.items():
        p[I[k]] = v
    return p


def leggi(nome):
    righe = [r for r in (CART / nome).read_text().splitlines() if not r.startswith("#")]
    return list(csv.DictReader(righe))


def colonne(R, nome):
    return np.array([float(r[nome]) if r[nome] != "" else np.nan for r in R])


def dentro(t, a, b, m=0.15):
    return (t > a + m) & (t < b - m)


if __name__ == "__main__":
    P = f1.Progetto()
    NT = 4
    for k in range(8):
        az = np.radians(-135 + 90 * k)
        P.enc_val[k * 4 + 0] = (0.6 * np.sin(az) + 1) / 2
        P.enc_val[k * 4 + 1] = (0.6 * np.cos(az) + 1) / 2
        P.enc_val[k * 4 + 2] = 0.5
    gesto = [(t, (0.6 * np.sin(np.radians(-135 + 3 * t)) + 1) / 2, (0.6 * np.cos(np.radians(-135 + 3 * t)) + 1) / 2)
             for t in np.arange(0, 30.01, 1.0)]
    P.envs["Multi-AmbiEncoder|0|0"] = [(t, x, 0, 0) for t, x, y in gesto]
    P.envs["Multi-AmbiEncoder|0|1"] = [(t, y, 0, 0) for t, x, y in gesto]
    SEL = (2.0, 26.0)
    ok_tutti = []

    def esito(nome, cond):
        ok_tutti.append((nome, bool(cond)))
        print(f"  [{'ok' if cond else 'NO'}] {nome}")

    # 1. MOSTRA: niente scritto, anteprima nel pannello
    g = P.lancia(SCRIPT, pan(), sel=SEL, ntracce=NT, titolo="1. MOSTRA, due moduli accesi (valori di partenza)")
    N_, NP_ = int(P.gmem[1]), int(P.gmem[2])
    esito("niente scritto nell'encoder", P.curva(2, "X") == [] and len(P.curva(1, "X")) == len(gesto))
    esito("gmem: serie, N=4, punti", P.gmem.get(0, 0) >= 1 and N_ == 4 and NP_ > 400)
    diff = max(abs(P.gmem[200000 + i] - P.gmem[1000 + i]) for i in range(0, NP_ * N_ * 3, 7))
    esito(f"l'anteprima differisce dall'automazione (max {diff:.3f})", diff > 0.05)
    massimo = max(P.gmem.keys())
    esito(f"indice massimo in gmem {massimo} < 1048576", massimo < 1048576)

    # 2. APPLICA solo il modulo 1: verifica della formula
    g = P.lancia(SCRIPT, pan(modo=1, m2=0, esc4=0.0), sel=SEL, ntracce=NT, titolo="2. APPLICA, solo singolo suono (Y <- attacco, Z <- brillantezza), escursione 4 = 0")
    R = leggi("risultato.csv")
    B = leggi("base_campionata.csv")
    t = colonne(R, "t")
    m = dentro(t, *SEL)
    err = 0
    for k in range(1, 5):
        e_k = 0.0 if k == 4 else 0.5
        att, br = np.nan_to_num(colonne(R, f"att{k}") - 0.5) * 0 + colonne(R, f"att{k}"), colonne(R, f"brill{k}")
        ys = colonne(B, f"y{k}") + np.nan_to_num(e_k * 2 * (att - 0.5))
        zs = colonne(B, f"z{k}") + np.nan_to_num(e_k * 2 * (br - 0.5))
        err = max(err, np.abs(np.clip(ys, -1, 1) - colonne(R, f"y{k}"))[m].max(), np.abs(np.clip(zs, 0, 1) - colonne(R, f"z{k}"))[m].max(),  # v3c: Z >= 0
                  np.abs(colonne(B, f"x{k}") - colonne(R, f"x{k}"))[m].max())
    esito(f"posizione = automazione + escursione x 2 (q - 0,5), errore {err:.5f}", err < 1e-3)
    fermo4 = max(np.abs(colonne(B, f"{a}4") - colonne(R, f"{a}4")).max() for a in "xyz")
    esito(f"escursione 0: la sorgente 4 resta sull'automazione (scarto {fermo4:.5f})", fermo4 < 1e-4)
    esito("curve scritte nell'encoder", len(P.curva(2, "Z")) > 2)
    z3 = colonne(R, "z3")
    print(f"  dente scuro (3): Z da {np.nanmin(z3[m]):.2f} a {np.nanmax(z3[m]):.2f}; dente secco (1) Y da "
          f"{np.nanmin(colonne(R, 'y1')[m]):.2f} a {np.nanmax(colonne(R, 'y1')[m]):.2f}")

    # 3. secondo APPLICA identico: la base salvata non si somma
    z_prima = colonne(R, "z2").copy()
    g = P.lancia(SCRIPT, pan(modo=1, m2=0, esc4=0.0), sel=SEL, ntracce=NT, titolo="3. stesso APPLICA di nuovo: base salvata, analisi riusata")
    R = leggi("risultato.csv")
    esito("risultato identico (non si somma)", np.nanmax(np.abs(colonne(R, "z2") - z_prima)) < 1e-6)
    esito("analisi riusata", any("riusata" in str(v) for v in g.CONSOLE.values()))

    # 4. forza 0 e modulo 2 spento: l'encoder torna all'automazione
    g = P.lancia(SCRIPT, pan(modo=1, m2=0, forza1=0.0), sel=SEL, ntracce=NT, titolo="4. forza 0, gruppo spento")
    R = leggi("risultato.csv")
    e0 = max(np.abs(colonne(B, f"{a}{k}") - colonne(R, f"{a}{k}")).max() for a in "xyz" for k in range(1, 5))
    esito(f"uguale all'automazione (scarto {e0:.6f})", e0 < 3e-5)

    # 5. solo il gruppo, regola 0: identita'
    g = P.lancia(SCRIPT, pan(modo=1, m1=0, regola=0.0), sel=SEL, ntracce=NT, titolo="5. solo gruppo, regola 0")
    R = leggi("risultato.csv")
    B5 = leggi("base_campionata.csv")   # v3b: con il modulo 1 spento la partenza sono le curve sull'encoder
    e0 = max(np.abs(colonne(B5, f"{a}{k}") - colonne(R, f"{a}{k}")).max() for a in "xyz" for k in range(1, 5))
    esito(f"uguale alla partenza (scarto {e0:.6f})", e0 < 3e-5)
    ep = max(np.abs(colonne(B5, f"{a}{k}") - colonne(B, f"{a}{k}")).max() for a in "xyz" for k in range(1, 5))
    esito(f"la partenza (curve scritte dal 4) = l'automazione a meno del diradamento (scarto {ep:.4f})", ep < 0.005)

    # 6. due suoni, solo gruppo, accordo +1, tempi 0: deve coincidere con la v2.1 (separazione (1 - L) D)
    g = P.lancia(SCRIPT, pan(modo=1, m1=0, regola=1.0, unione=0.0, sep=0.0), sel=SEL, ntracce=2, titolo="6. due suoni, accordo +1, tempi 0: confronto con la v2.1")
    R = leggi("risultato.csv")
    B2 = leggi("base_campionata.csv")
    t = colonne(R, "t")
    m = dentro(t, *SEL)
    L = colonne(R, "legame1")
    azb = [np.degrees(np.arctan2(colonne(B2, f"x{k}"), colonne(B2, f"y{k}"))) for k in (1, 2)]
    azf = [np.degrees(np.arctan2(colonne(R, f"x{k}"), colonne(R, f"y{k}"))) for k in (1, 2)]
    D = (azb[1] - azb[0] + 180) % 360 - 180
    sep = (azf[1] - azf[0] + 180) % 360 - 180
    lontani = m & (np.abs((1 - L) * D) > 1)
    e6 = np.abs(sep - (1 - L) * D)[m].max()
    esito(f"separazione = (1 - L) D come la v2.1 (errore massimo {e6:.4f} gradi)", e6 < 0.05)
    s12 = colonne(R, "s1_2")
    print(f"  somiglianza 1-2 da {np.nanmin(s12[m]):.2f} a {np.nanmax(s12[m]):.2f}; legame da {L[m].min():.2f} a {L[m].max():.2f}; "
          f"angolo da {np.abs(sep[m]).min():.0f} a {np.abs(sep[m]).max():.0f} gradi (posti a {np.abs(D[m]).min():.0f}-{np.abs(D[m]).max():.0f})")

    # 7. carrier acceso: il carrier non si sposta, gli altri vanno verso di lui
    g = P.lancia(SCRIPT, pan(modo=1, m1=0, regola=1.0, segui=1, carrier=2, unione=0.3, sep=0.3, ritardo=500), sel=SEL, ntracce=NT,
                 titolo="7. carrier = traccia 2, accordo +1")
    R = leggi("risultato.csv")
    B = leggi("base_campionata.csv")
    fermo = max(np.abs(colonne(B, f"{a}2") - colonne(R, f"{a}2")).max() for a in "xyz")
    esito(f"il carrier resta sull'automazione (scarto {fermo:.6f})", fermo < 1e-5)
    for k in (1, 3, 4):
        db = np.hypot(colonne(B, f"x{k}") - colonne(B, "x2"), colonne(B, f"y{k}") - colonne(B, "y2"))
        dr = np.hypot(colonne(R, f"x{k}") - colonne(R, "x2"), colonne(R, f"y{k}") - colonne(R, "y2"))
        print(f"  sorgente {k}: legame medio {colonne(R, f'legame{k}')[m].mean():.2f}, distanza dal carrier media {db[m].mean():.2f} -> {dr[m].mean():.2f}")
    esito("nessuno si allontana dal carrier", all(
        (np.hypot(colonne(R, f"x{k}") - colonne(R, "x2"), colonne(R, f"y{k}") - colonne(R, "y2"))
         <= np.hypot(colonne(B, f"x{k}") - colonne(B, "x2"), colonne(B, f"y{k}") - colonne(B, "y2")) + 1e-4)[m].all() for k in (1, 3, 4)))

    # 8. regola automatizzata da -1 a +1 (valori veri)
    P.envs["Regole|0|14"] = [(2.0, -1.0, 0, 0), (26.0, 1.0, 0, 0)]
    g = P.lancia(SCRIPT, pan(modo=1, m1=0, regola=0.0), sel=SEL, ntracce=NT, titolo="8. regola dall'automazione, da -1 a +1")
    esito("la console riporta la curva della regola", any("regola dall'automazione" in str(v) for v in g.CONSOLE.values()))
    del P.envs["Regole|0|14"]

    # 9. tutti e due i moduli, 4 suoni, valori di partenza
    g = P.lancia(SCRIPT, pan(modo=1), sel=SEL, ntracce=NT, titolo="9. APPLICA con i due moduli (valori di partenza)")
    R = leggi("risultato.csv")
    esito("risultato dentro i limiti -1..1", max(np.nanmax(np.abs(colonne(R, f"{a}{k}"))) for a in "xyz" for k in range(1, 5)) <= 1.0)
    reg = (CART / "registro/registro.csv").read_text().splitlines()
    esito(f"registro: {len(reg) - 1} righe", len(reg) - 1 >= 8)

    # 10. automazione cambiata a mano dopo l'applicazione: la finestra deve comparire; Si' = nuova base
    P.envs["Multi-AmbiEncoder|0|8"] = P.envs.get("Multi-AmbiEncoder|0|8", []) + [(13.0, 0.95, 0, 0)]
    P.envs["Multi-AmbiEncoder|0|8"].sort()
    g = P.lancia(SCRIPT, pan(modo=1), sel=SEL, ntracce=NT, risposte=[6], titolo="10. punto aggiunto a mano nella X della sorgente 3: risposta Si'")
    esito("la finestra 'automazione cambiata' compare", any("MB: L'automazione" in str(v) for v in g.CONSOLE.values()))
    esito("la nuova base contiene il punto a 13 s", "13.000000 0.950000" in (CART / "base_automazione.txt").read_text())

    # 11. caso di Lorenzo (8 dic sera): due suoni entrambi al centro, solo il gruppo -> avviso; No = niente scritto
    P = f1.Progetto()
    g = P.lancia(SCRIPT, pan(modo=1, m1=0, regola=0.91, forza2=0.5), sel=SEL, ntracce=2,
                 titolo="11. due suoni al centro, solo gruppo: risposta No")
    esito("compare l'avviso 'tutti nello stesso punto'", any("stesso punto" in str(v) for v in g.CONSOLE.values()))
    esito("No: niente scritto nell'encoder", P.curva(1, "X") == [] and P.curva(2, "Y") == [])
    g = P.lancia(SCRIPT, pan(modo=1, m1=0, regola=0.91, forza2=0.5), sel=SEL, ntracce=2, risposte=[6],
                 titolo="12. stesso caso: risposta Si' (accende il modulo 1)")
    R = leggi("risultato.csv")
    esito("Si': il modulo 1 e' acceso nel pannello", float(g.TP.fx[1].val[2]) >= 0.5)
    mov = max(np.nanmax(np.abs(colonne(R, f"{a}{k}"))) for a in "yz" for k in (1, 2))
    esito(f"Si': le curve si muovono (max {mov:.2f})", mov > 0.05 and len(P.curva(1, "Z")) > 2)

    # 13-16. v3b (8 dic sera): con il modulo 1 spento il gruppo parte dalle curve presenti sull'encoder
    R12 = leggi("risultato.csv")
    g = P.lancia(SCRIPT, pan(modo=1, m1=0, regola=0.91, forza2=1.0), sel=SEL, ntracce=2,
                 titolo="13. dopo il calcolo del timbro: solo gruppo, parte dalle curve sull'encoder")
    B13, R13 = leggi("base_campionata.csv"), leggi("risultato.csv")
    m = dentro(colonne(B13, "t"), *SEL)
    e13 = max(np.abs(colonne(B13, f"{a}{k}") - colonne(R12, f"{a}{k}"))[m].max() for a in "xyz" for k in (1, 2))
    esito(f"la partenza = le curve scritte dal calcolo precedente (scarto {e13:.4f})", e13 < 0.01)
    mov13 = max(np.abs(colonne(R13, f"{a}{k}") - colonne(B13, f"{a}{k}"))[m].max() for a in "xyz" for k in (1, 2))
    esito(f"il gruppo muove le curve (max {mov13:.3f})", mov13 > 0.01)
    esito("console: 'curve presenti adesso'", any("curve presenti adesso" in str(v) for v in g.CONSOLE.values()))
    esito("niente domanda 'automazione cambiata'", not any("MB: L'automazione" in str(v) for v in g.CONSOLE.values()))
    g = P.lancia(SCRIPT, pan(modo=1, m1=0, regola=0.91, forza2=1.0), sel=SEL, ntracce=2,
                 titolo="14. stesso calcolo di nuovo: la partenza si riusa, il gruppo non si somma")
    R14 = leggi("risultato.csv")
    e14 = max(np.nanmax(np.abs(colonne(R14, f"{a}{k}") - colonne(R13, f"{a}{k}"))) for a in "xyz" for k in (1, 2))
    esito(f"risultato identico al 13, a meno dell'arrotondamento del file (scarto {e14:.6f})", e14 < 3e-5)
    esito("console: 'copia riusata'", any("copia riusata" in str(v) for v in g.CONSOLE.values()))
    P.envs["Multi-AmbiEncoder|0|0"] = sorted(P.envs.get("Multi-AmbiEncoder|0|0", []) + [(13.0, 0.9, 0, 0)])
    g = P.lancia(SCRIPT, pan(modo=1, m1=0, regola=0.91, forza2=1.0), sel=SEL, ntracce=2,
                 titolo="15. punto aggiunto a mano nella X della sorgente 1: la partenza si rilegge, la base resta")
    B15 = leggi("base_campionata.csv")
    t15 = colonne(B15, "t")
    esito("la partenza contiene il punto a 13 s", abs(np.interp(13.0, t15, colonne(B15, "x1")) - 0.8) < 0.01)
    esito("la base del modulo 1 resta al centro", "costante 0.500000" in (CART / "base_automazione.txt").read_text()
          and "13.000000 0.900000" not in (CART / "base_automazione.txt").read_text())
    g = P.lancia(SCRIPT, pan(modo=1, m1=1, regola=0.91, forza2=0.5), sel=SEL, ntracce=2,
                 titolo="16. modulo 1 di nuovo acceso: riparte dall'automazione di base")
    B16 = leggi("base_campionata.csv")
    e16 = max(np.abs(colonne(B16, f"{a}{k}")).max() for a in "xyz" for k in (1, 2))
    esito(f"partenza = base al centro (max {e16:.5f})", e16 < 1e-4)

    # 17. lanciato da Actions (nessun tasto): scrive come WRITE
    n_prima = len(P.curva(1, "Z"))
    g = P.lancia(SCRIPT, pan(modo=-1, m1=1), sel=(4.0, 20.0), ntracce=2, titolo="17. da Actions, senza tasto: = WRITE")
    esito("da Actions scrive (= WRITE)", any("WRITE (scrive" in str(v) for v in g.CONSOLE.values()) and P.curva(1, "Z") != [])
    g = P.lancia(SCRIPT, pan(modo=0, m1=1), sel=(4.0, 20.0), ntracce=2, titolo="18. tasto Preview: non scrive")
    esito("Preview non scrive", any("PREVIEW" in str(v) for v in g.CONSOLE.values()) and not any("Curve X/Y/Z scritte" in str(v) for v in g.CONSOLE.values()))

    # 19-21. v3c: elevazione mai sotto l'ascoltatore; asse spento con il cursore negativo; brillantezza sempre riferita
    P = f1.Progetto()
    for k in range(8):
        P.enc_val[k * 4 + 0] = (0.6 * np.sin(np.radians(-135 + 90 * k)) + 1) / 2
        P.enc_val[k * 4 + 1] = (0.6 * np.cos(np.radians(-135 + 90 * k)) + 1) / 2
    g = P.lancia(SCRIPT, pan(modo=1, az=2, nz=0.9, regola=-1.0), sel=SEL, ntracce=NT,
                 titolo="19. calibrazione Z 0,9 (quasi tutti andrebbero sotto) + contraddizione")
    R = leggi("risultato.csv")
    zmin = min(np.nanmin(colonne(R, n)) for k in range(1, 5) for n in (f"z{k}", f"z1_{k}"))
    esito(f"Z mai sotto l'ascoltatore (minimo {zmin:.4f})", zmin >= 0)
    zenc = min(v for k in range(1, 5) for (_, v, *_r) in P.curva(k, "Z")) if P.curva(1, "Z") else 0.5
    esito(f"curve Z dell'encoder >= 0,5 (minimo {zenc:.4f})", zenc >= 0.5 - 1e-6)
    g = P.lancia(SCRIPT, pan(modo=1, m2=0, ax=0, ay=-1, az=2), sel=SEL, ntracce=NT, titolo="20. Dietro/Davanti spento (cursore -1)")
    R, B = leggi("risultato.csv"), leggi("base_campionata.csv")
    ey = max(np.abs(colonne(R, f"y{k}") - colonne(B, f"y{k}")).max() for k in range(1, 5))
    esito(f"asse spento: Y resta sull'automazione (scarto {ey:.6f})", ey < 3e-5)
    esito("console: Dietro/Davanti non compare nella mappa", not any("Dietro/Davanti <-" in str(v) for v in g.CONSOLE.values()))
    g = P.lancia(SCRIPT, pan(modo=0, brill=1, ay=6), sel=SEL, ntracce=NT, titolo="21. cursore Brillantezza su assoluta: ignorato; f0 sul fronte")
    esito("brillantezza riferita anche con il vecchio cursore su assoluta", any("brillantezza riferita" in str(v) for v in g.CONSOLE.values()))
    esito("f0 si chiama 'f0 (altezza)' e la calibrazione 'calibrazione'", any("f0 (altezza) (calibrazione" in str(v) for v in g.CONSOLE.values()))

    # 22-27. v3d: descrittore 7 = inviluppo (attacco istantaneo, rilascio regolabile)
    g = P.lancia(SCRIPT, pan(modo=1, m2=0, ax=0, ay=7, az=-2, ril=150), sel=SEL, ntracce=NT,
                 titolo="22. inviluppo su Dietro/Davanti, rilascio 150 ms, solo modulo 1")
    R, B = leggi("risultato.csv"), leggi("base_campionata.csv")
    t = colonne(R, "t")
    m = dentro(t, *SEL)
    passo = float(np.median(np.diff(t)))
    esito(f"con l'inviluppo il passo della griglia e' 0,01 s (passo {passo:.4f})", abs(passo - 0.01) < 1e-3)
    err = max(np.abs(np.clip(colonne(B, f"y{k}") + 2 * 0.5 * (colonne(R, f"inv{k}") - 0.5), -1, 1) - colonne(R, f"y{k}"))[m].max()
              for k in range(1, 5))
    esito(f"Y = automazione + forza x 2 (inviluppo - 0,5), errore {err:.5f}", err < 1e-3)
    inv1 = {k: colonne(R, f"inv{k}") for k in range(1, 5)}
    salita = max(np.nanmax(np.diff(v[m])) for v in inv1.values())
    a_r = 1 - math.exp(-passo / 0.150)
    # in discesa ogni passo perde al massimo la frazione a_r della distanza dal fondo (0) + il campionamento a 5 ms
    disc = max(np.nanmax((v[m][:-1] - v[m][1:]) - a_r * v[m][:-1] * 1.6) for v in inv1.values())
    esito(f"il colpo arriva in un passo (salto massimo {salita:.2f})", salita > 0.2)
    esito(f"la coda non scende piu' in fretta del rilascio (eccesso {disc:.4f})", disc < 0.02)
    esito("console: inviluppo con il rilascio", any("inviluppo (calibrazione 0.50, rilascio 150 ms)" in str(v) for v in g.CONSOLE.values()))
    N_, NP_ = int(P.gmem[1]), int(P.gmem[2])
    gq = 37
    eq = max(abs(P.gmem[300000 + (gq * N_ + k) * 7 + 6] - inv1[k + 1][gq]) for k in range(N_))
    esito(f"gmem: 7 descrittori per punto, il settimo = inviluppo (scarto {eq:.5f})", eq < 1e-3)
    ecarr = max(abs(P.gmem.get(830000 + gg, 0) - float(R[gg]["carrier"])) for gg in range(0, NP_, 13))
    esito(f"gmem: carrier intatto dopo le sovrapposizioni ({NP_} punti, scarto {ecarr:.3f})", ecarr < 1e-6 and max(P.gmem.keys()) < 1048576)
    reg = (CART / "registro/registro.csv").read_text().splitlines()
    ic = reg[0].split(",").index("rilascio_ms") if "rilascio_ms" in reg[0].split(",") else -1
    esito("registro: colonna rilascio_ms (intestazione e riga)", ic >= 0 and reg[-1].split(",")[ic] == "150")
    g = P.lancia(SCRIPT, pan(modo=0, m2=0, ax=0, ay=7, az=-2, ril=800), sel=SEL, ntracce=NT,
                 titolo="23. stesso calcolo con rilascio 800 ms (Preview)")
    R8 = leggi("risultato.csv")
    lento = np.nanmean([np.nanmean(colonne(R8, f"inv{k}")[m]) for k in range(1, 5)])
    veloce = np.nanmean([np.nanmean(v[m]) for v in inv1.values()])
    esito(f"rilascio piu' lungo = coda piu' lunga (media {veloce:.3f} -> {lento:.3f})", lento > veloce + 0.01)
    esito("cambiare il rilascio non rifa' l'analisi", any("riusata" in str(v) for v in g.CONSOLE.values()))
    g = P.lancia(SCRIPT, pan(modo=0, m2=0, ax=0, ay=1, az=-2), sel=SEL, ntracce=NT, titolo="24. senza inviluppo: passo di nuovo 0,05 s")
    t24 = colonne(leggi("risultato.csv"), "t")
    esito(f"senza inviluppo il passo resta 0,05 s ({float(np.median(np.diff(t24))):.3f})", abs(float(np.median(np.diff(t24))) - 0.05) < 1e-3)

    # 25-31. v3e: modulo 3, ritmo (indipendente dalla sovrapposizione spettrale)
    import subprocess
    prova = subprocess.run([str(ICST.parents[1] / ".venv/bin/python"), "-c", (
        "import sys; sys.path.insert(0, %r)\n" % str(ICST / "pipeline") +
        "import numpy as np, timbro_spazio3 as ts\n"
        "t = np.arange(0, 4, 0.01)\n"
        "a = np.arange(0, 4, 0.25)\n"
        "print(*[round(float(np.nanmedian(ts.vicinanza_temporale(a, b, t, 1.5)[150:])), 3) for b in (a, a + 0.125, np.arange(0.05, 4, 0.31))])\n")],
        capture_output=True, text=True)
    try:
        r_ins, r_alt, r_ind = (float(v) for v in prova.stdout.split())
    except ValueError:
        print(prova.stderr)
        r_ins = r_alt = r_ind = -1
    esito(f"vicinanza temporale (v3f): insieme {r_ins:.2f}, alternati {r_alt:.2f}, indipendenti {r_ind:.2f}",
          r_ins > 0.95 and 0 <= r_alt < 0.1 and 0.15 < r_ind < 0.85)
    g = P.lancia(SCRIPT, pan(modo=1, m2=0, ax=0, ay=7, az=-2, m3=1, regola3=1.0), sel=SEL, ntracce=NT,
                 titolo="25. ritmo acceso (accordo), gruppo spento, inviluppo sul fronte")
    R, B = leggi("risultato.csv"), leggi("base_campionata.csv")
    t = colonne(R, "t")
    m = dentro(t, *SEL)
    rr = np.concatenate([colonne(R, f"r{i}_{j}") for i in range(1, 4) for j in range(i + 1, 5)])
    rr = rr[np.isfinite(rr)]
    esito(f"ritmo delle coppie fra 0 e 1 ({rr.size} valori, da {rr.min():.2f} a {rr.max():.2f})", rr.size > 0 and rr.min() >= 0 and rr.max() <= 1)
    lgr = max(np.nanmax(colonne(R, f"legr{k}")) for k in range(1, 5))
    mov = max(np.abs(colonne(R, f"{a}{k}") - colonne(R, f"{a}1_{k}"))[m].max() for a in "xyz" for k in range(1, 5))
    esito(f"il ritmo lega (legame massimo {lgr:.2f}) e sposta (max {mov:.3f}) con il gruppo spento", lgr > 0.05 and mov > 0.01)
    esito("console: modulo 3 con la sua regola", any("Modulo 3 (vicinanza temporale): regola +1.00" in str(v) for v in g.CONSOLE.values()))
    N_, NP_ = int(P.gmem[1]), int(P.gmem[2])
    gq = 401
    er = abs(P.gmem[840000 + gq * 28 + 0] - (float(R[gq]["r1_2"]) if R[gq]["r1_2"] else -1))
    er += abs(P.gmem[840000 + gq * 28 + 4] - (float(R[gq]["r2_4"]) if R[gq]["r2_4"] else -1))   # (2,4) = 5a coppia con 4 suoni
    el = max(abs(P.gmem[960000 + gq * N_ + k] - float(R[gq][f"legr{k + 1}"])) for k in range(N_))
    esito(f"gmem: ritmo delle coppie e legame di ritmo (scarto {er + el:.5f}), indice massimo < 1048576",
          er + el < 1e-3 and max(P.gmem.keys()) < 1048576)
    reg = (CART / "registro/registro.csv").read_text().splitlines()
    esito("registro: colonne del modulo 3", reg[0].endswith("mod3,regola3,forza3,sensibilita3,unione3_s,separazione3_s,finestra3_s")
          and reg[-1].split(",")[-7] == "1")
    g = P.lancia(SCRIPT, pan(modo=0, m2=0, ax=0, ay=7, az=-2, m3=1, forza3=0.0), sel=SEL, ntracce=NT, titolo="26. ritmo con forza 0")
    R0 = leggi("risultato.csv")
    e0 = max(np.abs(colonne(R0, f"{a}{k}") - colonne(R0, f"{a}1_{k}")).max() for a in "xyz" for k in range(1, 5))
    esito(f"forza del ritmo 0: resta l'uscita del modulo 1 (scarto {e0:.6f})", e0 < 3e-5)
    g = P.lancia(SCRIPT, pan(modo=0, m2=0, ax=0, ay=7, az=-2, m3=1, regola3=-1.0), sel=SEL, ntracce=NT, titolo="27. ritmo in contraddizione")
    Rc = leggi("risultato.csv")
    # in contraddizione si legano le coppie con ritmo basso: legame atteso piu' alto dove il ritmo e' sotto Molti
    esito("contraddizione: si legano le coppie che non colpiscono insieme",
          any("Modulo 3 (vicinanza temporale): regola -1.00" in str(v) for v in g.CONSOLE.values())
          and max(np.nanmax(colonne(Rc, f"legr{k}")) for k in range(1, 5)) > 0.05)
    P.envs["Regole|0|33"] = [(2.0, -1.0, 0, 0), (26.0, 1.0, 0, 0)]
    g = P.lancia(SCRIPT, pan(modo=0, m2=0, ax=0, ay=7, az=-2, m3=1), sel=SEL, ntracce=NT, titolo="28. Regola del ritmo automatizzata")
    esito("Regola del ritmo letta come curva", any("Modulo 3 (vicinanza temporale): regola dall'automazione" in str(v) for v in g.CONSOLE.values())
          and (CART / "regola3.csv").exists())
    del P.envs["Regole|0|33"]
    g = P.lancia(SCRIPT, pan(modo=0, m1=0, m2=0, m3=1), sel=SEL, ntracce=NT, titolo="29. solo il ritmo, modulo 1 spento")
    esito("solo il ritmo: parte dalle curve sull'encoder", any("Partenza di gruppo e ritmo (modulo 1 spento)" in str(v) for v in g.CONSOLE.values()))
    g = P.lancia(SCRIPT, pan(modo=0, m2=1, m3=0), sel=SEL, ntracce=NT, titolo="30. ritmo spento: il gruppo come prima")
    esito("ritmo spento: console 'Modulo 3 (vicinanza temporale): spento'", any("Modulo 3 (vicinanza temporale): spento" in str(v) for v in g.CONSOLE.values()))

    # v3g (20 dic): i cursori 40-46 del pannello arrivano a Python e tornano nel pannello
    g = P.lancia(SCRIPT, pan(modo=0, m2=1, ax=2, ay=7, az=6), sel=SEL, ntracce=NT, titolo="31. v3g spenta: base del confronto")
    Rs = leggi("risultato.csv")
    testa = (CART / "risultato.csv").read_text().splitlines()[0]
    esito("v3g spenta: opzioni spente nella riga di commento e nel pannello",
          "auto_cal=off polare=0" in testa and "auto_sens=0 auto_sens3=0 liscio1=0" in testa
          and P.gmem.get(960, -9) == 0 and P.gmem.get(971, 0) == -1)
    g = P.lancia(SCRIPT, pan(modo=0, m2=1, ax=2, ay=7, az=6, mappa=1, cal=1, liscio1=0.5, az_max=120, el_max=45, rel2=1),
                 sel=SEL, ntracce=NT, titolo="32. v3g: polare, calibrazione automatica, lisciatura, Sensibilita' relativa")
    Rp = leggi("risultato.csv")
    testa = (CART / "risultato.csv").read_text().splitlines()[0]
    esito("v3g: le opzioni arrivano a Python",
          "auto_cal=comune polare=1 az_max=120 el_max=45 auto_sens=1 auto_sens3=0 liscio1=0.5" in testa)
    dp = max(np.nanmax(np.abs(colonne(Rp, f"{a}{k}") - colonne(Rs, f"{a}{k}"))) for a in "xyz" for k in range(1, 5))
    esito(f"v3g: le posizioni cambiano rispetto alla v3f (max {dp:.3f})", dp > 0.05)
    cen = [P.gmem.get(971 + a, -9) for a in range(3)]
    esito(f"v3g: soglie e centri nel pannello (molti {P.gmem.get(967, -9):.2f}, uno {P.gmem.get(968, -9):.2f}, centri "
          f"{', '.join(f'{c:.2f}' for c in cen)})",
          P.gmem.get(960) == 1 and P.gmem.get(961) == 1 and abs(P.gmem.get(962, 0) - 0.5) < 1e-6 and P.gmem.get(963) == 120
          and P.gmem.get(965) == 1 and 0 <= P.gmem.get(967, -9) <= P.gmem.get(968, -9) <= 1 and all(0 <= c <= 1 for c in cen))
    reg = (CART / "registro/registro.csv").read_text().splitlines()
    esito("v3g: registro con le stesse colonne, opzioni nella colonna versione",
          len(reg[-1].split(",")) == len(reg[0].split(",")) and "+v3g(polare120-45/cal-comune/liscio0.50/rel2)" in reg[-1])
    esito("v3g: la console le dice", any("Mappa polare" in str(v) and "Calibrazione automatica" in str(v) for v in g.CONSOLE.values()))
    g = P.lancia(SCRIPT, pan(modo=0, m2=1, ax=2, ay=7, az=6, cal=2), sel=SEL, ntracce=NT, titolo="33. v3g: calibrazione per suono")
    esito("calibrazione per suono: nessun centro comune nel pannello", all(P.gmem.get(971 + a, 0) == -1 for a in range(3)))

    print("\nRIASSUNTO:", sum(c for _, c in ok_tutti), "di", len(ok_tutti), "verifiche passate")
    for n, c in ok_tutti:
        if not c:
            print("  NON PASSATA:", n)
