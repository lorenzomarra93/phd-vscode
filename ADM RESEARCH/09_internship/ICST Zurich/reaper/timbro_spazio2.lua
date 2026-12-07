-- Timbro e spazio 2, versione semplice (3 dicembre 2026, pomeriggio): matrice a spine, quattro descrittori,
-- una regola (Distanza), carrier acceso/spento. La versione a moduli della mattina e' in archivio/v2_moduli_2026-12-03/.
--
-- Uso: pannello "Timbro e spazio 2" (timbro_spazio2_pannello.jsfx) su una traccia qualsiasi; selezione temporale;
--      tracce dei suoni selezionate (2..8, nell'ordine del progetto); poi il pulsante CALCOLA del pannello
--      (serve timbro_spazio2_ascolta.lua in esecuzione) oppure questo script da Actions.
--      Senza selezione temporale o senza tracce selezionate usa quelle dell'ultimo calcolo.
--      NON tenere nello stesso progetto il pannello della v1: lo script v1 troverebbe anche questo.
--
-- Che cosa fa: copia della base X/Y/Z (timbro_spazio2_analisi/base_automazione.txt), analisi degli eventi come la
-- v1.2 (riusata se audio e selezione non cambiano), regola con i pesi della matrice
-- (sovrapposizione spettrale, dinamica, centroide o f0, rumorosita'), carrier dal cursore Carrier (automatizzabile)
-- se "Segui il carrier" e' acceso; in modo Applica scrive X/Y/Z dentro la selezione; passa i dati al pannello
-- (gmem "ICST_timbro_spazio2"); una riga nel registro.
-- Convenzione ICST: X destra, Y fronte, Z alto; parametro dell'encoder 0..1 = coordinata -1..+1.

local PYTHON       = "/Users/lorenzomarra/Desktop/PHD - VScode/ADM RESEARCH/.venv/bin/python"
local VERSIONE     = "2026-12-07-v2.2-regola-curva"
local VERSIONE_AN  = "2026-12-01-v1.2"   -- l'analisi e' quella della v1.2
local PANEL_NAME   = "timbro e spazio 2"
local ENCODER_NAME = "ambiencoder"
local GMEM         = "ICST_timbro_spazio2"
local EXT          = "ICST_timbro_spazio2"
local MAX_SORGENTI = 8
local MAX_PUNTI    = 4000
local MAX_STATI    = 2000
local MAX_EVENTI   = 499
local PASSO_MIN    = 0.05
local TOLL_POS     = 0.002
local BLOCCO       = 4096
local TITOLO       = "Timbro e spazio 2"
-- cursori del pannello (indice del parametro = numero del cursore - 1)
local P = { modo = 0, regola = 1, forza = 2, transizione = 3, sensibilita = 4, tenuta = 5, ritardo = 6,
            carrier = 7, segui = 8, prima = 9, centro = 10, pesi = 11 }
-- memoria condivisa (stessa mappa nel pannello)
local G = { serie = 0, n = 1, npunti = 2, t0 = 3, dt = 4, nstati = 5, modo = 6, t1 = 13, trans = 14,
            tenuta = 16, sorg = 20, nomi = 40, base = 1000, fin = 70000, acc = 140000,
            st_t = 150000, st_q = 300000, ev = 250000, evq = 270000, zb = 400000, zf = 440000,
            leg = 480000, rit = 520000, dc = 560000, carr = 600000, ov = 700000,
            regola = 900, regola_curva = 901, forza = 902, sens = 903, ritardo = 904, segui = 905, centro = 906, pesi = 910 }
local DNOMI = { "sovrapposizione spettrale", "dinamica", "centroide", "rumorosita'" }
local NQ = 4     -- per stato e per sorgente: dinamica, centroide, f0, rumorosita'

local function avviso(s) reaper.MB(s, TITOLO, 0) end
local function clamp(v, a, b) return math.max(a, math.min(b, v)) end
local qui = debug.getinfo(1, "S").source:match("^@(.*[/\\])") or ""
local SCRIPT_PY = qui .. "../pipeline/timbro_spazio2.py"

-- 1. controlli -----------------------------------------------------------------------------------
local t0, t1 = reaper.GetSet_LoopTimeRange(false, false, 0, 0, false)
if t1 - t0 < 0.5 then
  local _, s0 = reaper.GetProjExtState(0, EXT, "sel_t0")
  local _, s1 = reaper.GetProjExtState(0, EXT, "sel_t1")
  t0, t1 = tonumber(s0) or 0, tonumber(s1) or 0
  if t1 - t0 < 0.5 then avviso("Fai una selezione temporale di almeno mezzo secondo.") return end
end

local pan_tr, pan_fx
local enc_tr, enc_fx, enc_np, enc_nome = nil, nil, -1, ""
for t = 0, reaper.CountTracks(0) - 1 do
  local tr = reaper.GetTrack(0, t)
  for i = 0, reaper.TrackFX_GetCount(tr) - 1 do
    local _, n = reaper.TrackFX_GetFXName(tr, i, "")
    local nl = n:lower()
    if not pan_tr and nl:find(PANEL_NAME, 1, true) then pan_tr, pan_fx = tr, i end
    if nl:find(ENCODER_NAME, 1, true) then
      local np = reaper.TrackFX_GetNumParams(tr, i)
      if np > enc_np then
        local _, nt = reaper.GetTrackName(tr)
        enc_tr, enc_fx, enc_np, enc_nome = tr, i, np, nt .. " / " .. n
      end
    end
  end
end
if not pan_tr then avviso("Manca il pannello \"Timbro e spazio 2\" (JSFX timbro_spazio2_pannello).") return end
if not enc_tr then avviso("Nel progetto non c'e' un AmbiEncoder.") return end

local tracce = {}
for i = 0, reaper.CountSelectedTracks(0) - 1 do
  local tr = reaper.GetSelectedTrack(0, i)
  if tr ~= enc_tr and tr ~= pan_tr then tracce[#tracce + 1] = tr end
end
if #tracce < 2 then
  -- nessuna selezione: le tracce dell'ultimo calcolo
  tracce = {}
  local _, lista_g = reaper.GetProjExtState(0, EXT, "tracce")
  for guid in lista_g:gmatch("[^;]+") do
    for t = 0, reaper.CountTracks(0) - 1 do
      local tr = reaper.GetTrack(0, t)
      if reaper.GetTrackGUID(tr) == guid then tracce[#tracce + 1] = tr end
    end
  end
end
if #tracce < 2 then avviso("Seleziona le tracce dei suoni: almeno 2, al massimo " .. MAX_SORGENTI .. ".") return end
local troppe = #tracce > MAX_SORGENTI
while #tracce > MAX_SORGENTI do table.remove(tracce) end
local N = #tracce

local function par(p) return reaper.TrackFX_GetParam(pan_tr, pan_fx, p) end
local modo        = (par(P.modo) >= 0.5) and 1 or 0
local regola      = clamp(par(P.regola), -1, 1)
local forza       = clamp(par(P.forza), 0, 1)
local transizione = clamp(par(P.transizione), 0, 2000)
local sensibilita = clamp(par(P.sensibilita), 0, 1)
local tenuta      = clamp(par(P.tenuta), 0, 5000)
local ritardo     = clamp(par(P.ritardo), 0, 4000)
local segui       = (par(P.segui) >= 0.5)
local prima       = clamp(math.floor(par(P.prima) + 0.5), 1, 64)
local centro      = (par(P.centro) >= 0.5) and "f0" or "centroide"
local brill       = "riferita"      -- l'analisi v1.2 resta quella; il centroide si legge dal baricentro assoluto
local PD = {}
for q = 1, 4 do PD[q] = clamp(par(P.pesi + q - 1), 0, 1) end
DNOMI[3] = centro == "f0" and "fondamentale f0" or "centroide"
local function lista(V) local s = {} for q = 1, 4 do s[q] = string.format("%.2f", V[q]) end return table.concat(s, ",") end
local function collegati(V)
  local s = {}
  for q = 1, 4 do if V[q] > 0 then s[#s + 1] = string.format("%s %.2f", DNOMI[q], V[q]) end end
  return #s > 0 and table.concat(s, ", ") or "nessuno"
end

-- parametri X/Y/Z cercati per nome ("X 1", "Y 1"...), mai per posizione
local mappa, elenco = {}, {}
for p = 0, reaper.TrackFX_GetNumParams(enc_tr, enc_fx) - 1 do
  local _, nome = reaper.TrackFX_GetParamName(enc_tr, enc_fx, p, "")
  if p < 30 then elenco[#elenco + 1] = string.format("%3d  %s", p, nome) end
  local asse, num = nome:lower():match("^%s*([xyz])%s*(%d+)%s*$")
  if asse and mappa[asse .. tonumber(num)] == nil then mappa[asse .. tonumber(num)] = p end
end
local sorg = {}
for k = 1, N do
  local s = prima + k - 1
  sorg[k] = { num = s, x = mappa["x" .. s], y = mappa["y" .. s], z = mappa["z" .. s] }
  if not (sorg[k].x and sorg[k].y and sorg[k].z) then
    reaper.ShowConsoleMsg("Timbro e spazio 2: non trovo X/Y/Z della sorgente " .. s
      .. ".\nPrimi parametri dell'encoder:\n" .. table.concat(elenco, "\n") .. "\n\n")
    avviso("Non trovo i parametri X/Y/Z della sorgente " .. s .. " nell'encoder: l'elenco e' nella console.") return
  end
end

for _, file in ipairs({ PYTHON, SCRIPT_PY }) do
  local f = io.open(file, "r")
  if not f then avviso("Non trovo:\n" .. file) return end
  f:close()
end

local cartella = reaper.GetProjectPath("") .. "/timbro_spazio2_analisi"
reaper.RecursiveCreateDirectory(cartella, 0)
reaper.RecursiveCreateDirectory(cartella .. "/registro", 0)

-- 2. automazione di base -------------------------------------------------------------------------
local FILE_BASE = cartella .. "/base_automazione.txt"

local function leggi_inviluppo(p)
  local env = reaper.GetFXEnvelope(enc_tr, enc_fx, p, false)
  if env and reaper.CountEnvelopePoints(env) > 0 then
    local modo_s = reaper.GetEnvelopeScalingMode(env)
    local pts = {}
    for i = 0, reaper.CountEnvelopePoints(env) - 1 do
      local _, t, v, forma, tens = reaper.GetEnvelopePoint(env, i)
      pts[#pts + 1] = { t, reaper.ScaleFromEnvelopeMode(modo_s, v), forma, tens }
    end
    return { punti = pts }
  end
  return { costante = reaper.TrackFX_GetParam(enc_tr, enc_fx, p) }
end

local function leggi_file_base()
  local base = {}
  local f = io.open(FILE_BASE, "r")
  if not f then return base end
  local cur
  for riga in f:lines() do
    local s, p, tipo, val = riga:match("^P (%d+) (%d+) (%a+) ([%d%.%-eE]+)$")
    if s then
      cur = { sorgente = tonumber(s), p = tonumber(p) }
      if tipo == "costante" then cur.costante = tonumber(val) else cur.punti = {} end
      base[tonumber(p)] = cur
    elseif cur and cur.punti then
      local t, v, fo, te = riga:match("^([%d%.%-eE]+) ([%d%.%-eE]+) (%d+) ([%d%.%-eE]+)$")
      if t then cur.punti[#cur.punti + 1] = { tonumber(t), tonumber(v), tonumber(fo), tonumber(te) } end
    end
  end
  f:close()
  return base
end

local function scrivi_file_base(base)
  local f = io.open(FILE_BASE, "w")
  if not f then return false end
  local chiavi = {}
  for p in pairs(base) do chiavi[#chiavi + 1] = p end
  table.sort(chiavi)
  for _, p in ipairs(chiavi) do
    local b = base[p]
    if b.punti then
      f:write(string.format("P %d %d punti 0\n", b.sorgente, p))
      for _, q in ipairs(b.punti) do f:write(string.format("%.6f %.6f %d %.4f\n", q[1], q[2], q[3] or 0, q[4] or 0)) end
    else
      f:write(string.format("P %d %d costante %.6f\n", b.sorgente, p, b.costante))
    end
  end
  f:close()
  return true
end

-- firma delle curve X/Y/Z nell'encoder: serve a capire se l'automazione e' stata cambiata a mano
local function firma()
  local acc = {}
  for k = 1, N do
    for _, p in ipairs({ sorg[k].x, sorg[k].y, sorg[k].z }) do
      local env = reaper.GetFXEnvelope(enc_tr, enc_fx, p, false)
      local n, s = 0, 0
      if env then
        n = reaper.CountEnvelopePoints(env)
        for i = 0, n - 1 do
          local _, t, v = reaper.GetEnvelopePoint(env, i)
          s = s + t * 0.37 + v
        end
      end
      acc[#acc + 1] = string.format("%d:%d:%.4f", p, n, s)
    end
  end
  return table.concat(acc, ";")
end

local _, stato = reaper.GetProjExtState(0, EXT, "stato")
local _, firma_salvata = reaper.GetProjExtState(0, EXT, "firma")
local base = {}
local base_nuova = false
if stato == "finale" then
  base = leggi_file_base()
  if firma() ~= firma_salvata then
    local r = reaper.MB("L'automazione delle sorgenti e' cambiata dopo l'ultima applicazione delle regole.\n\n"
      .. "Si' = usa l'automazione di adesso come nuova base (la copia precedente si perde).\n"
      .. "No = tieni la base salvata: le modifiche dentro la selezione verranno sovrascritte.\n"
      .. "Annulla = esci senza fare niente.", TITOLO, 3)
    if r == 2 then return end
    if r == 6 then base, base_nuova = {}, true end
  end
end
for k = 1, N do
  for _, p in ipairs({ sorg[k].x, sorg[k].y, sorg[k].z }) do
    if not base[p] then
      local b = leggi_inviluppo(p)
      b.sorgente, b.p = sorg[k].num, p
      base[p] = b
      base_nuova = true
    end
  end
end
if base_nuova and not scrivi_file_base(base) then avviso("Non riesco a scrivere:\n" .. FILE_BASE) return end

local function valuta(b, t)
  if b.costante then return b.costante end
  local pts = b.punti
  if t <= pts[1][1] then return pts[1][2] end
  if t >= pts[#pts][1] then return pts[#pts][2] end
  local lo, hi = 1, #pts
  while hi - lo > 1 do
    local m = (lo + hi) // 2
    if pts[m][1] <= t then lo = m else hi = m end
  end
  local a, c = pts[lo], pts[hi]
  if (a[3] or 0) == 1 then return a[2] end
  local u = (t - a[1]) / math.max(c[1] - a[1], 1e-9)
  return a[2] + (c[2] - a[2]) * u
end

-- 3. esportazione e analisi (come la v1) ---------------------------------------------------------
local sr = math.floor(reaper.GetSetProjectInfo(0, "PROJECT_SRATE", 0, false))
if sr <= 0 then
  local _, s = reaper.GetAudioDeviceInfo("SRATE", "")
  sr = math.floor(tonumber(s) or 48000)
end

local function esporta(tr, percorso)
  local nch = math.max(1, math.floor(reaper.GetMediaTrackInfo_Value(tr, "I_NCHAN")))
  local acc = reaper.CreateTrackAudioAccessor(tr)
  local tot = math.floor((t1 - t0) * sr + 0.5)
  local pezzi, fatti, picco = {}, 0, 0
  while fatti < tot do
    local n = math.min(BLOCCO, tot - fatti)
    local buf = reaper.new_array(n * nch)
    reaper.GetAudioAccessorSamples(acc, sr, nch, t0 + fatti / sr, n, buf)
    local v = buf.table(1, n * nch)
    local mono = {}
    for k = 1, n do
      local x = 0
      for c = 1, nch do x = x + (v[(k - 1) * nch + c] or 0) end
      x = x / nch
      mono[k] = x
      if math.abs(x) > picco then picco = math.abs(x) end
    end
    pezzi[#pezzi + 1] = string.pack("<" .. string.rep("f", n), table.unpack(mono))
    fatti = fatti + n
  end
  reaper.DestroyAudioAccessor(acc)
  local fh = io.open(percorso, "wb")
  if not fh then return nil end
  local byte = tot * 4
  fh:write("RIFF", string.pack("<I4", 36 + byte), "WAVE",
           "fmt ", string.pack("<I4I2I2I4I4I2I2", 16, 3, 1, sr, sr * 4, 4, 32),
           "data", string.pack("<I4", byte))
  for _, b in ipairs(pezzi) do fh:write(b) end
  fh:close()
  return picco
end

local function chiave()
  local c = { string.format("%s-%.4f-%.4f-%d-%s", VERSIONE_AN, t0, t1, sr, brill) }
  for _, tr in ipairs(tracce) do
    c[#c + 1] = reaper.GetTrackGUID(tr)
    for i = 0, reaper.CountTrackMediaItems(tr) - 1 do
      local it = reaper.GetTrackMediaItem(tr, i)
      local pos = reaper.GetMediaItemInfo_Value(it, "D_POSITION")
      local len = reaper.GetMediaItemInfo_Value(it, "D_LENGTH")
      if pos < t1 and pos + len > t0 then
        local tk = reaper.GetActiveTake(it)
        local fonte, offs = "", 0
        if tk then
          offs = reaper.GetMediaItemTakeInfo_Value(tk, "D_STARTOFFS")
          fonte = reaper.GetMediaSourceFileName(reaper.GetMediaItemTake_Source(tk), "")
        end
        c[#c + 1] = string.format("%.4f/%.4f/%.4f/%.3f/%s", pos, len, offs,
          reaper.GetMediaItemInfo_Value(it, "D_VOL"), fonte)
      end
    end
  end
  return table.concat(c, "|")
end

local function esegui(cmd)
  local r = reaper.ExecProcess(cmd, 300000) or "nessuna risposta"
  local code = r:match("^(%-?%d+)")
  if code ~= "0" then
    reaper.ShowConsoleMsg("Timbro e spazio 2: errore di Python\n" .. cmd .. "\n" .. r .. "\n\n")
    return nil
  end
  return r
end

local EVENTI = cartella .. "/eventi.csv"
local k_ora = chiave()
local _, k_salvata = reaper.GetProjExtState(0, EXT, "chiave_analisi")
local fe = io.open(EVENTI, "r")
local riuso = (fe ~= nil) and (k_ora == k_salvata)
if fe then fe:close() end
local WAV = {}
for k = 1, N do
  WAV[k] = string.format("%s/traccia_%d.wav", cartella, k)
  local fw = io.open(WAV[k], "rb")
  if fw then fw:close() else riuso = false end
end
local nomi = {}
for k, tr in ipairs(tracce) do local _, n = reaper.GetTrackName(tr) nomi[k] = n end
if not riuso then
  local wav = {}
  for k, tr in ipairs(tracce) do
    wav[k] = WAV[k]
    local pk = esporta(tr, wav[k])
    if not pk then avviso("Non riesco a scrivere i file in:\n" .. cartella) return end
    if pk == 0 then reaper.ShowConsoleMsg("Timbro e spazio 2: la traccia '" .. nomi[k] .. "' e' silenziosa nella selezione.\n") end
  end
  os.remove(EVENTI)
  local q = {}
  for _, w in ipairs(wav) do q[#q + 1] = '"' .. w .. '"' end
  local cmd = string.format('"%s" "%s" analizza "%s" %s --t0 %.6f --brillantezza %s',
    PYTHON, SCRIPT_PY, EVENTI, table.concat(q, " "), t0, brill)
  if not esegui(cmd) then avviso("Python si e' fermato durante l'analisi: il messaggio e' nella console.") return end
  reaper.SetProjExtState(0, EXT, "chiave_analisi", k_ora)
end

-- 4. base campionata, carrier e regole -----------------------------------------------------------
local dt = math.max(PASSO_MIN, (t1 - t0) / (MAX_PUNTI - 1))
local npunti = math.floor((t1 - t0) / dt + 0.5) + 1
dt = (t1 - t0) / (npunti - 1)
local TS, BX, BY, BZ = {}, {}, {}, {}
local FILE_B = cartella .. "/base_campionata.csv"
local fb = io.open(FILE_B, "w")
if not fb then avviso("Non riesco a scrivere:\n" .. FILE_B) return end
local intest = { "t" }
for k = 1, N do intest[#intest + 1] = string.format("x%d,y%d,z%d", k, k, k) end
fb:write(table.concat(intest, ",") .. "\n")
for g = 1, npunti do
  local t = t0 + (g - 1) * dt
  TS[g] = t
  local riga = { string.format("%.4f", t) }
  for k = 1, N do
    local x = 2 * valuta(base[sorg[k].x], t) - 1
    local y = 2 * valuta(base[sorg[k].y], t) - 1
    local z = 2 * valuta(base[sorg[k].z], t) - 1
    BX[#BX + 1], BY[#BY + 1], BZ[#BZ + 1] = x, y, z
    riga[#riga + 1] = string.format("%.5f,%.5f,%.5f", x, y, z)
  end
  fb:write(table.concat(riga, ",") .. "\n")
end
fb:close()

-- carrier: l'inviluppo del cursore "Carrier" (valori normalizzati 0..1 sul campo 0..8), oppure il valore di adesso
local CARR = {}
local _, cmin, cmax = reaper.TrackFX_GetParam(pan_tr, pan_fx, P.carrier)
if not cmax or cmax <= cmin then cmin, cmax = 0, 8 end
local env_c = reaper.GetFXEnvelope(pan_tr, pan_fx, P.carrier, false)
local carrier_auto = env_c and reaper.CountEnvelopePoints(env_c) > 0
local valori_c = {}
-- l'inviluppo puo' dare valori veri (0..8) o normalizzati (0..1): si confronta col valore attuale del cursore,
-- che con l'automazione in lettura e' quello dell'inviluppo nel punto del cursore di modifica
local normalizzato = false
if carrier_auto then
  local _, v_ora = reaper.Envelope_Evaluate(env_c, reaper.GetCursorPosition(), 0, 0)
  local p_ora = par(P.carrier)
  if math.abs(v_ora - p_ora) > 0.01 and math.abs(cmin + (cmax - cmin) * v_ora - p_ora) < 0.01 then
    normalizzato = true
  elseif math.abs(v_ora - p_ora) > 0.01 then
    -- caso incerto: valori tutti fra 0 e 1 = normalizzati
    normalizzato = true
    for g = 1, npunti, 10 do
      local _, v = reaper.Envelope_Evaluate(env_c, TS[g], 0, 0)
      if v > 1.0001 then normalizzato = false break end
    end
  end
end
for g = 1, npunti do
  local c
  if not segui then
    c = 0
  elseif carrier_auto then
    local _, v = reaper.Envelope_Evaluate(env_c, TS[g], 0, 0)
    c = normalizzato and (cmin + (cmax - cmin) * v) or v
  else
    c = par(P.carrier)
  end
  c = math.floor(c + 0.5)
  if c < 0 or c > N then c = 0 end
  CARR[g] = c
  valori_c[c] = true
end
local FILE_C = cartella .. "/carrier.csv"
local fc = io.open(FILE_C, "w")
if not fc then avviso("Non riesco a scrivere:\n" .. FILE_C) return end
fc:write("t,carrier\n")
for g = 1, npunti do fc:write(string.format("%.4f,%d\n", TS[g], CARR[g])) end
fc:close()
local usati = {}
for c = 0, N do if valori_c[c] then usati[#usati + 1] = tostring(c) end end

-- regola: l'inviluppo del cursore "Regola" (v2.2, 7 dic), oppure il valore di adesso per tutta la selezione.
-- Senza questa lettura un'automazione di Regola non contava: valeva il valore sotto il cursore di modifica.
local REG = {}
local env_r = reaper.GetFXEnvelope(pan_tr, pan_fx, P.regola, false)
local regola_auto = (env_r ~= nil) and reaper.CountEnvelopePoints(env_r) > 0
local reg_min, reg_max, reg_media = regola, regola, regola
if regola_auto then
  local ms_r = reaper.GetEnvelopeScalingMode(env_r)
  local function val_r(tt)
    local _, v = reaper.Envelope_Evaluate(env_r, tt, 0, 0)
    return reaper.ScaleFromEnvelopeMode(ms_r, v)
  end
  local _, rmin, rmax = reaper.TrackFX_GetParam(pan_tr, pan_fx, P.regola)
  if not rmax or rmax <= rmin then rmin, rmax = -1, 1 end
  -- valori veri (-1..1) o normalizzati (0..1)? Un valore sotto 0 e' per forza vero; altrimenti si confronta col
  -- cursore, che con l'automazione in lettura vale l'inviluppo nel punto del cursore di modifica
  local negativo = false
  for g = 1, npunti do if val_r(TS[g]) < -0.0001 then negativo = true break end end
  local normalizzato = false
  if not negativo then
    local v_ora, p_ora = val_r(reaper.GetCursorPosition()), par(P.regola)
    local vero_ok = math.abs(v_ora - p_ora) < 0.01
    local norm_ok = math.abs(rmin + (rmax - rmin) * v_ora - p_ora) < 0.01
    normalizzato = norm_ok or not vero_ok
  end
  local somma = 0
  reg_min, reg_max = 1, -1
  for g = 1, npunti do
    local v = val_r(TS[g])
    if normalizzato then v = rmin + (rmax - rmin) * v end
    v = clamp(v, -1, 1)
    REG[g] = v
    somma = somma + v
    reg_min, reg_max = math.min(reg_min, v), math.max(reg_max, v)
  end
  reg_media = somma / math.max(npunti, 1)
  if reg_max - reg_min < 0.005 then regola_auto = false; regola = REG[1] end   -- curva piatta = valore unico
end
local FILE_R = cartella .. "/regola.csv"
os.remove(FILE_R)
if regola_auto then
  local fr_c = io.open(FILE_R, "w")
  if not fr_c then avviso("Non riesco a scrivere:\n" .. FILE_R) return end
  fr_c:write("t,regola\n")
  for g = 1, npunti do fr_c:write(string.format("%.4f,%.4f\n", TS[g], REG[g])) end
  fr_c:close()
end

local RIS, STATI = cartella .. "/risultato.csv", cartella .. "/stati.csv"
os.remove(RIS); os.remove(STATI)
local qwav = {}
for k = 1, N do qwav[k] = '"' .. WAV[k] .. '"' end
local cmd = string.format('"%s" "%s" applica "%s" "%s" "%s" "%s" --wav %s --t0 %.6f --carrier-csv "%s" --pesi %s'
  .. ' --centro %s --regola %.4f --ritardo %.1f --forza %.4f --transizione %.1f --sensibilita %.4f --tenuta %.1f%s',
  PYTHON, SCRIPT_PY, EVENTI, FILE_B, RIS, STATI, table.concat(qwav, " "), t0, FILE_C, lista(PD), centro,
  regola, ritardo, forza, transizione, sensibilita, tenuta, segui and " --segui" or "")
if regola_auto then cmd = cmd .. string.format(' --regola-csv "%s"', FILE_R) end
local uscita = esegui(cmd)
if not uscita then avviso("Python si e' fermato durante la regola: il messaggio e' nella console.") return end

local function leggi_csv(percorso)
  local f = io.open(percorso, "r")
  if not f then return nil end
  local righe, testa = {}, nil
  for riga in f:lines() do
    if riga:sub(1, 1) ~= "#" then
      local campi = {}
      for v in (riga .. ","):gmatch("([^,]*),") do campi[#campi + 1] = v end
      if not testa then testa = campi else righe[#righe + 1] = campi end
    end
  end
  f:close()
  return righe, testa
end

local R = leggi_csv(RIS)
local S, testa_s = leggi_csv(STATI)
local COL = {}
for i, nome in ipairs(testa_s or {}) do COL[nome] = i end
local E, testa_e = leggi_csv(EVENTI)
local EC = {}
for i, nome in ipairs(testa_e or {}) do EC[nome] = i end
if not R or #R ~= npunti or not S then avviso("I file del risultato mancano o sono incompleti:\n" .. RIS) return end

-- colonne: t, stato, carrier, accordo_base, accordo_finale, poi per sorgente x, y, z, scarto, legame, ritardo, dist_carrier
local FX, FY, FZ, ACC_B, ACC_F, SC, LG, TAU, DC = {}, {}, {}, {}, {}, {}, {}, {}, {}
for g = 1, npunti do
  local r = R[g]
  ACC_B[g], ACC_F[g] = tonumber(r[4]), tonumber(r[5])
  for k = 1, N do
    local c = 5 + (k - 1) * 7
    local i = (g - 1) * N + k
    FX[i], FY[i], FZ[i] = tonumber(r[c + 1]), tonumber(r[c + 2]), tonumber(r[c + 3])
    SC[i], LG[i], TAU[i] = tonumber(r[c + 4]), tonumber(r[c + 5]) or 0, tonumber(r[c + 6]) or 0
    DC[i] = tonumber(r[c + 7]) or -1
  end
end

-- 5. scrittura nell'encoder (solo in modo Applica) -----------------------------------------------
local function dirada(T, serie, toll)
  local n = #T
  local tieni, pila = { [1] = true, [n] = true }, { { 1, n } }
  while #pila > 0 do
    local seg = table.remove(pila)
    local a, b = seg[1], seg[2]
    if b - a > 1 then
      local peggio, ip = 0, nil
      for i = a + 1, b - 1 do
        local u = (T[i] - T[a]) / (T[b] - T[a])
        for _, Sr in ipairs(serie) do
          local e = math.abs(Sr[i] - (Sr[a] + (Sr[b] - Sr[a]) * u))
          if e > peggio then peggio, ip = e, i end
        end
      end
      if ip and peggio > toll then
        tieni[ip] = true
        pila[#pila + 1] = { a, ip }
        pila[#pila + 1] = { ip, b }
      end
    end
  end
  local idx = {}
  for i = 1, n do if tieni[i] then idx[#idx + 1] = i end end
  return idx
end

local scritti, ok = 0, true
if modo == 1 then
  reaper.Undo_BeginBlock()
  reaper.PreventUIRefresh(1)
  for k = 1, N do
    local VX, VY, VZ = {}, {}, {}
    for g = 1, npunti do
      local i = (g - 1) * N + k
      VX[g] = clamp((FX[i] + 1) / 2, 0, 1)
      VY[g] = clamp((FY[i] + 1) / 2, 0, 1)
      VZ[g] = clamp((FZ[i] + 1) / 2, 0, 1)
    end
    local idx = dirada(TS, { VX, VY, VZ }, TOLL_POS)
    for _, coppia in ipairs({ { sorg[k].x, VX }, { sorg[k].y, VY }, { sorg[k].z, VZ } }) do
      local env = reaper.GetFXEnvelope(enc_tr, enc_fx, coppia[1], true)
      if not env then ok = false else
        local ms = reaper.GetEnvelopeScalingMode(env)
        reaper.DeleteEnvelopePointRange(env, t0 - 1e-4, t1 + 1e-4)
        for _, i in ipairs(idx) do
          reaper.InsertEnvelopePoint(env, TS[i], reaper.ScaleToEnvelopeMode(ms, coppia[2][i]), 0, 0, false, true)
          scritti = scritti + 1
        end
        reaper.Envelope_SortPoints(env)
      end
    end
  end
  reaper.PreventUIRefresh(-1)
  reaper.Undo_EndBlock("Timbro e spazio 2: applica la regola", -1)
  reaper.UpdateArrange()
  reaper.SetProjExtState(0, EXT, "stato", "finale")
  reaper.SetProjExtState(0, EXT, "firma", firma())
end

-- 6. memoria condivisa per il pannello -----------------------------------------------------------
local nstati = math.min(#S, MAX_STATI)
reaper.gmem_attach(GMEM)
local W = reaper.gmem_write
W(G.serie, -1)
W(G.n, N); W(G.npunti, npunti); W(G.t0, t0); W(G.dt, dt); W(G.nstati, nstati); W(G.modo, modo)
W(G.t1, t1); W(G.trans, transizione); W(G.tenuta, tenuta)
W(G.regola, regola); W(G.regola_curva, regola_auto and 1 or 0); W(G.forza, forza); W(G.sens, sensibilita); W(G.ritardo, ritardo)
W(G.segui, segui and 1 or 0); W(G.centro, centro == "f0" and 1 or 0)
for q = 1, 4 do W(G.pesi + q - 1, PD[q]) end
for k = 1, N do
  W(G.sorg + k - 1, sorg[k].num)
  local nm = nomi[k] or ""
  for c = 1, 23 do W(G.nomi + (k - 1) * 24 + c - 1, c <= #nm and nm:byte(c) or 0) end
  W(G.nomi + (k - 1) * 24 + 23, 0)
end
for g = 1, npunti do
  for k = 1, N do
    local i = (g - 1) * N + k
    local o = ((g - 1) * N + (k - 1)) * 2
    W(G.base + o, BX[i]); W(G.base + o + 1, BY[i]); W(G.zb + i - 1, BZ[i])
    if modo == 1 then
      W(G.fin + o, FX[i]); W(G.fin + o + 1, FY[i]); W(G.zf + i - 1, FZ[i])
    else
      W(G.fin + o, BX[i]); W(G.fin + o + 1, BY[i]); W(G.zf + i - 1, BZ[i])
    end
    W(G.leg + i - 1, LG[i]); W(G.rit + i - 1, TAU[i]); W(G.dc + i - 1, DC[i])
  end
  W(G.acc + (g - 1) * 2, ACC_B[g] or 0); W(G.acc + (g - 1) * 2 + 1, ACC_F[g] or 0)
  W(G.carr + g - 1, CARR[g])
end
local QN = { "din", "cen", "f0", "rum" }
for s = 1, nstati do
  local r = S[s]
  W(G.st_t + s - 1, tonumber(r[2]) or t0)
  for k = 1, N do
    for q = 1, NQ do
      local c = COL[QN[q] .. k]
      W(G.st_q + ((s - 1) * N + (k - 1)) * NQ + q - 1, (c and tonumber(r[c])) or -1)
    end
    for j = 1, N do
      local v = -1
      if j == k then v = 1 else
        local c = COL[string.format("ov%d_%d", math.min(k, j), math.max(k, j))]
        v = (c and tonumber(r[c])) or -1
      end
      W(G.ov + (s - 1) * 64 + (k - 1) * 8 + (j - 1), v)
    end
  end
end
-- eventi (il corpus della mappa): dinamica, centroide (dal baricentro in Bark, 4..16), f0, rumorosita'
local function num(r, nome) local c = EC[nome] return c and tonumber(r[c]) or nil end
local conta, n_ev, n_cambi = {}, {}, {}
for k = 1, N do conta[k], n_ev[k], n_cambi[k] = 0, 0, 0 end
for _, r in ipairs(E or {}) do
  local k, t, tipo = tonumber(r[1]), tonumber(r[2]), r[#r]
  if k and t and k <= N then
    if tipo == "cambio" then n_cambi[k] = n_cambi[k] + 1 else n_ev[k] = n_ev[k] + 1 end
    if conta[k] < MAX_EVENTI then
      conta[k] = conta[k] + 1
      W(G.ev + (k - 1) * 500 + conta[k], t)
      local bk = num(r, "baricentro_bark")
      local vals = { num(r, "q_dinamica"), bk and clamp((bk - 4) / 12, 0, 1) or nil, num(r, "q_altezza"), num(r, "q_rumorosita") }
      for q = 1, NQ do W(G.evq + ((k - 1) * 500 + conta[k]) * NQ + q - 1, vals[q] or -1) end
    end
  end
end
for k = 1, N do W(G.ev + (k - 1) * 500, conta[k]) end
local guids = {}
for k, tr in ipairs(tracce) do guids[k] = reaper.GetTrackGUID(tr) end
reaper.SetProjExtState(0, EXT, "tracce", table.concat(guids, ";"))
reaper.SetProjExtState(0, EXT, "sel_t0", string.format("%.6f", t0))
reaper.SetProjExtState(0, EXT, "sel_t1", string.format("%.6f", t1))
local _, serie_prec = reaper.GetProjExtState(0, EXT, "serie")
local serie = (tonumber(serie_prec) or 0) + 1
reaper.SetProjExtState(0, EXT, "serie", tostring(serie))
W(G.serie, serie)

-- 7. registro ------------------------------------------------------------------------------------
local function media(V) local s = 0 for _, v in ipairs(V) do s = s + v end return s / math.max(#V, 1) end
local acc_b, acc_f = media(ACC_B), media(ACC_F)
local sc_med, sc_max = media(SC), 0
for _, v in ipairs(SC) do sc_max = math.max(sc_max, v) end
local quando = os.date("%Y-%m-%d_%H%M%S")
local reg = cartella .. "/registro/registro_semplice.csv"
local INTESTA = "quando,t0,t1,modo,regola,forza,transizione_ms,sensibilita,tenuta_ms,ritardo_ms,pesi,centro,"
  .. "segui,carrier_usati,sorgenti,accordo_base,accordo_dopo,scarto_medio,scarto_massimo,file,versione,regola_curva\n"
local fv = io.open(reg, "r")
local nuovo = (fv == nil)
if fv then
  -- v2.2: un registro vecchio riceve la colonna nuova nell'intestazione (le righe vecchie restano come sono)
  local tutto = fv:read("a")
  fv:close()
  local prima_riga = tutto:match("^[^\n]*") or ""
  if prima_riga:find("^quando,") and not prima_riga:find("regola_curva", 1, true) then
    local fw = io.open(reg, "w")
    if fw then fw:write(INTESTA .. tutto:sub(#prima_riga + 2)); fw:close() end
  end
end
local fr = io.open(reg, "a")
if fr then
  if nuovo then fr:write(INTESTA) end
  fr:write(string.format("%s,%.3f,%.3f,%s,%.2f,%.2f,%.0f,%.2f,%.0f,%.0f,%s,%s,%d,%s,%d-%d,%.3f,%.3f,%.3f,%.3f,%s,%s,%s\n",
    quando, t0, t1, modo == 1 and "applica" or "mostra", regola_auto and reg_media or regola, forza, transizione, sensibilita, tenuta, ritardo,
    (lista(PD):gsub(",", "/")), centro, segui and 1 or 0, table.concat(usati, "/"), prima, prima + N - 1,
    acc_b, modo == 1 and acc_f or acc_b, modo == 1 and sc_med or 0, modo == 1 and sc_max or 0,
    quando .. "_risultato.csv", VERSIONE,
    regola_auto and string.format("%+.2f/%+.2f", REG[1], REG[npunti]) or ""))
  if regola_auto then
    local a2, b2 = io.open(FILE_R, "r"), io.open(cartella .. "/registro/" .. quando .. "_regola.csv", "w")
    if a2 and b2 then b2:write(a2:read("a")) end
    if a2 then a2:close() end
    if b2 then b2:close() end
  end
  fr:close()
  local a, b = io.open(RIS, "r"), io.open(cartella .. "/registro/" .. quando .. "_risultato.csv", "w")
  if a and b then b:write(a:read("a")) end
  if a then a:close() end
  if b then b:close() end
end

-- 8. riassunto -----------------------------------------------------------------------------------
local nev, ncambi, vuote = 0, 0, {}
for k = 1, N do
  nev, ncambi = nev + n_ev[k], ncambi + n_cambi[k]
  if n_ev[k] == 0 then vuote[#vuote + 1] = "'" .. nomi[k] .. "'" end
end
local righe_s = {}
for k = 1, N do
  local lm, tm, nl = 0, 0, 0
  for g = 1, npunti do
    local i = (g - 1) * N + k
    if CARR[g] > 0 and CARR[g] ~= k then lm, tm, nl = lm + LG[i], tm + TAU[i], nl + 1 end
  end
  local extra = nl > 0 and string.format(", segue %.2f con %.2f s di ritardo (medie)", lm / nl, tm / nl) or ""
  righe_s[#righe_s + 1] = string.format("  traccia '%s' -> sorgente %d: %d eventi, %d cambi%s",
    nomi[k], sorg[k].num, n_ev[k], n_cambi[k], extra)
end
local msg = {
  string.format("Timbro e spazio 2, da %.2f a %.2f s. Modo: %s. Encoder: %s.", t0, t1,
    modo == 1 and "APPLICA (scrive X/Y/Z dentro la selezione)" or "MOSTRA (non scrive niente)", enc_nome),
  table.concat(righe_s, "\n"),
  string.format("Analisi: %s; %d eventi, %d cambi di timbro, %d stati. Brillantezza %s.",
    riuso and "riusata (audio e selezione invariati)" or "nuova", nev, ncambi, #S, brill),
  string.format("Carrier: %s.", segui and ((carrier_auto and "acceso, dall'automazione del cursore" or "acceso, traccia fissa")
    .. " (valori usati: " .. table.concat(usati, ", ") .. ")") or "spento (distanza fra tutte le coppie)"),
  string.format("Matrice: %s.", collegati(PD)),
  (regola_auto and string.format("Regola dall'automazione: da %+.2f a %+.2f (minimo %+.2f, massimo %+.2f, media %+.2f); ",
    REG[1], REG[npunti], reg_min, reg_max, reg_media) or string.format("Regola %+.2f (valore unico); ", regola))
  .. string.format("forza %.0f %%, transizione %.0f ms, tenuta minima %.0f ms, sensibilita' %.2f, ritardo massimo %.0f ms.",
    forza * 100, transizione, tenuta, sensibilita, ritardo),
  string.format("Accordo: automazione %+.2f%s.", acc_b, modo == 1 and string.format(", dopo la regola %+.2f", acc_f) or ""),
}
if modo == 1 then
  msg[#msg + 1] = string.format("Scarto: medio %.3f, massimo %.3f (unita' della scena). Punti scritti: %d.", sc_med, sc_max, scritti)
end
msg[#msg + 1] = base_nuova and ("Copia dell'automazione di base aggiornata: " .. FILE_BASE) or "Automazione di base: copia salvata (intatta)."
if #vuote > 0 then msg[#msg + 1] = "ATTENZIONE: nessun suono trovato in " .. table.concat(vuote, ", ") .. "." end
if troppe then msg[#msg + 1] = "Nota: piu' di " .. MAX_SORGENTI .. " tracce selezionate, usate le prime " .. MAX_SORGENTI .. "." end
if #S > MAX_STATI then msg[#msg + 1] = "Nota: il pannello mostra solo i primi " .. MAX_STATI .. " stati." end
if not ok then msg[#msg + 1] = "ATTENZIONE: non tutte le curve dell'encoder sono state scritte." end
msg[#msg + 1] = "Registro: " .. reg
reaper.ShowConsoleMsg(table.concat(msg, "\n") .. "\n\n")
