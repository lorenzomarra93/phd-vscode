-- Timbro e spazio 3 (8 dicembre 2026, sera): due moduli in catena sopra l'automazione.
--   Modulo 1, singolo suono: descrittori continui -> Sx/Dx, Dietro/Davanti, Elevazione, attorno al posto
--     dato dall'automazione (punto neutro fisso), mappa comune, forza per suono (era «escursione»), Forza.
--   Modulo 2, gruppo: regola 1 come il legame variabile v2.1 estesa a 8 suoni (+ accordo, - contraddizione),
--     Forza, Sensibilita' (centro della finestra Molti/Uno), tempi di Unione e Separazione, carrier.
--   v3e (8 dic, notte): modulo 3, RITMO, dopo il gruppo e indipendente dalla sovrapposizione spettrale: somiglianza
--     di ritmo = correlazione degli inviluppi (insieme 1, indipendenti 0,5, alternati verso 0), con Regola, Forza,
--     Sensibilita', Finestra, Unione e Separazione propri; Regola del ritmo automatizzabile come quella del gruppo.
--     Con il modulo 1 spento anche il solo ritmo parte dalle curve presenti sull'encoder.
--   v3f (14 dic): il modulo 3 diventa TEMPORAL PROXIMITY (vicinanza temporale degli eventi, relativa alla densita'
--     locale con tetto assoluto di 1 s) al posto della correlazione degli inviluppi; la Finestra diventa Memoria
--     (di default 1,5 s). Calcolo in pipeline/timbro_spazio3.py; serve rifare l'analisi (salva gli eventi).
--   v3d (8 dic, notte): descrittore 7 "inviluppo" (attacco istantaneo, Rilascio regolabile nel pannello): sul colpo
--     il suono va da una parte, nella coda torna. Con l'inviluppo su un asse il passo della griglia scende a 0,01 s.
--     Memoria condivisa ridisposta (7 descrittori per punto; sovrapposizioni e carrier non si accavallano piu').
--   v3c (8 dic, sera): elevazione mai sotto l'ascoltatore (Z >= 0, come nei plugin ICST); descrittore acceso/spento
--     con un clic (cursore negativo = spento); brillantezza sempre riferita a f0; "neutro" si chiama calibrazione.
--   v3b (8 dic, sera): con il modulo 1 spento il gruppo parte dalle curve presenti sull'encoder (per esempio il
--     risultato di un calcolo del timbro), non dall'automazione di base. Ricalcolando solo il gruppo si riusa la
--     partenza salvata (partenza_gruppo.txt), cosi' il gruppo non si somma a se stesso; se le curve si toccano a mano
--     si rileggono. La base del modulo 1 resta salvata a parte e torna quando il modulo 1 si riaccende.
-- Proposta e decisioni: ../proposta_timbro_spazio3_2026-12-08.md. Calcolo: ../pipeline/timbro_spazio3.py.
--
-- Uso: pannello "Timbro e spazio 3" (timbro_spazio3_pannello.jsfx) su una traccia qualsiasi; selezione temporale;
--      tracce dei suoni selezionate (2..8, nell'ordine del progetto); poi Preview o WRITE nel pannello
--      (serve timbro_spazio3_ascolta.lua acceso) oppure questo script da Actions (= WRITE).
--      Senza selezione temporale o senza tracce selezionate usa quelle dell'ultimo calcolo.
--      NON tenere nello stesso progetto il pannello della v1 (lo script v1 cerca "timbro e spazio" e troverebbe
--      anche questo). Con la v2 non c'e' conflitto di nomi, ma le due scrivono le stesse sorgenti: una alla volta.
-- Convenzione ICST: X destra, Y fronte, Z alto; parametro dell'encoder 0..1 = coordinata -1..+1.

local PYTHON       = "/Users/lorenzomarra/Desktop/PHD - VScode/ADM RESEARCH/.venv/bin/python"
local VERSIONE     = "2026-12-14-v3f"
local VERSIONE_AN  = "2026-12-14-v3f-analisi"   -- v3f: l'analisi salva anche gli eventi (EV)
local PANEL_NAME   = "timbro e spazio 3"
local ENCODER_NAME = "ambiencoder"
local GMEM         = "ICST_timbro_spazio3"
local EXT          = "ICST_timbro_spazio3"
local MAX_SORGENTI = 8
local MAX_PUNTI    = 4000
local PASSO_MIN    = 0.05
local PASSO_INV    = 0.01      -- v3d: passo con l'inviluppo su un asse (fino a 40 s di selezione, poi piu' largo)
local TOLL_POS     = 0.002
local BLOCCO       = 4096
local TITOLO       = "Timbro e spazio 3"
-- cursori del pannello (indice del parametro = numero del cursore - 1)
local P = { modo = 0, m1 = 1, forza1 = 2, asse = 3, segno = 6, neutro = 9, brill = 12, m2 = 13, regola = 14,
            forza2 = 15, sens = 16, unione = 17, separazione = 18, segui = 19, carrier = 20, ritardo = 21,
            prima = 22, esc = 23, rilascio = 31,
            m3 = 32, regola3 = 33, forza3 = 34, sens3 = 35, unione3 = 36, separazione3 = 37, finestra3 = 38,
            mappa = 39, cal = 40, liscio1 = 41, az_max = 42, el_max = 43, rel2 = 44, rel3 = 45 }   -- v3g
