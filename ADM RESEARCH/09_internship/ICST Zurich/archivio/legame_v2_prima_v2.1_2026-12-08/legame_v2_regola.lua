-- Variable link v2: rule 1, model (c). One button. 24 November 2026.
--
-- Each sound has its own path (hidden curves "Own path of A/B" of the panel, azimuth in degrees).
-- Spectral similarity decides how much movement they share: similar spectra -> the sounds group
-- together (agreement); with a negative Link the opposite holds (contradiction).
-- Sensitivity works as a contrast around the average link of the time selection.
--
-- Use: panel "Variable link v2" (legame_v2_pannello.jsfx) on any track;
--      time selection; select the TWO tracks of the sounds (the upper one is sound A);
--      run this script.
-- What it does, inside the selection:
--   1. exports the audio of the two tracks (the items, before effects) to two mono WAV files;
--   2. runs pipeline/differenza_spettro.py (same analysis as the 18 Nov panel);
--   3. writes the two differences as hidden curves of the panel;
--   4. for each instant: similarity s = 1 - difference; rule link Lr from Link;
--      m = mean of Lr over the selection; L = clamp(m + Sensitivity * (Lr - m), 0, 1);
--      centre c = mean of the two own paths, D = distance between paths;
--      separation = (1 - L) * D           (Movement and position: with L = 1 same point)
--      separation = (1 - L) * D + L * D0  (Movement only: with L = 1 parallel motion,
--                                          at the distance D0 they had at the start of the selection)
--      A = c - separation/2, B = c + separation/2;
--   5. writes X/Y/Z of sources SOURCE_A and SOURCE_B of the ICST encoder (horizontal plane,
--      radius RADIUS) and the hidden curves: applied link, applied azimuths;
--   6. saves legame_v2_last_run.csv next to the project.
-- X/Y/Z are rewritten at every run.
-- Convention: azimuth 0 = front, positive to the right (+X right, +Y front, +Z up).

local PYTHON       = "/Users/lorenzomarra/Desktop/PHD - VScode/ADM RESEARCH/.venv/bin/python"
local PANEL_NAME   = "variable link v2"
local ENCODER_NAME = "ambiencoder"
local SOURCE_A     = 1       -- encoder source for the upper track
local SOURCE_B     = 2
local RADIUS       = 1.0     -- distance of the two sounds from the centre (scene units, 1 = edge)
local POINTS_PER_S = 20
local TOL_POS      = 0.004   -- thinning of the X/Y curves (0..1 units, about half a degree)
local TOL_DIFF     = 0.01
local TOL_LINK     = 0.01
local TOL_DEG      = 0.5
local BLOCK        = 4096
local TITLE        = "Variable link v2"
local P = { link = 0, measure = 1, share = 2, sensitivity = 3, path_a = 4, path_b = 5,
            d_overlap = 6, d_shift = 7, link_applied = 8, az_a = 9, az_b = 10 }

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

-- own paths: without curves the two sounds stay still. Two test paths can be created.
local function has_curve(p)
  local env = reaper.GetFXEnvelope(pan_tr, pan_fx, p, false)
  return env ~= nil and reaper.CountEnvelopePoints(env) > 0
end
if not has_curve(P.path_a) and not has_curve(P.path_b) then
  local r = reaper.MB(string.format(
    "The own paths of A and B have no curves: the two sounds have no movement of their own "
    .. "(A still at %.0f degrees, B still at %.0f).\n\n"
    .. "Create two test paths inside the selection?\n"
    .. "A from -30 to -150 degrees (opens to the left), B from +30 to +150 degrees (to the right).\n\n"
    .. "Yes = create the paths. No = continue with the sounds still. Cancel = quit.",
    reaper.TrackFX_GetParam(pan_tr, pan_fx, P.path_a), reaper.TrackFX_GetParam(pan_tr, pan_fx, P.path_b)), TITLE, 3)
  if r == 2 then return end
  if r == 6 then
    reaper.Undo_BeginBlock()
    for _, q in ipairs({ { P.path_a, -30, -150 }, { P.path_b, 30, 150 } }) do
      local env = reaper.GetFXEnvelope(pan_tr, pan_fx, q[1], true)
      reaper.DeleteEnvelopePointRange(env, t0 - 1e-4, t1 + 1e-4)
      reaper.InsertEnvelopePoint(env, t0, q[2], 0, 0, false, true)
      reaper.InsertEnvelopePoint(env, t1, q[3], 0, 0, false, true)
      reaper.Envelope_SortPoints(env)
    end
    reaper.Undo_EndBlock("Variable link v2: test paths", -1)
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

