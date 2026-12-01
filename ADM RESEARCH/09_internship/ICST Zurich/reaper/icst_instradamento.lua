-- Diagnostica: quale traccia alimenta quale sorgente dell'AmbiEncoder?
-- Seleziona la traccia con l'AmbiEncoder e lancia lo script.
-- Guarda (1) le tracce figlie della cartella, con il loro offset di canale verso il genitore,
--        (2) i send che arrivano all'encoder, con il canale di destinazione.
-- Sorgente N = canale N della traccia dell'encoder.

local tr = reaper.GetSelectedTrack(0, 0)
if not tr then reaper.MB("Seleziona la traccia con l'AmbiEncoder.", "Instradamento ICST", 0) return end

local function nome(t) local _, n = reaper.GetTrackName(t) return n end
local righe = { "Traccia encoder: " .. nome(tr) ..
  "  (canali: " .. math.floor(reaper.GetMediaTrackInfo_Value(tr, "I_NCHAN")) .. ")", "" }

-- (1) tracce figlie dirette della cartella
righe[#righe + 1] = "Figlie della cartella (offset verso il genitore → sorgenti):"
local trovate = 0
for i = 0, reaper.CountTracks(0) - 1 do
  local t = reaper.GetTrack(0, i)
  if reaper.GetParentTrack(t) == tr then
    trovate = trovate + 1
    local offs  = math.floor(reaper.GetMediaTrackInfo_Value(t, "C_MAINSEND_OFFS"))
    local nch   = math.floor(reaper.GetMediaTrackInfo_Value(t, "I_NCHAN"))
    local main  = reaper.GetMediaTrackInfo_Value(t, "B_MAINSEND") == 1
    local sorg  = (nch <= 1 or nch == 2) and tostring(offs + 1) or (offs + 1) .. "-" .. (offs + nch)
    if nch == 2 then sorg = (offs + 1) .. "-" .. (offs + 2) .. " (traccia stereo)" end
    righe[#righe + 1] = string.format("  '%s': offset %d, canali traccia %d, invio al genitore %s → sorgente %s",
      nome(t), offs, nch, main and "sì" or "NO", sorg)
  end
end
if trovate == 0 then righe[#righe + 1] = "  nessuna" end

-- (2) send ricevuti dall'encoder
righe[#righe + 1] = ""
righe[#righe + 1] = "Send ricevuti dall'encoder (canale di destinazione → sorgente):"
local nric = reaper.GetTrackNumSends(tr, -1)
for i = 0, nric - 1 do
  local _, da = reaper.GetTrackReceiveName(tr, i, "")
  local dst = math.floor(reaper.GetTrackSendInfo_Value(tr, -1, i, "I_DSTCHAN"))
  local src = math.floor(reaper.GetTrackSendInfo_Value(tr, -1, i, "I_SRCCHAN"))
  local mono = (src >= 0) and (src & 1024) ~= 0
  righe[#righe + 1] = string.format("  da '%s': canale destinazione %d%s → sorgente %d",
    da, (dst & 1023) + 1, mono and " (mono)" or " (stereo: anche la successiva)", (dst & 1023) + 1)
end
if nric == 0 then righe[#righe + 1] = "  nessuno" end

local testo = table.concat(righe, "\n")
reaper.ShowConsoleMsg(testo .. "\n")
local f = io.open(os.getenv("HOME") .. "/Desktop/ICST Pipeline/instradamento.txt", "w")
if f then f:write(testo .. "\n") f:close() end
