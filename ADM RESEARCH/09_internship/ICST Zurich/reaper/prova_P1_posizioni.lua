-- prova_P1_posizioni.lua (2 dicembre 2026)
-- Prova P1 (somiglianza di timbro e vicinanza nello spazio). Scrive nell'ICST AmbiEncoder le posizioni delle
-- sorgenti 1-4 per tutta la sessione, a gradini, e crea le regioni (CAL-1...CAL-8, PROVA 1-4, T01-T48, PAUSA).
--
-- Legge studio_dati/prova_P1_2026-12-02/sessione/sessione_posizioni.csv:
--   regione, inizio_s, fine_s, cambio_s, d1, d2, d3, d4      (d = direzione 0-7 di ciascuna sorgente)
-- Azimut = OFFSET + 45 * d, in senso orario da davanti (convenzione ICST: X destra, Y davanti).
--   preset del decoder "Regular 2D - Octagon (8)":          OFFSET = 22,5 (altoparlanti a +-22,5, +-67,5 ...)
--   preset del decoder "Regular 2D - Centered Octagon (8)": OFFSET = 0    (altoparlanti a 0, 45, 90 ...)
-- Le sorgenti stanno sul cerchio di raggio 1, quota 0: sempre sulla direzione di un altoparlante.
--
-- Uso: Actions > Show action list > New action > Load ReaScript > questo file > Run.
-- Non serve selezionare niente: lo script cerca l'AmbiEncoder nel progetto.
-- Sovrascrive le automazioni X/Y/Z delle sorgenti 1-4 su tutta la sessione (Annulla: Ctrl/Cmd+Z).

local TITOLO       = "Prova P1: posizioni"
local ENCODER_NAME = "ambiencoder"
local N_SORGENTI   = 4
local qui = debug.getinfo(1, "S").source:match("^@(.*[/\\])") or ""
local CSV_DEFAULT = qui .. "../studio_dati/prova_P1_2026-12-02/sessione/sessione_posizioni.csv"

local function avviso(s) reaper.MB(s, TITOLO, 0) end

-- 1. preset del decoder -------------------------------------------------------------------------
local ok, risposta = reaper.GetUserInputs(TITOLO, 1,
  "Preset decoder (1 Octagon / 2 Centered),extrawidth=80", "1")
if not ok then return end
local scelta = tonumber(risposta)
if scelta ~= 1 and scelta ~= 2 then avviso("Scrivi 1 (Regular 2D - Octagon) o 2 (Centered Octagon).") return end
local OFFSET = (scelta == 1) and 22.5 or 0.0

-- 2. file delle posizioni -----------------------------------------------------------------------
local percorso = CSV_DEFAULT
local f = io.open(percorso, "r")
if not f then
  local ok2, scelto = reaper.GetUserFileNameForRead("", "sessione_posizioni.csv", "csv")
  if not ok2 then return end
  percorso = scelto
  f = io.open(percorso, "r")
  if not f then avviso("Non riesco ad aprire:\n" .. percorso) return end
