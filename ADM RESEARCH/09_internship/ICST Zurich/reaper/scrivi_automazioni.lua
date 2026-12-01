-- Bozza, NON ancora provata in Reaper. Scrive le posizioni calcolate da Python come automazioni
-- dell'ICST AmbiEncoder_64 (una sola traccia, fino a 64 sorgenti = canali della traccia).
-- Mappatura dei parametri presa dal writer ufficiale ICST
-- (JS_Write_AmbiEncoder64_Spat_Motion_Automation.lua, ICST Ambi Motion Map Bundle):
--   parametro (API, da 0) della sorgente s = 10 + (s-1)*5 + {0: X, 1: Y, 2: Z}, valori normalizzati 0..1 (0.5 = centro).
-- Assi dell'encoder (guida ICST Kristall v2.4): +X destra, +Y davanti, +Z alto: coincidono con la pipeline.
-- Legge posizioni.csv nella cartella del progetto: sorgente,tempo_s,x,y,z  (x, y, z fra -1 e 1)

local NOME_PLUGIN  = "ambiencoder"
local PRIMO_PARAM  = 10
local PASSO        = 5

local function clamp(v, a, b) return math.max(a, math.min(b, v)) end

local tr = reaper.GetSelectedTrack(0, 0)
if not tr then reaper.ShowMessageBox("Seleziona la traccia con l'AmbiEncoder_64", "Regole spaziali", 0) return end
local fx
for i = 0, reaper.TrackFX_GetCount(tr) - 1 do
  local _, n = reaper.TrackFX_GetFXName(tr, i, "")
  if n:lower():find(NOME_PLUGIN, 1, true) then fx = i break end
end
if not fx then reaper.ShowMessageBox("Nessun AmbiEncoder sulla traccia selezionata", "Regole spaziali", 0) return end

local percorso = reaper.GetProjectPath("") .. "/posizioni.csv"
local f = io.open(percorso, "r")
if not f then reaper.ShowMessageBox("Manca " .. percorso, "Regole spaziali", 0) return end
local dati = {}
for riga in f:lines() do
  local s, t, x, y, z = riga:match("^(%d+),([^,]+),([^,]+),([^,]+),([^,]+)$")
  if s then
    s = tonumber(s)
    dati[s] = dati[s] or {}
    table.insert(dati[s], {tonumber(t), tonumber(x), tonumber(y), tonumber(z)})
  end
end
f:close()

reaper.Undo_BeginBlock()
for s, punti in pairs(dati) do
  for asse = 0, 2 do
    local p = PRIMO_PARAM + (s - 1) * PASSO + asse
    local env = reaper.GetFXEnvelope(tr, fx, p, true)
    if env then
      local t0, t1 = punti[1][1], punti[#punti][1]
      reaper.DeleteEnvelopePointRange(env, t0 - 0.001, t1 + 0.001)  -- qui andranno escluse le regioni "manuale"
      for _, pt in ipairs(punti) do
        local v = clamp((pt[2 + asse] + 1) / 2, 0, 1)                -- da -1..1 a 0..1
        reaper.InsertEnvelopePoint(env, pt[1], v, 0, 0, false, true)
      end
      reaper.Envelope_SortPoints(env)
    end
  end
end
reaper.Undo_EndBlock("Regole spaziali: scrivi automazioni AmbiEncoder_64", -1)
reaper.UpdateArrange()
