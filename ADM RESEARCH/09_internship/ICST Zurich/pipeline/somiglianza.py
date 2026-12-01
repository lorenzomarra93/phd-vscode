"""Due rapporti fra due suoni nel tempo: colore in comune e sincronia (regola 1; versione 2, 16 novembre 2026).

Uso:
  python somiglianza.py PORTANTE.wav SEGUACE.wav USCITA.csv [--t0 0] [--fps 25] [--liscio 1.0] [--gate 50]
         [--finestra-sinc 0.5] [--recupero 2.0] [--soglia-moto 60]

1. COLORE IN COMUNE (0..1). Per ogni istante lo spettro di ciascun suono e' raccolto nelle 24 bande
   critiche dell'udito (scala Bark) e compresso come la loudness (energia^0,23, Zwicker). Le bande piu'
   di 60 dB sotto la piu' forte si scartano. Il profilo si normalizza (conta il colore, non il livello).
   Colore in comune = somma, banda per banda, del minimo fra i due profili: 1 se i suoni occupano le
   stesse bande nelle stesse proporzioni, 0 se occupano bande diverse. E' anche la sovrapposizione
   spettrale che serve allo spazio. Sostituisce "baricentro + piattezza" (versione 1), che crollava
   con un rumore debole (vedi analisi_modulo_somiglianza.md).
   Per SPIEGARE il valore il CSV riporta anche, per ciascun suono: brillantezza (baricentro del profilo,
   in Bark) e rumorosita' (piattezza dello spettro, in dB fra -60 e 0).

2. SINCRONIA (0..1). Dice se i due suoni si muovono insieme nel tempo. Inviluppo d'energia di ciascun
   suono (passa-basso a 25 Hz, quindi risoluzione di circa 20-30 ms), in dB, con pavimento a 60 dB sotto
   il picco. Su una finestra mobile si confrontano le VARIAZIONI dei due inviluppi:
       sincronia = 1 - RMS(dA - dB) / (RMS(dA) + RMS(dB))
   Le variazioni piu' lente di SOGLIA-MOTO (dB al secondo) non contano: le micro-fluttuazioni di un
   rumore e i decadimenti lenti non sono "movimento". Vale 1 se i due inviluppi cambiano insieme, o se sono fermi tutti e due; scende verso 0 se uno ha un
   attacco, un decadimento o una modulazione che l'altro non ha (attacchi sfasati, tremolo indipendente).
   Dopo una caduta risale lentamente (RECUPERO secondi): un attacco sfasato separa per tutta la nota.

Uscita: CSV a FPS righe al secondo, con il tempo di progetto (t0 + t).
"""
import argparse
import csv
import sys

import numpy as np
import soundfile as sf
import librosa
from scipy.signal import butter, sosfiltfilt

N_FFT = 4096
N_BANDE = 24
PAVIMENTO_DB = -60.0
FS_INV = 200          # frequenza dell'inviluppo per la sincronia (Hz)


def bark(f):
    """Traunmueller 1990."""
    return 26.81 * f / (1960.0 + f) - 0.53


def carica(percorso):
    x, sr = sf.read(percorso, always_2d=True)
    return x.mean(axis=1).astype(np.float64), sr


def colore(x, sr, fps):
    """Profilo di loudness per banda critica (normalizzato), brillantezza, piattezza, livello."""
    hop = int(round(sr / fps))
    S = np.abs(librosa.stft(x, n_fft=N_FFT, hop_length=hop, center=True)) ** 2
    f = librosa.fft_frequencies(sr=sr, n_fft=N_FFT)
    z = bark(f)
    E = np.zeros((N_BANDE, S.shape[1]))
    for b in range(N_BANDE):
        m = (z >= b) & (z < b + 1)
        if m.any():
            E[b] = S[m].sum(0)
    E[E < E.max(0) * 10 ** (PAVIMENTO_DB / 10)] = 0.0
    N = E ** 0.23
    p = N / (N.sum(0) + 1e-20)
    brillantezza = (p * (np.arange(N_BANDE) + 0.5)[:, None]).sum(0)
    banda = (f >= 30) & (f <= min(16000, sr / 2))
    P = S[banda] + 1e-20
    Pp = P + P.max(0) * 10 ** (PAVIMENTO_DB / 10)
    piattezza = np.clip(10 * np.log10(np.exp(np.log(Pp).mean(0)) / Pp.mean(0)), PAVIMENTO_DB, 0)
    livello = 10 * np.log10(S.sum(0) + 1e-20)
    return p, brillantezza, piattezza, livello


def inviluppo_db(x, sr):
    """Inviluppo d'energia in dB a FS_INV Hz, passa-basso a 25 Hz, pavimento a 60 dB sotto il picco."""
    sos = butter(2, 25.0, btype="low", fs=sr, output="sos")
    e = np.maximum(sosfiltfilt(sos, x * x), 0.0)
    passo = int(round(sr / FS_INV))
    e = e[::passo]
    db = 10 * np.log10(e + 1e-20)
    return np.maximum(db, db.max() + PAVIMENTO_DB)


