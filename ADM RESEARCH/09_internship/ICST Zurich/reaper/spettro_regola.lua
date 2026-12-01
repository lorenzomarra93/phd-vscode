-- Differenza di spettro -> apertura: la regola minimale, un tasto solo. 18 novembre 2026.
--
-- Uso: pannello "Differenza di spettro" (spettro_pannello.jsfx) su una traccia qualsiasi;
--      selezione temporale; selezionate le DUE tracce dei suoni (la piu' in alto e' il suono A);
--      lancia questo script.
-- Che cosa fa, dentro la selezione:
--   1. esporta l'audio delle due tracce (gli item, prima degli effetti) in due WAV mono;
--   2. lancia pipeline/differenza_spettro.py: differenza con la sovrapposizione e con lo spostamento;
--   3. scrive le due curve nascoste del pannello;
--   4. legge Regola, Misura e Correzione (curve o valori fissi) e calcola l'apertura;
--   5. apre i due suoni simmetricamente attorno al fronte: A a -apertura/2, B a +apertura/2,
--      sul piano orizzontale, a raggio RAGGIO; scrive X/Y/Z delle sorgenti SORGENTE_A e SORGENTE_B
--      dell'encoder ICST e la curva nascosta "Apertura applicata";
--   6. salva spettro_ultima_applicazione.csv accanto al progetto.
-- Le correzioni a orecchio vanno sulla curva Correzione del pannello: X/Y/Z vengono riscritte a ogni lancio.

