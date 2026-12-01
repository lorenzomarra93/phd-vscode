"""make_position_video.py -- animazione delle posizioni inviate a Nuendo (talk I3DA, slide 12).

Il renderer interno di Nuendo mostra solo la vista dall'alto, dove z non si legge.
Qui le stesse posizioni del passaggio MTC (timeline calibrata, una riga per attacco e oggetto)
sono disegnate in due viste affiancate:
  - sinistra: vista dall'alto (x, y), ascoltatore al centro, fronte in alto;
  - destra:   vista frontale (x, z), il piano dell'ascoltatore z = 0 in basso.
Le posizioni sono quelle effettivamente inviate, cioè tagliate come in mtc_sync.py
(x, y in [-1, 1], z in [0, 1]). Nella vista frontale un segno vuoto e una linea tratteggiata
mostrano dove la regola metteva la voce prima del taglio a z = 0.
Le voci che coincidono (raddoppi d'ottava) hanno un'etichetta unica, es. "Vla = Vc".
Dal 4 nov il movimento è interpolato con la stessa funzione del dispatcher
(03_parameter_space_mapping_pipeline/src/cre/glide.py): rampa lineare di --glide-ms dopo ogni attacco.

Uso:
    python make_position_video.py                 # video muto, 25 fps, rampa 1000 ms
    python make_position_video.py --audio bin.wav # con il render binaurale di Nuendo
    python make_position_video.py --stills        # solo le due immagini b. 1 e b. 3

Scrive in figure_slide/.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib import font_manager

for f in ["/System/Library/Fonts/Supplemental/Arial Unicode.ttf"]:
    if Path(f).exists():
        font_manager.fontManager.addfont(f)

HERE = Path(__file__).resolve().parent
PIPE = HERE.parents[1] / "03_parameter_space_mapping_pipeline" / "outputs"
TIMELINE = PIPE / "i3da_final_calibrated.csv"
DESC = PIPE / "i3da_final_descriptors.csv"
OUT = HERE / "figure_slide"
OUT.mkdir(exist_ok=True)
sys.path.insert(0, str(PIPE.parent / "src"))
from cre.glide import GlideTimeline, DEFAULT_GLIDE_S  # noqa: E402
GLIDE_S = DEFAULT_GLIDE_S

INK, MUTED = "#1C2230", "#6B7385"
VOICES = ["violin_1", "violin_2", "viola", "cello"]
LABEL = {"violin_1": "Vln I", "violin_2": "Vln II", "viola": "Vla", "cello": "Vc"}
COLOR = {"violin_1": "#1f77b4", "violin_2": "#2ca02c",
         "viola": "#e07b00", "cello": "#c0392b"}
MARK = {"violin_1": "o", "violin_2": "s", "viola": "D", "cello": "^"}
# velocity media normalizzata -> segno di dinamica della partitura (45 pp, 63 p, 81 mp, 126 f, 127 ff)
DYNAMIC = {0.25: "pp", 0.375: "p", 0.5: "mp", 0.75: "f", 0.875: "ff"}
PC_NAME = ["C", "C♯", "D", "E♭", "E", "F", "F♯", "G", "A♭", "A", "B♭", "B"]

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial Unicode MS", "Arial", "DejaVu Sans"],
    "font.size": 15,
    "axes.edgecolor": "#3A4255", "axes.labelcolor": INK, "text.color": INK,
    "xtick.color": "#3A4255", "ytick.color": "#3A4255",
    "figure.facecolor": "white", "savefig.facecolor": "white",
})

tl = pd.read_csv(TIMELINE)
desc = pd.read_csv(DESC)
EVENTS = sorted(tl["timestamp_s"].unique())

# Anello di R2: prima della calibrazione ogni voce sta su un cerchio di raggio
# s = 1 + kappa (1/2 - v_mean) attorno all'ascoltatore. La calibrazione globale fa
# x -> c (x - mu) e lascia y: il cerchio diventa un'ellisse di centro (-c mu, 0) e
# semiassi (c s, s), su cui le posizioni calibrate cadono esattamente.
# c e mu si ricavano dal confronto fra timeline grezza e calibrata (fit lineare esatto).
KAPPA = 0.3
_raw = pd.read_csv(PIPE / "i3da_final_raw.csv").sort_values(["timestamp_s", "object_index"])
_cal = tl.sort_values(["timestamp_s", "object_index"])
CAL_C, CAL_B = np.polyfit(_raw["x"].to_numpy(), _cal["x"].to_numpy(), 1)
S_R2 = np.array([1 + KAPPA * (0.5 - desc.loc[desc["time_s"] == e, "mean_velocity"].iloc[0])
                 for e in EVENTS])


SHOW_CALIB_CHART = False
SHOW_3D = False
VIEW3D_ELEV, VIEW3D_AZIM = 22, -62     # camera fissa, obliqua da davanti a destra


def draw_3d(ax, t_s: float) -> None:
    """Vista 3D della geometria delle regole: le quattro voci come vertici di un solido
    (spigoli e facce trasparenti), il piano dell'ascoltatore z = 0 con l'anello di R2.
    Qui z NON è tagliata: si vede l'altezza calcolata dalle regole, anche sotto il piano;
    le voci sotto il piano sono più chiare."""
    from itertools import combinations
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    gt = _gt_noclip()
    P = {v: np.array(gt.position(v, t_s)) for v in VOICES}
    # piano dell'ascoltatore e anello di R2
    sq = np.array([[-1.1, -1.1, 0], [1.1, -1.1, 0], [1.1, 1.1, 0], [-1.1, 1.1, 0]])
    ax.add_collection3d(Poly3DCollection([sq], facecolor="#E9EDF3", edgecolor="#C9D0DA",
                                         alpha=0.30, lw=0.8))
    th = np.linspace(0, 2 * np.pi, 181)
    s = r2_scale(t_s)
    ax.plot(CAL_B + CAL_C * s * np.cos(th), s * np.sin(th), 0 * th, color="0.55", lw=1.0,
            ls="--")
    # ascoltatore: testa e naso verso il fronte
    ax.scatter([0], [0], [0], s=90, c="white", edgecolors=INK, linewidths=1.2, depthshade=False)
    ax.plot([0, 0], [0.08, 0.28], [0, 0], color=INK, lw=2.2)
    ax.text(0, 1.32, 0, "front", fontsize=11, color=MUTED, ha="center")
    # solido dell'accordo
    pts = np.array([P[v] for v in VOICES])
    faces = [pts[list(c)] for c in combinations(range(4), 3)]
    ax.add_collection3d(Poly3DCollection(faces, facecolor="#8FA3BF", edgecolor="none",
                                         alpha=0.10))
    for i, j in combinations(range(4), 2):
        ax.plot(*zip(pts[i], pts[j]), color="#5A6B85", lw=1.1, alpha=0.8)
    for v in VOICES:
        x, y, z = P[v]
        below = z < 0
        ax.scatter([x], [y], [z], s=150, marker=MARK[v], c=COLOR[v],
                   edgecolors=INK, linewidths=0.8, alpha=0.6 if below else 1.0,
                   depthshade=False)
        ax.plot([x, x], [y, y], [0, z], color=COLOR[v], lw=0.9, ls=":", alpha=0.8)
    ax.set_xlim(-1.1, 1.1); ax.set_ylim(-1.1, 1.1); ax.set_zlim(-1.1, 1.1)
    ax.set_box_aspect((1, 1, 0.9), zoom=1.28)
    ax.view_init(elev=VIEW3D_ELEV, azim=VIEW3D_AZIM)
    ax.set_xticks([-1, 0, 1]); ax.set_yticks([-1, 0, 1]); ax.set_zticks([-1, 0, 1])
    ax.set_xticklabels([]); ax.set_yticklabels([]); ax.set_zticklabels([])
    ax.tick_params(length=0)
    for a in (ax.xaxis, ax.yaxis, ax.zaxis):
        a.pane.set_facecolor((1, 1, 1, 0)); a.pane.set_edgecolor("#D5DAE2")
        a._axinfo["grid"]["color"] = (0.9, 0.9, 0.92, 1)
    ax.set_xlabel("x", fontsize=11, color=MUTED, labelpad=-14)
    ax.set_ylabel("y", fontsize=11, color=MUTED, labelpad=-14)
    ax.set_zlabel("z", fontsize=11, color=MUTED, labelpad=-14)
    ax.set_title("3D view", fontsize=17, pad=-4)


_GT_NOCLIP = {}


def _gt_noclip():
    key = (GLIDE_S, id(tl))
    if key not in _GT_NOCLIP:
        _GT_NOCLIP.clear()
        _GT_NOCLIP[key] = GlideTimeline(tl, glide_s=GLIDE_S, clip=False)
    return _GT_NOCLIP[key]
_CHART = {}


def use_timeline(kind: str) -> None:
    """'calibrated' (default, quella inviata a Nuendo) o 'raw' (solo le regole R1-R3).

    Con 'raw' l'anello di R2 torna un cerchio centrato sull'ascoltatore.
    """
    global tl, CAL_C, CAL_B
    if kind == "raw":
        tl = _raw.copy()
        CAL_C, CAL_B = 1.0, 0.0
    else:
        tl = pd.read_csv(TIMELINE)
        CAL_C, CAL_B = np.polyfit(_raw["x"].to_numpy(), _cal["x"].to_numpy(), 1)
    _GT.clear()


def draw_calib_chart(fig, t_s: float) -> None:
    """Centro della scena (media di x sulle quattro voci) per accordo, prima e dopo la
    calibrazione, come la figura di calibrazione del paper; punto sull'accordo corrente."""
    if not _CHART:
        ev = np.array(EVENTS)
        _CHART["t"] = ev
        _CHART["raw"] = np.array([_raw.loc[_raw["timestamp_s"] == e, "x"].mean() for e in ev])
        _CHART["cal"] = np.array([_cal.loc[_cal["timestamp_s"] == e, "x"].mean() for e in ev])
    ev, xr, xc = _CHART["t"], _CHART["raw"], _CHART["cal"]
    ax = fig.add_axes([0.435, 0.16, 0.15, 0.56])
    ax.plot(xr, ev, color="0.6", lw=1.4, marker="o", ms=4, zorder=2)
    ax.plot(xc, ev, color="#2166AC", lw=1.6, marker="o", ms=4, zorder=3)
    ax.axvline(0, color="0.8", lw=0.8, zorder=0)
    k = max(i for i, e in enumerate(ev) if e <= t_s + 1e-9)
    ax.plot(xr[k], ev[k], "o", ms=9, mfc="white", mec="0.45", mew=1.5, zorder=4)
    ax.plot(xc[k], ev[k], "o", ms=9, mfc="#2166AC", mec=INK, mew=0.8, zorder=5)
    ax.set_ylim(ev[-1] + 6, ev[0] - 6)           # il tempo scorre verso il basso
    lo = min(xr.min(), xc.min()) - 0.12
    hi = max(xr.max(), xc.max()) + 0.12
    ax.set_xlim(min(lo, -0.6), max(hi, 0.6))
    bar_of = {e: int(desc.loc[desc["time_s"] == e, "measure"].iloc[0]) for e in ev}
    ticks = [ev[0], ev[6], ev[-1]]
    ax.set_yticks(ticks); ax.set_yticklabels([f"bar {bar_of[e]}" for e in ticks], fontsize=11,
                                             color=MUTED)
    ax.tick_params(axis="y", length=0)
    ax.set_xticks([-0.5, 0, 0.5]); ax.tick_params(labelsize=11)
    for s_ in ("top", "right", "left"):  # solo l'asse x
        ax.spines[s_].set_visible(False)
    ax.set_title("Scene centre x", fontsize=15, pad=8)
    ax.text(xr[0] - 0.04, ev[0] - 2.5, "rules", fontsize=12, color="0.45", ha="right")
    ax.text(xc[0] + 0.04, ev[0] - 2.5, "calibrated", fontsize=12, color="#2166AC", ha="left")