end
local righe, testa = {}, nil
for riga in f:lines() do
  riga = riga:gsub("\r", "")
  if riga ~= "" then
    local c = {}
    for v in (riga .. ","):gmatch("([^,]*),") do c[#c + 1] = v end
    if not testa then testa = c
    else
      local r = { nome = c[1], t0 = tonumber(c[2]), t1 = tonumber(c[3]), tc = tonumber(c[4]), d = {} }
      for s = 1, N_SORGENTI do r.d[s] = tonumber(c[4 + s]) end
      if not (r.t0 and r.t1 and r.tc and r.d[N_SORGENTI]) then f:close() avviso("Riga non valida nel file:\n" .. riga) return end
      righe[#righe + 1] = r
    end
  end
end
f:close()
if #righe == 0 then avviso("Il file delle posizioni e' vuoto:\n" .. percorso) return end
table.sort(righe, function(a, b) return a.tc < b.tc end)
local t_fine = 0
for _, r in ipairs(righe) do t_fine = math.max(t_fine, r.t1) end

-- 3. encoder e parametri (cercati per nome: "X 1", "Y 1", "Z 1" ...) ---------------------------
local enc_tr, enc_fx, enc_np, enc_nome = nil, nil, -1, ""
for t = 0, reaper.CountTracks(0) - 1 do
  local tr = reaper.GetTrack(0, t)
  for i = 0, reaper.TrackFX_GetCount(tr) - 1 do
    local _, n = reaper.TrackFX_GetFXName(tr, i, "")
    if n:lower():find(ENCODER_NAME, 1, true) then
      local np = reaper.TrackFX_GetNumParams(tr, i)
      if np > enc_np then
        local _, nt = reaper.GetTrackName(tr)
        enc_tr, enc_fx, enc_np, enc_nome = tr, i, np, nt .. " / " .. n
      end
    end
  end
end
if not enc_tr then avviso("Nel progetto non c'e' un ICST AmbiEncoder.") return end

local mappa, elenco = {}, {}
for p = 0, reaper.TrackFX_GetNumParams(enc_tr, enc_fx) - 1 do
  local _, nome = reaper.TrackFX_GetParamName(enc_tr, enc_fx, p, "")
  if p < 32 then elenco[#elenco + 1] = string.format("%3d  %s", p, nome) end
  local asse, num = nome:lower():match("^%s*([xyz])%s*(%d+)%s*$")
  if asse and mappa[asse .. tonumber(num)] == nil then mappa[asse .. tonumber(num)] = p end
end
for s = 1, N_SORGENTI do
  if not (mappa["x" .. s] and mappa["y" .. s] and mappa["z" .. s]) then
    reaper.ShowConsoleMsg("Prova P1: non trovo X/Y/Z della sorgente " .. s .. ". Primi parametri:\n"
      .. table.concat(elenco, "\n") .. "\n\n")
    avviso("Non trovo i parametri X/Y/Z della sorgente " .. s .. ": l'elenco e' nella console.") return
  end
end

local conferma = reaper.MB(string.format(
  "Encoder: %s\nPreset decoder: %s (offset %.1f gradi)\nFile: %s\n\n%d cambi di posizione da 0 a %.0f s.\n"
  .. "Le automazioni X/Y/Z delle sorgenti 1-4 vengono riscritte e le regioni della prova ricreate. Procedo?",
  enc_nome, scelta == 1 and "Regular 2D - Octagon (8)" or "Regular 2D - Centered Octagon (8)", OFFSET,
  percorso, #righe, t_fine), TITOLO, 1)
if conferma ~= 1 then return end

-- 4. automazioni a gradini ---------------------------------------------------------------------
local function coord(d)
  local a = math.rad(OFFSET + 45 * d)
  return math.sin(a), math.cos(a), 0.0            -- X destra, Y davanti, Z alto
end
local function norm(v) return math.max(0, math.min(1, (v + 1) / 2)) end   -- -1..1 -> 0..1 (parametro host)

reaper.Undo_BeginBlock()
reaper.PreventUIRefresh(1)
local punti, mancati = 0, 0
for s = 1, N_SORGENTI do
  for asse_i, asse in ipairs({ "x", "y", "z" }) do
    local env = reaper.GetFXEnvelope(enc_tr, enc_fx, mappa[asse .. s], true)
    if not env then mancati = mancati + 1 else
      local ms = reaper.GetEnvelopeScalingMode(env)
      reaper.DeleteEnvelopePointRange(env, -1, t_fine + 60)
      local prima = true
      for _, r in ipairs(righe) do
        local c = { coord(r.d[s]) }
        local v = reaper.ScaleToEnvelopeMode(ms, norm(c[asse_i]))
        if prima and r.tc > 0 then          -- un punto anche a 0, con la prima posizione
          reaper.InsertEnvelopePoint(env, 0, v, 1, 0, false, true)
          punti = punti + 1
        end
        reaper.InsertEnvelopePoint(env, r.tc, v, 1, 0, false, true)   -- forma 1 = gradino
        punti = punti + 1
        prima = false
      end
      reaper.Envelope_SortPoints(env)
    end
  end
end

-- 5. regioni (quelle con gli stessi nomi vengono tolte e ricreate) ------------------------------
local nomi = {}
for _, r in ipairs(righe) do nomi[r.nome] = true end
local da_togliere = {}
local i = 0
while true do
  local ret, isrgn, _, _, nome, idx = reaper.EnumProjectMarkers3(0, i)
  if ret == 0 then break end
  if isrgn and nomi[nome] then da_togliere[#da_togliere + 1] = idx end
  i = i + 1
end
for _, idx in ipairs(da_togliere) do reaper.DeleteProjectMarker(0, idx, true) end
local COLORI = { CAL = 0x808080, PROVA = 0xC08040, T = 0x4080C0, PAUSA = 0x40A040 }
for _, r in ipairs(righe) do
  local fam = r.nome:match("^CAL") and "CAL" or r.nome:match("^PROVA") and "PROVA"
    or r.nome:match("^PAUSA") and "PAUSA" or "T"
  reaper.AddProjectMarker2(0, true, r.t0, r.t1, r.nome, -1, reaper.ColorToNative(
    (COLORI[fam] >> 16) & 255, (COLORI[fam] >> 8) & 255, COLORI[fam] & 255) | 0x1000000)
end

reaper.PreventUIRefresh(-1)
reaper.Undo_EndBlock("Prova P1: posizioni delle sorgenti 1-4", -1)
reaper.UpdateArrange()

-- 6. riassunto ---------------------------------------------------------------------------------
local function gradi(d) return (OFFSET + 45 * d) % 360 end
local esempio = {}
for _, r in ipairs(righe) do
  if r.nome == "CAL-1" or r.nome == "CAL-2" or r.nome == "PROVA 1" or r.nome == "PROVA 2" then   -- mai una prova T: la console non deve svelare le condizioni
    esempio[#esempio + 1] = string.format("  %-8s a %7.1f s: sorgenti 1-4 a %5.1f, %5.1f, %5.1f, %5.1f gradi",
      r.nome, r.tc, gradi(r.d[1]), gradi(r.d[2]), gradi(r.d[3]), gradi(r.d[4]))
  end
end
reaper.ShowConsoleMsg(string.format(
  "Prova P1: %d punti scritti in %s (offset %.1f gradi); %d regioni; %d curve non trovate.\n"
  .. "Controllo (azimut orario da davanti):\n%s\n"
  .. "Durante CAL-1...CAL-8 il rumore rosa deve uscire, in ordine, da un altoparlante alla volta in senso orario.\n\n",
  punti, enc_nome, OFFSET, #righe, mancati, table.concat(esempio, "\n")))
if mancati > 0 then avviso("Attenzione: " .. mancati .. " curve dell'encoder non sono state create.") end
