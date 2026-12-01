-- Regola 1, passo 2: colore in comune e sincronia calcolati dall'audio. 16 novembre 2026 (versione 2).
--
-- Che cosa fa, dentro la selezione temporale:
--   1. prende le DUE tracce selezionate: la piu' in alto e' la portante, l'altra la seguace;
--   2. ne esporta l'audio (gli item della traccia, prima degli effetti) in due WAV mono,
--      nella cartella "regola1_analisi" accanto al progetto;
--   3. lancia pipeline/somiglianza.py (Python), che misura due rapporti fra i suoni nel tempo:
--      il colore in comune (profili sulle 24 bande dell'udito) e la sincronia (inviluppi che si muovono insieme);
--   4. scrive le curve "Colore in comune" e "Sincronia" del pannello Regola 1 (solo nella selezione).
-- Poi si lancia regola1_applica.lua, che usa la nuova curva.
--
-- ATTENZIONE: si analizza l'audio degli item, non l'uscita degli effetti. Un filtro messo come effetto
-- sulla traccia non entra nell'analisi: per ora le trasformazioni vanno "stampate" nel file audio.

local PYTHON   = "/Users/lorenzomarra/Desktop/PHD - VScode/ADM RESEARCH/.venv/bin/python"
local NOME_PANNELLO = "regola 1"
local P_COLORE    = 1          -- indice del cursore "Colore in comune" nel pannello
local P_SINCRONIA = 9          -- indice del cursore "Sincronia" (solo pannello versione 2)
local BLOCCO   = 4096
local TOLL     = 0.01          -- diradamento della curva (unita' di somiglianza)
local TITOLO   = "Regola 1 - Somiglianza"

local function avviso(s) reaper.MB(s, TITOLO, 0) end

-- cartelle: questo script sta in .../ICST Zurich/reaper/, Python in .../ICST Zurich/pipeline/
local qui = debug.getinfo(1, "S").source:match("^@(.*[/\\])") or ""
local SCRIPT_PY = qui .. "../pipeline/somiglianza.py"

-- 1. tracce, selezione, pannello
if reaper.CountSelectedTracks(0) ~= 2 then
  avviso("Seleziona le due tracce dei suoni (la piu' in alto fa da portante).") return
end
local tr_a, tr_b = reaper.GetSelectedTrack(0, 0), reaper.GetSelectedTrack(0, 1)
local t0, t1 = reaper.GetSet_LoopTimeRange(false, false, 0, 0, false)
if t1 - t0 < 0.5 then avviso("Crea una selezione temporale di almeno mezzo secondo.") return end

local pan_tr, pan_fx
for t = 0, reaper.CountTracks(0) - 1 do
  local tr = reaper.GetTrack(0, t)
  for i = 0, reaper.TrackFX_GetCount(tr) - 1 do
    local _, n = reaper.TrackFX_GetFXName(tr, i, "")
    if not pan_tr and n:lower():find(NOME_PANNELLO, 1, true) then pan_tr, pan_fx = tr, i end
  end
end
if not pan_tr then avviso("Manca il pannello \"Regola 1\" (JSFX regola1_pannello).") return end

local f = io.open(PYTHON, "r")
if not f then avviso("Non trovo Python in:\n" .. PYTHON) return end
f:close()
f = io.open(SCRIPT_PY, "r")
if not f then avviso("Non trovo somiglianza.py in:\n" .. SCRIPT_PY) return end
f:close()

local sr = math.floor(reaper.GetSetProjectInfo(0, "PROJECT_SRATE", 0, false))
if sr <= 0 then
  local _, s = reaper.GetAudioDeviceInfo("SRATE", "")
  sr = math.floor(tonumber(s) or 48000)
end

-- 2. esportazione (media di tutti i canali della traccia, float32)
local cartella = reaper.GetProjectPath("") .. "/regola1_analisi"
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

local wav_a, wav_b = cartella .. "/portante.wav", cartella .. "/seguace.wav"
local csv = cartella .. "/somiglianza.csv"
local pk_a, pk_b = esporta(tr_a, wav_a), esporta(tr_b, wav_b)
if not (pk_a and pk_b) then avviso("Non riesco a scrivere i file in:\n" .. cartella) return end
if pk_a == 0 or pk_b == 0 then avviso("Una delle due tracce e' silenziosa nella selezione.") return end
os.remove(csv)

-- 3. Python
local cmd = string.format('"%s" "%s" "%s" "%s" "%s" --t0 %.6f', PYTHON, SCRIPT_PY, wav_a, wav_b, csv, t0)
local esito = reaper.ExecProcess(cmd, 120000) or "nessuna risposta"
local codice, testo = esito:match("^(%-?%d+)\n?(.*)$")
if codice ~= "0" then
  reaper.ShowConsoleMsg("Regola 1 - Somiglianza: errore di Python\n" .. cmd .. "\n" .. esito .. "\n\n")
  avviso("Python si e' fermato con un errore: il messaggio e' nella console di Reaper.") return
end

-- 4. lettura del CSV e scrittura della curva
local T, V, K = {}, {}, {}
local fh = io.open(csv, "r")
if not fh then avviso("Python non ha scritto:\n" .. csv) return end
for riga in fh:lines() do
  local t, c, k = riga:match("^([%d%.%-]+),([%d%.%-]+),([%d%.%-]+),")
  if t then T[#T + 1], V[#V + 1], K[#K + 1] = tonumber(t), tonumber(c), tonumber(k) end
end
fh:close()
if #T < 2 then avviso("Il file della somiglianza e' vuoto.") return end

-- diradamento (Ramer-Douglas-Peucker): tiene i punti che servono a restare entro TOLL
local function dirada(S)
  local tieni, pila = { [1] = true, [#T] = true }, { { 1, #T } }
  while #pila > 0 do
    local a, b = table.unpack(table.remove(pila))
    if b - a > 1 then
      local peggio, ip = 0, nil
      for i = a + 1, b - 1 do
        local u = (T[i] - T[a]) / (T[b] - T[a])
        local e = math.abs(S[i] - (S[a] + (S[b] - S[a]) * u))
        if e > peggio then peggio, ip = e, i end
      end
      if ip and peggio > TOLL then
        tieni[ip] = true
        pila[#pila + 1] = { a, ip }
        pila[#pila + 1] = { ip, b }
      end
    end
  end
  return tieni
end

local function scrivi(param, S)
  local env = reaper.GetFXEnvelope(pan_tr, pan_fx, param, true)
  if not env then return nil end
  local tieni = dirada(S)
  reaper.DeleteEnvelopePointRange(env, t0 - 1e-4, t1 + 1e-4)
  local n = 0
  for i = 1, #T do
    if tieni[i] and T[i] >= t0 - 1e-4 and T[i] <= t1 + 1e-4 then
      reaper.InsertEnvelopePoint(env, T[i], math.max(0, math.min(1, S[i])), 0, 0, false, true)
      n = n + 1
    end
  end
  reaper.Envelope_SortPoints(env)
  return n
end

-- il cursore Sincronia esiste solo nel pannello versione 2: lo si riconosce dal nome
local _, nome_sinc = reaper.TrackFX_GetParamName(pan_tr, pan_fx, P_SINCRONIA, "")
local pannello_v2 = (nome_sinc or ""):lower():find("sincronia", 1, true) ~= nil

reaper.Undo_BeginBlock()
local n_col = scrivi(P_COLORE, V)
local n_sin = pannello_v2 and scrivi(P_SINCRONIA, K) or nil
reaper.Undo_EndBlock("Regola 1: colore e sincronia dall'audio", -1)
reaper.UpdateArrange()
if not n_col then avviso("Non riesco a creare la curva del colore.") return end

local _, na = reaper.GetTrackName(tr_a)
local _, nb = reaper.GetTrackName(tr_b)
reaper.ShowConsoleMsg(string.format(
  "Regola 1 - Colore e sincronia da %.2f a %.2f s.\nPortante: '%s'. Seguace: '%s'.\n%s"
  .. "Curva Colore in comune: %d punti. Curva Sincronia: %s.\nFile in %s\nOra lancia regola1_applica.lua.\n\n",
  t0, t1, na, nb, testo, n_col,
  n_sin and (n_sin .. " punti") or "NON scritta: il pannello e' la versione vecchia, ricaricalo (Edit..., Cmd+S)",
  cartella))