local PYTHON        = "/Users/lorenzomarra/Desktop/PHD - VScode/ADM RESEARCH/.venv/bin/python"
local NOME_PANNELLO = "differenza di spettro"
local NOME_ENCODER  = "ambiencoder"
local SORGENTE_A    = 1       -- sorgente dell'encoder per la traccia piu' in alto
local SORGENTE_B    = 2
local RAGGIO        = 1.0     -- distanza dei due suoni (coordinate della scena, 1 = bordo)
local PUNTI_AL_S    = 20
local TOLL_POS      = 0.004   -- diradamento delle curve X/Y (unita' 0..1, circa mezzo grado)
local TOLL_DIFF     = 0.01
local TOLL_GRADI    = 0.5
local BLOCCO        = 4096
local TITOLO        = "Differenza di spettro"
local P = { regola = 0, misura = 1, correzione = 2, d_sovr = 3, d_spost = 4, apertura = 5 }

local function avviso(s) reaper.MB(s, TITOLO, 0) end
local function clamp(v, a, b) return math.max(a, math.min(b, v)) end
local qui = debug.getinfo(1, "S").source:match("^@(.*[/\\])") or ""
local SCRIPT_PY = qui .. "../pipeline/differenza_spettro.py"

-- 1. controlli -----------------------------------------------------------------------------------
if reaper.CountSelectedTracks(0) ~= 2 then
  avviso("Seleziona le due tracce dei suoni (la piu' in alto e' il suono A, sorgente " .. SORGENTE_A .. ").") return
end
local tr_a, tr_b = reaper.GetSelectedTrack(0, 0), reaper.GetSelectedTrack(0, 1)
local t0, t1 = reaper.GetSet_LoopTimeRange(false, false, 0, 0, false)
if t1 - t0 < 0.5 then avviso("Crea una selezione temporale di almeno mezzo secondo.") return end

local pan_tr, pan_fx
local enc_tr, enc_fx, enc_np, enc_nome = nil, nil, -1, ""
for t = 0, reaper.CountTracks(0) - 1 do
  local tr = reaper.GetTrack(0, t)
  for i = 0, reaper.TrackFX_GetCount(tr) - 1 do
    local _, n = reaper.TrackFX_GetFXName(tr, i, "")
    local nl = n:lower()
    if not pan_tr and nl:find(NOME_PANNELLO, 1, true) then pan_tr, pan_fx = tr, i end
    if nl:find(NOME_ENCODER, 1, true) then
      local np = reaper.TrackFX_GetNumParams(tr, i)
      if np > enc_np then
        local _, nt = reaper.GetTrackName(tr)
        enc_tr, enc_fx, enc_np, enc_nome = tr, i, np, nt .. " / " .. n
      end
    end
  end
end
if not pan_tr then avviso("Manca il pannello \"Differenza di spettro\" (JSFX spettro_pannello).") return end
if not enc_tr then avviso("Nessun AmbiEncoder nel progetto.") return end

-- parametri X/Y/Z cercati per nome ("X 1", "Y 1"...), mai per posizione
local mappa, elenco = {}, {}
for p = 0, reaper.TrackFX_GetNumParams(enc_tr, enc_fx) - 1 do
  local _, nome = reaper.TrackFX_GetParamName(enc_tr, enc_fx, p, "")
  if p < 30 then elenco[#elenco + 1] = string.format("%3d  %s", p, nome) end
  local asse, num = nome:lower():match("^%s*([xyz])%s*(%d+)%s*$")
  if asse and mappa[asse .. tonumber(num)] == nil then mappa[asse .. tonumber(num)] = p end
end
local pa = { mappa["x" .. SORGENTE_A], mappa["y" .. SORGENTE_A], mappa["z" .. SORGENTE_A] }
local pb = { mappa["x" .. SORGENTE_B], mappa["y" .. SORGENTE_B], mappa["z" .. SORGENTE_B] }
if not (pa[1] and pa[2] and pa[3] and pb[1] and pb[2] and pb[3]) then
  reaper.ShowConsoleMsg("Differenza di spettro: non trovo X/Y/Z delle sorgenti " .. SORGENTE_A .. " e " .. SORGENTE_B
    .. ".\nPrimi parametri dell'encoder:\n" .. table.concat(elenco, "\n") .. "\n\n")
  avviso("Non trovo i parametri X/Y/Z delle sorgenti nell'encoder: l'elenco e' nella console.") return
end

for _, file in ipairs({ PYTHON, SCRIPT_PY }) do
  local f = io.open(file, "r")
  if not f then avviso("Non trovo:\n" .. file) return end
  f:close()
end

local sr = math.floor(reaper.GetSetProjectInfo(0, "PROJECT_SRATE", 0, false))
if sr <= 0 then
  local _, s = reaper.GetAudioDeviceInfo("SRATE", "")
  sr = math.floor(tonumber(s) or 48000)
end

-- 2. esportazione e analisi ----------------------------------------------------------------------
local cartella = reaper.GetProjectPath("") .. "/spettro_analisi"
reaper.RecursiveCreateDirectory(cartella, 0)

local function esporta(tr, percorso)
  local nch = math.max(1, math.floor(reaper.GetMediaTrackInfo_Value(tr, "I_NCHAN")))
  local acc = reaper.CreateTrackAudioAccessor(tr)
  local totale = math.floor((t1 - t0) * sr + 0.5)
  local pezzi, letti, picco = {}, 0, 0
  while letti < totale do
    local n = math.min(BLOCCO, totale - letti)
    local buf = reaper.new_array(n * nch)
    reaper.GetAudioAccessorSamples(acc, sr, nch, t0 + letti / sr, n, buf)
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
    letti = letti + n
  end
  reaper.DestroyAudioAccessor(acc)
  local fh = io.open(percorso, "wb")
  if not fh then return nil end
  local dati = totale * 4
  fh:write("RIFF", string.pack("<I4", 36 + dati), "WAVE",
           "fmt ", string.pack("<I4I2I2I4I4I2I2", 16, 3, 1, sr, sr * 4, 4, 32),
           "data", string.pack("<I4", dati))
  for _, b in ipairs(pezzi) do fh:write(b) end
  fh:close()
  return picco
end

local wav_a, wav_b, csv = cartella .. "/suono_A.wav", cartella .. "/suono_B.wav", cartella .. "/differenza.csv"
local pk_a, pk_b = esporta(tr_a, wav_a), esporta(tr_b, wav_b)
if not (pk_a and pk_b) then avviso("Non riesco a scrivere i file in:\n" .. cartella) return end
if pk_a == 0 or pk_b == 0 then avviso("Una delle due tracce e' silenziosa nella selezione.") return end
os.remove(csv)

local cmd = string.format('"%s" "%s" "%s" "%s" "%s" --t0 %.6f', PYTHON, SCRIPT_PY, wav_a, wav_b, csv, t0)
local esito = reaper.ExecProcess(cmd, 120000) or "nessuna risposta"
local codice, testo = esito:match("^(%-?%d+)\n?(.*)$")
if codice ~= "0" then
  reaper.ShowConsoleMsg("Differenza di spettro: errore di Python\n" .. cmd .. "\n" .. esito .. "\n\n")
  avviso("Python si e' fermato con un errore: il messaggio e' nella console di Reaper.") return
end

local T, DS, DP = {}, {}, {}
local fh = io.open(csv, "r")
if not fh then avviso("Python non ha scritto:\n" .. csv) return end
local costanti = ""
for riga in fh:lines() do
  if riga:sub(1, 1) == "#" then
    costanti = riga:sub(3)
  else
    local t, a, b = riga:match("^([%d%.%-]+),([%d%.%-]+),([%d%.%-]+),")
    if t then T[#T + 1], DS[#DS + 1], DP[#DP + 1] = tonumber(t), tonumber(a), tonumber(b) end
  end
end
fh:close()
if #T < 2 then avviso("Il file dell'analisi e' vuoto.") return end

-- 3. funzioni comuni -----------------------------------------------------------------------------
local function dirada(TT, serie, tol)
  local n = #TT
  local tieni, pila = { [1] = true, [n] = true }, { { 1, n } }
  while #pila > 0 do
    local seg = table.remove(pila)
    local a, b = seg[1], seg[2]
    if b - a > 1 then
      local peggio, ip = 0, nil
      for i = a + 1, b - 1 do
        local u = (TT[i] - TT[a]) / (TT[b] - TT[a])
        for _, S in ipairs(serie) do
          local e = math.abs(S[i] - (S[a] + (S[b] - S[a]) * u))
          if e > peggio then peggio, ip = e, i end
        end
      end
      if ip and peggio > tol then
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

local function scrivi(tr, fx, p, TT, V, idx)
  local env = reaper.GetFXEnvelope(tr, fx, p, true)
  if not env then return nil end
  reaper.DeleteEnvelopePointRange(env, t0 - 1e-4, t1 + 1e-4)
  local n = 0
  for _, i in ipairs(idx) do
    if TT[i] >= t0 - 1e-4 and TT[i] <= t1 + 1e-4 then
      reaper.InsertEnvelopePoint(env, TT[i], V[i], 0, 0, false, true)
      n = n + 1
    end
  end
  reaper.Envelope_SortPoints(env)
  return n
end

local function lettore(p)
  local env = reaper.GetFXEnvelope(pan_tr, pan_fx, p, false)
  if env and reaper.CountEnvelopePoints(env) > 0 then
    return function(t) local _, v = reaper.Envelope_Evaluate(env, t, 0, 0) return v end, true
  end
  local v = reaper.TrackFX_GetParam(pan_tr, pan_fx, p)
  return function() return v end, false
end

-- interpolazione lineare nel CSV dell'analisi (piu' fedele della curva diradata)
local function interp(S, t)
  if t <= T[1] then return S[1] end
  if t >= T[#T] then return S[#T] end
  local i = math.floor((t - T[1]) / (T[2] - T[1])) + 1
  i = clamp(i, 1, #T - 1)
  while i < #T - 1 and T[i + 1] < t do i = i + 1 end
  while i > 1 and T[i] > t do i = i - 1 end
  local u = (t - T[i]) / (T[i + 1] - T[i])
  return S[i] + (S[i + 1] - S[i]) * u
end

-- 4. calcolo -------------------------------------------------------------------------------------
local f_R, a_R = lettore(P.regola)
local f_M, a_M = lettore(P.misura)
local f_C, a_C = lettore(P.correzione)

local n  = math.max(2, math.floor((t1 - t0) * PUNTI_AL_S + 0.5))
local dt = (t1 - t0) / n
local TS, AX, AY, BX, BY, AP = {}, {}, {}, {}, {}, {}
local righe = { "# " .. costanti, "tempo_s,misura,differenza,regola_gradi,correzione_gradi,apertura_gradi,az_A,az_B" }
local ap_min, ap_max, d_min, d_max = math.huge, -math.huge, math.huge, -math.huge
local mis_usate = {}

for k = 0, n do
  local t = t0 + dt * k
  local R = clamp(f_R(t), -90, 90)
  local mis = (f_M(t) >= 0.5) and 1 or 0
  mis_usate[mis] = true
  local d = clamp(mis == 0 and interp(DS, t) or interp(DP, t), 0, 1)
  local regola = (R >= 0) and (R * d) or (-R * (1 - d))
  local c = clamp(f_C(t), -45, 45)
  local ap = clamp(regola + c, 0, 180)
  local az = math.rad(ap / 2)                 -- B a destra (+), A a sinistra (-); 0 = davanti
  local i = k + 1
  TS[i] = t
  AX[i] = clamp((RAGGIO * math.sin(-az) + 1) / 2, 0, 1)
  AY[i] = clamp((RAGGIO * math.cos(-az) + 1) / 2, 0, 1)
  BX[i] = clamp((RAGGIO * math.sin(az) + 1) / 2, 0, 1)
  BY[i] = clamp((RAGGIO * math.cos(az) + 1) / 2, 0, 1)
  AP[i] = ap
  ap_min, ap_max = math.min(ap_min, ap), math.max(ap_max, ap)
  d_min, d_max = math.min(d_min, d), math.max(d_max, d)
  righe[#righe + 1] = string.format("%.3f,%s,%.4f,%.1f,%.1f,%.2f,%.2f,%.2f", t,
    mis == 0 and "sovrapposizione" or "spostamento", d, R, c, ap, -ap / 2, ap / 2)
end
local ZM = {}
for i = 1, #TS do ZM[i] = 0.5 end            -- piano orizzontale

-- 5. scrittura -----------------------------------------------------------------------------------
reaper.Undo_BeginBlock()
reaper.PreventUIRefresh(1)
local n_ds = scrivi(pan_tr, pan_fx, P.d_sovr, T, DS, dirada(T, { DS }, TOLL_DIFF))
local n_dp = scrivi(pan_tr, pan_fx, P.d_spost, T, DP, dirada(T, { DP }, TOLL_DIFF))
local idx = dirada(TS, { AX, AY, BX, BY }, TOLL_POS)
local ok = true
for asse, V in ipairs({ AX, AY, ZM }) do ok = (scrivi(enc_tr, enc_fx, pa[asse], TS, V, idx) ~= nil) and ok end
for asse, V in ipairs({ BX, BY, ZM }) do ok = (scrivi(enc_tr, enc_fx, pb[asse], TS, V, idx) ~= nil) and ok end
scrivi(pan_tr, pan_fx, P.apertura, TS, AP, dirada(TS, { AP }, TOLL_GRADI))
reaper.PreventUIRefresh(-1)
reaper.Undo_EndBlock("Differenza di spettro: applica", -1)
reaper.UpdateArrange()

local registro = reaper.GetProjectPath("") .. "/spettro_ultima_applicazione.csv"
local f = io.open(registro, "w")
if f then f:write(table.concat(righe, "\n") .. "\n") f:close() end

-- 6. riassunto -----------------------------------------------------------------------------------
local function sn(b) return b and "curva" or "valore fisso" end
local _, na = reaper.GetTrackName(tr_a)
local _, nb = reaper.GetTrackName(tr_b)
local mis_txt = (mis_usate[0] and mis_usate[1]) and "sovrapposizione e spostamento (cambia nel tempo)"
  or (mis_usate[1] and "spostamento" or "sovrapposizione")
local msg = {
  string.format("Differenza di spettro da %.2f a %.2f s.", t0, t1),
  string.format("Suono A: '%s' -> sorgente %d. Suono B: '%s' -> sorgente %d. Encoder: %s.", na, SORGENTE_A, nb, SORGENTE_B, enc_nome),
  testo,
  string.format("Misura: %s. Differenza usata: da %.2f a %.2f.", mis_txt, d_min, d_max),
  string.format("Regola: %s (%.0f gradi all'inizio). Correzione: %s.", sn(a_R), f_R(t0), sn(a_C)),
  string.format("Apertura fra i due suoni: da %.1f a %.1f gradi (A a sinistra, B a destra). Punti scritti: %d.", ap_min, ap_max, #idx),
  string.format("Curve nascoste del pannello: differenza sovrapposizione %s punti, spostamento %s punti.", tostring(n_ds), tostring(n_dp)),
  "Costanti dell'analisi: " .. costanti,
}
if math.abs(f_R(t0)) < 0.5 and not a_R then msg[#msg + 1] = "Nota: Regola = 0, la regola e' spenta e i due suoni restano al centro." end
if not ok then msg[#msg + 1] = "ATTENZIONE: non sono riuscito a scrivere tutte le curve dell'encoder." end
msg[#msg + 1] = f and ("Registro: " .. registro) or "Registro non scritto."
reaper.ShowConsoleMsg(table.concat(msg, "\n") .. "\n\n")