local cmd = string.format('"%s" "%s" "%s" "%s" "%s" --t0 %.6f', PYTHON, SCRIPT_PY, wav_a, wav_b, csv, t0)
local result = reaper.ExecProcess(cmd, 120000) or "no answer"
local code = result:match("^(%-?%d+)")
if code ~= "0" then
  reaper.ShowConsoleMsg("Variable link v2: Python error\n" .. cmd .. "\n" .. result .. "\n\n")
  alert("Python stopped with an error: the message is in the REAPER console.") return
end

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
local f_K, a_K = reader(P.sensitivity)
local f_A, a_A = reader(P.path_a)
local f_B, a_B = reader(P.path_b)

-- "Movement only" with still paths: there is no movement to share, so nothing changes
if not a_Q and f_Q(t0) >= 0.5 and not a_A and not a_B then
  local r = reaper.MB("'What they share' is set to Movement only, but the own paths are still: "
    .. "there is no movement to share and the two sounds will stay where they are.\n\n"
    .. "To hear the link choose 'Movement and position' in the panel, or draw the paths.\n\n"
    .. "OK = apply anyway. Cancel = quit.", TITLE, 1)
  if r == 2 then return end
end

local n  = math.max(2, math.floor((t1 - t0) * POINTS_PER_S + 0.5))
local dt = (t1 - t0) / n

-- first pass: rule link at each instant, and its mean over the selection
local TS, SIM, DIF, LR, KK, MEAS, SHR = {}, {}, {}, {}, {}, {}, {}
local meas_used, share_used = {}, {}
local lr_sum = 0
for k = 0, n do
  local i, t = k + 1, t0 + dt * k
  local w = clamp(f_W(t), -1, 1)
  local mea = (f_M(t) >= 0.5) and 1 or 0
  local shr = (f_Q(t) >= 0.5) and 1 or 0
  meas_used[mea], share_used[shr] = true, true
  local d = clamp(mea == 0 and interp(DO, t) or interp(DS, t), 0, 1)
  local s = 1 - d
  TS[i], DIF[i], SIM[i], MEAS[i], SHR[i] = t, d, s, mea, shr
  LR[i] = (w >= 0) and (w * s) or (-w * (1 - s))
  KK[i] = clamp(f_K(t), 0, 5)
  lr_sum = lr_sum + LR[i]
end
local m = lr_sum / (n + 1)

-- second pass: contrast, geometry
local AX, AY, BX, BY, LG, ZA, ZB = {}, {}, {}, {}, {}, {}, {}
local rows = { "# " .. constants .. string.format(" mean_rule_link=%.4f", m),
  "time_s,measure,difference,similarity,rule_link,mean_rule_link,sensitivity,link,share,path_A,path_B,"
  .. "path_distance,applied_separation,az_A,az_B" }
local l_min, l_max, s_min, s_max = math.huge, -math.huge, math.huge, -math.huge
local sepP_min, sepP_max, sepA_min, sepA_max = math.huge, -math.huge, math.huge, -math.huge
local clipped = 0
local thA, thB, D, D0

for i = 1, n + 1 do
  local t = TS[i]
  local raw = m + KK[i] * (LR[i] - m)
  if raw < 0 or raw > 1 then clipped = clipped + 1 end
  local L = clamp(raw, 0, 1)

  -- own paths, made continuous; D = signed distance from A to B, continuous in time
  thA = unwrap(clamp(f_A(t), -180, 180), thA)
  thB = unwrap(clamp(f_B(t), -180, 180), thB)
  local Dg = thB - thA
  if D == nil then D = wrap(Dg) else D = unwrap(Dg, D) end
  if D0 == nil then D0 = D end
  local centre = thA + D / 2
  local ref = (SHR[i] == 1) and D0 or 0
  local sep = (1 - L) * D + L * ref
  local azA, azB = centre - sep / 2, centre + sep / 2

  local ra, rb = math.rad(azA), math.rad(azB)
  AX[i] = clamp((RADIUS * math.sin(ra) + 1) / 2, 0, 1)
  AY[i] = clamp((RADIUS * math.cos(ra) + 1) / 2, 0, 1)
  BX[i] = clamp((RADIUS * math.sin(rb) + 1) / 2, 0, 1)
  BY[i] = clamp((RADIUS * math.cos(rb) + 1) / 2, 0, 1)
  LG[i], ZA[i], ZB[i] = L, wrap(azA), wrap(azB)
  l_min, l_max = math.min(l_min, L), math.max(l_max, L)
  s_min, s_max = math.min(s_min, SIM[i]), math.max(s_max, SIM[i])
  sepP_min, sepP_max = math.min(sepP_min, math.abs(D)), math.max(sepP_max, math.abs(D))
  sepA_min, sepA_max = math.min(sepA_min, math.abs(sep)), math.max(sepA_max, math.abs(sep))
  rows[#rows + 1] = string.format("%.3f,%s,%.4f,%.4f,%.3f,%.3f,%.2f,%.3f,%s,%.1f,%.1f,%.1f,%.1f,%.1f,%.1f", t,
    MEAS[i] == 0 and "overlap" or "shift", DIF[i], SIM[i], LR[i], m, KK[i], L,
    SHR[i] == 0 and "movement_and_position" or "movement_only",
    wrap(thA), wrap(thB), D, sep, wrap(azA), wrap(azB))