def r2_scale(t_s: float) -> float:
    """Raggio di R2 al tempo t, con la stessa rampa delle posizioni."""
    k, a = _gt().segment(t_s)
    if k <= 0:
        return float(S_R2[max(k, 0)])
    return float(S_R2[k - 1] + a * (S_R2[k] - S_R2[k - 1]))
END_S = EVENTS[-1] + 4.0 + 2.0  # fine della battuta 25 (100 s) + 2 s di coda


_GT = {}


def _gt():
    if GLIDE_S not in _GT:
        _GT[GLIDE_S] = GlideTimeline(tl, glide_s=GLIDE_S, clip=True)
    return _GT[GLIDE_S]


def note_name(midi: int) -> str:
    return f"{PC_NAME[midi % 12]}{midi // 12 - 1}"


def state_at(t_s: float):
    """Posizioni inviate al tempo t_s (interpolate, tagliate) e grezze dell'attacco corrente."""
    gt = _gt()
    t_ev = max(e for e in EVENTS if e <= t_s + 1e-9)
    rows = tl[tl["timestamp_s"] == t_ev].set_index("object_id").loc[VOICES]
    sent = pd.DataFrame([gt.position(v, t_s) for v in VOICES], index=VOICES,
                        columns=["x", "y", "z"])
    d = desc[desc["time_s"] == t_ev].iloc[0]
    return t_ev, rows, sent, d


