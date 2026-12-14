"""Panels for the figure "How temporal proximity is measured" (14 Dec 2026).

Same layout and style as ../shared_colour_scheme (five panels, 4.0 x 3.8 cm). Uses the tool's own code:
events from timbro_spazio.eventi() and the measure from timbro_spazio3.vicinanza_temporale() (v3f),
so the events, the distances and the value are those of the tool.
Pair: two trains of short noise ticks, A at 4.0 and B at 4.1 per second (B drifts away from A and back every 10 s).
Writes panel_a.pdf ... panel_e.pdf and value_at_mark.txt; temporal_proximity.tex assembles them.

Run from this folder:  "../../../../.venv/bin/python" make_panels.py
"""
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
ICST = HERE.parents[1]
sys.path.insert(0, str(ICST / "pipeline"))
import timbro_spazio as v1   # noqa: E402
import timbro_spazio3 as ts  # noqa: E402

SR = 48000
DUR = 12.0
T_MARK = 3.0           # instant shown in panels (b), (c), (d), seconds
MEM = 1.5              # memory of the measure (tool default), seconds

COL_A, COL_B = "#2A5B8C", "#D9822B"
GREY, INK = "#A7AFBD", "#1F2A44"
MARK = "#B03A2E"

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
W, H = 4.0, 4.0
L, R, B, T = 0.62, 0.34, 0.62, 0.06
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


def ticks(rate, seed, offset=0.02):
    rng = np.random.default_rng(seed)
    x = np.zeros(int(DUR * SR))
    n = int(0.08 * SR)
    env = np.exp(-np.arange(n) / (0.012 * SR))
    for t0 in np.arange(offset, DUR - 0.05, 1 / rate):
        i = int(t0 * SR)
        x[i:i + n] += 0.8 * env * rng.standard_normal(n)
    return x


def save(fig, name):
    fig.savefig(HERE / name)
    plt.close(fig)


