-- Diagnostica: elenca i parametri dell'ICST AmbiEncoder sulla traccia selezionata,
-- con il valore mostrato dal plugin a 0, 0.5 e 1 (per capire unità e intervalli).
-- Scrive il risultato in ~/Desktop/ICST Pipeline/encoder_parametri.txt e nella console di Reaper.
-- Uso: seleziona la traccia con l'AmbiEncoder, poi Actions > Load ReaScript > questo file > Run.

local NOME_PLUGIN = "ambiencoder"
local MAX_PARAM = 40   -- i primi 40 bastano per vedere le prime sorgenti

local tr = reaper.GetSelectedTrack(0, 0)
if not tr then reaper.MB("Seleziona la traccia con l'AmbiEncoder.", "ICST parametri", 0) return end

local fx
for i = 0, reaper.TrackFX_GetCount(tr) - 1 do
  local _, n = reaper.TrackFX_GetFXName(tr, i, "")
  if n:lower():find(NOME_PLUGIN, 1, true) then fx = i break end
end
if not fx then reaper.MB("Nessun AmbiEncoder sulla traccia selezionata.", "ICST parametri", 0) return end

local function mostrato(p, v)
  local _, s = reaper.TrackFX_FormatParamValueNormalized(tr, fx, p, v, "")
  return s
end

local _, nomefx = reaper.TrackFX_GetFXName(tr, fx, "")
local righe = { "Plugin: " .. nomefx, "Parametri totali: " .. reaper.TrackFX_GetNumParams(tr, fx),
                "indice | nome | valore attuale | a 0 | a 0.5 | a 1" }
for p = 0, math.min(MAX_PARAM, reaper.TrackFX_GetNumParams(tr, fx)) - 1 do
  local _, nome = reaper.TrackFX_GetParamName(tr, fx, p, "")
  local orig = reaper.TrackFX_GetParamNormalized(tr, fx, p)
  local _, attuale = reaper.TrackFX_GetFormattedParamValue(tr, fx, p, "")
  righe[#righe + 1] = string.format("%3d | %s | %s (%.3f) | %s | %s | %s",
    p, nome, attuale, orig, mostrato(p, 0), mostrato(p, 0.5), mostrato(p, 1))
end

local testo = table.concat(righe, "\n")
reaper.ShowConsoleMsg(testo .. "\n")
local cartella = os.getenv("HOME") .. "/Desktop/ICST Pipeline"
local f = io.open(cartella .. "/encoder_parametri.txt", "w")
if f then f:write(testo .. "\n") f:close() end
