"""Reaper simulato per provare legame_regola.lua fuori da Reaper (Lua 5.4 vero, Python vero, audio vero).

Uso: python finto_reaper.py SCENARIO   (vedi SCENARI in fondo)
"""
import json, math, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf
import lupa.lua54 as lupa

ICST = Path("/Users/lorenzomarra/Desktop/PHD - VScode/ADM RESEARCH/09_internship/ICST Zurich")
SCRIPT = ICST / "reaper/legame_regola.lua"
SUONI = ICST / "suoni_prova/colore_2026-11-18"
PROG = Path(__file__).resolve().parent / "progetto"
PROG.mkdir(exist_ok=True)

audio = {1: sf.read(SUONI / "SA_dente220_40s.wav")[0], 2: sf.read(SUONI / "S1_dente220_filtro_scende.wav")[0]}

def campioni(trk, t, n, buf):
    x = audio.get(int(trk))
    i0 = int(round(t * 48000))
    seg = np.zeros(n)
    if x is not None and i0 < len(x):
        s = x[i0:i0 + n]; seg[:len(s)] = s
    d = buf.data
    for k in range(n):
        d[k + 1] = float(seg[k])

def esegui(cmd, timeout):
    p = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return f"{p.returncode}\n{p.stdout}{p.stderr}"