def main():
    xa, xb = ticks(4.0, 1), ticks(4.1, 2)
    ea = np.array([s / SR for s, _, _ in v1.eventi(xa, SR)])
    eb = np.array([s / SR for s, _, _ in v1.eventi(xb, SR)])
    tg = np.arange(0, DUR, 0.01)
    raw = ts.vicinanza_temporale(ea, eb, tg, MEM)
    curve = ts.tieni(raw, np.isfinite(raw))

    # the computation at T_MARK, step by step (same steps as vicinanza_temporale)
    tc = T_MARK - ts.T_INSIEME
    A, Bv = ea[ea <= tc], eb[eb <= tc]
    Am, Bm = A[A > tc - MEM], Bv[Bv > tc - MEM]

    def nearest(x, y):
        return y[np.argmin(np.abs(y - x))]
    pairs = [(a, nearest(a, Bv), "A") for a in Am] + [(b, nearest(b, A), "B") for b in Bm]
    d = np.array([abs(p - q) for p, q, _ in pairs])
    ioi = np.concatenate([np.diff(A[A > tc - 2 * MEM]), np.diff(Bv[Bv > tc - 2 * MEM])])
    ioi = ioi[ioi > ts.T_INSIEME]
    half = float(np.clip(np.median(ioi) / 2, ts.T_INSIEME + 1e-3, ts.TETTO))
    score = np.where(d <= ts.T_INSIEME, 1.0, np.clip(1 - (d - ts.T_INSIEME) / (half - ts.T_INSIEME), 0, 1))
    P = float(score.mean())
    P_tool = float(np.interp(T_MARK, tg, curve))
    (HERE / "value_at_mark.txt").write_text(
        f"t = {T_MARK} s, events in memory: A {len(Am)}, B {len(Bm)}\n"
        f"distances (ms): {', '.join(f'{v * 1000:.0f}' for v in d)}\n"
        f"half interval = {half * 1000:.0f} ms\nscores: {', '.join(f'{v:.2f}' for v in score)}\n"
        f"P = {P:.3f} (tool at t: {P_tool:.3f})\n")
    print((HERE / "value_at_mark.txt").read_text())

    # (a) two sounds, first 4 s
    fig, top, bot = fig_stacked()
    t = np.arange(len(xa)) / SR
    sel = t < 4.0
    for ax, x, c, lab in ((top, xa, COL_A, "A"), (bot, xb, COL_B, "B")):
        ax.plot(t[sel][::8], x[sel][::8], color=c, lw=0.35)
        ax.set_ylim(-1.1, 1.1)
        ax.set_yticks([])
        ax.set_xlim(0, 4)
        ax.text(0.02, 0.82, lab, transform=ax.transAxes, color=c, fontweight="bold", fontsize=7)
        ax.axvline(T_MARK, color=MARK, lw=0.6, ls="--")
    top.set_xticklabels([])
    bot.set_xlabel("time (s)", labelpad=1)
    save(fig, "panel_a.pdf")

    # (b) events and memory
    fig, ax = fig_single()
    ax.axvspan(tc - MEM, tc, color=GREY, alpha=0.35, lw=0)
    ax.vlines(ea[ea < 4], 0.6, 1.4, color=COL_A, lw=0.7)
    ax.vlines(eb[eb < 4], -0.4, 0.4, color=COL_B, lw=0.7)
    ax.axvline(T_MARK, color=MARK, lw=0.6, ls="--")
    ax.set_xlim(0, 4)
    ax.set_ylim(-0.8, 1.8)
    ax.set_yticks([0, 1])
    ax.set_yticklabels(["B", "A"])
    for lab, c in zip(ax.get_yticklabels(), (COL_B, COL_A)):
        lab.set_color(c)
    ax.text(tc - MEM / 2, 1.6, "memory", ha="center", va="center", fontsize=6, color=INK)
    ax.set_xlabel("time (s)", labelpad=1)
    save(fig, "panel_b.pdf")

    # (c) nearest neighbours inside the memory (zoom)
    fig, ax = fig_single()
    lo, hi = tc - MEM - 0.05, T_MARK + 0.02
    ax.vlines(A[(A > lo)], 0.6, 1.4, color=COL_A, lw=0.8)
    ax.vlines(Bv[(Bv > lo)], -0.4, 0.4, color=COL_B, lw=0.8)
    for (p, q, who), dd in zip(pairs, d):
        if who == "A":
            ax.plot([p, q], [0.6, 0.4], color=INK, lw=0.5)
            ax.text((p + q) / 2, 0.5, f"{dd * 1000:.0f}", ha="center", va="center", fontsize=5,
                    color=INK, bbox=dict(fc="white", ec="none", pad=0.3))
        elif abs(q - p) > 0.1:
            ax.plot([p, q], [0.4, 0.6], color=MARK, lw=0.5, ls=":")
            ax.text(p - 0.02, -0.6, f"{dd * 1000:.0f}", ha="right", va="center", fontsize=5, color=MARK)
    ax.axvline(T_MARK, color=MARK, lw=0.6, ls="--")
    ax.set_xlim(lo, hi)
    ax.set_ylim(-0.8, 1.8)
    ax.set_yticks([0, 1])
    ax.set_yticklabels(["B", "A"])
    for lab, c in zip(ax.get_yticklabels(), (COL_B, COL_A)):
        lab.set_color(c)
    ax.set_xlabel("time (s)", labelpad=1)
    save(fig, "panel_c.pdf")

    # (d) score of each distance
    fig, ax = fig_single()
    x = np.linspace(0, 160, 400)
    y = np.where(x <= ts.T_INSIEME * 1000, 1.0,
                 np.clip(1 - (x - ts.T_INSIEME * 1000) / ((half - ts.T_INSIEME) * 1000), 0, 1))
    ax.plot(x, y, color=INK, lw=0.8)
    ax.scatter(d * 1000, score, s=6, color=MARK, zorder=3, lw=0)
    ax.axhline(P, color=GREY, lw=0.6, ls=":")
    ax.text(158, P + 0.05, f"mean {P:.2f}", ha="right", fontsize=6, color=INK)
    ax.set_xticks([0, 35, half * 1000])
    ax.set_xticklabels(["0", "35", f"{half * 1000:.0f}"])
    ax.set_xlim(0, 160)
    ax.set_ylim(-0.05, 1.1)
    ax.set_xlabel("distance (ms)", labelpad=1)
    save(fig, "panel_d.pdf")

    # (e) over time
    fig, ax = fig_single()
    ax.plot(tg, curve, color=INK, lw=0.7)
    ax.axvline(T_MARK, color=MARK, lw=0.6, ls="--")
    ax.scatter([T_MARK], [P_tool], s=6, color=MARK, zorder=3, lw=0)
    ax.set_xlim(0, DUR)
    ax.set_ylim(-0.05, 1.05)
    ax.set_xlabel("time (s)", labelpad=1)
    save(fig, "panel_e.pdf")


if __name__ == "__main__":
    main()