-- memoria condivisa (stessa mappa nel pannello)
local G = { serie = 0, n = 1, npunti = 2, t0 = 3, dt = 4, modo = 6, t1 = 13, sorg = 20, nomi = 40,
            base = 1000, m1 = 100000, fin = 200000, q = 300000, leg = 530000, ov = 570000, carr = 830000,
            rit = 840000, legr = 960000,      -- v3e: ritmo delle coppie (28 per punto), legame di ritmo (8 per punto)
            p_m1 = 900, p_forza1 = 901, p_asse = 902, p_segno = 905, p_neutro = 908, p_brill = 911, p_m2 = 912,
            p_regola = 913, p_regc = 914, p_forza2 = 915, p_sens = 916, p_unione = 917, p_sep = 918, p_segui = 919,
            p_ritardo = 920, p_rilascio = 921, p_esc = 930,
            p_m3 = 940, p_regola3 = 941, p_regc3 = 942, p_forza3 = 943, p_sens3 = 944, p_unione3 = 945, p_sep3 = 946,
            p_fin3 = 947,
            -- v3g: cursori nuovi dell'ultimo calcolo, soglie usate (molti/uno, molti3/uno3), centri della calibrazione automatica
            p_mappa = 960, p_cal = 961, p_liscio = 962, p_az = 963, p_el = 964, p_rel2 = 965, p_rel3 = 966,
            soglie = 967, centro = 971 }
local MENU = { [0] = "nessuno", "attacco", "brillantezza", "rumorosita'", "densita'", "dinamica", "f0 (altezza)", "inviluppo" }
local N_D = 7                  -- descrittori per punto (colonne del risultato e memoria condivisa)
local ASSI = { "Sx/Dx", "Dietro/Davanti", "Elevazione" }

local function avviso(s) reaper.MB(s, TITOLO, 0) end

-- v3g (20 dic 2026): piu' ascoltatori accesi insieme lanciavano lo stesso calcolo piu' volte (otto nel progetto
-- "descriptors tests"). Ogni pressione del pannello ha un numero (gmem 950): se e' gia' stato calcolato, le copie
-- successive escono subito. dofile rilegge questo file a ogni pressione, quindi vale anche per gli ascoltatori gia' accesi.
if TIMBRO3_TASTO ~= nil then
  reaper.gmem_attach(GMEM)
  local c = reaper.gmem_read(950)
  if c ~= 0 and reaper.gmem_read(956) == c then return end
  reaper.gmem_write(956, c)
end
local function clamp(v, a, b) return math.max(a, math.min(b, v)) end
local qui = debug.getinfo(1, "S").source:match("^@(.*[/\\])") or ""
local SCRIPT_PY = qui .. "../pipeline/timbro_spazio3.py"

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
    -- il nome nella cache di REAPER puo' essere quello vecchio (italiano) o quello del file dal 15 dic (inglese)
    if not pan_tr and (nl:find(PANEL_NAME, 1, true) or nl:find("timbre and space 3", 1, true)) then pan_tr, pan_fx = tr, i end
    if nl:find(ENCODER_NAME, 1, true) then
      local np = reaper.TrackFX_GetNumParams(tr, i)
      if np > enc_np then
        local _, nt = reaper.GetTrackName(tr)
        enc_tr, enc_fx, enc_np, enc_nome = tr, i, np, nt .. " / " .. n
      end
    end
  end
end
if not pan_tr then avviso("Manca il pannello \"Timbro e spazio 3\" (JSFX timbro_spazio3_pannello).") return end
if not enc_tr then avviso("Nel progetto non c'e' un AmbiEncoder.") return end
if reaper.TrackFX_GetNumParams(pan_tr, pan_fx) < P.esc + 8 then
  avviso("Il pannello e' di una versione vecchia: toglilo e rimettilo (F5 nel browser degli effetti).") return
end