def groups(sent: pd.DataFrame, cols, tol=1e-3):
    """Raggruppa le voci che coincidono nelle colonne date (per le etichette)."""
    out, used = [], set()
    for v in VOICES:
        if v in used:
            continue
        g = [w for w in VOICES if w not in used
             and all(abs(sent.loc[v, c] - sent.loc[w, c]) < tol for c in cols)]
        used.update(g)
        out.append(g)
    return out


def listener_top(ax, r=0.08):
    ax.add_patch(plt.Circle((0, 0), r, fc="white", ec=INK, lw=1.2, zorder=3))
    ax.add_patch(plt.Polygon([[-0.045, r * 0.9], [0.045, r * 0.9], [0, r + 0.08]],
                             fc=INK, ec=INK, lw=0.5, zorder=3))


def draw(fig, t_s: float, show_progress=True, footnote_y=0.115, bottom=0.05, top=0.86,
         minimal=False):
    """minimal=True: niente didascalie, solo "Bar N" in alto a destra (video con partitura)."""
    fig.clf()
    t_ev, raw, sent, d = state_at(t_s)
    pitches = [int(p) for p in str(d["pitches"]).split(",")]
    n_pc = len(str(d["pcs"]).split(","))

    ncol = 3 if SHOW_3D else 2
    gs = fig.add_gridspec(2, ncol, height_ratios=[1, 0.035], hspace=0.18,
                          wspace=0.08 if SHOW_3D else 0.12,
                          left=0.02 if SHOW_3D else 0.04, right=0.99 if SHOW_3D else 0.98,
                          top=top, bottom=bottom)
    ax_top = fig.add_subplot(gs[0, 0])
    ax_front = fig.add_subplot(gs[0, 1])
    if SHOW_3D:
        draw_3d(fig.add_subplot(gs[0, 2], projection="3d"), t_s)

    # -- vista dall'alto -----------------------------------------------------
    lim = 1.25
    th = np.linspace(0, 2 * np.pi, 361)
    s = r2_scale(t_s)
    ax_top.plot(CAL_B + CAL_C * s * np.cos(th), s * np.sin(th), color="0.6", lw=1.1, ls="--",
                zorder=1)
    ax_top.axhline(0, color="0.88", lw=0.8, zorder=0)
    ax_top.axvline(0, color="0.88", lw=0.8, zorder=0)
    ax_top.add_patch(plt.Rectangle((-lim, -lim), 2 * lim, lim, fc="#F6EEEF", ec="none", zorder=0))
    listener_top(ax_top)
    ax_top.set_xlim(-lim, lim); ax_top.set_ylim(-lim, lim); ax_top.set_aspect("equal")
    ax_top.set_xticks([]); ax_top.set_yticks([])
    ax_top.set_title("Top view" if minimal else "Top view (x, y)", fontsize=17, pad=8)
    ax_top.text(0, lim - 0.04, "front", ha="center", va="top", fontsize=12, color=MUTED)
    ax_top.text(0, -lim + 0.04, "rear", ha="center", va="bottom", fontsize=12, color="#B2182B")
    ax_top.text(-lim + 0.04, 0.03, "L", fontsize=12, color=MUTED, va="bottom")
    ax_top.text(lim - 0.04, 0.03, "R", fontsize=12, color=MUTED, va="bottom", ha="right")
    for v in VOICES:
        ax_top.plot(sent.loc[v, "x"], sent.loc[v, "y"], MARK[v], color=COLOR[v], ms=17,
                    mec=INK, mew=0.8, alpha=0.9, zorder=5)
    for g in groups(sent, ["x", "y"]):
        v = g[0]
        txt = " = ".join(LABEL[w] for w in g)
        ax_top.annotate(txt, (sent.loc[v, "x"], sent.loc[v, "y"]), xytext=(13, 9),
                        textcoords="offset points", fontsize=14,
                        fontweight="bold" if len(g) > 1 else "normal", zorder=6)

    # -- vista frontale --------------------------------------------------------
    zmin = -1.05
    ax_front.add_patch(plt.Rectangle((-lim, zmin), 2 * lim, -zmin, fc="#EEF1F5", ec="none", zorder=0))
    ax_front.axhline(0, color=INK, lw=1.4, zorder=2)
    ax_front.text(lim - 0.04, -0.04, "listener plane  z = 0", fontsize=12, color=MUTED,
                  va="top", ha="right")
    if not minimal:
        fig.text(0.76, footnote_y, "hollow marks: height computed by the rules, below the plane;\n"
                 "filled marks: position sent to Atmos (z clipped to 0)",
                 fontsize=12, color=MUTED, ha="center", va="top")
    ax_front.add_patch(plt.Circle((0, 0), 0.035, fc="white", ec=MUTED, lw=1.0, zorder=1))
    ax_front.set_xlim(-lim, lim); ax_front.set_ylim(zmin, 1.1)
    ax_front.set_aspect("equal")
    ax_front.set_xticks([]); ax_front.set_yticks([0, 0.5, 1])
    ax_front.set_title("Front view" if minimal else "Front view (x, z)", fontsize=17, pad=8)
    for v in VOICES:
        zr = float(raw.loc[v, "z"])
        x = sent.loc[v, "x"]
        arrived = abs(sent.loc[v, "x"] - max(-1, min(1, float(raw.loc[v, "x"])))) < 1e-6
        if zr < 0 and arrived:
            ax_front.plot([x, x], [zr, 0], color=COLOR[v], lw=1.2, ls=":", zorder=3)
            ax_front.plot(x, zr, MARK[v], mfc="none", mec=COLOR[v], ms=13, mew=1.4, zorder=3)
        ax_front.plot(x, sent.loc[v, "z"], MARK[v], color=COLOR[v], ms=17,
                      mec=INK, mew=0.8, alpha=0.9, zorder=5)
    fg = sorted(groups(sent, ["x", "z"]), key=lambda g: sent.loc[g[0], "x"])
    placed = []   # (x, z, livello) delle etichette già messe
    for g in fg:
        v = g[0]
        x, z = sent.loc[v, "x"], sent.loc[v, "z"]
        txt = " = ".join(LABEL[w] for w in g)
        near = [p for p in placed if abs(p[0] - x) < 0.5 and abs(p[1] - z) < 0.3]
        if near:
            off, ha = (14, -5), "left"          # quote diverse: etichetta a destra
        else:
            lvl = (near[-1][2] + 1) % 2 if near else 0
            off, ha = (-8, 14 + 22 * lvl), "center"
            placed.append((x, z, lvl))
            off = off
        if ha == "left":
            placed.append((x, z, 0))
        ax_front.annotate(txt, (x, z), xytext=off, ha=ha,
                          textcoords="offset points", fontsize=14,
                          fontweight="bold" if len(g) > 1 else "normal", zorder=6)

    # -- intestazione ----------------------------------------------------------
    if minimal:
        bar = int(min(24, max(0, t_s // 4.0))) + 1      # la battuta del cursore in partitura
        fig.text(0.98, 0.95, f"Bar {bar}", fontsize=22, ha="right", va="center", color=INK)
        # tensione e dinamica dell'accordo che suona (cambiano sull'attacco, non sulla rampa)
        d_now = desc[desc["time_s"] <= t_s + 1e-9].iloc[-1]
        v = float(d_now["mean_velocity"])
        dyn = DYNAMIC.get(round(v, 3), "")
        if SHOW_CALIB_CHART:
            draw_calib_chart(fig, t_s)
        fig.text(0.02, 0.95, f"Tension  t = {d_now['tension_t']:.2f}        "
                 f"Dynamics  {dyn}  (v̄ = {v:.2f})", fontsize=19,
                 ha="left", va="center", color=INK)
        return
    target = pd.DataFrame({"x": raw["x"].clip(-1, 1), "y": raw["y"].clip(-1, 1),
                           "z": raw["z"].clip(0, 1)})
    n_coinc = sum(len(g) - 1 for g in groups(target, ["x", "y", "z"]))
    fig.text(0.04, 0.95, f"Bar {int(d['measure'])}   ·   t = {t_ev:.0f} s", fontsize=22,
             fontweight="bold", va="center")
    chord = "  ".join(note_name(p) for p in pitches)
    fig.text(0.04, 0.905, f"{chord}   ·   {n_pc} pitch classes   ·   tension t = {d['tension_t']:.2f}"
             f"   ·   mean velocity {d['mean_velocity']:.2f}", fontsize=15, color=MUTED, va="center")
    if n_pc < 4:
        msg = ("octave doubling: two voices share an angle" +
               ("; both clipped to z = 0, so they coincide" if n_coinc else "; separated only in height"))
        fig.text(0.98, 0.95, msg, fontsize=14, color="#B2182B", ha="right", va="center")
    else:
        fig.text(0.98, 0.95, "four pitch classes: four separate objects", fontsize=14,
                 color="#1B7837", ha="right", va="center")

    # -- barra del tempo ---------------------------------------------------------
    if show_progress:
        axp = fig.add_subplot(gs[1, :])
        axp.set_xlim(0, END_S); axp.set_ylim(0, 1)
        axp.barh(0.5, t_s, height=1, color="#C9D2E0")
        for e in EVENTS:
            axp.axvline(e, color=INK, lw=0.8)
        axp.set_xticks(EVENTS); axp.set_xticklabels([f"{int(e)}" for e in EVENTS], fontsize=11)
        axp.set_yticks([])
        for s in ["top", "right", "left"]:
            axp.spines[s].set_visible(False)


def render_video(fps: int, audio: Path | None):
    W, H, DPI = 1920, 1080, 100
    fig = plt.figure(figsize=(W / DPI, H / DPI), dpi=DPI)
    silent = OUT / "positions_animation_silent.mp4"
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba",
           "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", str(silent)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    n = int(round(END_S * fps))
    for i in range(n):
        draw(fig, i / fps)
        fig.canvas.draw()
        proc.stdin.write(fig.canvas.buffer_rgba().tobytes())
    proc.stdin.close(); proc.wait()
    plt.close(fig)
    print("scritto", silent)
    if audio:
        out = OUT / "positions_animation.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(silent), "-i", str(audio),
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest", str(out)],
                       check=True)
        print("scritto", out)


def render_stills():
    for t in (0.0, 8.0):
        fig = plt.figure(figsize=(19.2, 10.8), dpi=100)
        draw(fig, t + GLIDE_S + 0.5, show_progress=False)
        p = OUT / f"positions_bar{int(state_at(t)[3]['measure'])}.png"
        fig.savefig(p, dpi=100)
        plt.close(fig)
        print("scritto", p)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--fps", type=int, default=25)
    ap.add_argument("--glide-ms", type=float, default=DEFAULT_GLIDE_S * 1000)
    ap.add_argument("--audio", type=Path, default=None)
    ap.add_argument("--stills", action="store_true")
    a = ap.parse_args()
    GLIDE_S = a.glide_ms / 1000.0
    render_stills()
    if not a.stills:
        render_video(a.fps, a.audio)
