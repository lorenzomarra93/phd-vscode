-- Variable link v2.1: rule 1, model (c). One button. 8 December 2026 (v2: 24 November).
--
-- Each sound has a place (panel: azimuth, distance, height; automatable, so a place can move).
-- Spectral similarity decides how far the two sounds leave their places to meet:
-- at their places = many, one shared point = one. Negative Link = contradiction.
-- New in v2.1 (from the 8 Dec test, ICST_Zurich.md 125-126):
--   - window One/Many on the similarity instead of the Sensitivity around the mean of the selection;
--   - the link follows the rule looking only at the past, with a time to join and a time to split
--     (v2 smoothed 1 s centred: space moved about 0.7 s before the sound changed);
--   - places with distance and height: the first run copies them from the encoder, so the rule no
--     longer throws the sounds to the edge (v2 always wrote radius 1 on the horizontal plane);
--   - warning when the two signals are identical (apart they would give one phantom image).
--
-- Use: panel "Variable link v2" (legame_v2_pannello.jsfx) on any track;
--      time selection; select the TWO tracks of the sounds (the upper one is sound A);
--      run this script.
-- What it does, inside the selection:
--   1. exports the audio of the two tracks (the items, before effects) to two mono WAV files;
--   2. runs pipeline/differenza_spettro.py --liscio 0 (frame by frame, same profiles as the 18 Nov panel);
--   3. writes the two differences as hidden curves of the panel;
--   4. for each instant: s = 1 - difference; g = clamp((s - Many)/(One - Many), 0, 1);
--      Lr = Link * g (agreement) or |Link| * (1 - g) (contradiction);
--      L follows Lr with Time to join (L grows) or Time to split (L falls), causal;
--      centre = midpoint of the places, D = angle between them;
--      separation = (1 - L) * D (Movement and position; distance and height go to their mean)
--      separation = (1 - L) * D + L * D0 (Movement only);
--   5. writes X/Y/Z of sources SOURCE_A and SOURCE_B of the ICST encoder and the hidden curves;
--   6. saves legame_v2_last_run.csv next to the project.
-- X/Y/Z are rewritten at every run.
-- Convention: azimuth 0 = front, positive to the right (+X right, +Y front, +Z up).

local PYTHON       = "/Users/lorenzomarra/Desktop/PHD - VScode/ADM RESEARCH/.venv/bin/python"
local PANEL_NAME   = "variable link v2"
local ENCODER_NAME = "ambiencoder"
local SOURCE_A     = 1       -- encoder source for the upper track
local SOURCE_B     = 2
local VERSION      = "2026-12-08-v2.1b"
local POINTS_PER_S = 20
local TOL_POS      = 0.004   -- thinning of the X/Y curves (0..1 units, about half a degree)
local TOL_DIFF     = 0.01
local TOL_LINK     = 0.01
local TOL_DEG      = 0.5
local MIN_DIST     = 0.05    -- below this distance from the centre a place has no direction
local BLOCK        = 4096
local TITLE        = "Variable link v2.1"
local P = { link = 0, measure = 1, share = 2, sensitivity = 3, path_a = 4, path_b = 5,
            d_overlap = 6, d_shift = 7, link_applied = 8, az_a = 9, az_b = 10,
            many = 11, one = 12, t_join = 13, t_split = 14, dist_a = 15, dist_b = 16,
            height_a = 17, height_b = 18, taken = 19 }

local function alert(s) reaper.MB(s, TITLE, 0) end
local function clamp(v, a, b) return math.max(a, math.min(b, v)) end
local function wrap(g) return (g + 180) % 360 - 180 end        -- into [-180, 180)
local here = debug.getinfo(1, "S").source:match("^@(.*[/\\])") or ""
local SCRIPT_PY = here .. "../pipeline/differenza_spettro.py"

-- 1. checks --------------------------------------------------------------------------------------
if reaper.CountSelectedTracks(0) ~= 2 then
  alert("Select the two tracks of the sounds (the upper one is sound A, source " .. SOURCE_A .. ").") return