def media_mobile(v, k, centrata=True):
    if k <= 1:
        return v
    pad = np.pad(v, (k // 2, k - 1 - k // 2), mode="edge")
    return np.convolve(pad, np.ones(k) / k, mode="valid")


def sincronia(xa, xb, sr, finestra, recupero, soglia_db_s):
    ea, eb = inviluppo_db(xa, sr), inviluppo_db(xb, sr)
    n = min(len(ea), len(eb))
    da, db = np.diff(ea[:n], prepend=ea[0]), np.diff(eb[:n], prepend=eb[0])     # dB per passo
    k = max(1, int(round(finestra * FS_INV)))
    rms = lambda v: np.sqrt(media_mobile(v * v, k))
    # zona morta: le variazioni piu' lente della soglia non contano (micro-fluttuazioni di un rumore,
    # decadimenti lenti); cosi' un suono rumoroso ma fermo non risulta "in movimento"
    soglia = soglia_db_s / FS_INV
    da = np.sign(da) * np.maximum(np.abs(da) - soglia, 0.0)
    db = np.sign(db) * np.maximum(np.abs(db) - soglia, 0.0)
    grezza = 1.0 - np.clip(rms(da - db) / (rms(da) + rms(db) + 0.1 * soglia), 0.0, 1.0)
    # caduta immediata, risalita lenta
    a = 1.0 - np.exp(-1.0 / (max(recupero, 1e-3) * FS_INV))
    s = np.empty(n)
    y = grezza[0]
    for i in range(n):
        y = grezza[i] if grezza[i] < y else y + (grezza[i] - y) * a
        s[i] = y
    return s


def principale():
    ap = argparse.ArgumentParser()
    ap.add_argument("portante")
    ap.add_argument("seguace")
    ap.add_argument("uscita")
    ap.add_argument("--t0", type=float, default=0.0, help="inizio della selezione nel progetto (s)")
    ap.add_argument("--fps", type=float, default=25.0)
    ap.add_argument("--liscio", type=float, default=1.0, help="media mobile del colore (s)")
    ap.add_argument("--gate", type=float, default=50.0, help="dB sotto il picco del file")
    ap.add_argument("--finestra-sinc", type=float, default=0.5, help="finestra della sincronia (s)")
    ap.add_argument("--recupero", type=float, default=2.0, help="tempo di risalita della sincronia (s)")
    ap.add_argument("--soglia-moto", type=float, default=60.0, help="variazione che conta (dB al secondo)")
    a = ap.parse_args()

    xa, sr = carica(a.portante)
    xb, srb = carica(a.seguace)
    if sr != srb:
        print("ERRORE: i due file hanno frequenze di campionamento diverse", file=sys.stderr)
        sys.exit(2)
    m = min(len(xa), len(xb))
    xa, xb = xa[:m], xb[:m]

    pA, bA, fA, lA = colore(xa, sr, a.fps)
    pB, bB, fB, lB = colore(xb, sr, a.fps)
    n = min(pA.shape[1], pB.shape[1])
    t = np.arange(n) / a.fps
    valido = (lA[:n] > lA.max() - a.gate) & (lB[:n] > lB.max() - a.gate)
    if not valido.any():
        print("ERRORE: uno dei due file e' silenzioso nella selezione", file=sys.stderr)
        sys.exit(2)

    c = np.minimum(pA[:, :n], pB[:, :n]).sum(0)
    ultimo = c[np.argmax(valido)]
    for i in range(n):                       # nei silenzi si tiene l'ultimo valore valido
        if valido[i]:
            ultimo = c[i]
        else:
            c[i] = ultimo
    c = np.clip(media_mobile(c, max(1, int(round(a.liscio * a.fps)))), 0, 1)

    s200 = sincronia(xa, xb, sr, a.finestra_sinc, a.recupero, a.soglia_moto)
    idx = np.minimum((t * FS_INV).round().astype(int), len(s200) - 1)
    s = np.clip(s200[idx], 0, 1)
    # nei silenzi (uno dei due suoni sotto la soglia) la sincronia non e' definita: si tiene l'ultimo
    # valore valido, come per il colore. Senza questo, due silenzi "fermi insieme" davano sincronia 1.
    ultimo = s[np.argmax(valido)]
    for i in range(n):
        if valido[i]:
            ultimo = s[i]
        else:
            s[i] = ultimo

    with open(a.uscita, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["tempo_s", "colore", "sincronia", "valido", "brill_portante_bark", "brill_seguace_bark",
                    "piatt_portante_db", "piatt_seguace_db"])
        for i in range(n):
            w.writerow([f"{a.t0 + t[i]:.3f}", f"{c[i]:.4f}", f"{s[i]:.4f}", int(valido[i]),
                        f"{bA[i]:.3f}", f"{bB[i]:.3f}", f"{fA[i]:.2f}", f"{fB[i]:.2f}"])

    v = valido
    print(f"finestre {n}, valide {int(v.sum())}")
    print(f"colore in comune: min {c.min():.2f}, mediana {np.median(c):.2f}, max {c.max():.2f}")
    print(f"sincronia: min {s.min():.2f}, mediana {np.median(s):.2f}, max {s.max():.2f}")
    print(f"brillantezza (Bark, mediana): portante {np.median(bA[:n][v]):.2f}, seguace {np.median(bB[:n][v]):.2f}")
    print(f"rumorosita' (dB, mediana): portante {np.median(fA[:n][v]):.1f}, seguace {np.median(fB[:n][v]):.1f}")


if __name__ == "__main__":
    principale()
