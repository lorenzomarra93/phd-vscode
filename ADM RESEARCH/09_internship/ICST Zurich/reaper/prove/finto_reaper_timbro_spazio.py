"""REAPER simulato per provare timbro_spazio.lua e timbro_spazio_ripristina.lua fuori da REAPER
(Lua 5.4 vero, Python vero, audio vero: le 8 tracce di suoni_prova/eventi_2026-11-26). 26 novembre 2026.

Uso: python finto_reaper_timbro_spazio.py   (serve lupa: vedi timbro_spazio_LEGGIMI.md)
"""
import csv
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf
import lupa.lua54 as lupa

ICST = Path(__file__).resolve().parents[2]
SCRIPT = ICST / "reaper/timbro_spazio.lua"
RIPRISTINA = ICST / "reaper/timbro_spazio_ripristina.lua"
SUONI = ICST / "suoni_prova/eventi_2026-11-26"
PROG = Path(__file__).resolve().parent / "progetto_timbro_spazio"
SR = 48000

audio = {}
for k in range(1, 9):
    f = sorted(SUONI.glob(f"{k}_*.wav"))[0]
    x, sr = sf.read(f)
    assert sr == SR
    audio[k] = x


def campioni(lua):
    def f(trk, t, n, buf):
        x = audio.get(int(trk))
        i0 = int(round(t * SR))
        seg = np.zeros(int(n))
        if x is not None and i0 < len(x):
            s = x[i0:i0 + int(n)]
            seg[:len(s)] = s
        buf["data"] = lua.table_from(seg.tolist())
    return f


def esegui(cmd, timeout):
    p = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return f"{p.returncode}\n{p.stdout}{p.stderr}"