end
local tr_a, tr_b = reaper.GetSelectedTrack(0, 0), reaper.GetSelectedTrack(0, 1)
local t0, t1 = reaper.GetSet_LoopTimeRange(false, false, 0, 0, false)
if t1 - t0 < 0.5 then alert("Make a time selection of at least half a second.") return end

local pan_tr, pan_fx
local enc_tr, enc_fx, enc_np, enc_name = nil, nil, -1, ""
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
        enc_tr, enc_fx, enc_np, enc_name = tr, i, np, nt .. " / " .. n
      end
    end
  end
end
if not pan_tr then alert("The \"Variable link v2\" panel is missing (JSFX legame_v2_pannello).") return end
if not enc_tr then alert("No AmbiEncoder in the project.") return end

-- X/Y/Z parameters looked up by name ("X 1", "Y 1"...), never by position
local map, listing = {}, {}
for p = 0, reaper.TrackFX_GetNumParams(enc_tr, enc_fx) - 1 do
  local _, name = reaper.TrackFX_GetParamName(enc_tr, enc_fx, p, "")
  if p < 30 then listing[#listing + 1] = string.format("%3d  %s", p, name) end
  local axis, num = name:lower():match("^%s*([xyz])%s*(%d+)%s*$")
  if axis and map[axis .. tonumber(num)] == nil then map[axis .. tonumber(num)] = p end
end
local pa = { map["x" .. SOURCE_A], map["y" .. SOURCE_A], map["z" .. SOURCE_A] }
local pb = { map["x" .. SOURCE_B], map["y" .. SOURCE_B], map["z" .. SOURCE_B] }
if not (pa[1] and pa[2] and pa[3] and pb[1] and pb[2] and pb[3]) then
  reaper.ShowConsoleMsg("Variable link v2: cannot find X/Y/Z of sources " .. SOURCE_A .. " and " .. SOURCE_B
    .. ".\nFirst encoder parameters:\n" .. table.concat(listing, "\n") .. "\n\n")
  alert("Cannot find the X/Y/Z source parameters in the encoder: the list is in the console.") return
end

-- places: the first run copies them from the encoder (only sources without X/Y/Z curves:
-- curves are probably written by an earlier run and would bring back the old result)
local function has_curve(tr, fx, p)
  local env = reaper.GetFXEnvelope(tr, fx, p, false)
  return env ~= nil and reaper.CountEnvelopePoints(env) > 0
end
if reaper.TrackFX_GetNumParams(pan_tr, pan_fx) < 20 then
  alert("The panel is still version 2: remove it and add it again (FX browser, F5) to get v2.1.") return
end
local place_note
if reaper.TrackFX_GetParam(pan_tr, pan_fx, P.taken) < 0.5 then
  local function encoder_curves(pp) return has_curve(enc_tr, enc_fx, pp[1]) or has_curve(enc_tr, enc_fx, pp[2]) or has_curve(enc_tr, enc_fx, pp[3]) end
  if encoder_curves(pa) or encoder_curves(pb) then
    place_note = "Places NOT taken from the encoder: sources " .. SOURCE_A .. " and " .. SOURCE_B
      .. " already have X/Y/Z curves (probably from an earlier run). Places used: the panel values. "
      .. "To take them from the encoder: delete those X/Y/Z lanes, put the sources where you want them, run again."
  else
    -- a source at the centre has no direction: it is not taken as a place (8 Dec, v2.1b)
    local got, n_taken = {}, 0
    for k, pp in ipairs({ pa, pb }) do
      local x = 2 * reaper.TrackFX_GetParam(enc_tr, enc_fx, pp[1]) - 1
      local y = 2 * reaper.TrackFX_GetParam(enc_tr, enc_fx, pp[2]) - 1
      local z = 2 * reaper.TrackFX_GetParam(enc_tr, enc_fx, pp[3]) - 1
      local az, r = math.deg(math.atan(x, y)), math.sqrt(x * x + y * y)
      local nm = (k == 1) and "A" or "B"
      if r < MIN_DIST then
        got[k] = string.format("%s is at the centre of the encoder (distance %.2f): not taken, panel values kept", nm, r)
      else
        local q = (k == 1) and { P.path_a, P.dist_a, P.height_a } or { P.path_b, P.dist_b, P.height_b }
        if not has_curve(pan_tr, pan_fx, q[1]) then reaper.TrackFX_SetParam(pan_tr, pan_fx, q[1], az) end
        reaper.TrackFX_SetParam(pan_tr, pan_fx, q[2], clamp(r, 0, 1))
        reaper.TrackFX_SetParam(pan_tr, pan_fx, q[3], clamp(z, -1, 1))
        got[k] = string.format("%s azimuth %.0f, distance %.2f, height %.2f", nm, az, r, z)
        n_taken = n_taken + 1
      end
    end
    if n_taken > 0 then reaper.TrackFX_SetParam(pan_tr, pan_fx, P.taken, 1) end
    place_note = (n_taken > 0 and "Places taken from the encoder (and now stored in the panel): " or "Places NOT taken from the encoder: ")
      .. got[1] .. "; " .. got[2] .. "."
  end
end

for _, file in ipairs({ PYTHON, SCRIPT_PY }) do
  local f = io.open(file, "r")
  if not f then alert("Cannot find:\n" .. file) return end
  f:close()
end

local sr = math.floor(reaper.GetSetProjectInfo(0, "PROJECT_SRATE", 0, false))
if sr <= 0 then
  local _, s = reaper.GetAudioDeviceInfo("SRATE", "")
  sr = math.floor(tonumber(s) or 48000)
end

-- 2. export and analysis -------------------------------------------------------------------------
local folder = reaper.GetProjectPath("") .. "/legame_v2_analysis"
reaper.RecursiveCreateDirectory(folder, 0)

local function export(tr, path)
  local nch = math.max(1, math.floor(reaper.GetMediaTrackInfo_Value(tr, "I_NCHAN")))
  local acc = reaper.CreateTrackAudioAccessor(tr)
  local total = math.floor((t1 - t0) * sr + 0.5)
  local chunks, done, peak = {}, 0, 0
  while done < total do
    local n = math.min(BLOCK, total - done)
    local buf = reaper.new_array(n * nch)
    reaper.GetAudioAccessorSamples(acc, sr, nch, t0 + done / sr, n, buf)
    local v = buf.table(1, n * nch)
    local mono = {}
    for k = 1, n do
      local x = 0
      for c = 1, nch do x = x + (v[(k - 1) * nch + c] or 0) end
      x = x / nch
      mono[k] = x
      if math.abs(x) > peak then peak = math.abs(x) end
    end
    chunks[#chunks + 1] = string.pack("<" .. string.rep("f", n), table.unpack(mono))
    done = done + n
  end
  reaper.DestroyAudioAccessor(acc)
  local fh = io.open(path, "wb")
  if not fh then return nil end
  local bytes = total * 4
  fh:write("RIFF", string.pack("<I4", 36 + bytes), "WAVE",
           "fmt ", string.pack("<I4I2I2I4I4I2I2", 16, 3, 1, sr, sr * 4, 4, 32),
           "data", string.pack("<I4", bytes))
  for _, b in ipairs(chunks) do fh:write(b) end
  fh:close()
  return peak
end

local wav_a, wav_b, csv = folder .. "/sound_A.wav", folder .. "/sound_B.wav", folder .. "/difference.csv"
local pk_a, pk_b = export(tr_a, wav_a), export(tr_b, wav_b)
if not (pk_a and pk_b) then alert("Cannot write the files in:\n" .. folder) return end
if pk_a == 0 or pk_b == 0 then alert("One of the two tracks is silent in the selection.") return end
os.remove(csv)

local cmd = string.format('"%s" "%s" "%s" "%s" "%s" --t0 %.6f --liscio 0', PYTHON, SCRIPT_PY, wav_a, wav_b, csv, t0)
local result = reaper.ExecProcess(cmd, 120000) or "no answer"
local code = result:match("^(%-?%d+)")
if code ~= "0" then
  reaper.ShowConsoleMsg("Variable link v2: Python error\n" .. cmd .. "\n" .. result .. "\n\n")
  alert("Python stopped with an error: the message is in the REAPER console.") return
end

local identical_s = tonumber(result:match("identici_s ([%d%.]+)") or "0") or 0
local T, DO, DS = {}, {}, {}
local fh = io.open(csv, "r")
if not fh then alert("Python did not write:\n" .. csv) return end
local constants = ""
for line in fh:lines() do
  if line:sub(1, 1) == "#" then
    constants = line:sub(3)
  else
    local t, a, b = line:match("^([%d%.%-]+),([%d%.%-]+),([%d%.%-]+),")
    if t then T[#T + 1], DO[#DO + 1], DS[#DS + 1] = tonumber(t), tonumber(a), tonumber(b) end
  end
end
fh:close()
if #T < 2 then alert("The analysis file is empty.") return end

-- 3. shared functions ----------------------------------------------------------------------------
local function thin(TT, series, tol)
  local n = #TT
  local keep, stack = { [1] = true, [n] = true }, { { 1, n } }
  while #stack > 0 do
    local seg = table.remove(stack)
    local a, b = seg[1], seg[2]
    if b - a > 1 then
      local worst, ip = 0, nil
      for i = a + 1, b - 1 do
        local u = (TT[i] - TT[a]) / (TT[b] - TT[a])
        for _, S in ipairs(series) do
          local e = math.abs(S[i] - (S[a] + (S[b] - S[a]) * u))
          if e > worst then worst, ip = e, i end
        end
      end
      if ip and worst > tol then
        keep[ip] = true
        stack[#stack + 1] = { a, ip }
        stack[#stack + 1] = { ip, b }
      end
    end
  end
  local idx = {}
  for i = 1, n do if keep[i] then idx[#idx + 1] = i end end
  return idx
end

local function write(tr, fx, p, TT, V, idx)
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

local function reader(p)
  local env = reaper.GetFXEnvelope(pan_tr, pan_fx, p, false)
  if env and reaper.CountEnvelopePoints(env) > 0 then
    return function(t) local _, v = reaper.Envelope_Evaluate(env, t, 0, 0) return v end, true
  end
  local v = reaper.TrackFX_GetParam(pan_tr, pan_fx, p)
  return function() return v end, false
end

-- linear interpolation in the analysis CSV (more faithful than the thinned curve)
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

-- continuous angle: picks the turn closest to the previous value (a path crossing from
-- +180 to -180 behind the listener stays continuous)
local function unwrap(g, prev)
  if prev == nil then return g end
  return g + 360 * math.floor((prev - g) / 360 + 0.5)
end

-- 4. computation ---------------------------------------------------------------------------------
local f_W, a_W = reader(P.link)
local f_M, a_M = reader(P.measure)
local f_Q, a_Q = reader(P.share)
local f_A, a_A = reader(P.path_a)
local f_B, a_B = reader(P.path_b)
local f_lo, a_lo = reader(P.many)
local f_hi, a_hi = reader(P.one)
local f_tj, a_tj = reader(P.t_join)
local f_ts, a_ts = reader(P.t_split)
local f_rA, a_rA = reader(P.dist_a)
local f_rB, a_rB = reader(P.dist_b)
local f_hA, a_hA = reader(P.height_a)
local f_hB, a_hB = reader(P.height_b)
local places_move = a_A or a_B or a_rA or a_rB or a_hA or a_hB

-- both places at the centre: the sounds cannot separate (the 8 Dec run wrote distance 0 everywhere)
if not a_rA and not a_rB and f_rA(t0) < MIN_DIST and f_rB(t0) < MIN_DIST then
  local r = reaper.MB(string.format("Both places are at the centre (distance A %.2f, B %.2f): the two sounds would always "
    .. "be in the same point and the encoder curves would stay still.\n\n"
    .. "Yes = set both distances to 1 (edge) and continue.\nNo = continue anyway.\nCancel = quit and set the "
    .. "distances in the panel (Place of A/B: distance).", f_rA(t0), f_rB(t0)), TITLE, 3)
  if r == 2 then return end
  if r == 6 then
    reaper.TrackFX_SetParam(pan_tr, pan_fx, P.dist_a, 1)
    reaper.TrackFX_SetParam(pan_tr, pan_fx, P.dist_b, 1)
    f_rA, a_rA = reader(P.dist_a)
    f_rB, a_rB = reader(P.dist_b)
    place_note = (place_note and (place_note .. " ") or "") .. "Distances set to 1 (both places were at the centre)."
  end
end

-- "Movement only" with still places: there is no movement to share, so nothing changes
if not a_Q and f_Q(t0) >= 0.5 and not places_move then
  local r = reaper.MB("'What they share' is set to Movement only, but the places are still: "
    .. "there is no movement to share and the two sounds will stay where they are.\n\n"
    .. "To hear the link choose 'Movement and position' in the panel, or automate the places.\n\n"
    .. "OK = apply anyway. Cancel = quit.", TITLE, 1)
  if r == 2 then return end
end

local n  = math.max(2, math.floor((t1 - t0) * POINTS_PER_S + 0.5))
local dt = (t1 - t0) / n

local function window(s, lo, hi)
  if hi <= lo + 1e-6 then return (s >= lo) and 1 or 0 end
  return clamp((s - lo) / (hi - lo), 0, 1)
end

local AX, AY, AZ, BX, BY, BZ, LG, ZA, ZB, TS = {}, {}, {}, {}, {}, {}, {}, {}, {}, {}
local rows = { string.format("# version=%s %s many=%.2f one=%.2f t_join=%.2f t_split=%.2f (values at the start)",
    VERSION, constants, f_lo(t0), f_hi(t0), f_tj(t0), f_ts(t0)),
  "time_s,measure,difference,similarity,window,rule_link,link,share,place_A,place_B,place_distance,"
  .. "applied_separation,az_A,az_B,dist_A,dist_B,height_A,height_B" }
local l_min, l_max, s_min, s_max = math.huge, -math.huge, math.huge, -math.huge
local sepP_min, sepP_max, sepA_min, sepA_max = math.huge, -math.huge, math.huge, -math.huge
local rA_min, rA_max, rB_min, rB_max = math.huge, -math.huge, math.huge, -math.huge
local meas_used, share_used = {}, {}
local thA, thB, D, D0, L

for k = 0, n do
  local i, t = k + 1, t0 + dt * k
  TS[i] = t
  local w = clamp(f_W(t), -1, 1)
  local mea = (f_M(t) >= 0.5) and 1 or 0
  local shr = (f_Q(t) >= 0.5) and 1 or 0
  meas_used[mea], share_used[shr] = true, true
  local d = clamp(mea == 0 and interp(DO, t) or interp(DS, t), 0, 1)
  local s = 1 - d
  local g = window(s, clamp(f_lo(t), 0, 1), clamp(f_hi(t), 0, 1))
  local lr = (w >= 0) and (w * g) or (-w * (1 - g))

  -- causal follower with two times
  if L == nil then
    L = lr
  else
    local tau = (lr > L) and math.max(0, f_tj(t)) or math.max(0, f_ts(t))
    local a = (tau <= 1e-6) and 1 or (1 - math.exp(-dt / tau))
    L = L + a * (lr - L)
  end

  -- places, azimuth made continuous; D = signed angle from A to B, continuous in time
  thA = unwrap(clamp(f_A(t), -180, 180), thA)
  thB = unwrap(clamp(f_B(t), -180, 180), thB)
  local Dg = thB - thA
  if D == nil then D = wrap(Dg) else D = unwrap(Dg, D) end
  if D0 == nil then D0 = D end
  local centre = thA + D / 2
  local ref = (shr == 1) and D0 or 0
  local sep = (1 - L) * D + L * ref
  local azA, azB = centre - sep / 2, centre + sep / 2
  local rA, rB = clamp(f_rA(t), 0, 1), clamp(f_rB(t), 0, 1)
  local hA, hB = clamp(f_hA(t), -1, 1), clamp(f_hB(t), -1, 1)
  if shr == 0 then                               -- distance and height meet too
    local rm, hm = (rA + rB) / 2, (hA + hB) / 2
    rA, rB = rA + L * (rm - rA), rB + L * (rm - rB)
    hA, hB = hA + L * (hm - hA), hB + L * (hm - hB)
  end

  local ra, rb = math.rad(azA), math.rad(azB)
  AX[i] = clamp((rA * math.sin(ra) + 1) / 2, 0, 1)
  AY[i] = clamp((rA * math.cos(ra) + 1) / 2, 0, 1)
  AZ[i] = clamp((hA + 1) / 2, 0, 1)
  BX[i] = clamp((rB * math.sin(rb) + 1) / 2, 0, 1)
  BY[i] = clamp((rB * math.cos(rb) + 1) / 2, 0, 1)
  BZ[i] = clamp((hB + 1) / 2, 0, 1)
  LG[i], ZA[i], ZB[i] = L, wrap(azA), wrap(azB)
  l_min, l_max = math.min(l_min, L), math.max(l_max, L)
  s_min, s_max = math.min(s_min, s), math.max(s_max, s)
  sepP_min, sepP_max = math.min(sepP_min, math.abs(D)), math.max(sepP_max, math.abs(D))
  sepA_min, sepA_max = math.min(sepA_min, math.abs(sep)), math.max(sepA_max, math.abs(sep))
  rA_min, rA_max, rB_min, rB_max = math.min(rA_min, rA), math.max(rA_max, rA), math.min(rB_min, rB), math.max(rB_max, rB)
  rows[#rows + 1] = string.format("%.3f,%s,%.4f,%.4f,%.3f,%.3f,%.3f,%s,%.1f,%.1f,%.1f,%.1f,%.1f,%.1f,%.3f,%.3f,%.3f,%.3f", t,
    mea == 0 and "overlap" or "shift", d, s, g, lr, L,
    shr == 0 and "movement_and_position" or "movement_only",
    wrap(thA), wrap(thB), D, sep, wrap(azA), wrap(azB), rA, rB, hA, hB)
end

-- 5. writing -------------------------------------------------------------------------------------
reaper.Undo_BeginBlock()
reaper.PreventUIRefresh(1)
local n_do = write(pan_tr, pan_fx, P.d_overlap, T, DO, thin(T, { DO }, TOL_DIFF))
local n_ds = write(pan_tr, pan_fx, P.d_shift, T, DS, thin(T, { DS }, TOL_DIFF))
local idx = thin(TS, { AX, AY, AZ, BX, BY, BZ }, TOL_POS)
local ok = true
for axis, V in ipairs({ AX, AY, AZ }) do ok = (write(enc_tr, enc_fx, pa[axis], TS, V, idx) ~= nil) and ok end
for axis, V in ipairs({ BX, BY, BZ }) do ok = (write(enc_tr, enc_fx, pb[axis], TS, V, idx) ~= nil) and ok end
write(pan_tr, pan_fx, P.link_applied, TS, LG, thin(TS, { LG }, TOL_LINK))
write(pan_tr, pan_fx, P.az_a, TS, ZA, thin(TS, { ZA }, TOL_DEG))
write(pan_tr, pan_fx, P.az_b, TS, ZB, thin(TS, { ZB }, TOL_DEG))
reaper.PreventUIRefresh(-1)
reaper.Undo_EndBlock("Variable link v2.1: apply", -1)
reaper.UpdateArrange()

local logfile = reaper.GetProjectPath("") .. "/legame_v2_last_run.csv"
local f = io.open(logfile, "w")
if f then f:write(table.concat(rows, "\n") .. "\n") f:close() end

-- 6. summary -------------------------------------------------------------------------------------
local function cv(b) return b and "curve" or "fixed value" end
local _, na = reaper.GetTrackName(tr_a)
local _, nb = reaper.GetTrackName(tr_b)
local meas_txt = (meas_used[0] and meas_used[1]) and "overlap and shift (changes over time)"
  or (meas_used[1] and "shift" or "overlap")
local share_txt = (share_used[0] and share_used[1]) and "changes over time"
  or (share_used[1] and "movement only" or "movement and position")
local msg = {
  string.format("Variable link v2.1 (%s) from %.2f to %.2f s.", VERSION, t0, t1),
  string.format("Sound A: '%s' -> source %d. Sound B: '%s' -> source %d. Encoder: %s.", na, SOURCE_A, nb, SOURCE_B, enc_name),
  string.format("Measure: %s. Spectral similarity: from %.2f to %.2f.", meas_txt, s_min, s_max),
  string.format("Window: Many %.2f, One %.2f (%s). Link (rule): %s, %.2f at the start.",
    f_lo(t0), f_hi(t0), (a_lo or a_hi) and "curves" or "fixed", cv(a_W), f_W(t0)),
  string.format("Times: join %.2f s, split %.2f s (%s). Applied link: from %.2f to %.2f. Shared: %s.",
    f_tj(t0), f_ts(t0), (a_tj or a_ts) and "curves" or "fixed", l_min, l_max, share_txt),
  string.format("Places: A azimuth %.0f, distance %.2f, height %.2f; B azimuth %.0f, distance %.2f, height %.2f (at the start; %s).",
    f_A(t0), f_rA(t0), f_hA(t0), f_B(t0), f_rB(t0), f_hB(t0), places_move and "some places move" or "still"),
  string.format("Angle between places: from %.1f to %.1f degrees. Applied angle: from %.1f to %.1f. Distance A %.2f-%.2f, B %.2f-%.2f. Points written: %d.",
    sepP_min, sepP_max, sepA_min, sepA_max, rA_min, rA_max, rB_min, rB_max, #idx),
  string.format("Hidden panel curves: overlap difference %s points, shift difference %s points.", tostring(n_do), tostring(n_ds)),
}
local _, enc_track_name = reaper.GetTrackName(enc_tr)
local _, pan_track_name = reaper.GetTrackName(pan_tr)
msg[#msg + 1] = string.format("Encoder curves X/Y/Z of sources %d and %d written on track '%s' (%d points each). "
  .. "Panel curves (differences, applied link, applied azimuths) on track '%s'.", SOURCE_A, SOURCE_B, enc_track_name, #idx, pan_track_name)
if place_note then msg[#msg + 1] = place_note end
if identical_s > 0.2 then
  msg[#msg + 1] = string.format("WARNING: the two signals are identical for %.1f s of the selection. Joined they are fine; "
    .. "apart they give one phantom image between the loudspeakers, not two sounds. To test separation use decorrelated versions.", identical_s)
end
if math.abs(f_W(t0)) < 0.005 and not a_W then msg[#msg + 1] = "Note: Link = 0, the rule is off and each sound stays at its place." end
if s_max < f_lo(t0) and f_W(t0) > 0 then msg[#msg + 1] = "Note: the similarity never reaches Many: in agreement the sounds never leave their places. Lower Many." end
if s_min > f_hi(t0) and f_W(t0) > 0 then msg[#msg + 1] = "Note: the similarity is always above One: in agreement the sounds are always one point. Raise One." end
if not ok then msg[#msg + 1] = "WARNING: could not write all the encoder curves." end
msg[#msg + 1] = f and ("Log: " .. logfile) or "Log not written."
reaper.ShowConsoleMsg(table.concat(msg, "\n") .. "\n\n")
