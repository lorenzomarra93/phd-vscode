-- Prova: scrive un cerchio per la sorgente 1 (e la sorgente 2 in opposizione)
-- come automazioni X/Y dell'ICST AmbiEncoder, solo dentro la selezione temporale.
-- Serve a verificare: scrittura delle curve e convenzione degli assi.
-- Uso: seleziona la traccia con l'AmbiEncoder, crea una selezione temporale, Run.
-- Atteso: la sorgente 1 parte DAVANTI e gira verso DESTRA; la 2 parte dietro.

local NOME_PLUGIN = "ambiencoder"
local SORGENTI    = 2      -- quante sorgenti muovere
local RAGGIO      = 0.7    -- in unità della scena (-1..1)
local PUNTI_AL_S  = 20     -- densità dei punti di automazione
local PRIMO, PASSO = 10, 5 -- verificato: X s = 10 + (s-1)*5, Y = +1, Z = +2, poi Gain e Mute

local tr = reaper.GetSelectedTrack(0, 0)
if not tr then reaper.MB("Seleziona la traccia con l'AmbiEncoder.", "Cerchio di prova", 0) return end
local fx
for i = 0, reaper.TrackFX_GetCount(tr) - 1 do
  local _, n = reaper.TrackFX_GetFXName(tr, i, "")
  if n:lower():find(NOME_PLUGIN, 1, true) then fx = i break end
end
if not fx then reaper.MB("Nessun AmbiEncoder sulla traccia selezionata.", "Cerchio di prova", 0) return end

local t0, t1 = reaper.GetSet_LoopTimeRange(false, false, 0, 0, false)
if t1 - t0 < 0.5 then reaper.MB("Crea una selezione temporale di almeno mezzo secondo.", "Cerchio di prova", 0) return end

-- Verificato il 12 ottobre con icst_parametri.lua: i parametri "X s", "Y s", "Z s" mostrano 0..1,
-- con 0,5 al centro. La coordinata della scena (-1..1) diventa quindi (v + 1) / 2, come nel writer ICST.
-- (La taratura sul valore mostrato qui non serve: il plugin mostra il valore normalizzato, non la coordinata.)
local function normalizza(v) return math.max(0, math.min(1, (v + 1) / 2)) end
local NOMI = { [0] = "x", [1] = "y" }

local rapporto = {}
reaper.Undo_BeginBlock()
for s = 1, SORGENTI do
  local fase = (s - 1) * math.pi                    -- la sorgente 2 parte dalla parte opposta
  for asse = 0, 1 do                                -- 0 = X (destra), 1 = Y (davanti)
    local p = PRIMO + (s - 1) * PASSO + asse
    local _, nome = reaper.TrackFX_GetParamName(tr, fx, p, "")
    local atteso = NOMI[asse] .. " " .. s                  -- es. "x 1": controllo di sicurezza sul nome
    local env = (nome:lower():gsub("%s+", " ") == atteso) and reaper.GetFXEnvelope(tr, fx, p, true) or nil
    if not env then rapporto[#rapporto + 1] = string.format("SALTATO param %d: nome '%s', atteso '%s'", p, nome, atteso) end
    if env then
      if reaper.SetEnvelopeInfo_Value then           -- non esiste nelle versioni meno recenti di Reaper
        reaper.SetEnvelopeInfo_Value(env, "B_ACTIVE", 1)
        reaper.SetEnvelopeInfo_Value(env, "B_VISIBLE", 1)
      end                                            -- GetFXEnvelope(..., true) crea comunque la curva attiva
      reaper.DeleteEnvelopePointRange(env, t0 - 0.001, t1 + 0.001)
      local n = math.max(2, math.floor((t1 - t0) * PUNTI_AL_S))
      for k = 0, n do
        local t = t0 + (t1 - t0) * k / n
        local a = 2 * math.pi * k / n + fase       -- 0 = davanti, cresce verso destra
        local v = (asse == 0) and RAGGIO * math.sin(a) or RAGGIO * math.cos(a)
        reaper.InsertEnvelopePoint(env, t, normalizza(v), 0, 0, false, true)
      end
      reaper.Envelope_SortPoints(env)
      rapporto[#rapporto + 1] = string.format("sorgente %d, param %d '%s': scritto", s, p, nome)
    end
  end
end
reaper.Undo_EndBlock("Cerchio di prova AmbiEncoder", -1)
reaper.UpdateArrange()
reaper.ShowConsoleMsg("Cerchio di prova scritto:\n" .. table.concat(rapporto, "\n") .. "\n")