PRELUDIO = r"""
local R = {}
reaper = R
local tracks = {}
local console = {}
CONSOLE = console
ENVS = {}
local function nuova_traccia(nome, fx, sel)
  local t = { nome = nome, fx = fx, sel = sel }
  tracks[#tracks + 1] = t
  return t
end
local enc_par = {}
for s = 1, 8 do for _, a in ipairs({"X","Y","Z","Gain","Width"}) do enc_par[#enc_par + 1] = a .. " " .. s end end
local pan_par = {"Legame","Misura","Condividono","Correzione","Percorso A","Percorso B","d sovr","d spost","legame app","az A","az B"}
TA = nuova_traccia("dente", {}, true)
TB = nuova_traccia("dente filtro", {}, true)
TE = nuova_traccia("Multi-AmbiEncoder", {{nome = "VST3: AmbiEncoder_64 (ICST)", par = enc_par, val = {}}}, false)
TP = nuova_traccia("Regole", {{nome = "JS: Legame variabile - regola 1c (ICST 2026)", par = pan_par, val = PANNELLO_VAL}}, false)
TA.id, TB.id = 1, 2
function R.CountSelectedTracks() local n = 0 for _, t in ipairs(tracks) do if t.sel then n = n + 1 end end return n end
function R.GetSelectedTrack(_, i) local n = -1 for _, t in ipairs(tracks) do if t.sel then n = n + 1 if n == i then return t end end end end
function R.GetSet_LoopTimeRange() return SEL0, SEL1 end
function R.CountTracks() return #tracks end
function R.GetTrack(_, i) return tracks[i + 1] end
function R.TrackFX_GetCount(t) return #t.fx end
function R.TrackFX_GetFXName(t, i) return true, t.fx[i + 1].nome end
function R.TrackFX_GetNumParams(t, i) return #t.fx[i + 1].par end
function R.TrackFX_GetParamName(t, i, p) return true, t.fx[i + 1].par[p + 1] end
function R.TrackFX_GetParam(t, i, p) return t.fx[i + 1].val[p + 1] or 0 end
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
function R.GetFXEnvelope(t, fx, p, crea)
  local k = t.nome .. "|" .. fx .. "|" .. p
  if not ENVS[k] and crea then ENVS[k] = { pts = {} } end
  return ENVS[k]
end
function R.DeleteEnvelopePointRange(e, a, b)
  local r = {} for _, q in ipairs(e.pts) do if q[1] < a or q[1] > b then r[#r + 1] = q end end e.pts = r
end
function R.InsertEnvelopePoint(e, t, v) e.pts[#e.pts + 1] = { t, v } end
function R.Envelope_SortPoints(e) table.sort(e.pts, function(a, b) return a[1] < b[1] end) end
function R.CountEnvelopePoints(e) return #e.pts end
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

def curva(lua, nome_traccia, p, punti):
    ENVS = lua.globals().ENVS
    e = lua.table_from({"pts": lua.table_from([lua.table_from(q) for q in punti])})
    ENVS[f"{nome_traccia}|0|{p}"] = e

def leggi_env(lua, k):
    e = lua.globals().ENVS[k]
    if e is None: return []
    return [(q[1], q[2]) for q in e.pts.values()]

def prova(nome, val, curve=None, sel=(0.0, 40.0), risposte=()):
    lua = lupa.LuaRuntime(unpack_returned_tuples=True)
    g = lua.globals()
    g.PY_CAMPIONI, g.PY_ESEGUI = campioni, esegui
    g.SEL0, g.SEL1 = sel
    g.PROGETTO = str(PROG)
    g.PANNELLO_VAL = lua.table_from(val)
    g.RISPOSTE = lua.table_from(list(risposte))
    lua.execute(PRELUDIO)
    for p, punti in (curve or {}).items():
        curva(lua, "Regole", p, punti)
    src = SCRIPT.read_text()
    lua.execute(f"debug.getinfo = function() return {{ source = '@{SCRIPT.parent}/' }} end")
    f = lua.eval("function(src) local f, e = load(src, '@legame_regola.lua') if not f then error(e) end return f end")(src)
    f()
    print(f"===== {nome}")
    print("\n".join(str(v) for v in g.CONSOLE.values()))
    f_reg = PROG / "legame_ultima_applicazione.csv"
    reg = f_reg.read_text().splitlines() if f_reg.exists() else []
    if f_reg.exists(): f_reg.unlink()
    return lua, reg

if __name__ == "__main__":
    import csv as _csv
    def righe(reg):
        return list(_csv.DictReader(reg[1:]))
    def riassumi(reg, ts=(0, 10, 20, 30, 40)):
        R = righe(reg)
        for r in R:
            if abs(float(r["tempo_s"]) - round(float(r["tempo_s"]))) < 1e-6 and round(float(r["tempo_s"])) in ts:
                print(f"  t={r['tempo_s']:>6}  s={r['somiglianza']}  L={r['legame']}  propri A {r['percorso_A']:>7} B {r['percorso_B']:>7}"
                      f"  ->  A {r['az_A']:>7} B {r['az_B']:>7}  sep {r['separazione_applicata']}")
        return R
    # valori del pannello: legame, misura, condividono, correzione, perc_a, perc_b, (nascosti)
    base = [1, 0, 0, 0, -30, 30, 0, 0, 0, 0, 0]
    moto = {4: [(0, -30), (40, -150)], 5: [(0, 30), (40, 150)]}
    lua, reg = prova("1. accordo, movimento e posizione, percorsi che si aprono", base, moto)
    R1 = riassumi(reg)
    v = list(base); v[0] = 0
    lua0, reg0 = prova("2. legame 0: devono coincidere con i percorsi propri", v, moto)
    R0 = riassumi(reg0)
    err = max(abs(float(r["az_A"]) - float(r["percorso_A"])) + abs(float(r["az_B"]) - float(r["percorso_B"])) for r in R0)
    print("  errore massimo con legame 0:", err)
    v = list(base); v[2] = 1
    _, reg2 = prova("3. accordo, solo movimento", v, moto)
    riassumi(reg2)
    v = list(base); v[0] = -1
    _, reg3 = prova("4. contraddizione, movimento e posizione", v, moto)
    riassumi(reg3)
    # 5. percorso di A che gira dietro: da 150 a 179, salto a -179, poi a -150; B fermo a 0
    giro = {4: [(0, 150), (19.99, 179), (20.0, -179), (40, -150)]}
    v = list(base); v[5] = 0; v[0] = 0
    _, reg4 = prova("5. continuita' dietro l'ascoltatore (legame 0)", v, giro)
    R4 = riassumi(reg4, ts=(0, 19, 20, 21, 40))
    salti = max(abs(float(R4[i + 1]["distanza_percorsi"]) - float(R4[i]["distanza_percorsi"])) for i in range(len(R4) - 1))
    print("  salto massimo della distanza fra percorsi fra due punti:", salti)
    # curve scritte
    for k in ("Multi-AmbiEncoder|0|0", "Multi-AmbiEncoder|0|1", "Multi-AmbiEncoder|0|5", "Regole|0|8", "Regole|0|9"):
        pts = leggi_env(lua, k)
        print(f"  curva {k}: {len(pts)} punti, primo {pts[0] if pts else None}, ultimo {pts[-1] if pts else None}")

    # 6. movimenti nella stessa direzione, velocita' diverse: A da -30 a +90, B da +30 a +60
    stessa = {4: [(0, -30), (40, 90)], 5: [(0, 30), (40, 60)]}
    for cond in (0, 1):
        v = list(base); v[2] = cond
        _, r = prova(f"6.{cond} accordo, stessa direzione, condividono={'solo movimento' if cond else 'movimento e posizione'}", v, stessa)
        riassumi(r)

    # 7-9: nessuna curva dei percorsi (il caso di Lorenzo, 23 nov sera)
    _, r = prova("7. senza percorsi, risposta Si': crea i percorsi di prova", base, None, risposte=[6])
    riassumi(r)
    v = list(base); v[2] = 1
    _, r = prova("8. senza percorsi, solo movimento: No al primo popup, OK al secondo", v, None, risposte=[7, 1])
    riassumi(r)
    _, r = prova("9. senza percorsi, movimento e posizione, risposta No", base, None, risposte=[7])
    riassumi(r)
    _, r = prova("10. senza percorsi, Annulla", base, None, risposte=[2])
    print("  registro scritto:", bool(r))