end
local ZM = {}
for i = 1, #TS do ZM[i] = 0.5 end            -- horizontal plane

-- 5. writing -------------------------------------------------------------------------------------
reaper.Undo_BeginBlock()
reaper.PreventUIRefresh(1)
local n_do = write(pan_tr, pan_fx, P.d_overlap, T, DO, thin(T, { DO }, TOL_DIFF))
local n_ds = write(pan_tr, pan_fx, P.d_shift, T, DS, thin(T, { DS }, TOL_DIFF))
local idx = thin(TS, { AX, AY, BX, BY }, TOL_POS)
local ok = true
for axis, V in ipairs({ AX, AY, ZM }) do ok = (write(enc_tr, enc_fx, pa[axis], TS, V, idx) ~= nil) and ok end
for axis, V in ipairs({ BX, BY, ZM }) do ok = (write(enc_tr, enc_fx, pb[axis], TS, V, idx) ~= nil) and ok end
write(pan_tr, pan_fx, P.link_applied, TS, LG, thin(TS, { LG }, TOL_LINK))
write(pan_tr, pan_fx, P.az_a, TS, ZA, thin(TS, { ZA }, TOL_DEG))
write(pan_tr, pan_fx, P.az_b, TS, ZB, thin(TS, { ZB }, TOL_DEG))
reaper.PreventUIRefresh(-1)
reaper.Undo_EndBlock("Variable link v2: apply", -1)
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
  string.format("Variable link v2 from %.2f to %.2f s.", t0, t1),
  string.format("Sound A: '%s' -> source %d. Sound B: '%s' -> source %d. Encoder: %s.", na, SOURCE_A, nb, SOURCE_B, enc_name),
  string.format("Measure: %s. Spectral similarity: from %.2f to %.2f.", meas_txt, s_min, s_max),
  string.format("Link (rule): %s, %.2f at the start. Mean rule link over the selection: %.2f.", cv(a_W), f_W(t0), m),
  string.format("Sensitivity: %s, %.2f at the start.%s", cv(a_K), f_K(t0),
    clipped > 0 and string.format(" Link clipped to 0..1 in %d of %d points.", clipped, n + 1) or ""),
  string.format("Applied link: from %.2f to %.2f. Shared: %s. Own paths: A %s, B %s.", l_min, l_max, share_txt, cv(a_A), cv(a_B)),
  string.format("Distance between own paths: from %.1f to %.1f degrees. Applied distance: from %.1f to %.1f degrees. Points written: %d.",
    sepP_min, sepP_max, sepA_min, sepA_max, #idx),
  string.format("Hidden panel curves: overlap difference %s points, shift difference %s points.", tostring(n_do), tostring(n_ds)),
}
if math.abs(f_W(t0)) < 0.005 and not a_W then msg[#msg + 1] = "Note: Link = 0, the rule is off and each sound follows its own path." end
if f_K(t0) < 0.005 and not a_K then msg[#msg + 1] = string.format("Note: Sensitivity = 0, the link stays at its average (%.2f): the spectrum moves nothing.", clamp(m, 0, 1)) end
if not a_A and not a_B then msg[#msg + 1] = "Note: the own paths are still (no curves). With 'Movement and position' the link only changes the distance; with 'Movement only' nothing changes, because there is no movement to share." end
if not ok then msg[#msg + 1] = "WARNING: could not write all the encoder curves." end
msg[#msg + 1] = f and ("Log: " .. logfile) or "Log not written."
reaper.ShowConsoleMsg(table.concat(msg, "\n") .. "\n\n")
