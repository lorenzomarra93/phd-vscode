import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
H = "/private/tmp/claude-501/-Users-lorenzomarra-Desktop-PHD---VScode/c381169d-cb99-47ea-8ded-ca8d849d8f80/scratchpad/slide_pipeline/"
d = np.load(H + "dati.npz"); z = np.load(H + "sinc.npz")
BLU, ORA, GRI, INK, MUT = "#2F6DB5", "#D9822B", "#C9C4B8", "#1C2430", "#8A8F98"
W, HH, DPI = 2.76, 1.70, 300
def fig(h=HH):
    f, ax = plt.subplots(figsize=(W, h), dpi=DPI); f.patch.set_alpha(0); ax.patch.set_alpha(0); return f, ax
def pulisci(ax):
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    for s in ("left", "bottom"): ax.spines[s].set_color(MUT); ax.spines[s].set_linewidth(1)
    ax.set_xticks([]); ax.set_yticks([])
def salva(f, nome):
    f.savefig(H + "panels/" + nome, transparent=True, bbox_inches="tight", pad_inches=0.03); plt.close(f)
k, t = d["k"], d["t"]
# 1: P_j(b,t)
f, ax = fig()
cm = LinearSegmentedColormap.from_list("o", ["#FBF7F0", "#F3C79A", ORA, "#7A3E0B"])
ax.imshow(np.clip(20*np.log10(d["pB"]+1e-6), -40, None), origin="lower", aspect="auto", cmap=cm, extent=[0, 40, 0, 24], interpolation="nearest")
pulisci(ax); salva(f, "p1_profilo.png")
# 2: profiles at 25 s + synchrony
f, (a1, a2) = plt.subplots(2, 1, figsize=(W, 2.1), dpi=DPI, gridspec_kw=dict(height_ratios=[1.6, 1], hspace=0.35))
f.patch.set_alpha(0)
i = int(25 * 25); pa, pb = d["pA"][:, i - 12:i + 13].mean(1), d["pB"][:, i - 12:i + 13].mean(1)
pa, pb = pa / pa.sum(), pb / pb.sum(); b = np.arange(24)
a1.bar(b, np.minimum(pa, pb), width=1.0, color=GRI, linewidth=0)
a1.step(b, pa, where="mid", color=BLU, lw=2.2); a1.step(b, pb, where="mid", color=ORA, lw=2.2)
a1.set_xlim(-0.5, 23.5); pulisci(a1)
print("k at 25 s (frame mean)", np.minimum(pa, pb).sum())
e5, e6 = z["e5"], z["e6"]; s0 = int(1.0 * 200); s1 = s0 + int(2.2 * 200); tt = np.arange(s1 - s0) / 200
a2.plot(tt, e5[s0:s1], color=BLU, lw=1.8); a2.plot(tt, e6[s0:s1], color=ORA, lw=1.8, ls=(0, (3, 1.5)))
a2.set_ylim(max(e5.max(), e6.max()) - 45, max(e5.max(), e6.max()) + 3); pulisci(a2)
salva(f, "p2_confronto.png")
# 3: rule d(a)
f, ax = fig(); aa = np.linspace(0, 1, 50)
ax.plot(aa, (1 - aa) * 90, color=INK, lw=2.4); ax.plot(aa, aa * 90, color=INK, lw=2.4, ls=(0, (4, 2)))
a25 = float(k[int(25 * 25)]); ax.plot([a25], [(1 - a25) * 90], "o", color=ORA, ms=8, mec=INK, mew=1)
ax.set_xlim(0, 1.02); ax.set_ylim(0, 95); pulisci(ax); salva(f, "p3_regola.png")
print("a25", a25, "d25", (1 - a25) * 90)
# 4: proposed vs corrected
dp = (1 - k) * 90
delta = -12 * np.exp(-0.5 * ((t - 20) / 4.5) ** 2)
dc = dp + delta
f, ax = fig()
ax.fill_between(t, dp, dc, color="#6B4C9A", alpha=0.18, lw=0)
ax.plot(t, dp, color=INK, lw=2.2); ax.plot(t, dc, color="#6B4C9A", lw=2.2, ls=(0, (4, 2)))
ax.set_xlim(0, 40); ax.set_ylim(0, 70); pulisci(ax); salva(f, "p4_ascolto.png")
print("d proposed 5/20/35", dp[125], dp[500], dp[875])
# 5: top view
f, ax = plt.subplots(figsize=(W, HH), dpi=DPI); f.patch.set_alpha(0); ax.set_aspect("equal"); ax.axis("off")
R = 1.0
ax.add_patch(plt.Circle((0, 0), R, fill=False, color=MUT, lw=1))
for az in range(0, 360, 45):
    r = np.radians(az); ax.add_patch(plt.Rectangle((R * 1.12 * np.sin(r) - 0.06, R * 1.12 * np.cos(r) - 0.06), 0.12, 0.12, color=MUT))
ax.add_patch(plt.Circle((0, 0), 0.09, color=INK)); ax.plot([0], [0.13], marker="^", color=INK, ms=5)
def pos(az, r=0.78): a = np.radians(az); return r * np.sin(a), r * np.cos(a)
for tt_, al in ((5, 0.35), (20, 0.65), (35, 1.0)):
    x, y = pos(float(dp[int(tt_ * 25)])); ax.add_patch(plt.Circle((x, y), 0.1, color=ORA, alpha=al))
x, y = pos(0); ax.add_patch(plt.Circle((x, y), 0.1, color=BLU))
arc = np.radians(np.linspace(4, float(dp[875]) - 4, 40)); ax.plot(0.6 * np.sin(arc), 0.6 * np.cos(arc), color=ORA, lw=1.4)
ax.set_xlim(-1.3, 1.3); ax.set_ylim(-1.3, 1.3); salva(f, "p5_sala.png")
