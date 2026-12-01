-- Regola 1 (somiglianza -> distanza), pipeline A "portante e seguace", passo 1. 16 novembre 2026.
--
-- Che cosa fa, dentro la selezione temporale:
--   1. legge dal pannello "Regola 1" le curve Apertura, Colore in comune, Sincronia, Correzione, Distanza massima
--      (se un cursore non ha automazione usa il suo valore attuale);
--   2. legge l'automazione X/Y/Z della sorgente PORTANTE nell'ICST AmbiEncoder_64;
--   3. calcola l'affinita'  s = colore^sensibilita' * (1 - peso * (1 - sincronia))  e la distanza:
--      accordo (w >= 0)  w * (1 - s) * D ;  contraddizione (w < 0)  |w| * s * D ;
--      distanza finale = regola + correzione, levigata dall'inerzia;
--   4. sposta la sorgente SEGUACE di quell'angolo rispetto alla portante (a destra, a sinistra o in alto)
--      e ne scrive l'automazione X/Y/Z; scrive anche la curva "Distanza proposta" sul pannello;
--   5. salva regola1_ultima_applicazione.csv nella cartella del progetto.
--
-- Uso: pannello "Regola 1" su una traccia qualsiasi; selezione temporale; lancia questo script.
-- Le correzioni a orecchio si fanno sulla curva Correzione del pannello, non sulle curve X/Y/Z
-- della seguace: quelle vengono riscritte a ogni lancio.
--
-- Convenzioni verificate (cerchio_prova.lua, 12 ottobre): valori 0..1 con 0,5 al centro;
-- +X destra, +Y davanti, +Z alto; azimut orario da davanti. I parametri X/Y/Z si cercano per nome
-- ("X 1", "Y 1"...), perche' il loro ordine cambia fra le versioni dell'encoder.
-- Vale con Distance Scaler = 1 (predefinito), non con "Infinite".

