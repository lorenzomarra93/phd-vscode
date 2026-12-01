#!/usr/bin/env python3
"""Test: spazio + spettro su un film 5.1 intero, poi clustering.

Legge il WAV a blocchi di 1 s (il film non sta in memoria), calcola per ogni
finestra i descrittori spaziali della pipeline (baricentro e spread con i
vettori ITU di multichannel_motion_analysis.py, più quote per zona e
correlazioni fra canali) e alcuni descrittori spettrali (centroide, bande,
contrasto spettrale fronte/surround). Poi standardizza, sceglie k con la
silhouette e descrive i cluster.

Uso:
    python test_cluster_spazio_spettro.py --wav film_51.wav --outdir cartella
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import soundfile as sf
from scipy.ndimage import median_filter
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "02_analysis_pipeline/scripts/01_multichannel_analysis"))
from multichannel_motion_analysis import build_vectors  # noqa: E402

ORDER = ("L", "R", "C", "LFE", "Ls", "Rs")
EPS = 1e-12
GATE_DB = -60.0
NFFT = 4096
BANDS = ((20, 250), (250, 2000), (2000, 20000))


def spettro_medio(x: np.ndarray, fs: int) -> tuple[np.ndarray, np.ndarray]:
    """Spettro di potenza medio della finestra (frame di NFFT, Hann, metà sovrapposti)."""
    hop = NFFT // 2
    win = np.hanning(NFFT)
    frames = [x[i:i + NFFT] * win for i in range(0, len(x) - NFFT + 1, hop)]
    P = np.mean(np.abs(np.fft.rfft(np.array(frames), axis=1)) ** 2, axis=0)
    f = np.fft.rfftfreq(NFFT, 1 / fs)
    return f, P


def correlazione(a: np.ndarray, b: np.ndarray) -> float:
    """Correlazione fra due canali; NaN se uno dei due è muto."""
    if a.std() < 1e-9 or b.std() < 1e-9:
        return np.nan
    return float(np.corrcoef(a, b)[0, 1])


def centroide(f: np.ndarray, P: np.ndarray) -> float:
    m = f >= 20
    return float(np.sum(f[m] * P[m]) / (np.sum(P[m]) + EPS))


def analizza(wav: Path) -> pd.DataFrame:
    info = sf.info(str(wav))
    fs = info.samplerate
    coords, labels = build_vectors(ORDER, use_itu=True)
    idx = {lab: i for i, lab in enumerate(ORDER)}
    main = [idx[lab] for lab in labels]
    rows = []
    for k, blk in enumerate(sf.blocks(str(wav), blocksize=fs, dtype="float32", fill_value=None)):
        if len(blk) < fs // 2:
            break
        rms = np.sqrt(np.mean(blk.astype(np.float64) ** 2, axis=0) + EPS)
        livello = 20 * np.log10(np.sqrt(np.sum(rms[main] ** 2)) + EPS)
        r = {"t": k, "livello_db": livello}
        if livello < GATE_DB:
            r["silenzio"] = True
            rows.append(r)
            continue
        # spazio, come la pipeline: pesi = RMS dei canali principali
        E = rms[main]
        w = E / E.sum()
        c = (w[:, None] * coords).sum(axis=0)
        r["x_lr"], r["y_fb"] = float(c[0]), float(c[1])
        r["spread"] = float(np.sqrt(np.sum(w * np.linalg.norm(coords - c, axis=1) ** 2)))
        en = rms ** 2
        tot = en[main].sum()
        r["quota_C"] = en[idx["C"]] / tot
        r["quota_surround"] = (en[idx["Ls"]] + en[idx["Rs"]]) / tot
        r["lfe_rel_db"] = 10 * np.log10(en[idx["LFE"]] / tot + EPS)
        r["corr_LR"] = correlazione(blk[:, idx["L"]], blk[:, idx["R"]])
        r["corr_LsRs"] = correlazione(blk[:, idx["Ls"]], blk[:, idx["Rs"]])
        # spettro del mix (canali principali sommati)
        mono = blk[:, main].sum(axis=1)
        f, P = spettro_medio(mono, fs)
        r["centroide_hz"] = centroide(f, P)
        totP = P[(f >= 20)].sum() + EPS
        for (a, b), nome in zip(BANDS, ("grave", "medio", "acuto")):
            r[f"quota_{nome}"] = P[(f >= a) & (f < b)].sum() / totP
        # spettro e spazio: contrasto fronte/surround (come l'OSS di Murtezaoglu)
        front = blk[:, [idx["L"], idx["R"], idx["C"]]].sum(axis=1)
        surr = blk[:, [idx["Ls"], idx["Rs"]]].sum(axis=1)
        if 20 * np.log10(np.sqrt(np.mean(surr.astype(np.float64) ** 2)) + EPS) > GATE_DB:
            cf = centroide(*spettro_medio(front, fs))
            cs = centroide(*spettro_medio(surr, fs))
            r["oss_front_surr"] = float(np.log2(cf / (cs + EPS)))
        else:
            r["oss_front_surr"] = np.nan
        r["silenzio"] = False
        rows.append(r)
        if k % 1800 == 0:
            print(f"  {k // 60} min", flush=True)
    return pd.DataFrame(rows)


FEATURES = ["x_lr", "y_fb", "spread", "quota_C", "quota_surround", "lfe_rel_db",
            "corr_LR", "log_centroide", "quota_grave", "quota_acuto", "oss_front_surr"]


def clusterizza(df: pd.DataFrame, outdir: Path) -> pd.DataFrame:
    d = df[~df["silenzio"]].copy()
    d["log_centroide"] = np.log2(d["centroide_hz"])
    d["oss_front_surr"] = d["oss_front_surr"].fillna(d["oss_front_surr"].median())
    X = StandardScaler().fit_transform(d[FEATURES])
    rng = np.random.default_rng(0)
    sample = rng.choice(len(X), size=min(4000, len(X)), replace=False)
    scores = {}
    for k in range(3, 9):
        lab = KMeans(n_clusters=k, n_init=10, random_state=0).fit_predict(X)
        scores[k] = silhouette_score(X[sample], lab[sample])
    k_best = max(scores, key=scores.get)
    km = KMeans(n_clusters=k_best, n_init=20, random_state=0).fit(X)
    d["cluster"] = km.labels_
    # etichette levigate (5 s) per i segmenti
    d["cluster_liscio"] = median_filter(d["cluster"].to_numpy(), size=5, mode="nearest")
    (outdir / "silhouette.txt").write_text(
        "\n".join(f"k={k}: {s:.3f}" for k, s in scores.items()) + f"\nscelto k={k_best}\n")
    pca = PCA(n_components=2).fit(X)
    Z = pca.transform(X)
    fig, ax = plt.subplots(figsize=(7, 6))
    for c in sorted(d["cluster"].unique()):
        m = d["cluster"].to_numpy() == c
        ax.scatter(Z[m, 0], Z[m, 1], s=3, alpha=0.4, label=f"C{c}")
    ax.set_xlabel(f"PC1 ({pca.explained_variance_ratio_[0]:.0%})")
    ax.set_ylabel(f"PC2 ({pca.explained_variance_ratio_[1]:.0%})")
    ax.legend(markerscale=4)
    fig.tight_layout()
    fig.savefig(outdir / "pca_cluster.png", dpi=130)
    plt.close(fig)
    load = pd.DataFrame(pca.components_.T, index=FEATURES, columns=["PC1", "PC2"])
    load.round(2).to_csv(outdir / "pca_pesi.csv")
    return d


def segmenti(d: pd.DataFrame) -> pd.DataFrame:
    lab = d["cluster_liscio"].to_numpy()
    t = d["t"].to_numpy()
    seg, start = [], 0
    for i in range(1, len(lab) + 1):
        if i == len(lab) or lab[i] != lab[start] or t[i] - t[i - 1] > 1:
            seg.append((lab[start], t[start], t[i - 1] + 1))
            start = i
    s = pd.DataFrame(seg, columns=["cluster", "inizio_s", "fine_s"])
    s["durata_s"] = s["fine_s"] - s["inizio_s"]
    return s


def hms(sec: float) -> str:
    sec = int(sec)
    return f"{sec // 3600}:{sec % 3600 // 60:02d}:{sec % 60:02d}"


def report(df: pd.DataFrame, d: pd.DataFrame, outdir: Path) -> None:
    prof = d.groupby("cluster").agg(
        quota_tempo=("t", lambda s: len(s) / len(d)),
        livello_db=("livello_db", "mean"),
        x_lr=("x_lr", "mean"), y_fb=("y_fb", "mean"), spread=("spread", "mean"),
        quota_C=("quota_C", "mean"), quota_surround=("quota_surround", "mean"),
        lfe_rel_db=("lfe_rel_db", "mean"), corr_LR=("corr_LR", "mean"),
        centroide_hz=("centroide_hz", "median"), quota_grave=("quota_grave", "mean"),
        quota_acuto=("quota_acuto", "mean"), oss_front_surr=("oss_front_surr", "median"),
    )
    prof.round(3).to_csv(outdir / "profili_cluster.csv")
    s = segmenti(d)
    s.to_csv(outdir / "segmenti.csv", index=False)
    righe = ["Profili dei cluster (medie; centroide e OSS mediane)", prof.round(3).to_string(), ""]
    for c in sorted(s["cluster"].unique()):
        top = s[s["cluster"] == c].nlargest(5, "durata_s")
        righe.append(f"C{c}: segmenti più lunghi da ascoltare")
        righe += [f"   {hms(a)} – {hms(b)}  ({int(du)} s)" for a, b, du in
                  top[["inizio_s", "fine_s", "durata_s"]].itertuples(index=False)]
    righe.append(f"\nFinestre silenziose (< {GATE_DB} dB): {int(df['silenzio'].sum())} su {len(df)}")
    (outdir / "riassunto.txt").write_text("\n".join(righe))
    print("\n".join(righe))

    # linea del tempo: cluster lungo il film + spread e quota surround (medie su 30 s)
    fig, axs = plt.subplots(3, 1, figsize=(14, 7), sharex=True)
    tt = d["t"] / 60
    axs[0].scatter(tt, d["cluster_liscio"], c=d["cluster_liscio"], cmap="tab10", s=2, marker="|")
    axs[0].set_ylabel("cluster")
    for col, ax, lab in (("spread", axs[1], "spread"), ("quota_surround", axs[2], "quota surround")):
        ax.plot(tt, d[col].rolling(30, center=True, min_periods=5).mean(), lw=0.8)
        ax.set_ylabel(lab)
    axs[2].set_xlabel("minuti")
    fig.tight_layout()
    fig.savefig(outdir / "linea_del_tempo.png", dpi=130)
    plt.close(fig)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--wav", required=True)
    ap.add_argument("--outdir", required=True)
    a = ap.parse_args()
    out = Path(a.outdir)
    out.mkdir(parents=True, exist_ok=True)
    df = analizza(Path(a.wav))
    df.to_csv(out / "descrittori_1s.csv", index=False)
    d = clusterizza(df, out)
    report(df, d, out)


if __name__ == "__main__":
    main()