PRELUDIO = r"""
local R = {}
reaper = R
local tracks = {}
local console = {}
CONSOLE = console
ENVS = ENVS or {}
EXTSTATE = EXTSTATE or {}
GMEM = {}
local function traccia(nome, fx, sel, id)
  local t = { nome = nome, fx = fx, sel = sel, id = id }
  tracks[#tracks + 1] = t
  return t
end
local enc_par = {}
for s = 1, 16 do for _, a in ipairs({"X","Y","Z","Gain"}) do enc_par[#enc_par + 1] = a .. " " .. s end end
local pan_par = {"Modo","Regola","Forza","Transizione","Sensibilita","Asse X","Asse Y",
                 "Solo l'angolo","Prima sorgente","Brillantezza","Asse Z","Tenuta","Categorie"}
local nomi = {"dente secco","quadra secca","dente scuro","rumore secco","sinusoide","rumore scuro","quadra morbida","dente rumore"}
for k = 1, NTRACCE do traccia(nomi[k], {}, true, k) end
TE = traccia("Multi-AmbiEncoder", {{nome = "VST3: AmbiEncoder_64ch (ICST)", par = enc_par, val = ENC_VAL}}, false, 0)
TP = traccia("Regole", {{nome = "JS: Timbro e spazio (ICST 2026)", par = pan_par, val = PANNELLO_VAL}}, false, 0)
function R.CountSelectedTracks() local n = 0 for _, t in ipairs(tracks) do if t.sel then n = n + 1 end end return n end
function R.GetSelectedTrack(_, i) local n = -1 for _, t in ipairs(tracks) do if t.sel then n = n + 1 if n == i then return t end end end end
function R.GetSet_LoopTimeRange() return SEL0, SEL1 end
function R.CountTracks() return #tracks end
function R.GetTrack(_, i) return tracks[i + 1] end
function R.GetTrackGUID(t) return "{" .. t.nome .. "}" end
function R.TrackFX_GetCount(t) return #t.fx end
function R.TrackFX_GetFXName(t, i) return true, t.fx[i + 1].nome end
function R.TrackFX_GetNumParams(t, i) return #t.fx[i + 1].par end
function R.TrackFX_GetParamName(t, i, p) return true, t.fx[i + 1].par[p + 1] end
function R.TrackFX_GetParam(t, i, p) return t.fx[i + 1].val[p + 1] or 0 end
function R.TrackFX_SetParam(t, i, p, v) t.fx[i + 1].val[p + 1] = v return true end
function R.GetTrackName(t) return true, t.nome end
function R.MB(s, tit, tipo) console[#console + 1] = "MB: " .. s local r = table.remove(RISPOSTE, 1) return r or (tipo == 3 and 7 or 1) end
function R.ShowConsoleMsg(s) console[#console + 1] = s end
function R.GetSetProjectInfo() return 48000 end
function R.GetAudioDeviceInfo() return true, "48000" end
function R.GetProjectPath() return PROGETTO end
function R.RecursiveCreateDirectory(p) os.execute('mkdir -p "' .. p .. '"') end
function R.GetMediaTrackInfo_Value() return 1 end
function R.CreateTrackAudioAccessor(t) return t end
function R.DestroyAudioAccessor() end
function R.new_array(n)
  local a = { data = {} }
  a.table = function(s, len) local r = {} for i = 1, len do r[i] = a.data[s + i - 1] or 0 end return r end
  return a
end
function R.GetAudioAccessorSamples(acc, sr, nch, t, n, buf) PY_CAMPIONI(acc.id or 0, t, n, buf) return 1 end
function R.ExecProcess(cmd, to) return PY_ESEGUI(cmd, to) end
function R.CountTrackMediaItems(t) return t.id > 0 and 1 or 0 end
function R.GetTrackMediaItem(t, i) return { tr = t } end
function R.GetMediaItemInfo_Value(it, k) if k == "D_LENGTH" then return 30 elseif k == "D_VOL" then return 1 end return 0 end
function R.GetActiveTake(it) return it end
function R.GetMediaItemTakeInfo_Value() return 0 end
function R.GetMediaItemTake_Source(tk) return tk end
function R.GetMediaSourceFileName(src) return "traccia_" .. src.tr.nome .. ".wav" end
function R.GetProjExtState(_, sez, k) local v = EXTSTATE[sez .. "|" .. k] or "" return #v, v end
function R.SetProjExtState(_, sez, k, v) EXTSTATE[sez .. "|" .. k] = v return 1 end
function R.gmem_attach(n) GMEM_NOME = n end
function R.gmem_write(i, v) GMEM[i] = v end
function R.gmem_read(i) return GMEM[i] or 0 end
function R.GetFXEnvelope(t, fx, p, crea)
  local k = t.nome .. "|" .. fx .. "|" .. p
  if not ENVS[k] and crea then ENVS[k] = { pts = {} } end
  return ENVS[k]
end
function R.GetEnvelopeScalingMode() return 0 end
function R.ScaleFromEnvelopeMode(m, v) return v end
function R.ScaleToEnvelopeMode(m, v) return v end
function R.DeleteEnvelopePointRange(e, a, b)
  local r = {} for _, q in ipairs(e.pts) do if q[1] < a or q[1] > b then r[#r + 1] = q end end e.pts = r
end
function R.InsertEnvelopePoint(e, t, v, forma, tens) e.pts[#e.pts + 1] = { t, v, forma or 0, tens or 0 } end
function R.Envelope_SortPoints(e) table.sort(e.pts, function(a, b) return a[1] < b[1] end) end
function R.CountEnvelopePoints(e) return #e.pts end
function R.GetEnvelopePoint(e, i) local q = e.pts[i + 1] return true, q[1], q[2], q[3] or 0, q[4] or 0, false end
function R.Envelope_Evaluate(e, t)
  local p = e.pts
  if t <= p[1][1] then return 0, p[1][2] end
  if t >= p[#p][1] then return 0, p[#p][2] end
  for i = 1, #p - 1 do
    if t >= p[i][1] and t <= p[i + 1][1] then
      local u = (t - p[i][1]) / (p[i + 1][1] - p[i][1])
      return 0, p[i][2] + (p[i + 1][2] - p[i][2]) * u
    end
  end
end
function R.Undo_BeginBlock() end
function R.Undo_EndBlock() end
function R.PreventUIRefresh() end
function R.UpdateArrange() end
"""


