-- Esporta l'audio che arriva a ogni sorgente dell'ICST AmbiEncoder, solo nella selezione temporale.
-- Per ogni send verso l'encoder: sorgente = canale di destinazione + 1; si esporta il canale
-- sorgente del send (lo stesso che ascolta l'encoder), in un file WAV mono a 32 bit float.
-- L'audio è letto prima degli effetti della traccia (audio accessor di Reaper).
-- Uscita in ~/Desktop/ICST Pipeline/regione/: sorgente_01.wav, sorgente_02.wav, ... e manifesto.json.
-- Uso: crea una selezione temporale; seleziona la traccia dell'encoder (o lascia che lo script la cerchi); Run.

local NOME_PLUGIN = "ambiencoder"
local CARTELLA    = os.getenv("HOME") .. "/Desktop/ICST Pipeline/regione"
local BLOCCO      = 4096   -- campioni letti per volta

local function avviso(s) reaper.MB(s, "Esporta sorgenti", 0) end

local function ha_encoder(t)
  for i = 0, reaper.TrackFX_GetCount(t) - 1 do
    local _, n = reaper.TrackFX_GetFXName(t, i, "")
    if n:lower():find(NOME_PLUGIN, 1, true) then return true end
  end
  return false
end
local function nome(t) local _, n = reaper.GetTrackName(t) return n end

-- 1. traccia dell'encoder: quella selezionata, altrimenti la prima che ne contiene uno
local enc = reaper.GetSelectedTrack(0, 0)
if not (enc and ha_encoder(enc)) then
  enc = nil
  for i = 0, reaper.CountTracks(0) - 1 do
    local t = reaper.GetTrack(0, i)
    if ha_encoder(t) then enc = t break end
  end
end
if not enc then avviso("Nessuna traccia con l'AmbiEncoder nel progetto.") return end

-- 2. porzione da esportare
local t0, t1 = reaper.GetSet_LoopTimeRange(false, false, 0, 0, false)
if t1 - t0 < 0.1 then avviso("Crea una selezione temporale.") return end

-- 3. frequenza di campionamento: quella del progetto, altrimenti quella della scheda audio
local sr = math.floor(reaper.GetSetProjectInfo(0, "PROJECT_SRATE", 0, false))
if sr <= 0 then
  local _, s = reaper.GetAudioDeviceInfo("SRATE", "")
  sr = math.floor(tonumber(s) or 48000)
end

-- 4. tracce per nome (i send ricevuti danno il nome della traccia di partenza)
local per_nome = {}
for i = 0, reaper.CountTracks(0) - 1 do
  local t = reaper.GetTrack(0, i)
  local n = nome(t)
  per_nome[n] = per_nome[n] or {}
  table.insert(per_nome[n], t)
end

-- 5. scrittura di un WAV mono float32
local function scrivi_wav(percorso, campioni_str, n)
  local f = io.open(percorso, "wb")
  if not f then return false end
  local dati = n * 4
  f:write("RIFF", string.pack("<I4", 36 + dati), "WAVE",
          "fmt ", string.pack("<I4I2I2I4I4I2I2", 16, 3, 1, sr, sr * 4, 4, 32),
          "data", string.pack("<I4", dati))
  for _, blocco in ipairs(campioni_str) do f:write(blocco) end
  f:close()
  return true
end

-- 6. lettura dell'audio di un canale della traccia nella selezione
local function leggi_canale(t, canale, stereo)
  local nch = math.max(1, math.floor(reaper.GetMediaTrackInfo_Value(t, "I_NCHAN")))
  local acc = reaper.CreateTrackAudioAccessor(t)
  local totale = math.floor((t1 - t0) * sr + 0.5)
  local pezzi, letti, picco = {}, 0, 0
  while letti < totale do
    local n = math.min(BLOCCO, totale - letti)
    local buf = reaper.new_array(n * nch)
    reaper.GetAudioAccessorSamples(acc, sr, nch, t0 + letti / sr, n, buf)
    local v = buf.table(1, n * nch)
    local mono = {}
    for k = 1, n do
      local x = v[(k - 1) * nch + canale + 1] or 0
      if stereo and canale + 2 <= nch then x = 0.5 * (x + (v[(k - 1) * nch + canale + 2] or 0)) end
      mono[k] = x
      if math.abs(x) > picco then picco = math.abs(x) end
    end
    pezzi[#pezzi + 1] = string.pack("<" .. string.rep("f", n), table.unpack(mono))
    letti = letti + n
  end
  reaper.DestroyAudioAccessor(acc)
  return pezzi, totale, picco
end

-- 7. un file per ogni send verso l'encoder
reaper.RecursiveCreateDirectory(CARTELLA, 0)
for s = 1, 64 do os.remove(string.format("%s/sorgente_%02d.wav", CARTELLA, s)) end

local voci, rapporto = {}, {}
for i = 0, reaper.GetTrackNumSends(enc, -1) - 1 do
  local _, da = reaper.GetTrackReceiveName(enc, i, "")
  local src = math.floor(reaper.GetTrackSendInfo_Value(enc, -1, i, "I_SRCCHAN"))
  local dst = math.floor(reaper.GetTrackSendInfo_Value(enc, -1, i, "I_DSTCHAN"))
  local sorgente = (dst & 1023) + 1
  local tracce = per_nome[da] or {}
  if src < 0 then
    rapporto[#rapporto + 1] = string.format("SALTATA '%s': il send non porta audio", da)
  elseif #tracce ~= 1 then
    rapporto[#rapporto + 1] = string.format("SALTATA '%s': %d tracce con questo nome (servono nomi unici)", da, #tracce)
  else
    local canale, stereo = src & 1023, (src & 1024) == 0
    local pezzi, n, picco = leggi_canale(tracce[1], canale, stereo)
    local file = string.format("sorgente_%02d.wav", sorgente)
    if scrivi_wav(CARTELLA .. "/" .. file, pezzi, n) then
      local picco_db = picco > 0 and 20 * math.log(picco, 10) or -200
      voci[#voci + 1] = string.format(
        '    {"sorgente": %d, "traccia": "%s", "canale": %d, "stereo": %s, "file": "%s", "picco_db": %.1f}',
        sorgente, da:gsub('"', '\\"'), canale + 1, tostring(stereo), file, picco_db)
      rapporto[#rapporto + 1] = string.format("sorgente %d ← '%s' canale %d%s: %s, picco %.1f dB%s",
        sorgente, da, canale + 1, stereo and " (stereo mediato)" or "", file, picco_db,
        picco == 0 and "  ATTENZIONE: silenzio" or "")
    end
  end
end

-- 8. manifesto per Python
local m = io.open(CARTELLA .. "/manifesto.json", "w")
m:write("{\n",
  string.format('  "progetto": "%s",\n', (reaper.GetProjectName(0, "")):gsub('"', '\\"')),
  string.format('  "encoder": "%s",\n', nome(enc):gsub('"', '\\"')),
  string.format('  "inizio_s": %.6f,\n  "fine_s": %.6f,\n  "sr": %d,\n', t0, t1, sr),
  '  "sorgenti": [\n', table.concat(voci, ",\n"), "\n  ]\n}\n")
m:close()

reaper.ShowConsoleMsg(string.format("Esportazione %.2f–%.2f s, %d Hz, in %s\n%s\n",
  t0, t1, sr, CARTELLA, table.concat(rapporto, "\n")))