local NOME_ENCODER  = "ambiencoder"
local NOME_PANNELLO = "regola 1"
local PUNTI_AL_S    = 20      -- passo di calcolo
local TOLLERANZA    = 0.004   -- diradamento dei punti (unita' del parametro, 0..1): circa mezzo grado
local TOLL_GRADI    = 0.5     -- diradamento della curva "Distanza proposta"
local TITOLO        = "Regola 1 - Applica"

-- cursori del pannello (indici da 0)
local P = { apertura = 0, somiglianza = 1, correzione = 2, dmax = 3, lato = 4, inerzia = 5,
            proposta = 6, portante = 7, seguace = 8, sincronia = 9, peso = 10, sensib = 11 }

local atan2 = math.atan2 or math.atan
local function clamp(v, a, b) return math.max(a, math.min(b, v)) end
local function avviso(s) reaper.MB(s, TITOLO, 0) end

-- Cerca un effetto per nome: prima sulla traccia selezionata, poi su tutte.
local function trova_fx(pezzo)
  local function cerca(tr)
    for i = 0, reaper.TrackFX_GetCount(tr) - 1 do
      local _, n = reaper.TrackFX_GetFXName(tr, i, "")
      if n:lower():find(pezzo, 1, true) then return i end
    end
  end
  local sel = reaper.GetSelectedTrack(0, 0)
  if sel then
    local i = cerca(sel)
    if i then return sel, i end
  end
  for t = 0, reaper.CountTracks(0) - 1 do
    local tr = reaper.GetTrack(0, t)
    local i = cerca(tr)
    if i then return tr, i end
  end
end

-- Restituisce una funzione t -> valore: dall'automazione se esiste, altrimenti il valore fisso.
local function lettore(tr, fx, p)
  local env = reaper.GetFXEnvelope(tr, fx, p, false)
  if env and reaper.CountEnvelopePoints(env) > 0 then
    return function(t)
      local _, v = reaper.Envelope_Evaluate(env, t, 0, 0)
      return v
    end, true
  end
  local v = reaper.TrackFX_GetParam(tr, fx, p)
  return function() return v end, false
end

-- Diradamento (Ramer-Douglas-Peucker nel tempo): tiene solo i punti che servono
-- perche' l'interpolazione lineare resti entro la tolleranza su tutte le serie.
local function dirada(T, serie, tol)
  local n = #T
  local tieni = { [1] = true, [n] = true }
  local pila = { { 1, n } }
  while #pila > 0 do
    local seg = table.remove(pila)
    local a, b = seg[1], seg[2]
    if b - a > 1 then
      local peggio, ip = 0, nil
      for i = a + 1, b - 1 do
        local u = (T[i] - T[a]) / (T[b] - T[a])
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

---------------------------------------------------------------------------------------------------
-- 1. effetti e selezione
-- Encoder: fra TUTTI gli effetti "AmbiEncoder" del progetto si prende quello con piu' parametri,
-- cioe' il Multi-AmbiEncoder_64. Non si guarda la traccia selezionata: il 16 novembre una traccia
-- sorgente conteneva un altro encoder ICST (parametri X 1..X 9, Y 1.., Z 1..) e lo script scriveva li'.
local enc_tr, enc_fx, enc_np, enc_nome, n_enc = nil, nil, -1, "", 0
for t = 0, reaper.CountTracks(0) - 1 do
  local tr = reaper.GetTrack(0, t)
  for i = 0, reaper.TrackFX_GetCount(tr) - 1 do
    local _, n = reaper.TrackFX_GetFXName(tr, i, "")
    if n:lower():find(NOME_ENCODER, 1, true) then
      n_enc = n_enc + 1
      local np = reaper.TrackFX_GetNumParams(tr, i)
      if np > enc_np then
        local _, nt = reaper.GetTrackName(tr)
        enc_tr, enc_fx, enc_np, enc_nome = tr, i, np, nt .. " / " .. n
      end
    end
  end
end
if not enc_tr then avviso("Nessuna traccia con l'AmbiEncoder nel progetto.") return end
local pan_tr, pan_fx = trova_fx(NOME_PANNELLO)
if not pan_tr then avviso("Manca il pannello \"Regola 1\" (JSFX regola1_pannello).") return end

local t0, t1 = reaper.GetSet_LoopTimeRange(false, false, 0, 0, false)
if t1 - t0 < 0.2 then avviso("Crea una selezione temporale.") return end

local function fisso(p) local v = reaper.TrackFX_GetParam(pan_tr, pan_fx, p) return v end
local s_port = math.floor(fisso(P.portante) + 0.5)
local s_seg  = math.floor(fisso(P.seguace) + 0.5)
local lato   = math.floor(fisso(P.lato) + 0.5)
local inerzia = fisso(P.inerzia)
if s_port == s_seg then avviso("Portante e seguace sono la stessa sorgente.") return end

-- 2. parametri dell'encoder, cercati per NOME ("X 1", "Y 1", "Z 1"...) e non per posizione:
--    l'ordine dei parametri cambia fra le versioni dell'encoder (16 novembre: la formula
--    10 + (s-1)*5 non vale per la versione installata).
local NOMI = { "x", "y", "z" }
local mappa, elenco = {}, {}
for p = 0, reaper.TrackFX_GetNumParams(enc_tr, enc_fx) - 1 do
  local _, nome = reaper.TrackFX_GetParamName(enc_tr, enc_fx, p, "")
  if p < 30 then elenco[#elenco + 1] = string.format("%3d  %s", p, nome) end
  local a, num = nome:lower():match("^%s*([xyz])%s*(%d+)%s*$")
  if a then
    local chiave = a .. tonumber(num)
    if mappa[chiave] == nil then mappa[chiave] = p end
  end
end
local function diagnosi(quale, s)
  reaper.ShowConsoleMsg("Regola 1: non trovo X/Y/Z della " .. quale .. " (sorgente " .. tostring(s) .. ").\n"
    .. "Primi parametri dell'encoder:\n" .. table.concat(elenco, "\n") .. "\n\n")
  avviso("Non trovo i parametri X/Y/Z della " .. quale .. " (sorgente " .. tostring(s) .. ").\n"
    .. "Nella console di Reaper c'e' l'elenco dei parametri dell'encoder: incollalo a Claude.")
end
local p_port, p_seg = {}, {}
for asse = 1, 3 do
  p_port[asse] = mappa[NOMI[asse] .. s_port]
  p_seg[asse]  = mappa[NOMI[asse] .. s_seg]
end
if not (p_port[1] and p_port[2] and p_port[3]) then diagnosi("portante", s_port) return end
if not (p_seg[1] and p_seg[2] and p_seg[3]) then diagnosi("seguace", s_seg) return end

-- 3. lettori delle curve
local f_w, a_w = lettore(pan_tr, pan_fx, P.apertura)
local f_s, a_s = lettore(pan_tr, pan_fx, P.somiglianza)     -- colore in comune
-- Sincronia, peso e sensibilita' esistono solo nel pannello versione 2 (riconosciuto dal nome del cursore).
local _, nome_sinc = reaper.TrackFX_GetParamName(pan_tr, pan_fx, P.sincronia, "")
local pannello_v2 = (nome_sinc or ""):lower():find("sincronia", 1, true) ~= nil
local f_k, a_k = function() return 1 end, false
local f_p, f_e = function() return 0 end, function() return 1 end
if pannello_v2 then
  f_k, a_k = lettore(pan_tr, pan_fx, P.sincronia)
  f_p = lettore(pan_tr, pan_fx, P.peso)
  f_e = lettore(pan_tr, pan_fx, P.sensib)
end
local f_c, a_c = lettore(pan_tr, pan_fx, P.correzione)
local f_D, a_D = lettore(pan_tr, pan_fx, P.dmax)
local f_x, a_x = lettore(enc_tr, enc_fx, p_port[1])
local f_y, a_y = lettore(enc_tr, enc_fx, p_port[2])
local f_z, a_z = lettore(enc_tr, enc_fx, p_port[3])

-- 4. calcolo
local n  = math.max(2, math.floor((t1 - t0) * PUNTI_AL_S + 0.5))
local dt = (t1 - t0) / n
local T, BX, BY, BZ, PROP = {}, {}, {}, {}, {}
local righe = { "tempo_s,apertura,colore,sincronia,affinita,regola_gradi,correzione_gradi,distanza_gradi,"
                .. "az_portante,el_portante,az_seguace,el_seguace" }
local dist, d_min, d_max, al_centro = nil, math.huge, -math.huge, 0
local af_min, af_max = math.huge, -math.huge

for k = 0, n do
  local t = t0 + dt * k
  local w = clamp(f_w(t), -1, 1)
  -- affinita' = colore in comune (con la sua sensibilita') per sincronia pesata:
  -- due suoni sono "affini" se hanno lo stesso colore E si muovono insieme
  local col  = clamp(f_s(t), 0, 1)
  local sinc = clamp(f_k(t), 0, 1)
  local s = clamp((col ^ clamp(f_e(t), 0.25, 4)) * (1 - clamp(f_p(t), 0, 1) * (1 - sinc)), 0, 1)
  af_min, af_max = math.min(af_min, s), math.max(af_max, s)
  local c = f_c(t)
  local D = clamp(f_D(t), 0, 180)

  local regola = (w >= 0) and (w * (1 - s) * D) or (-w * s * D)
  local bersaglio = clamp(regola + c, 0, 180)
  if dist == nil or inerzia <= 0 then
    dist = bersaglio
  else
    dist = dist + (bersaglio - dist) * (1 - math.exp(-dt / inerzia))
  end
  d_min, d_max = math.min(d_min, dist), math.max(d_max, dist)

  -- portante: da 0..1 a coordinate della scena (-1..1), poi azimut, elevazione, raggio
  local x, y, z = 2 * f_x(t) - 1, 2 * f_y(t) - 1, 2 * f_z(t) - 1
  local r  = math.sqrt(x * x + y * y + z * z)
  local az = atan2(x, y)                              -- 0 = davanti, cresce verso destra
  local el = atan2(z, math.sqrt(x * x + y * y))
  local az2, el2 = az, el
  local d = math.rad(dist)
  if r < 1e-4 then
    al_centro = al_centro + 1                         -- portante al centro: direzione non definita
  elseif lato == 0 then az2 = az + d
  elseif lato == 1 then az2 = az - d
  else
    el2 = el + d
    if el2 > math.pi / 2 then el2 = math.pi - el2; az2 = az + math.pi end   -- oltre lo zenit scende dall'altra parte
  end
  local bx = r * math.cos(el2) * math.sin(az2)
  local by = r * math.cos(el2) * math.cos(az2)
  local bz = r * math.sin(el2)

  local i = k + 1
  T[i]  = t
  BX[i] = clamp((bx + 1) / 2, 0, 1)
  BY[i] = clamp((by + 1) / 2, 0, 1)
  BZ[i] = clamp((bz + 1) / 2, 0, 1)
  PROP[i] = clamp(regola, 0, 180)
  righe[#righe + 1] = string.format("%.3f,%.4f,%.4f,%.4f,%.4f,%.2f,%.2f,%.2f,%.2f,%.2f,%.2f,%.2f",
    t, w, col, sinc, s, regola, c, dist, math.deg(az), math.deg(el), math.deg(az2), math.deg(el2))
end

-- 5. scrittura
local function scrivi(tr, fx, p, V, idx)
  local env = reaper.GetFXEnvelope(tr, fx, p, true)
  if not env then return false end
  reaper.DeleteEnvelopePointRange(env, t0 - 1e-4, t1 + 1e-4)
  for _, i in ipairs(idx) do reaper.InsertEnvelopePoint(env, T[i], V[i], 0, 0, false, true) end
  reaper.Envelope_SortPoints(env)
  return true
end

local idx_pos  = dirada(T, { BX, BY, BZ }, TOLLERANZA)
local idx_prop = dirada(T, { PROP }, TOLL_GRADI)

reaper.Undo_BeginBlock()
reaper.PreventUIRefresh(1)
local ok = scrivi(enc_tr, enc_fx, p_seg[1], BX, idx_pos)
ok = scrivi(enc_tr, enc_fx, p_seg[2], BY, idx_pos) and ok
ok = scrivi(enc_tr, enc_fx, p_seg[3], BZ, idx_pos) and ok
scrivi(pan_tr, pan_fx, P.proposta, PROP, idx_prop)
reaper.PreventUIRefresh(-1)
reaper.Undo_EndBlock("Regola 1: applica (seguace " .. s_seg .. " dalla portante " .. s_port .. ")", -1)
reaper.UpdateArrange()

-- 6. registro su file e riassunto
local percorso = reaper.GetProjectPath("") .. "/regola1_ultima_applicazione.csv"
local f = io.open(percorso, "w")
if f then f:write(table.concat(righe, "\n") .. "\n") f:close() end

local function sn(b) return b and "automazione" or "valore fisso" end
local LATI = { [0] = "destra", [1] = "sinistra", [2] = "alto" }
local msg = {
  string.format("Regola 1 applicata da %.2f a %.2f s.", t0, t1),
  string.format("Encoder usato: %s (%d parametri; encoder ICST nel progetto: %d).", enc_nome, enc_np, n_enc),
  string.format("Portante: sorgente %d, parametri %d/%d/%d (X %s, Y %s, Z %s).", s_port,
    p_port[1], p_port[2], p_port[3], sn(a_x), sn(a_y), sn(a_z)),
  string.format("Seguace: sorgente %d, parametri %d/%d/%d, verso %s, %d punti scritti (calcolati %d).", s_seg,
    p_seg[1], p_seg[2], p_seg[3], LATI[lato] or "?", #idx_pos, n + 1),
  string.format("Apertura: %s. Colore: %s. Sincronia: %s. Correzione: %s. Distanza massima: %s.",
    sn(a_w), sn(a_s), pannello_v2 and sn(a_k) or "assente", sn(a_c), sn(a_D)),
  string.format("Affinita' (colore e sincronia insieme): da %.2f a %.2f. Peso della sincronia %.2f, sensibilita' %.2f.",
    af_min, af_max, f_p(t0), f_e(t0)),
  string.format("Distanza fra i due suoni: da %.1f a %.1f gradi. Inerzia %.2f s.", d_min, d_max, inerzia),
}
if not pannello_v2 then
  msg[#msg + 1] = "Nota: il pannello e' la versione vecchia (senza Sincronia). Ricaricalo: apri il pannello, "
    .. "Edit..., poi Cmd+S; oppure chiudi e riapri il progetto."
end
if d_max < 0.5 then
  msg[#msg + 1] = string.format("Nota: la distanza resta a zero, quindi la seguace e' scritta sopra la portante. "
    .. "Apertura %s = %.2f: con apertura 0 la regola e' spenta. Metti l'apertura a +1 (accordo) o -1 (contraddizione).",
    a_w and "(curva)" or "(valore fisso)", f_w(t0))
end
if al_centro > 0 then msg[#msg + 1] = "Attenzione: la portante passa dal centro in " .. al_centro .. " punti; li' la seguace coincide con lei." end
if not ok then msg[#msg + 1] = "ATTENZIONE: non sono riuscito a creare tutte le curve della seguace." end
if f then msg[#msg + 1] = "Registro: " .. percorso else msg[#msg + 1] = "Registro non scritto (" .. percorso .. ")." end
reaper.ShowConsoleMsg(table.concat(msg, "\n") .. "\n\n")
