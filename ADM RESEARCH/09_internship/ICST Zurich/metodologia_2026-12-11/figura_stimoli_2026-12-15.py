"""Schematic figure for the methodology document (11 Dec 2026): one two-sound miniature in three versions.
Illustrative curves, not measured data. Rule as in timbro_spazio3.py (two sounds): separation = (1 - L) * D."""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

dt, T, D = 0.05, 30.0, 120.0
t = np.arange(0, T, dt)
knots_t = [0, 4, 7.5, 11, 15.5, 19, 22, 26.5, 30]
knots_s = [0.85, 0.85, 0.25, 0.25, 0.85, 0.30, 0.30, 0.85, 0.85]
s = np.interp(t, knots_t, knots_s)
s = np.convolve(np.pad(s, 20, mode="edge"), np.ones(41) / 41, mode="same")[20:-20]
S, W = 0.55, 0.5
def g_of(x): return np.clip((x - (S - W / 2)) / W, 0, 1)
def follow(target, tu=0.5, ts=0.5):
    L = np.empty_like(target); L[0] = target[0]
    for i in range(1, len(target)):
        tau = tu if target[i] > L[i - 1] else ts
        L[i] = L[i - 1] + (1 - np.exp(-dt / tau)) * (target[i] - L[i - 1])
    return L
g = g_of(s)
agree = (1 - follow(g)) * D
contra = (1 - follow(1 - g)) * D
shift = int(round(T / 2 / dt))
ctrl = (1 - follow(g_of(np.roll(s, shift)))) * D
def r(x): return np.corrcoef(s, 1 - x / D)[0, 1]

plt.rcParams.update({"font.size": 9})
fig, ax = plt.subplots(2, 1, figsize=(6.6, 5.0), sharex=True, gridspec_kw={"height_ratios": [1, 1.5]})
ax[0].plot(t, s, color="#2E5A88", lw=1.8)
ax[0].axhspan(S - W / 2, S + W / 2, color="#EEF1F6", zorder=0)
ax[0].set_ylabel("similarity s(t)"); ax[0].set_ylim(0, 1)
ax[0].text(0.3, 0.06, "window between 'many' and 'one'", color="#8A94A6", fontsize=8)
ax[0].set_title("A. Similarity between the two sounds (spectral overlap or temporal proximity)", loc="left", fontsize=9)
ax[1].plot(t, agree, color="#2E5A88", lw=1.8, label=f"agreement: close when similar (r = {r(agree):+.2f})")
ax[1].plot(t, contra, color="#B03A2E", lw=1.8, label=f"contradiction: apart when similar (r = {r(contra):+.2f})")
ax[1].plot(t, ctrl, color="#8A94A6", lw=1.6, ls="--", label=f"control: similarity shifted by 15 s (r = {r(ctrl):+.2f})")
ax[1].set_ylabel("angle between sounds (°)"); ax[1].set_ylim(-5, 130); ax[1].set_xlabel("time (s)")
ax[1].set_title("B. Distance in space in the three versions", loc="left", fontsize=9)
ax[1].legend(loc="upper center", bbox_to_anchor=(0.5, -0.28), ncol=1, fontsize=8, frameon=False)
for a in ax:
    a.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("fig_stimoli_2026-12-15.png", dpi=220)
print("r agree", round(r(agree), 2), "contra", round(r(contra), 2), "ctrl", round(r(ctrl), 2))
print("mean |speed| deg/s", [round(np.mean(np.abs(np.diff(x))) / dt, 1) for x in (agree, contra, ctrl)])
print("mean angle", [round(x.mean(), 1) for x in (agree, contra, ctrl)])
