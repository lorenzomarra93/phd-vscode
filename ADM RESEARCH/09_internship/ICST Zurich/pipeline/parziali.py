"""Tracciamento dei parziali e separazione in due strati (versione 0.1, 12 ottobre 2026).

Uso:  python parziali.py FILE.wav CARTELLA_USCITA [risoluzione_hz]
Analisi con Loris (loristrck, modello sinusoidale "reassigned bandwidth-enhanced", Fitz & Haken).
Uscite:
  <nome>_parziali.wav   strato tonale: i parziali stabili risintetizzati
  <nome>_residuo.wav    strato residuo: originale meno strato tonale (rumore, transitori)
  <nome>_parziali.png   grafico dei parziali (tempo x frequenza, colore = ampiezza)
  <nome>_parziali.json  parziali stabili: frequenza media, inizio, fine, ampiezza, rumorosità
"""
import json, sys
from pathlib import Path
import numpy as np
import soundfile as sf
import loristrck as lt

DUR_MIN = 0.15      # s: i parziali più brevi sono frammenti, non strati
AMP_MIN_DB = -75    # dB: soglia di ampiezza media
CONTINUO = True     # aggiunge alla maschera tutto ciò che è continuo nel tempo


def db(a):
    return 20 * np.log10(np.maximum(a, 1e-12))


def tracciamento(percorso, uscita, risoluzione=40.0, finestra=-1):
    percorso, uscita = Path(percorso), Path(uscita); uscita.mkdir(parents=True, exist_ok=True)
    x2, sr = sf.read(percorso, always_2d=True)
    mono = np.ascontiguousarray(x2.mean(1), dtype=np.float64)
    parziali = lt.analyze(mono, float(sr), risoluzione, windowsize=finestra)

    tenuti = []
    for p in parziali:
        durata = p[-1, 0] - p[0, 0]
        amp = db(np.mean(p[:, 2]))
        if durata >= DUR_MIN and amp >= AMP_MIN_DB:
            tenuti.append(p)

    # Separazione nello spettro (maschera), non per sottrazione: la sintesi dei parziali non è in fase
    # con l'originale e sottrarla aggiungerebbe energia. Si tengono le zone dello spettro originale
    # occupate dai parziali tracciati (strato tonale) e il resto (strato residuo).
    import librosa
    n_fft, hop = 4096, 512
    X = librosa.stft(mono, n_fft=n_fft, hop_length=hop)
    tf = librosa.frames_to_time(np.arange(X.shape[1]), sr=sr, hop_length=hop)
    df = sr / n_fft
    M = np.zeros(X.shape, dtype=np.float32)
    for p in tenuti:
        f_frame = np.interp(tf, p[:, 0], p[:, 1], left=np.nan, right=np.nan)
        for j in np.where(~np.isnan(f_frame))[0]:
            b = f_frame[j] / df
            w = max(1.5, 0.006 * f_frame[j] / df)          # maschera più larga in alto (vibrato, deriva)
            lo, hi = int(np.floor(b - w)), int(np.ceil(b + w))
            M[max(lo, 0):min(hi + 1, M.shape[0]), j] = 1.0
    from scipy.ndimage import uniform_filter
    M = np.clip(uniform_filter(M, size=(3, 3)) * 1.5, 0, 1)     # maschera morbida
    if CONTINUO:
        # Secondo criterio, indipendente dal tracciamento: ciò che è continuo nel tempo (righe orizzontali
        # dello spettrogramma) va allo strato tonale (separazione armonica con margine, Driedger et al. 2014).
        mag = np.abs(X)
        from scipy.ndimage import median_filter
        Hm = median_filter(mag, size=(1, 31)); Pm = median_filter(mag, size=(31, 1))
        Mh = (Hm > 2.0 * Pm).astype(np.float32)
        M = np.maximum(M, uniform_filter(Mh, size=(3, 3)))
    tonale = librosa.istft(X * M, hop_length=hop, length=len(mono))
    residuo = librosa.istft(X * (1 - M), hop_length=hop, length=len(mono))
    base = uscita / percorso.stem.replace(" ", "_")
    sf.write(f"{base}_parziali.wav", tonale.astype(np.float32), sr, subtype="PCM_24")
    sf.write(f"{base}_residuo.wav", residuo.astype(np.float32), sr, subtype="PCM_24")

    def energia_db(s): return 10 * np.log10(np.mean(s ** 2) + 1e-20)
    e_orig, e_ton, e_res = energia_db(mono), energia_db(tonale), energia_db(residuo)

    righe = []
    for p in tenuti:
        w = p[:, 2] ** 2
        righe.append({"freq_media_hz": round(float(np.average(p[:, 1], weights=w + 1e-20)), 1),
                      "inizio_s": round(float(p[0, 0]), 3), "fine_s": round(float(p[-1, 0]), 3),
                      "ampiezza_media_db": round(float(db(np.mean(p[:, 2]))), 1),
                      "rumorosita_media": round(float(np.mean(p[:, 4])), 3)})
    righe.sort(key=lambda r: -r["ampiezza_media_db"])
    durate = np.array([r["fine_s"] - r["inizio_s"] for r in righe]) if righe else np.zeros(1)
    riassunto = {"parziali_trovati": len(parziali), "parziali_tenuti": len(tenuti),
                 "tenuti_oltre_2s": int((durate > 2).sum()), "durata_mediana_s": round(float(np.median(durate)), 3),
                 "energia_originale_db": round(e_orig, 1), "energia_tonale_db": round(e_ton, 1),
                 "energia_residuo_db": round(e_res, 1), "risoluzione_hz": risoluzione, "finestra_hz": finestra}
    Path(f"{base}_parziali.json").write_text(json.dumps({"file": str(percorso), "riassunto": riassunto,
                                                        "parziali": righe}, indent=1, ensure_ascii=False))

    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(13, 6))
    for p in tenuti:
        a = db(p[:, 2]); ax.scatter(p[:, 0], p[:, 1], c=a, s=1.2, cmap="inferno", vmin=-80, vmax=-20, linewidths=0)
    ax.set_yscale("log"); ax.set_ylim(40, sr / 2); ax.set_xlim(0, len(mono) / sr)
    ax.set_xlabel("tempo (s)"); ax.set_ylabel("frequenza (Hz)")
    ax.set_title(f"{percorso.name}: {len(tenuti)} parziali stabili (≥ {DUR_MIN}s, ≥ {AMP_MIN_DB} dB), colore = ampiezza")
    ax.set_facecolor("black"); fig.tight_layout(); fig.savefig(f"{base}_parziali.png", dpi=110)
    return riassunto, righe


if __name__ == "__main__":
    ris = float(sys.argv[3]) if len(sys.argv) > 3 else 40.0
    fin = float(sys.argv[4]) if len(sys.argv) > 4 else -1
    r, righe = tracciamento(sys.argv[1], sys.argv[2], ris, fin)
    for k, v in r.items(): print(f"{k:22s} {v}")
    print("i 15 parziali più forti:")
    for x in righe[:15]: print("  ", x)