local tracce = {}
for i = 0, reaper.CountSelectedTracks(0) - 1 do
  local tr = reaper.GetSelectedTrack(0, i)
  if tr ~= enc_tr and tr ~= pan_tr then tracce[#tracce + 1] = tr end
end
if #tracce < 2 then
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
local function acceso(p) return par(p) >= 0.5 end
-- modo: dal tasto premuto nel pannello (Preview = 0, WRITE = 1, passato dall'ascoltatore in TIMBRO3_TASTO);
-- lanciato da Actions = WRITE. Il cursore Modo del pannello non si usa piu'.
local modo     = (TIMBRO3_TASTO == 0) and 0 or 1
local m1       = acceso(P.m1)
local forza1   = clamp(par(P.forza1), 0, 1)
local assi, segni, neutri = {}, {}, {}
for a = 1, 3 do
  assi[a] = clamp(math.floor(par(P.asse + a - 1) + 0.5), 0, N_D)
  segni[a] = acceso(P.segno + a - 1) and -1 or 1
  neutri[a] = clamp(par(P.neutro + a - 1), 0, 1)
end
-- v3c: brillantezza sempre riferita a f0 (f0 e' un descrittore a se'); il cursore Brillantezza non si usa piu'
local brill    = "riferita"
local rilascio = clamp(par(P.rilascio), 5, 1000)       -- v3d: rilascio dell'inviluppo (ms)
local usa_inv  = m1 and (assi[1] == 7 or assi[2] == 7 or assi[3] == 7)
local m2       = acceso(P.m2)
local regola   = clamp(par(P.regola), -1, 1)
local forza2   = clamp(par(P.forza2), 0, 1)
local sens     = clamp(par(P.sens), 0, 1)
local unione   = clamp(par(P.unione), 0, 10)
local separaz  = clamp(par(P.separazione), 0, 10)
local segui    = acceso(P.segui)
local ritardo  = clamp(par(P.ritardo), 0, 4000)
local prima    = clamp(math.floor(par(P.prima) + 0.5), 1, 64)
local esc = {}
for k = 1, N do esc[k] = clamp(par(P.esc + k - 1), 0, 1) end
-- v3e: modulo 3, ritmo
local m3       = acceso(P.m3)
local regola3  = clamp(par(P.regola3), -1, 1)
local forza3   = clamp(par(P.forza3), 0, 1)
local sens3    = clamp(par(P.sens3), 0, 1)
local unione3  = clamp(par(P.unione3), 0, 10)
local separaz3 = clamp(par(P.separazione3), 0, 10)
local fin3     = clamp(par(P.finestra3), 0.05, 5)
-- v3g (20 dic 2026): mappa polare, calibrazione automatica, lisciatura, Sensibilita' relativa. Con un pannello vecchio
-- (senza i cursori 40-46) restano spente: il calcolo e' quello della v3f.
local v3g      = reaper.TrackFX_GetNumParams(pan_tr, pan_fx) > P.rel3
local polare   = v3g and acceso(P.mappa) or false
local cal_auto = v3g and clamp(math.floor(par(P.cal) + 0.5), 0, 2) or 0
local liscio1  = v3g and clamp(par(P.liscio1), 0, 2) or 0
local az_max   = v3g and clamp(par(P.az_max), 10, 180) or 90
local el_max   = v3g and clamp(par(P.el_max), 10, 85) or 60
local rel2     = v3g and acceso(P.rel2) or false
local rel3     = v3g and acceso(P.rel3) or false
local CAL_NOME = { [0] = "off", "comune", "suono" }
-- modulo 1 spento (o senza effetto) e gruppo acceso: il gruppo parte dalle curve presenti sull'encoder
local m1_attivo = m1 and forza1 > 0 and (assi[1] + assi[2] + assi[3]) > 0
local solo_gruppo = (m2 or m3) and not m1_attivo
local function unisci(V, f) local s = {} for i = 1, #V do s[i] = string.format(f or "%.3f", V[i]) end return table.concat(s, ",") end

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
    reaper.ShowConsoleMsg("Timbro e spazio 3: non trovo X/Y/Z della sorgente " .. s
      .. ".\nPrimi parametri dell'encoder:\n" .. table.concat(elenco, "\n") .. "\n\n")
    avviso("Non trovo i parametri X/Y/Z della sorgente " .. s .. " nell'encoder: l'elenco e' nella console.") return
  end
end

for _, file in ipairs({ PYTHON, SCRIPT_PY }) do
  local f = io.open(file, "r")
  if not f then avviso("Non trovo:\n" .. file) return end
  f:close()
end

local cartella = reaper.GetProjectPath("") .. "/timbro_spazio3_analisi"
reaper.RecursiveCreateDirectory(cartella, 0)
reaper.RecursiveCreateDirectory(cartella .. "/registro", 0)

-- 2. automazione di base (come la v2) ------------------------------------------------------------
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

local function leggi_file_base(percorso)
  local base = {}
  local f = io.open(percorso or FILE_BASE, "r")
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

local function scrivi_file_base(base, percorso)
  local f = io.open(percorso or FILE_BASE, "w")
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

-- firma delle curve X/Y/Z: una voce per parametro ("p:punti:somma"), cosi' si confrontano solo le curve
-- presenti in entrambi i lanci (cambiare il numero di tracce non conta come automazione cambiata)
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

local function voci(f)
  local t = {}
  for p, resto in f:gmatch("(%d+):([^;]+)") do t[p] = resto end
  return t
end
local function cambiata(ora, prima_f)
  local a, b = voci(ora), voci(prima_f)
  for p, v in pairs(a) do if b[p] and b[p] ~= v then return true end end
  return false
end
local _, stato = reaper.GetProjExtState(0, EXT, "stato")
local _, firma_salvata = reaper.GetProjExtState(0, EXT, "firma")
local _, ultimo = reaper.GetProjExtState(0, EXT, "ultimo")
local mano = stato == "finale" and cambiata(firma(), firma_salvata)
local base = {}
local base_nuova = false
if stato == "finale" then
  base = leggi_file_base()
  -- con il solo gruppo le curve di adesso sono la partenza: la base del modulo 1 resta com'e', senza domande
  if mano and not solo_gruppo then
    local r = reaper.MB("L'automazione delle sorgenti e' cambiata dopo l'ultima applicazione.\n\n"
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

-- partenza del gruppo quando il modulo 1 e' spento: le curve presenti sull'encoder. Se l'ultimo Applica era gia'
-- del solo gruppo e nessuno ha toccato le curve, si riusa la partenza di allora (il gruppo non si somma a se stesso).
local FILE_PART = cartella .. "/partenza_gruppo.txt"
local partenza, part_txt = base, nil
local function leggi_partenza()
  local riusa = stato == "finale" and ultimo == "gruppo" and not mano
  local part = riusa and leggi_file_base(FILE_PART) or {}
  local nuova = false
  for k = 1, N do
    for _, p in ipairs({ sorg[k].x, sorg[k].y, sorg[k].z }) do
      if not part[p] then
        local b = leggi_inviluppo(p)
        b.sorgente, b.p = sorg[k].num, p
        part[p] = b
        nuova = true
      end
    end
  end
  if nuova and not scrivi_file_base(part, FILE_PART) then return nil end
  return part, riusa and not nuova and "curve sull'encoder prima dell'ultimo calcolo del solo gruppo (copia riusata, il gruppo non si somma)"
    or (riusa and "copia riusata, completata con le curve di adesso" or "curve presenti adesso sull'encoder")
end
if solo_gruppo then
  partenza, part_txt = leggi_partenza()
  if not partenza then avviso("Non riesco a scrivere:\n" .. FILE_PART) return end
end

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

-- 3. esportazione e analisi ----------------------------------------------------------------------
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
  local c = { string.format("%s-%.4f-%.4f-%d", VERSIONE_AN, t0, t1, sr) }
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
    reaper.ShowConsoleMsg("Timbro e spazio 3: errore di Python\n" .. cmd .. "\n" .. r .. "\n\n")
    return nil
  end
  return r:gsub("^%-?%d+\r?\n", "")
end

local ANALISI = cartella .. "/analisi.npz"
local k_ora = chiave()
local _, k_salvata = reaper.GetProjExtState(0, EXT, "chiave_analisi")
local fa = io.open(ANALISI, "rb")
local riuso = (fa ~= nil) and (k_ora == k_salvata)
if fa then fa:close() end
local nomi = {}
for k, tr in ipairs(tracce) do local _, n = reaper.GetTrackName(tr) nomi[k] = n end
local uscita_an = ""
if not riuso then
  local q = {}
  for k, tr in ipairs(tracce) do
    local w = string.format("%s/traccia_%d.wav", cartella, k)
    local pk = esporta(tr, w)
    if not pk then avviso("Non riesco a scrivere i file in:\n" .. cartella) return end
    if pk == 0 then reaper.ShowConsoleMsg("Timbro e spazio 3: la traccia '" .. nomi[k] .. "' e' silenziosa nella selezione.\n") end
    q[#q + 1] = '"' .. w .. '"'
  end
  os.remove(ANALISI)
  local cmd = string.format('"%s" "%s" analizza "%s" %s --t0 %.6f', PYTHON, SCRIPT_PY, ANALISI, table.concat(q, " "), t0)
  uscita_an = esegui(cmd)
  if not uscita_an then avviso("Python si e' fermato durante l'analisi: il messaggio e' nella console.") return end
  reaper.SetProjExtState(0, EXT, "chiave_analisi", k_ora)
end

-- 4. base campionata, carrier, regola ------------------------------------------------------------
local dt = math.max(usa_inv and PASSO_INV or PASSO_MIN, (t1 - t0) / (MAX_PUNTI - 1))
local npunti = math.floor((t1 - t0) / dt + 0.5) + 1
dt = (t1 - t0) / (npunti - 1)
-- il gruppo lavora sulle distanze fra i suoni: se nella partenza stanno tutti nello stesso punto
-- (di solito al centro) e il modulo 1 e' spento, non c'e' niente da avvicinare o allontanare.
local function xyz(src, k, t)
  return 2 * valuta(src[sorg[k].x], t) - 1, 2 * valuta(src[sorg[k].y], t) - 1, 2 * valuta(src[sorg[k].z], t) - 1
end
if solo_gruppo then
  local dmax, al_centro = 0, true
  for g = 1, npunti do
    local t = t0 + (g - 1) * dt
    local Q = {}
    for k = 1, N do
      Q[k] = { xyz(partenza, k, t) }
      if math.abs(Q[k][1]) + math.abs(Q[k][2]) > 0.01 then al_centro = false end
    end
    for a = 1, N - 1 do
      for b = a + 1, N do
        local dx, dy, dz = Q[a][1] - Q[b][1], Q[a][2] - Q[b][2], Q[a][3] - Q[b][3]
        dmax = math.max(dmax, math.sqrt(dx * dx + dy * dy + dz * dz))
      end
    end
  end
  if dmax < 0.02 then
    local r = reaper.MB("Con il modulo 1 spento il gruppo parte dalle curve presenti sull'encoder, ma li' i suoni sono "
      .. "tutti nello stesso punto (" .. (al_centro and "al centro" or "insieme") .. "): il gruppo non ha distanze da "
      .. "cambiare e le curve resterebbero ferme.\n\n"
      .. "Si' = accendo il modulo 1 e calcolo timbro + gruppo dall'automazione di base salvata.\n"
      .. "No = annullo (sposta prima i suoni sull'encoder, oppure fai un calcolo con il modulo 1).", TITOLO, 4)
    if r ~= 6 then return end
    if (assi[1] + assi[2] + assi[3]) == 0 then
      avviso("Nel modulo 1 nessun asse ha un descrittore: scegline almeno uno e ricalcola.") return
    end
    reaper.TrackFX_SetParam(pan_tr, pan_fx, P.m1, 1)
    m1 = true
    if forza1 <= 0 then forza1 = 1 reaper.TrackFX_SetParam(pan_tr, pan_fx, P.forza1, 1) end
    m1_attivo, solo_gruppo, partenza, part_txt = true, false, base, nil
  end
end

-- partenza campionata: automazione di base (modulo 1 acceso) o curve dell'encoder (solo gruppo)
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
    local x, y, z = xyz(partenza, k, t)
    BX[#BX + 1], BY[#BY + 1], BZ[#BZ + 1] = x, y, z
    riga[#riga + 1] = string.format("%.5f,%.5f,%.5f", x, y, z)
  end
  fb:write(table.concat(riga, ",") .. "\n")
end
fb:close()

-- lettura di una curva del pannello: valori veri o normalizzati (si confronta con il cursore attuale)
local function curva_pannello(p, vmin_def, vmax_def)
  local env = reaper.GetFXEnvelope(pan_tr, pan_fx, p, false)
  if not (env and reaper.CountEnvelopePoints(env) > 0) then return nil end
  local ms = reaper.GetEnvelopeScalingMode(env)
  local function val(tt)
    local _, v = reaper.Envelope_Evaluate(env, tt, 0, 0)
    return reaper.ScaleFromEnvelopeMode(ms, v)
  end
  local _, vmin, vmax = reaper.TrackFX_GetParam(pan_tr, pan_fx, p)
  if not vmax or vmax <= vmin then vmin, vmax = vmin_def, vmax_def end
  local fuori = false
  for g = 1, npunti, 5 do
    local v = val(TS[g])
    if v < -0.0001 or v > 1.0001 then fuori = true break end
  end
  local normalizzato = false
  if not fuori then
    local v_ora, p_ora = val(reaper.GetCursorPosition()), par(p)
    local vero_ok = math.abs(v_ora - p_ora) < 0.01
    local norm_ok = math.abs(vmin + (vmax - vmin) * v_ora - p_ora) < 0.01
    normalizzato = norm_ok or not vero_ok
  end
  local V = {}
  for g = 1, npunti do
    local v = val(TS[g])
    if normalizzato then v = vmin + (vmax - vmin) * v end
    V[g] = v
  end
  return V
end

local CARR, valori_c = {}, {}
local carrier_auto = false
local VC = segui and curva_pannello(P.carrier, 0, 8) or nil
if VC then carrier_auto = true end
for g = 1, npunti do
  local c = 0
  if segui then c = VC and VC[g] or par(P.carrier) end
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

local REG = curva_pannello(P.regola, -1, 1)
local regola_auto, reg_min, reg_max, reg_media = false, regola, regola, regola
if REG then
  local s = 0
  reg_min, reg_max = 1, -1
  for g = 1, npunti do
    REG[g] = clamp(REG[g], -1, 1)
    s = s + REG[g]
    reg_min, reg_max = math.min(reg_min, REG[g]), math.max(reg_max, REG[g])
  end
  reg_media = s / npunti
  regola_auto = reg_max - reg_min >= 0.005
  if not regola_auto then regola = REG[1] end
end
-- v3e: Regola del ritmo, fissa o dall'automazione
local REG3 = curva_pannello(P.regola3, -1, 1)
local regola3_auto, reg3_min, reg3_max = false, regola3, regola3
if REG3 then
  reg3_min, reg3_max = 1, -1
  for g = 1, npunti do
    REG3[g] = clamp(REG3[g], -1, 1)
    reg3_min, reg3_max = math.min(reg3_min, REG3[g]), math.max(reg3_max, REG3[g])
  end
  regola3_auto = reg3_max - reg3_min >= 0.005
  if not regola3_auto then regola3 = REG3[1] end
end
local FILE_R3 = cartella .. "/regola3.csv"
os.remove(FILE_R3)
if regola3_auto then
  local f3 = io.open(FILE_R3, "w")
  if not f3 then avviso("Non riesco a scrivere:\n" .. FILE_R3) return end
  f3:write("t,regola3\n")
  for g = 1, npunti do f3:write(string.format("%.4f,%.4f\n", TS[g], REG3[g])) end
  f3:close()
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

-- 5. calcolo -------------------------------------------------------------------------------------
local RIS = cartella .. "/risultato.csv"
os.remove(RIS)
local cmd = string.format('"%s" "%s" applica "%s" "%s" "%s" --mod1 %d --forza1 %.4f --assi %s --segni %s --neutri %s'
  .. ' --brillantezza %s --escursioni %s --mod2 %d --regola %.4f --forza2 %.4f --sensibilita %.4f --unione %.3f'
  .. ' --separazione %.3f --carrier-csv "%s" --ritardo %.1f --rilascio %.1f%s',
  PYTHON, SCRIPT_PY, ANALISI, FILE_B, RIS, m1 and 1 or 0, forza1, unisci(assi, "%d"), unisci(segni, "%d"),
  unisci(neutri), brill, unisci(esc), m2 and 1 or 0, regola, forza2, sens, unione, separaz, FILE_C, ritardo,
  rilascio, segui and " --segui" or "")
if regola_auto then cmd = cmd .. string.format(' --regola-csv "%s"', FILE_R) end
cmd = cmd .. string.format(' --mod3 %d --regola3 %.4f --forza3 %.4f --sensibilita3 %.4f --unione3 %.3f --separazione3 %.3f'
  .. ' --finestra3 %.3f', m3 and 1 or 0, regola3, forza3, sens3, unione3, separaz3, fin3)
if regola3_auto then cmd = cmd .. string.format(' --regola3-csv "%s"', FILE_R3) end
-- v3g: dai cursori 40-46 del pannello (spenti = v3f)
cmd = cmd .. string.format(' --auto-cal %s --polare %d --az-max %.1f --el-max %.1f --auto-sens %d --auto-sens3 %d --liscio1 %.3f',
  CAL_NOME[cal_auto], polare and 1 or 0, az_max, el_max, rel2 and 1 or 0, rel3 and 1 or 0, liscio1)
local uscita = esegui(cmd)
if not uscita then avviso("Python si e' fermato durante il calcolo: il messaggio e' nella console.") return end

local function leggi_csv(percorso)
  local f = io.open(percorso, "r")
  if not f then return nil end
  local righe, testa, commento = {}, nil, nil
  for riga in f:lines() do
    if riga:sub(1, 1) == "#" then commento = commento or riga end
    if riga:sub(1, 1) ~= "#" then
      local campi = {}
      for v in (riga .. ","):gmatch("([^,]*),") do campi[#campi + 1] = v end
      if not testa then testa = campi else righe[#righe + 1] = campi end
    end
  end
  f:close()
  return righe, testa, commento
end

local R, testa, commento = leggi_csv(RIS)
-- v3g: soglie usate e centri della calibrazione automatica, dalla riga di commento del risultato
local function campo(nome)
  return commento and tonumber((commento .. " "):match(" " .. nome .. "=([%-%d%.eE+]+) ")) or nil
end
local centri = { -1, -1, -1 }
if commento then
  local c = commento:match(" centro=([^ ]+)")
  if c then
    local a = 1
    for v in c:gmatch("[^/]+") do centri[a] = tonumber(v) or -1; a = a + 1 end
  end
end
if not R or #R ~= npunti then avviso("Il file del risultato manca o e' incompleto:\n" .. RIS) return end
local COL = {}
for i, nome in ipairs(testa) do COL[nome] = i end
-- per sorgente: x, y, z, x1, y1, z1, legame, att, brill, rum, dens, din, alt, inv (14 colonne dopo t e carrier)
local FX, FY, FZ, MX, MY, MZ, LG, QQ = {}, {}, {}, {}, {}, {}, {}, {}
local NP = N * (N - 1) // 2
local OV, RT, LGR = {}, {}, {}
for g = 1, npunti do
  local r = R[g]
  for k = 1, N do
    local c = 2 + (k - 1) * (7 + N_D)
    local i = (g - 1) * N + k
    FX[i], FY[i], FZ[i] = tonumber(r[c + 1]), tonumber(r[c + 2]), tonumber(r[c + 3])
    MX[i], MY[i], MZ[i] = tonumber(r[c + 4]), tonumber(r[c + 5]), tonumber(r[c + 6])
    LG[i] = tonumber(r[c + 7]) or 0
    for d = 1, N_D do QQ[(i - 1) * N_D + d] = tonumber(r[c + 7 + d]) or -1 end
  end
  local c0 = 2 + N * (7 + N_D)
  for p = 1, NP do OV[(g - 1) * NP + p] = tonumber(r[c0 + p]) or -1 end
  for p = 1, NP do RT[(g - 1) * NP + p] = tonumber(r[c0 + NP + p]) or -1 end
  for k = 1, N do LGR[(g - 1) * N + k] = tonumber(r[c0 + 2 * NP + k]) or 0 end
end

-- 6. scrittura nell'encoder (solo in modo Applica) -----------------------------------------------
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
local punti_per = {}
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
    punti_per[k] = #idx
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
  reaper.Undo_EndBlock("Timbro e spazio 3: applica", -1)
  reaper.UpdateArrange()
  reaper.SetProjExtState(0, EXT, "stato", "finale")
  reaper.SetProjExtState(0, EXT, "ultimo", solo_gruppo and "gruppo" or "base")
  local unita = voci(firma_salvata)
  for p, v in pairs(voci(firma())) do unita[p] = v end
  local lista_f = {}
  for p, v in pairs(unita) do lista_f[#lista_f + 1] = p .. ":" .. v end
  table.sort(lista_f)
  reaper.SetProjExtState(0, EXT, "firma", table.concat(lista_f, ";"))
end

-- 7. memoria condivisa per il pannello -----------------------------------------------------------
reaper.gmem_attach(GMEM)
local W = reaper.gmem_write
W(G.serie, -1)
W(G.n, N); W(G.npunti, npunti); W(G.t0, t0); W(G.dt, dt); W(G.modo, modo); W(G.t1, t1)
W(G.p_m1, m1 and 1 or 0); W(G.p_forza1, forza1); W(G.p_brill, brill == "assoluta" and 1 or 0)
for a = 1, 3 do W(G.p_asse + a - 1, assi[a]); W(G.p_segno + a - 1, segni[a] < 0 and 1 or 0); W(G.p_neutro + a - 1, neutri[a]) end
W(G.p_m2, m2 and 1 or 0); W(G.p_regola, regola); W(G.p_regc, regola_auto and 1 or 0); W(G.p_forza2, forza2)
W(G.p_sens, sens); W(G.p_unione, unione); W(G.p_sep, separaz); W(G.p_segui, segui and 1 or 0); W(G.p_ritardo, ritardo)
W(G.p_rilascio, rilascio)
W(G.p_m3, m3 and 1 or 0); W(G.p_regola3, regola3); W(G.p_regc3, regola3_auto and 1 or 0); W(G.p_forza3, forza3)
W(G.p_sens3, sens3); W(G.p_unione3, unione3); W(G.p_sep3, separaz3); W(G.p_fin3, fin3)
for k = 1, 8 do W(G.p_esc + k - 1, k <= N and esc[k] or 0) end
W(G.p_mappa, polare and 1 or 0); W(G.p_cal, cal_auto); W(G.p_liscio, liscio1); W(G.p_az, az_max); W(G.p_el, el_max)
W(G.p_rel2, rel2 and 1 or 0); W(G.p_rel3, rel3 and 1 or 0)
W(G.soglie, campo("molti") or -1); W(G.soglie + 1, campo("uno") or -1)
W(G.soglie + 2, campo("molti3") or -1); W(G.soglie + 3, campo("uno3") or -1)
for a = 1, 3 do W(G.centro + a - 1, (cal_auto == 1 and centri[a]) or -1) end
for k = 1, N do
  W(G.sorg + k - 1, sorg[k].num)
  local nm = nomi[k] or ""
  for c = 1, 23 do W(G.nomi + (k - 1) * 24 + c - 1, c <= #nm and nm:byte(c) or 0) end
  W(G.nomi + (k - 1) * 24 + 23, 0)
end
for g = 1, npunti do
  for k = 1, N do
    local i = (g - 1) * N + k
    local o = (i - 1) * 3
    W(G.base + o, BX[i]); W(G.base + o + 1, BY[i]); W(G.base + o + 2, BZ[i])
    W(G.m1 + o, MX[i]); W(G.m1 + o + 1, MY[i]); W(G.m1 + o + 2, MZ[i])
    W(G.fin + o, FX[i]); W(G.fin + o + 1, FY[i]); W(G.fin + o + 2, FZ[i])
    for d = 1, N_D do W(G.q + (i - 1) * N_D + d - 1, QQ[(i - 1) * N_D + d]) end
    W(G.leg + i - 1, LG[i])
    W(G.legr + i - 1, LGR[i])
  end
  -- coppie i < j in una tavola 8 x 8 per punto: indice g*64 + i*8 + j (0-based)
  local p = 0
  for i = 0, N - 2 do
    for j = i + 1, N - 1 do
      p = p + 1
      W(G.ov + (g - 1) * 64 + i * 8 + j, OV[(g - 1) * NP + p])
      W(G.rit + (g - 1) * 28 + p - 1, RT[(g - 1) * NP + p])     -- coppie nell'ordine (1,2), (1,3) ... (2,3) ...
    end
  end
  W(G.carr + g - 1, CARR[g])
end
local guids = {}
for k, tr in ipairs(tracce) do guids[k] = reaper.GetTrackGUID(tr) end
reaper.SetProjExtState(0, EXT, "tracce", table.concat(guids, ";"))
reaper.SetProjExtState(0, EXT, "sel_t0", string.format("%.6f", t0))
reaper.SetProjExtState(0, EXT, "sel_t1", string.format("%.6f", t1))
local _, serie_prec = reaper.GetProjExtState(0, EXT, "serie")
local serie = (tonumber(serie_prec) or 0) + 1
reaper.SetProjExtState(0, EXT, "serie", tostring(serie))
W(G.serie, serie)

-- 8. registro ------------------------------------------------------------------------------------
local function scarti(A, Bx, By, Bz, Cx, Cy, Cz)
  local med, mx = 0, 0
  for i = 1, #A do
    local d = math.sqrt((Bx[i] - Cx[i]) ^ 2 + (By[i] - Cy[i]) ^ 2 + (Bz[i] - Cz[i]) ^ 2)
    med, mx = med + d, math.max(mx, d)
  end
  return med / math.max(#A, 1), mx
end
local s1_med, s1_max = scarti(BX, BX, BY, BZ, MX, MY, MZ)
local s2_med, s2_max = scarti(BX, MX, MY, MZ, FX, FY, FZ)
local quando = os.date("%Y-%m-%d_%H%M%S")
local reg = cartella .. "/registro/registro.csv"
local fv = io.open(reg, "r")
local nuovo = (fv == nil)
if fv then
  -- v3d: colonna rilascio_ms in coda; nei registri vecchi si aggiunge all'intestazione
  local tutto = fv:read("a")
  fv:close()
  local prima_riga, resto = tutto:match("^([^\n]*)\n(.*)$")
  if prima_riga then
    local agg = ""
    for _, col in ipairs({ "rilascio_ms", "mod3", "regola3", "forza3", "sensibilita3", "unione3_s", "separazione3_s", "finestra3_s" }) do
      if not prima_riga:find(col, 1, true) then agg = agg .. "," .. col end
    end
    if agg ~= "" then
      local fw = io.open(reg, "w")
      if fw then fw:write(prima_riga .. agg .. "\n" .. resto) fw:close() end
    end
  end
end
-- v3g: le opzioni accese vanno nella colonna versione (senza virgole: il registro resta con le stesse colonne)
local v3g_parti = {}
if polare then v3g_parti[#v3g_parti + 1] = string.format("polare%.0f-%.0f", az_max, el_max) end
if cal_auto > 0 then v3g_parti[#v3g_parti + 1] = "cal-" .. CAL_NOME[cal_auto] end
if liscio1 > 0 then v3g_parti[#v3g_parti + 1] = string.format("liscio%.2f", liscio1) end
if rel2 then v3g_parti[#v3g_parti + 1] = "rel2" end
if rel3 then v3g_parti[#v3g_parti + 1] = "rel3" end
local V3G_TAG = #v3g_parti > 0 and ("+v3g(" .. table.concat(v3g_parti, "/") .. ")") or ""
local fr = io.open(reg, "a")
if fr then
  if nuovo then
    fr:write("quando,t0,t1,modo,mod1,forza1,assi,segni,neutri,brillantezza,escursioni,mod2,regola,forza2,sensibilita,"
      .. "unione_s,separazione_s,segui,carrier_usati,ritardo_ms,sorgenti,scarto1_medio,scarto1_max,scarto2_medio,scarto2_max,"
      .. "file,versione,rilascio_ms,mod3,regola3,forza3,sensibilita3,unione3_s,separazione3_s,finestra3_s\n")
  end
  fr:write(string.format("%s,%.3f,%.3f,%s,%d,%.2f,%s,%s,%s,%s,%s,%d,%s,%.2f,%.2f,%.2f,%.2f,%d,%s,%.0f,%d-%d,%.3f,%.3f,%.3f,%.3f,%s,%s,%.0f,%d,%s,%.2f,%.2f,%.2f,%.2f,%.2f\n",
    quando, t0, t1, modo == 1 and "applica" or "mostra", m1 and 1 or 0, forza1, unisci(assi, "%d"):gsub(",", "/"),
    (unisci(segni, "%d"):gsub(",", "/")), (unisci(neutri, "%.2f"):gsub(",", "/")), brill, (unisci(esc, "%.2f"):gsub(",", "/")),
    m2 and 1 or 0, regola_auto and string.format("curva%+.2f/%+.2f", reg_min, reg_max) or string.format("%.2f", regola),
    forza2, sens, unione, separaz, segui and 1 or 0, table.concat(usati, "/"), ritardo, prima, prima + N - 1,
    s1_med, s1_max, s2_med, s2_max, quando .. "_risultato.csv", VERSIONE .. V3G_TAG, rilascio, m3 and 1 or 0,
    regola3_auto and string.format("curva%+.2f/%+.2f", reg3_min, reg3_max) or string.format("%.2f", regola3),
    forza3, sens3, unione3, separaz3, fin3))
  fr:close()
  local a, b = io.open(RIS, "r"), io.open(cartella .. "/registro/" .. quando .. "_risultato.csv", "w")
  if a and b then b:write(a:read("a")) end
  if a then a:close() end
  if b then b:close() end
end

-- 9. riassunto -----------------------------------------------------------------------------------
local mappa_txt = {}
for a = 1, 3 do
  if assi[a] > 0 then
    mappa_txt[#mappa_txt + 1] = string.format("%s <- %s%s (calibrazione %.2f%s)", ASSI[a], MENU[assi[a]],
      segni[a] < 0 and " invertito" or "", neutri[a],
      assi[a] == 7 and string.format(", rilascio %.0f ms", rilascio) or "")
  end
end
local righe_s = {}
for k = 1, N do
  righe_s[#righe_s + 1] = string.format("  traccia '%s' -> sorgente %d, forza %.2f%s", nomi[k], sorg[k].num, esc[k],
    modo == 1 and string.format(", %d punti per curva", punti_per[k] or 0) or "")
end
local _, enc_traccia = reaper.GetTrackName(enc_tr)
local msg = {
  string.format("Timbro e spazio 3 (%s), da %.2f a %.2f s. Modo: %s. Encoder: %s.", VERSIONE, t0, t1,
    modo == 1 and "WRITE (scrive X/Y/Z dentro la selezione)" or "PREVIEW (solo nel pannello, non scrive niente)", enc_nome),
  table.concat(righe_s, "\n"),
  string.format("Analisi: %s.", riuso and "riusata (audio e selezione invariati)" or "nuova"),
  m1 and string.format("Modulo 1 (singolo suono): forza %.0f %%; %s; brillantezza %s.", forza1 * 100,
    #mappa_txt > 0 and table.concat(mappa_txt, ", ") or "nessun asse collegato", brill)
    .. (polare and string.format(" Mappa polare: Sx/Dx = rotazione fino a %.0f gradi, Dietro/Davanti = distanza, Elevazione = quota fino a %.0f gradi.", az_max, el_max) or "")
    .. (cal_auto > 0 and (" Calibrazione automatica dalla selezione (" .. (cal_auto == 1 and "tutti i suoni insieme" or "per suono")
        .. "): i valori di calibrazione del pannello non contano.") or "")
    .. (liscio1 > 0 and string.format(" Lisciatura %.2f s.", liscio1) or "") or "Modulo 1: spento.",
  m2 and ((regola_auto and string.format("Modulo 2 (gruppo): regola dall'automazione da %+.2f a %+.2f (media %+.2f)", reg_min, reg_max, reg_media)
      or string.format("Modulo 2 (gruppo): regola %+.2f", regola))
    .. string.format(", forza %.0f %%, sensibilita' %.2f%s (molti %.2f, uno %.2f), unione %.2f s, separazione %.2f s; carrier %s.",
      forza2 * 100, sens, rel2 and " relativa alla selezione" or "", campo("molti") or clamp(sens - 0.25, 0, 1),
      campo("uno") or clamp(sens + 0.25, 0, 1), unione, separaz,
      segui and ((carrier_auto and "dall'automazione" or "fisso") .. " (valori usati: " .. table.concat(usati, ", ") .. ")"
        .. string.format(", ritardo massimo %.1f s", ritardo / 1000)) or "spento")) or "Modulo 2: spento.",
  m3 and ((regola3_auto and string.format("Modulo 3 (vicinanza temporale): regola dall'automazione da %+.2f a %+.2f", reg3_min, reg3_max)
      or string.format("Modulo 3 (vicinanza temporale): regola %+.2f", regola3))
    .. string.format(", forza %.0f %%, sensibilita' %.2f%s (molti %.2f, uno %.2f), memoria %.2f s, unione %.2f s, separazione %.2f s.",
      forza3 * 100, sens3, rel3 and " relativa alla selezione" or "", campo("molti3") or clamp(sens3 - 0.25, 0, 1),
      campo("uno3") or clamp(sens3 + 0.25, 0, 1), fin3, unione3, separaz3)) or "Modulo 3 (vicinanza temporale): spento.",
  solo_gruppo and string.format("Scarto di gruppo e ritmo dalle curve di partenza: medio %.3f, massimo %.3f (unita' della scena).", s2_med, s2_max)
    or string.format("Scarto del modulo 1 dall'automazione: medio %.3f, massimo %.3f. Scarto di gruppo e ritmo: medio %.3f, massimo %.3f (unita' della scena).",
    s1_med, s1_max, s2_med, s2_max),
}
if modo == 1 then
  msg[#msg + 1] = string.format("Curve X/Y/Z scritte sulla traccia '%s' (%d punti in tutto).", enc_traccia, scritti)
end
msg[#msg + 1] = "Python:\n" .. (uscita_an ~= "" and uscita_an or "") .. uscita
if solo_gruppo then
  msg[#msg + 1] = "Partenza di gruppo e ritmo (modulo 1 spento): " .. part_txt .. ". La base del modulo 1 resta salvata a parte."
end
msg[#msg + 1] = base_nuova and ("Copia dell'automazione di base aggiornata: " .. FILE_BASE) or "Automazione di base: copia salvata (intatta)."
if troppe then msg[#msg + 1] = "Nota: piu' di " .. MAX_SORGENTI .. " tracce selezionate, usate le prime " .. MAX_SORGENTI .. "." end
if not ok then msg[#msg + 1] = "ATTENZIONE: non tutte le curve dell'encoder sono state scritte." end
msg[#msg + 1] = "Registro: " .. reg
reaper.ShowConsoleMsg(table.concat(msg, "\n") .. "\n\n")
