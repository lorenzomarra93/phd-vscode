"""Profilo morfologico di un file audio (versione 0.1, 12 ottobre 2026).

Uso:  python analizza.py FILE.wav CARTELLA_USCITA
Uscite: <nome>_profilo.json (serie a 25 Hz + eventi + riassunto), <nome>_profilo.png (grafico).

Descrittori scelti per la validazione percettiva disponibile (Czedik-Eysenberg & Reuter, DAGA 2025):
brillantezza = sharpness DIN 45692 (MoSQITo), controllo col centroide spettrale;
ruvidità = roughness Daniel & Weber (MoSQITo); percussività = differenza di energia percussiva/armonica
dopo separazione con filtro mediano (Fitzgerald 2010); rumorosità = piattezza spettrale e armonicità (Praat);
intensità = loudness ISO 532-1 variabile nel tempo; eventi = attacchi; sezioni = novità (Foote 2000).
In più, per file stereo: correlazione fra i canali e bilanciamento (immagine propria del suono).
"""
import json, sys, time
from pathlib import Path
import numpy as np
import soundfile as sf
import librosa
import parselmouth
from mosqito.sq_metrics import loudness_zwtv, sharpness_din_from_loudness, roughness_dw

FPS = 25                       # frequenza del profilo (valori al secondo)
MPEG7 = {"centroide": "AudioSpectrumCentroid", "piattezza_db": "AudioSpectrumFlatness (in dB)",
         "armonicita": "AudioHarmonicity", "loudness": "AudioPower (approssimato, qui loudness ISO 532-1)"}


def su_griglia(t_src, v_src, t_dst):
    """Riporta una serie (tempi propri) sulla griglia comune a 25 Hz."""
    v_src = np.nan_to_num(np.asarray(v_src, float))
    return np.interp(t_dst, np.asarray(t_src, float), v_src)


def novita_foote(feat, k=12):
    """Curva di novità di Foote su matrice di auto-somiglianza (feat: dimensioni x frame)."""
    f = (feat - feat.mean(1, keepdims=True)) / (feat.std(1, keepdims=True) + 1e-9)
    f = f / (np.linalg.norm(f, axis=0, keepdims=True) + 1e-9)
    S = f.T @ f
    g = np.outer(np.r_[np.ones(k), -np.ones(k)], np.r_[np.ones(k), -np.ones(k)])
    g *= np.outer(np.hanning(2 * k), np.hanning(2 * k))
    n = S.shape[0]; nov = np.zeros(n)
    Sp = np.pad(S, k, mode="edge")
    for i in range(n):
        nov[i] = (Sp[i:i + 2 * k, i:i + 2 * k] * g).sum()
    nov = np.maximum(nov, 0)
    return nov / (nov.max() + 1e-9)