class Progetto:
    """Stato che resta fra un lancio e l'altro: curve, ExtState, valori dell'encoder."""

    def __init__(self):
        if PROG.exists():
            shutil.rmtree(PROG)
        PROG.mkdir(parents=True)
        self.envs = {}           # chiave -> lista di punti (t, v, forma, tensione)
        self.ext = {}
        self.enc_val = [0.5] * 64
        self.gmem = {}

    def lancia(self, script, pannello, sel=(0.0, 30.0), risposte=(), ntracce=8, titolo=""):
        lua = lupa.LuaRuntime(unpack_returned_tuples=True)
        g = lua.globals()
        g.PY_CAMPIONI, g.PY_ESEGUI = campioni(lua), esegui
        g.SEL0, g.SEL1 = sel
        g.NTRACCE = ntracce
        g.PROGETTO = str(PROG)
        g.PANNELLO_VAL = lua.table_from(pannello)
        g.ENC_VAL = lua.table_from(self.enc_val)
        g.RISPOSTE = lua.table_from(list(risposte))
        envs = lua.eval("{}")
        for k, pts in self.envs.items():
            envs[k] = lua.table_from({"pts": lua.table_from([lua.table_from(list(q)) for q in pts])})
        g.ENVS = envs
        ext = lua.eval("{}")
        for k, v in self.ext.items():
            ext[k] = v
        g.EXTSTATE = ext
        lua.execute(PRELUDIO)
        lua.execute(f"debug.getinfo = function() return {{ source = '@{script.parent}/' }} end")
        f = lua.eval("function(src, n) local f, e = load(src, '@' .. n) if not f then error(e) end return f end")(
            script.read_text(), script.name)
        f()
        print(f"===== {titolo}")
        print("\n".join(str(v) for v in g.CONSOLE.values()))
        # riporta lo stato
        self.envs = {k: [tuple(q.values()) for q in e.pts.values()] for k, e in g.ENVS.items()}
        self.ext = {k: v for k, v in g.EXTSTATE.items()}
        self.enc_val = [g.TE.fx[1].val[i + 1] for i in range(64)]
        self.gmem = {int(k): float(v) for k, v in g.GMEM.items()}
        return g

    def curva(self, sorgente, asse):
        p = (sorgente - 1) * 4 + "XYZ".index(asse)
        return self.envs.get(f"Multi-AmbiEncoder|0|{p}", [])


def valore(pts, t):
    if not pts:
        return None
    T = [q[0] for q in pts]
    V = [q[1] for q in pts]
    return float(np.interp(t, T, V))


