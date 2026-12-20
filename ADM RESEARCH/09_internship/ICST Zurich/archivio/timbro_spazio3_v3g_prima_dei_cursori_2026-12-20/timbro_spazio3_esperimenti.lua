-- Timbro e spazio 3, opzioni sperimentali v3g (20 dicembre 2026).
--
-- Le opzioni non hanno ancora cursori nel pannello: stanno nello stato del progetto (si salvano con il progetto).
-- Questo script apre una finestra per leggerle e cambiarle. Poi premi Preview o WRITE nel pannello come sempre.
-- Tutte spente = v3f identica. Dettagli e misure: timbro_spazio3_LEGGIMI.md, sezione "v3g".

local EXT = "ICST_timbro_spazio3"
local CHIAVI = {
  { "auto_cal", "Calibrazione automatica (off/comune/suono)", "off" },
  { "polare", "Mappa polare (0/1)", "0" },
  { "liscio1", "Lisciatura singolo suono (s, 0 = no)", "0" },
  { "auto_sens", "Sensibilita' relativa overlap (0/1)", "0" },
  { "auto_sens3", "Sensibilita' relativa proximity (0/1)", "0" },
  { "az_max", "Polare: rotazione massima (gradi)", "90" },
  { "el_max", "Polare: quota massima (gradi)", "60" },
}

local nomi, valori = {}, {}
for i, c in ipairs(CHIAVI) do
  local _, v = reaper.GetProjExtState(0, EXT, "esp_" .. c[1])
  nomi[i] = c[2]
  valori[i] = (v ~= nil and v ~= "") and v or c[3]
end

local ok, risposta = reaper.GetUserInputs("Timbro e spazio 3: opzioni sperimentali v3g", #CHIAVI,
  table.concat(nomi, ",") .. ",extrawidth=120", table.concat(valori, ","))
if not ok then return end

local i = 0
for v in (risposta .. ","):gmatch("([^,]*),") do
  i = i + 1
  if CHIAVI[i] then
    v = v:gsub("^%s+", ""):gsub("%s+$", "")
    reaper.SetProjExtState(0, EXT, "esp_" .. CHIAVI[i][1], v)
  end
end
reaper.MarkProjectDirty(0)
reaper.ShowConsoleMsg("Timbro e spazio 3: opzioni sperimentali salvate nel progetto. Premi Preview o WRITE.\n")
