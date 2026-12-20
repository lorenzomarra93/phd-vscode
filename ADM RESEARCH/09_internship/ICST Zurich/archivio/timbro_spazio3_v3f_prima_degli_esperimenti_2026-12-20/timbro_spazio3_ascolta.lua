-- Timbro e spazio 3: ascoltatore dei tasti Preview e WRITE del pannello. 8 dicembre 2026 (copia di quello della v2).
--
-- Un effetto JSFX non puo' lanciare script ne' programmi. Questo script resta acceso in sottofondo (reaper.defer):
-- quando nel pannello premi Preview o WRITE, il pannello scrive un numero nella memoria condivisa "ICST_timbro_spazio3";
-- l'ascoltatore lo vede e lancia timbro_spazio3.lua, come se lo avessi lanciato da Actions.
--
-- Lancialo una volta per sessione (Actions -> Load ReaScript... -> Run). Per spegnerlo, rilancialo: REAPER chiede
-- se terminarlo. Per averlo sempre acceso, mettilo nelle azioni d'avvio (vedi timbro_spazio3_LEGGIMI.md).
-- Mentre Python lavora REAPER resta fermo qualche secondo, come con il lancio da Actions.

local GMEM   = "ICST_timbro_spazio3"
local G_CMD  = 950    -- il pannello lo incrementa a ogni Preview o WRITE
local G_VIVO = 952    -- l'ascoltatore lo incrementa a ogni giro: il pannello capisce che e' acceso
local G_OCC  = 953    -- 1 mentre il calcolo e' in corso
local G_TASTO = 954   -- tasto premuto nel pannello: 0 Preview, 1 WRITE
local qui = debug.getinfo(1, "S").source:match("^@(.*[/\\])") or ""
local SCRIPT = qui .. "timbro_spazio3.lua"

reaper.gmem_attach(GMEM)
local ultimo = reaper.gmem_read(G_CMD)
local giro = 0
reaper.gmem_write(G_OCC, 0)

local function ciclo()
  reaper.gmem_attach(GMEM)
  giro = (giro + 1) % 1000000
  reaper.gmem_write(G_VIVO, giro)
  local c = reaper.gmem_read(G_CMD)
  if c ~= ultimo then
    ultimo = c
    TIMBRO3_TASTO = (reaper.gmem_read(G_TASTO) >= 0.5) and 1 or 0
    reaper.ShowConsoleMsg("Timbro e spazio 3: " .. (TIMBRO3_TASTO == 1 and "WRITE" or "Preview") .. " dal pannello.\n")
    reaper.gmem_write(G_OCC, 1)
    local ok, err = pcall(dofile, SCRIPT)
    TIMBRO3_TASTO = nil
    reaper.gmem_attach(GMEM)
    if not ok then reaper.ShowConsoleMsg("Timbro e spazio 3: errore nello script\n" .. tostring(err) .. "\n\n") end
    reaper.gmem_write(G_OCC, 0)
  end
  reaper.defer(ciclo)
end

reaper.atexit(function()
  reaper.gmem_attach(GMEM)
  reaper.gmem_write(G_VIVO, -1)
  reaper.gmem_write(G_OCC, 0)
end)
reaper.ShowConsoleMsg("Timbro e spazio 3: ascoltatore acceso. I tasti Preview e WRITE del pannello ora funzionano "
  .. "(fino alla chiusura di REAPER; per spegnerlo rilancia questo script).\n")
ciclo()
