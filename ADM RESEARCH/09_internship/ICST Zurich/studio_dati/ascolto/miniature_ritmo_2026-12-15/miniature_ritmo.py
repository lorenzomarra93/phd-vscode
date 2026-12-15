#!/usr/bin/env python3
"""Rhythm miniatures R1 and R2 of the listening study, NOT periodic (15 December 2026).

Why: in the design of 13-14 December R1 and R2 repeated a 10 s cycle, so the control (similarity curve shifted
by half the miniature, 15 s) was half a cycle off and behaved like half a contradiction (r = -0.65 and -0.57).
Here the states change at irregular times, each lasts at least 3 s, and each miniature ends in its initial state.

R1  tonal, written: two strikes at D4 and F4, about four per second; states together / alternating / independent.
    The real sounds come from the ICST Serge (low-pass gate); this script writes the trigger times (CSV, MIDI)
    and a synthetic preview of the two tracks.
R2  noisy, a phase process: two noise ticks of about 20 ms, five per second, in two different bands (2.5 and
    6 kHz), so that two synchronous ticks are still two sounds and not one phantom image. The phase of B moves
    against A in irregular steps: holds in phase, in antiphase and at an intermediate phase. Final audio.

For each miniature: temporal proximity measured on the audio with the tool (timbro_spazio3.vicinanza_temporale,
events from timbro_spazio.eventi), the three versions with the rule of the tool (S = 0.55, window 0.5, D = 120 deg,
time constants 0.5 s) and the manipulation check: correlation similarity-closeness (agreement >= 0.5, contradiction
<= -0.5, control within +-0.2), mean angular speed within 15 %, mean opening of agreement and contradiction within 10 deg.

Run: "<ADM RESEARCH>/.venv/bin/python" miniature_ritmo.py
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

HERE = Path(__file__).resolve().parent
PIPE = HERE.parents[2] / "pipeline"
sys.path.insert(0, str(PIPE))
import timbro_spazio as v1  # noqa: E402
import timbro_spazio3 as ts3  # noqa: E402

SR = 48000
T = 30.0
DT = 1 / ts3.FPS            # 20 values per second, as the tool
S_SENS, WIDTH, D = 0.55, ts3.LARGHEZZA, 120.0
TAU = 0.5
MEMORY = 1.5
SHIFT = T / 2               # control: similarity shifted by half the miniature, wrapped
RNG = np.random.default_rng(20261215)

# ------------------------------------------------------------------ R1: written states
# (state, duration s). Irregular durations, no repeating cycle, starts and ends "together".
R1_STATES = [("T", 4.5), ("A", 3.5), ("I", 4.0), ("T", 3.5), ("A", 5.0), ("I", 3.5), ("T", 6.0)]
R1_IOI = 0.25


def r1_onsets():
    a, b = [], []
    t0 = 0.0
    for st, dur in R1_STATES:
        n = int(round(dur / R1_IOI))
        ta = t0 + np.arange(n) * R1_IOI + RNG.normal(0, 0.004, n)
        a += list(ta)
        if st == "T":
            b += list(ta + RNG.normal(0, 0.005, n))
        elif st == "A":
            b += list(t0 + np.arange(n) * R1_IOI + R1_IOI / 2 + RNG.normal(0, 0.004, n))
        else:  # independent: same density, irregular gaps
            tb, x = [], t0 + RNG.uniform(0.05, 0.2)
            while x < t0 + dur - 0.05:
                tb.append(x)
                x += RNG.uniform(0.15, 0.40)
            b += tb
        t0 += dur
    a = np.clip(np.sort(a), 0.01, T - 0.2)
    b = np.clip(np.sort(b), 0.01, T - 0.2)
    return a, b


# ------------------------------------------------------------------ R2: phase process with irregular speed
R2_IOI = 0.2
# keyframes (time s, phase of B as a fraction of the interval). States: together (0), antiphase (0.5) and an
# intermediate phase (0.33, "loosely together"); holds of 3.1-5.9 s joined by slides of about 1 s.
# The third state breaks the near-periodicity that two states alone would have in 30 s (with only together and
# antiphase the best control still had r = 0.25). Antiphase holds are longer than together holds, because the
# 35 ms plateau makes "together" wider than "alternating": so the rule spends half the time on each side and
# agreement and contradiction have the same mean opening. Chosen by search on 15 Dec 2026.
R2_KEYS = [(0.0, 0.0), (3.2, 0.0), (4.1, 0.5), (9.0, 0.5), (10.0, 0.0), (13.1, 0.0), (14.1, 0.5), (20.0, 0.5),
           (20.9, 0.33), (24.6, 0.33), (25.4, 0.0), (30.0, 0.0)]


def r2_onsets():
    a = np.arange(0.01, T - 0.2, R2_IOI)
    kt, kp = zip(*R2_KEYS)
    b = a + np.interp(a, kt, kp) * R2_IOI
    return a, b[b < T - 0.2]


# ------------------------------------------------------------------ synthesis
def tick(fc, dur=0.02):
    n = int(dur * SR)
    x = RNG.standard_normal(n)
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(n, 1 / SR)
    X *= np.exp(-0.5 * (np.log2(np.maximum(f, 1) / fc) / 0.25) ** 2)   # band of about half an octave
    y = np.fft.irfft(X, n)
    env = np.minimum(1, np.arange(n) / (0.001 * SR)) * np.exp(-np.arange(n) / (0.006 * SR))
    y *= env
    return 0.5 * y / np.max(np.abs(y))


def pluck(f0, dur=0.18):
    n = int(dur * SR)
    tt = np.arange(n) / SR
    y = sum((0.6 ** (k - 1)) * np.sin(2 * np.pi * k * f0 * tt) for k in range(1, 6))
    env = np.minimum(1, tt / 0.002) * np.exp(-tt / 0.05)
    y *= env
    return 0.5 * y / np.max(np.abs(y))


def render(onsets, grain):
    x = np.zeros(int(T * SR))
    for o in onsets:
        i = int(round(o * SR))
        j = min(len(x), i + len(grain))
        x[i:j] += grain[:j - i]
    return x


# ------------------------------------------------------------------ rule, as timbro_spazio3 (two sounds)
def g_of(s):
    return np.clip((s - (S_SENS - WIDTH / 2)) / WIDTH, 0, 1)


def follow(target):
    return ts3.segue(target[:, None], DT, TAU, TAU)[:, 0]


def versions(s):
    g = g_of(s)
    shift = int(round(SHIFT / DT))
    out = {
        "agreement": (1 - follow(g)) * D,
        "contradiction": (1 - follow(1 - g)) * D,
        "control": (1 - follow(g_of(np.roll(s, shift)))) * D,
    }
    return out


def check(s, ver):
    res = {}
    for k, th in ver.items():
        close = 1 - th / D
        r = float(np.corrcoef(s, close)[0, 1])
        speed = float(np.mean(np.abs(np.diff(th))) / DT)
        res[k] = {"r": round(r, 2), "speed_deg_s": round(speed, 1), "mean_angle": round(float(th.mean()), 1)}
    sp = [v["speed_deg_s"] for v in res.values()]
    res["speed_spread_pct"] = round(100 * (max(sp) - min(sp)) / max(sp), 1)
    res["opening_gap_deg"] = round(abs(res["agreement"]["mean_angle"] - res["contradiction"]["mean_angle"]), 1)
    res["pass"] = bool(res["agreement"]["r"] >= 0.5 and res["contradiction"]["r"] <= -0.5
                       and abs(res["control"]["r"]) <= 0.2 and res["speed_spread_pct"] < 15
                       and res["opening_gap_deg"] <= 10)
    return res


def measure(xa, xb):
    ea = np.array([s / SR for s, _, _ in v1.eventi(xa, SR)])
    eb = np.array([s / SR for s, _, _ in v1.eventi(xb, SR)])
    t = np.arange(0, T, DT)
    s = ts3.vicinanza_temporale(ea, eb, t, MEMORY)
    s = ts3.tieni(s, np.isfinite(s))
    return t, s, ea, eb


def write_midi(path, a, b):
    import mido
    mid = mido.MidiFile(ticks_per_beat=960)
    tr = mido.MidiTrack()
    mid.tracks.append(tr)
    tr.append(mido.MetaMessage("set_tempo", tempo=500000))   # 120 bpm: 1 beat = 0.5 s
    ev = sorted([(x, 0, 62) for x in a] + [(x, 1, 65) for x in b] +
                [(x + 0.05, 0, -62) for x in a] + [(x + 0.05, 1, -65) for x in b], key=lambda e: e[0])
    last = 0
    for t, ch, note in ev:
        tick_ = int(round(t / 0.5 * 960))
        msg = "note_on" if note > 0 else "note_off"
        tr.append(mido.Message(msg, channel=ch, note=abs(note), velocity=100 if note > 0 else 0, time=tick_ - last))
        last = tick_
    mid.save(path)


def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    report = {}
    fig, axes = plt.subplots(4, 1, figsize=(7.0, 8.4), sharex=True, gridspec_kw={"height_ratios": [1, 1.4, 1, 1.4]})
    for row, (name, onsets, ga, gb, note) in enumerate([
        ("R1", r1_onsets, pluck(293.66), pluck(349.23), "preview (the real tracks come from the Serge)"),
        ("R2", r2_onsets, tick(2500), tick(6000), "final audio"),
    ]):
        a, b = onsets()
        xa, xb = render(a, ga), render(b, gb)
        sf.write(HERE / f"{name}_A.wav", xa.astype(np.float32), SR, subtype="PCM_24")
        sf.write(HERE / f"{name}_B.wav", xb.astype(np.float32), SR, subtype="PCM_24")
        with open(HERE / f"{name}_onsets.csv", "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["track", "onset_s"])
            w.writerows([["A", f"{x:.4f}"] for x in a] + [["B", f"{x:.4f}"] for x in b])
        if name == "R1":
            write_midi(HERE / "R1_triggers.mid", a, b)
        t, s, ea, eb = measure(xa, xb)
        ver = versions(s)
        with open(HERE / f"{name}_versions.csv", "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["t_s", "similarity", "angle_agreement", "angle_contradiction", "angle_control",
                        "azimuth_A_agreement", "azimuth_B_agreement"])
            for i in range(len(t)):
                th = ver["agreement"][i]
                w.writerow([f"{t[i]:.2f}", f"{s[i]:.3f}", f"{ver['agreement'][i]:.1f}", f"{ver['contradiction'][i]:.1f}",
                            f"{ver['control'][i]:.1f}", f"{-th / 2:.1f}", f"{th / 2:.1f}"])
        res = check(s, ver)
        res["events_found"] = {"A": int(len(ea)), "B": int(len(eb)), "written_A": int(len(a)), "written_B": int(len(b))}
        res["audio"] = note
        report[name] = res

        ax0, ax1 = axes[2 * row], axes[2 * row + 1]
        ax0.plot(t, s, color="#1F2A44", lw=1.4)
        ax0.axhspan(S_SENS - WIDTH / 2, S_SENS + WIDTH / 2, color="#EEF1F6", zorder=0)
        ax0.set_ylim(0, 1.05)
        ax0.set_ylabel("proximity")
        ax0.set_title(f"{name}: temporal proximity measured on the audio", loc="left", fontsize=9)
        if name == "R1":
            x0 = 0
            for st, dur in R1_STATES:
                ax0.text(x0 + dur / 2, 0.06, {"T": "together", "A": "altern.", "I": "indep."}[st],
                         ha="center", fontsize=7, color="#5A6478")
                ax0.axvline(x0, color="#C8CDD6", lw=0.6)
                x0 += dur
        for k, c, ls in [("agreement", "#1F2A44", "-"), ("contradiction", "#B03A2E", "-"), ("control", "#8A94A6", "--")]:
            ax1.plot(t, ver[k], color=c, ls=ls, lw=1.4, label=f"{k} (r = {res[k]['r']:+.2f}, {res[k]['speed_deg_s']:.0f}°/s)")
        ax1.set_ylim(-5, 130)
        ax1.set_ylabel("angle (°)")
        ax1.legend(fontsize=7, frameon=False, loc="lower right", ncol=3)
        ax1.set_title(f"{name}: angle between the two sounds in the three versions", loc="left", fontsize=9)
    axes[-1].set_xlabel("time (s)")
    for ax in axes:
        ax.spines[["top", "right"]].set_visible(False)
        ax.tick_params(labelsize=8)
    fig.tight_layout()
    fig.savefig(HERE / "fig_miniature_ritmo.png", dpi=200)
    (HERE / "controllo_manipolazione.json").write_text(json.dumps(report, indent=2))
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