def analizza(percorso, uscita):
    t_start = time.time()
    percorso, uscita = Path(percorso), Path(uscita); uscita.mkdir(parents=True, exist_ok=True)
    x2, sr = sf.read(percorso, always_2d=True)
    mono = x2.mean(1).astype(np.float64)
    dur = len(mono) / sr
    hop = sr // FPS; n_fft = 4096
    t = np.arange(int(dur * FPS)) / FPS

    # --- spettro e descrittori di librosa -------------------------------------------------
    S = np.abs(librosa.stft(mono, n_fft=n_fft, hop_length=hop))
    tl = librosa.frames_to_time(np.arange(S.shape[1]), sr=sr, hop_length=hop)
    centroide = librosa.feature.spectral_centroid(S=S, sr=sr)[0]
    piattezza = librosa.feature.spectral_flatness(S=S)[0]
    rolloff = librosa.feature.spectral_rolloff(S=S, sr=sr, roll_percent=0.85)[0]
    # percussività: separazione armonico/percussiva, differenza di energia in dB per frame
    H, P = librosa.decompose.hpss(S, margin=1.0)
    eH = (H ** 2).sum(0); eP = (P ** 2).sum(0)
    percussivita = 10 * np.log10(eP + 1e-12) - 10 * np.log10(eH + 1e-12)
    rms = librosa.feature.rms(S=S, frame_length=n_fft)[0]
    rms_db = 20 * np.log10(rms + 1e-9)

    # --- descrittori percettivi (MoSQITo) ------------------------------------------------
    N, N_spec, bark, tN = loudness_zwtv(mono, sr, field_type="free")
    Sh = sharpness_din_from_loudness(N, N_spec)
    if isinstance(Sh, tuple): Sh = Sh[0]
    R, _, _, tR = roughness_dw(mono, sr, overlap=0.5)

    # --- armonicità (Praat) ---------------------------------------------------------------
    snd = parselmouth.Sound(mono, sampling_frequency=sr)
    hnr = snd.to_harmonicity_cc(time_step=1 / FPS)
    hnr_v = hnr.values[0]; hnr_v[hnr_v < -100] = np.nan
    th = hnr.xs()

    # --- immagine stereo propria ----------------------------------------------------------
    if x2.shape[1] > 1:
        L = x2[:, 0]; Rr = x2[:, 1]; w = n_fft
        corr, bil = [], []
        for i in range(len(t)):
            a = int(t[i] * sr); seg_l = L[a:a + w]; seg_r = Rr[a:a + w]
            if len(seg_l) < 64 or seg_l.std() < 1e-6 or seg_r.std() < 1e-6:
                corr.append(np.nan); bil.append(0.0); continue
            corr.append(np.corrcoef(seg_l, seg_r)[0, 1])
            el, er = (seg_l ** 2).sum(), (seg_r ** 2).sum()
            bil.append((er - el) / (er + el + 1e-12))     # -1 sinistra, +1 destra
    else:
        corr = np.ones(len(t)); bil = np.zeros(len(t))

    serie = {
        "loudness_sone": su_griglia(tN, N, t),
        "sharpness_acum": su_griglia(tN, Sh, t),
        "roughness_asper": su_griglia(tR, R, t),
        "centroide_hz": su_griglia(tl, centroide, t),
        "rolloff85_hz": su_griglia(tl, rolloff, t),
        "piattezza_db": su_griglia(tl, 10 * np.log10(piattezza + 1e-12), t),
        "percussivita_db": su_griglia(tl, percussivita, t),
        "armonicita_db": su_griglia(th, np.nan_to_num(hnr_v, nan=-10.0), t),
        "rms_db": su_griglia(tl, rms_db, t),
        "correlazione_lr": np.nan_to_num(np.array(corr, float), nan=1.0),
        "bilanciamento_lr": np.array(bil, float),
    }

    # --- eventi (attacchi) e sezioni (novità) -------------------------------------------
    oenv = librosa.onset.onset_strength(S=librosa.amplitude_to_db(S, ref=np.max), sr=sr, hop_length=hop)
    onsets = librosa.onset.onset_detect(onset_envelope=oenv, sr=sr, hop_length=hop, units="time", backtrack=True)
    onsets = [o for i, o in enumerate(onsets) if i == 0 or o - onsets[i - 1] >= 0.25]
    mfcc = librosa.feature.mfcc(S=librosa.power_to_db(librosa.feature.melspectrogram(S=S ** 2, sr=sr)), n_mfcc=20)
    nov = novita_foote(np.vstack([mfcc, np.log1p(centroide)[None], piattezza[None]]), k=int(1.0 * FPS))
    kk = int(1.0 * FPS)
    nov[:kk // 2] = 0; nov[-(kk // 2):] = 0          # i bordi del file non sono confini
    picchi = librosa.util.peak_pick(nov, pre_max=FPS // 2, post_max=FPS // 2, pre_avg=FPS, post_avg=FPS, delta=0.1, wait=FPS)
    sezioni = [round(float(tl[p]), 2) for p in picchi]

    confini = [0.0] + list(onsets) + [dur]
    eventi = []
    for a, b in zip(confini[:-1], confini[1:]):
        if b - a < 0.1: continue
        m = (t >= a) & (t < b)
        if not m.any(): continue
        seg_rms = serie["rms_db"][m]
        ev = {"inizio": round(a, 3), "fine": round(b, 3),
              "attacco_s": round(float(np.argmax(seg_rms) / FPS), 3)}
        for k in ("loudness_sone", "sharpness_acum", "roughness_asper", "centroide_hz", "piattezza_db",
                  "percussivita_db", "armonicita_db", "correlazione_lr"):
            ev[k] = round(float(np.mean(serie[k][m])), 4)
        eventi.append(ev)

    riassunto = {k: {"media": round(float(np.mean(v)), 4), "min": round(float(np.min(v)), 4),
                     "max": round(float(np.max(v)), 4), "dev_std": round(float(np.std(v)), 4)}
                 for k, v in serie.items()}
    profilo = {"file": str(percorso), "durata_s": round(dur, 3), "sr": sr, "canali": int(x2.shape[1]),
               "frequenza_profilo_hz": FPS, "corrispondenze_mpeg7": MPEG7,
               "riassunto": riassunto, "sezioni_s": sezioni, "eventi": eventi,
               "serie": {k: [round(float(z), 4) for z in v] for k, v in serie.items()},
               "tempo_calcolo_s": round(time.time() - t_start, 1)}
    base = uscita / (percorso.stem.replace(" ", "_") + "_profilo")
    base.with_suffix(".json").write_text(json.dumps(profilo, indent=1, ensure_ascii=False))

    # --- grafico ---------------------------------------------------------------------------
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    pannelli = [("loudness_sone", "Intensità (sone)"), ("sharpness_acum", "Brillantezza: sharpness (acum)"),
                ("centroide_hz", "Centroide (Hz)"), ("roughness_asper", "Ruvidità (asper)"),
                ("percussivita_db", "Percussività (dB perc.−arm.)"), ("piattezza_db", "Piattezza spettrale (dB)"),
                ("armonicita_db", "Armonicità (dB)"), ("correlazione_lr", "Correlazione L/R")]
    fig, ax = plt.subplots(len(pannelli) + 1, 1, figsize=(13, 2 + 1.25 * len(pannelli)), sharex=True)
    M = librosa.power_to_db(librosa.feature.melspectrogram(S=S ** 2, sr=sr, n_mels=128), ref=np.max)
    librosa.display.specshow(M, sr=sr, hop_length=hop, x_axis="time", y_axis="mel", ax=ax[0], cmap="magma")
    ax[0].set_title(f"{percorso.name}: spettrogramma, attacchi (bianco) e confini di sezione (ciano)")
    for i, (k, nome) in enumerate(pannelli, start=1):
        ax[i].plot(t, serie[k], lw=1.1); ax[i].set_ylabel(nome, rotation=0, ha="right", va="center", fontsize=8)
    for a in ax:
        for o in onsets: a.axvline(o, color="w" if a is ax[0] else "0.75", lw=0.6)
        for s_ in sezioni: a.axvline(s_, color="c", lw=1.4)
    ax[-1].set_xlabel("tempo (s)"); fig.tight_layout(); fig.savefig(base.with_suffix(".png"), dpi=110)
    return profilo


if __name__ == "__main__":
    import librosa.display  # noqa: F401
    p = analizza(sys.argv[1], sys.argv[2])
    print(f"durata {p['durata_s']} s, eventi {len(p['eventi'])}, sezioni {p['sezioni_s']}, calcolo {p['tempo_calcolo_s']} s")
    for k, v in p["riassunto"].items():
        print(f"  {k:18s} media {v['media']:9.3f}  min {v['min']:9.3f}  max {v['max']:9.3f}  dev {v['dev_std']:8.3f}")