if __name__ == "__main__":
    P = Progetto()
    # automazione di base: la sorgente 1 si muove (gesto da -160 a -40 gradi in 30 s, raggio 0,8);
    # le altre sono ferme in cerchio (valori costanti del parametro, senza curva)
    for k in range(8):
        az = np.radians(-157.5 + 45 * k)
        P.enc_val[k * 4 + 0] = (0.8 * np.sin(az) + 1) / 2
        P.enc_val[k * 4 + 1] = (0.8 * np.cos(az) + 1) / 2
        P.enc_val[k * 4 + 2] = 0.5
    gesto = [(t, *(((0.8 * np.sin(np.radians(-160 + 4 * t)) + 1) / 2, (0.8 * np.cos(np.radians(-160 + 4 * t)) + 1) / 2)))
             for t in np.arange(0, 30.01, 2.0)]
    P.envs["Multi-AmbiEncoder|0|0"] = [(t, x, 0, 0) for t, x, y in gesto]
    P.envs["Multi-AmbiEncoder|0|1"] = [(t, y, 0, 0) for t, x, y in gesto]
    base_x1 = list(P.envs["Multi-AmbiEncoder|0|0"])
    base_y1 = list(P.envs["Multi-AmbiEncoder|0|1"])
    base_x5 = P.enc_val[4 * 4]

    # pannello: modo, regola, forza, transizione, sensibilita, asse orizzontale, asse verticale, solo angolo, prima, brill
    # v1.2: + asse Z (3 = densita'), tenuta 2000 ms, categorie
    pan = [0, 0.8, 0.6, 300, 0.8, 1, 2, 0, 1, 0, 3, 2000, 1]

    g = P.lancia(SCRIPT, pan, sel=(2.0, 26.0), titolo="1. MOSTRA: non scrive niente")
    print("  stato:", P.ext.get("ICST_timbro_spazio|stato", "(vuoto)"), " curve di 1 invariate:", P.curva(1, "X") == base_x1,
          " gmem serie", P.gmem.get(0), "N", P.gmem.get(1), "punti", P.gmem.get(2), "stati", P.gmem.get(5))
    N_, NQ_ = int(P.gmem[1]), 6
    print("  v1.2: categorie in gmem", P.gmem.get(17), " Z base sorgente 1-3:", [P.gmem.get(400000 + k) for k in range(3)],
          " qualita' stato 0 sorgente 1:", [round(P.gmem.get(300000 + q, -9), 3) for q in range(NQ_)],
          " primo evento sorgente 1:", [round(P.gmem.get(270000 + (0 * 500 + 1) * NQ_ + q, -9), 3) for q in range(NQ_)])

    pan[0] = 1
    g = P.lancia(SCRIPT, pan, sel=(2.0, 26.0), titolo="2. APPLICA, regola +0,8 (accordo), forza 60 %")
    x1 = P.curva(1, "X")
    fuori = [q for q in x1 if q[0] < 2.0 - 1e-3 or q[0] > 26.0 + 1e-3]
    print("  stato:", P.ext.get("ICST_timbro_spazio|stato"), " punti X1:", len(x1), " punti fuori selezione intatti:",
          fuori == [q for q in base_x1 if q[0] < 2.0 - 1e-3 or q[0] > 26.0 + 1e-3])
    print("  X1 ai bordi (base / dopo):", f"{valore(base_x1, 2.0):.4f}/{valore(x1, 2.0):.4f}",
          f"{valore(base_x1, 26.0):.4f}/{valore(x1, 26.0):.4f}", "  a 14 s:", f"{valore(base_x1, 14.0):.4f}/{valore(x1, 14.0):.4f}")
    print("  sorgente 5 (era costante) ora ha", len(P.curva(5, "X")), "punti; base", f"{base_x5:.4f}",
          "a 14 s", f"{valore(P.curva(5, 'X'), 14.0):.4f}")
    print("  gmem modo", P.gmem.get(6), "nome 1:", "".join(chr(int(P.gmem[40 + c])) for c in range(23) if P.gmem.get(40 + c, 0) > 0))

    pan[1] = -0.8
    g = P.lancia(SCRIPT, pan, sel=(2.0, 26.0), titolo="3. APPLICA di nuovo, regola -0,8: base salvata, analisi riusata")
    x1b = P.curva(1, "X")
    print("  a 14 s X1:", f"{valore(x1b, 14.0):.4f}", " (base", f"{valore(base_x1, 14.0):.4f})")

    pan[1] = 0.0
    g = P.lancia(SCRIPT, pan, sel=(2.0, 26.0), titolo="4. regola 0: l'encoder torna uguale alla base dentro la selezione")
    err = max(max(abs(valore(P.curva(1, "X"), t) - valore(base_x1, t)), abs(valore(P.curva(1, "Y"), t) - valore(base_y1, t)))
              for t in np.arange(2.0, 26.0, 0.37))
    err5 = max(abs(valore(P.curva(5, "X"), t) - base_x5) for t in np.arange(2.0, 26.0, 0.37))
    print("  scarto massimo dalla base: sorgente 1", f"{err:.5f}", " sorgente 5", f"{err5:.5f}")

    # 5. modifica a mano dopo l'applicazione: un punto in piu' nella X della sorgente 3
    P.envs.setdefault("Multi-AmbiEncoder|0|8", []).append((10.0, 0.9, 0, 0))
    pan[1] = 0.8
    g = P.lancia(SCRIPT, pan, sel=(2.0, 26.0), risposte=[6], titolo="5. automazione cambiata a mano: risposta Si' (nuova base)")
    nb = (PROG / "timbro_spazio_analisi/base_automazione.txt").read_text()
    print("  la nuova base contiene il punto a 10 s:", "10.000000 0.900000" in nb)

    g = P.lancia(RIPRISTINA, pan, titolo="6. RIPRISTINA")
    print("  stato:", P.ext.get("ICST_timbro_spazio|stato"), "  X1 a 14 s:", f"{valore(P.curva(1, 'X'), 14.0):.4f}")

    reg = list(csv.DictReader((PROG / "timbro_spazio_analisi/registro/registro.csv").read_text().splitlines()))
    print("===== registro:", len(reg), "righe")
    for r in reg:
        print(f"  {r['modo']:8s} regola {r['regola']:>5} forza {r['forza']}  accordo {r['accordo_base']} -> {r['accordo_dopo']}  scarto {r['scarto_medio']}")
