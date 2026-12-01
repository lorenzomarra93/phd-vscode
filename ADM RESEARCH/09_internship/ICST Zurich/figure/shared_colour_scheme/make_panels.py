"""Panels for the figure "How shared colour is measured" (24 Nov 2026).

Uses colore() from pipeline/somiglianza.py, so the profiles and the value are those of the pipeline.
Pair: SA_dente220_40s (sawtooth, 220 Hz) and S1_dente220_filtro_scende (same, low-pass filter closing).
Writes panel_a.pdf ... panel_e.pdf next to this file; shared_colour.tex assembles them.

Run from this folder:  ../../../../.venv/bin/python make_panels.py
"""
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import librosa

HERE = Path(__file__).resolve().parent
ICST = HERE.parents[1]
sys.path.insert(0, str(ICST / "pipeline"))
import somiglianza as sm  # noqa: E402

SOUNDS = ICST / "suoni_prova/colore_2026-11-18"
T_MARK = 30.0          # instant shown in panels (c) and (d), seconds
FPS = 25

COL_A, COL_B = "#2A5B8C", "#D9822B"
GREY, INK = "#A7AFBD", "#1F2A44"
MARK = "#B03A2E"        # the instant t, in every panel

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["cmr10"], "mathtext.fontset": "cm",
    "axes.formatter.use_mathtext": True, "axes.unicode_minus": False,
    "font.size": 7, "axes.linewidth": 0.5,
    "xtick.direction": "in", "ytick.direction": "in",
    "xtick.major.size": 2, "ytick.major.size": 2,
    "xtick.major.width": 0.5, "ytick.major.width": 0.5,
    "xtick.major.pad": 2, "ytick.major.pad": 2,
    "axes.edgecolor": INK, "xtick.color": INK, "ytick.color": INK, "text.color": INK,
})

CM = 1 / 2.54
W, H = 4.0, 3.8                      # every panel has the same size (cm)
L, R, B, T = 0.62, 0.34, 0.42, 0.06    # margins (cm)
GAP = 0.28


def fig_single():
    fig = plt.figure(figsize=(W * CM, H * CM))
    ax = fig.add_axes([L / W, B / H, (W - L - R) / W, (H - B - T) / H])
    return fig, ax


def fig_stacked():
    fig = plt.figure(figsize=(W * CM, H * CM))
    h = (H - B - T - GAP) / 2
    top = fig.add_axes([L / W, (B + h + GAP) / H, (W - L - R) / W, h / H])
    bot = fig.add_axes([L / W, B / H, (W - L - R) / W, h / H])
    return fig, top, bot


def tag(ax, s, col):
    ax.text(0.03, 0.93, s, transform=ax.transAxes, ha="left", va="top", color=col,
            fontsize=8, fontweight="bold", family="serif")


def save(fig, name):
    fig.savefig(HERE / name, dpi=400)
    plt.close(fig)


xa, sr = sm.carica(SOUNDS / "SA_dente220_40s.wav")
xb, _ = sm.carica(SOUNDS / "S1_dente220_filtro_scende.wav")
pA = sm.colore(xa, sr, FPS)[0]
pB = sm.colore(xb, sr, FPS)[0]
n = min(pA.shape[1], pB.shape[1])
c = np.minimum(pA[:, :n], pB[:, :n]).sum(0)
t = np.arange(n) / FPS
i = int(round(T_MARK * FPS))
dur = len(xa) / sr
print(f"c({T_MARK:g} s) = {c[i]:.3f}")

# (a) waveforms: min/max envelope
fig, top, bot = fig_stacked()
for ax, x, col, s in ((top, xa, COL_A, "A"), (bot, xb, COL_B, "B")):
    blk = sr // 50
    m = len(x) // blk
    xb_ = x[: m * blk].reshape(m, blk)
    tt = (np.arange(m) + 0.5) * blk / sr
    ax.fill_between(tt, xb_.min(1), xb_.max(1), color=col, lw=0)
    ax.axvline(T_MARK, color=MARK, lw=0.8, ls=(0, (3, 2)))
    ax.set_xlim(0, dur); ax.set_ylim(-1.15, 1.15)
    ax.set_yticks([]); tag(ax, s, col)
top.set_xticks([0, 20, 40]); top.set_xticklabels([])
bot.set_xticks([0, 20, 40]); bot.set_xticklabels(["0", "20", "40 s"])
save(fig, "panel_a.pdf")

