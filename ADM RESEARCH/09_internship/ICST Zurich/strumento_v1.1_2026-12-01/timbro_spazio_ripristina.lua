-- Timbro e spazio: rimette nell'encoder l'automazione di base (la tua). 26 novembre 2026.
--
-- timbro_spazio.lua, la prima volta, copia l'automazione X/Y/Z delle sorgenti in
-- timbro_spazio_analisi/base_automazione.txt e poi scrive nell'encoder il risultato della regola.
-- Questo script riscrive le curve X/Y/Z dalla copia, per intero, e segna che nell'encoder c'e' di nuovo
-- la base: puoi modificarla a mano, e al prossimo lancio di timbro_spazio.lua (modo Applica) la nuova
-- automazione diventa la base.

local ENCODER_NAME = "ambiencoder"
local EXT          = "ICST_timbro_spazio"
local TITOLO       = "Timbro e spazio: ripristina"

local function avviso(s) reaper.MB(s, TITOLO, 0) end

local enc_tr, enc_fx, enc_np = nil, nil, -1
for t = 0, reaper.CountTracks(0) - 1 do
  local tr = reaper.GetTrack(0, t)
  for i = 0, reaper.TrackFX_GetCount(tr) - 1 do
    local _, n = reaper.TrackFX_GetFXName(tr, i, "")
    if n:lower():find(ENCODER_NAME, 1, true) then
      local np = reaper.TrackFX_GetNumParams(tr, i)
      if np > enc_np then enc_tr, enc_fx, enc_np = tr, i, np end
    end
  end
end
if not enc_tr then avviso("Nel progetto non c'e' un AmbiEncoder.") return end

local FILE_BASE = reaper.GetProjectPath("") .. "/timbro_spazio_analisi/base_automazione.txt"
local f = io.open(FILE_BASE, "r")
if not f then avviso("Non c'e' una copia dell'automazione di base:\n" .. FILE_BASE) return end
local base, cur = {}, nil
for riga in f:lines() do
  local s, p, tipo, val = riga:match("^P (%d+) (%d+) (%a+) ([%d%.%-eE]+)$")
  if s then
    cur = { sorgente = tonumber(s), p = tonumber(p) }
    if tipo == "costante" then cur.costante = tonumber(val) else cur.punti = {} end
    base[#base + 1] = cur
  elseif cur and cur.punti then
    local t, v, fo, te = riga:match("^([%d%.%-eE]+) ([%d%.%-eE]+) (%d+) ([%d%.%-eE]+)$")
    if t then cur.punti[#cur.punti + 1] = { tonumber(t), tonumber(v), tonumber(fo), tonumber(te) } end
  end
end
f:close()
if #base == 0 then avviso("La copia dell'automazione di base e' vuota.") return end

local _, stato = reaper.GetProjExtState(0, EXT, "stato")
if stato ~= "finale" then
  local r = reaper.MB("Secondo il progetto nell'encoder c'e' gia' la base (la regola non e' stata applicata "
    .. "dopo l'ultimo ripristino). Riscrivere comunque la copia salvata?\n\n"
    .. "Le modifiche fatte a mano dopo la copia andrebbero perse.", TITOLO, 1)
  if r ~= 1 then return end
end

reaper.Undo_BeginBlock()
reaper.PreventUIRefresh(1)
local sorgenti, punti = {}, 0
for _, b in ipairs(base) do
  sorgenti[b.sorgente] = true
  local env = reaper.GetFXEnvelope(enc_tr, enc_fx, b.p, b.punti ~= nil)
  if env then reaper.DeleteEnvelopePointRange(env, -1e9, 1e9) end
  if b.punti then
    local ms = reaper.GetEnvelopeScalingMode(env)
    for _, q in ipairs(b.punti) do
      reaper.InsertEnvelopePoint(env, q[1], reaper.ScaleToEnvelopeMode(ms, q[2]), q[3], q[4], false, true)
      punti = punti + 1
    end
    reaper.Envelope_SortPoints(env)
  else
    reaper.TrackFX_SetParam(enc_tr, enc_fx, b.p, b.costante)
  end
end
reaper.PreventUIRefresh(-1)
reaper.Undo_EndBlock("Timbro e spazio: ripristina l'automazione di base", -1)
reaper.UpdateArrange()
reaper.SetProjExtState(0, EXT, "stato", "base")
reaper.SetProjExtState(0, EXT, "firma", "")

local elenco = {}
for s in pairs(sorgenti) do elenco[#elenco + 1] = s end
table.sort(elenco)
reaper.ShowConsoleMsg(string.format("Timbro e spazio: automazione di base rimessa nell'encoder (sorgenti %s, %d punti).\n"
  .. "Ora puoi modificarla a mano; al prossimo lancio in modo Applica diventa la nuova base.\n\n",
  table.concat(elenco, ", "), punti))