# (b) spectrograms, log frequency
cmap = LinearSegmentedColormap.from_list("ink", ["#FFFFFF", INK])
fig, top, bot = fig_stacked()
for ax, x, s, col in ((top, xa, "A", COL_A), (bot, xb, "B", COL_B)):
    S = np.abs(librosa.stft(x, n_fft=sm.N_FFT, hop_length=sr // FPS)) ** 2
    f = librosa.fft_frequencies(sr=sr, n_fft=sm.N_FFT)
    db = 10 * np.log10(S + 1e-20); db -= db.max()
    edges = np.geomspace(50, 16000, 121)
    G = np.full((120, S.shape[1]), -120.0)
    for r in range(120):
        m = (f >= edges[r]) & (f < edges[r + 1])
        if m.any():
            G[r] = db[m].max(0)
    for r in range(120):                      # empty rows (low frequencies): nearest filled row below
        if not np.isfinite(G[r]).all() or (G[r] == -120).all():
            G[r] = G[r - 1] if r else G[r]
    tt = np.arange(S.shape[1] + 1) / FPS
    ax.pcolormesh(tt, edges, G, cmap=cmap, vmin=-70, vmax=0, shading="flat", rasterized=True)
    ax.set_yscale("log"); ax.set_ylim(50, 16000); ax.set_xlim(0, dur)
    ax.set_yticks([100, 1000, 10000]); ax.set_yticklabels(["100", "1k", "10k"])
    ax.minorticks_off()
    ax.axvline(T_MARK, color=MARK, lw=0.8, ls=(0, (3, 2)))
    ax.text(0.03, 0.93, s, transform=ax.transAxes, ha="left", va="top", color=col, fontsize=8,
            fontweight="bold", bbox=dict(boxstyle="square,pad=0.15", fc="white", ec="none"))
top.set_xticks([0, 20, 40]); top.set_xticklabels([])
bot.set_xticks([0, 20, 40]); bot.set_xticklabels(["0", "20", "40 s"])
save(fig, "panel_b.pdf")

# (c) colour profiles at T_MARK
bands = np.arange(1, 25)
ymax = 1.08 * max(pA[:, i].max(), pB[:, i].max())
fig, top, bot = fig_stacked()
for ax, p, col, s in ((top, pA[:, i], COL_A, "A"), (bot, pB[:, i], COL_B, "B")):
    ax.bar(bands, p, width=0.8, color=col, lw=0)
    ax.set_xlim(0.3, 24.7); ax.set_ylim(0, ymax); ax.set_yticks([])
    ax.text(0.97, 0.93, s, transform=ax.transAxes, ha="right", va="top", color=col, fontsize=8, fontweight="bold")
top.set_xticks([1, 12, 24]); top.set_xticklabels([])
bot.set_xticks([1, 12, 24]); bot.set_xticklabels(["1", "12", "24"])
save(fig, "panel_c.pdf")

# (d) overlap
fig, ax = fig_single()
mn = np.minimum(pA[:, i], pB[:, i])
ax.bar(bands, mn, width=0.8, color=GREY, lw=0)
ax.step(np.r_[bands - 0.5, 24.5], np.r_[pA[:, i], pA[-1, i]], where="post", color=COL_A, lw=0.9)
ax.step(np.r_[bands - 0.5, 24.5], np.r_[pB[:, i], pB[-1, i]], where="post", color=COL_B, lw=0.9)
ax.set_xlim(0.3, 24.7); ax.set_ylim(0, ymax); ax.set_yticks([])
ax.set_xticks([1, 12, 24]); ax.set_xticklabels(["1", "12", "24"])
ax.text(0.97, 0.93, "A", transform=ax.transAxes, ha="right", va="top", color=COL_A, fontsize=8, fontweight="bold")
ax.text(0.97, 0.80, "B", transform=ax.transAxes, ha="right", va="top", color=COL_B, fontsize=8, fontweight="bold")
ax.text(0.97, 0.67, "shared", transform=ax.transAxes, ha="right", va="top", color="#5E6878", fontsize=7)
save(fig, "panel_d.pdf")

# (e) shared colour over time
fig, ax = fig_single()
ax.plot(t, c, color=INK, lw=1.0)
ax.axvline(T_MARK, color=MARK, lw=0.8, ls=(0, (3, 2)))
ax.plot([T_MARK], [c[i]], "o", ms=3.4, color=MARK)
ax.set_xlim(0, dur); ax.set_ylim(0, 1.05)
ax.set_yticks([0, 0.5, 1]); ax.set_yticklabels(["0", "0.5", "1"])
ax.set_xticks([0, 20, 40]); ax.set_xticklabels(["0", "20", "40 s"])
save(fig, "panel_e.pdf")

(HERE / "value_at_mark.txt").write_text(f"{c[i]:.2f}\n")
