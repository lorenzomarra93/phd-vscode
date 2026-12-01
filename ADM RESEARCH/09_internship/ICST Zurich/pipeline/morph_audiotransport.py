"""Passaggio graduale da un suono A a un suono B con l'audiotransport di FluCoMa.

L'audiotransport (trasporto ottimo, Henderson e Solomon 2019) accetta un solo valore
d'interpolazione per elaborazione. Per una transizione nel tempo si calcolano N versioni
a valori crescenti (0 = A, 1 = B) e le si suona in successione, a piccoli gradini.

Uso:
  python morph_audiotransport.py A.wav B.wav USCITA.wav [--passi 21] [--tenuta 0.5] [--dissolvenza 0.08]
         [--sinusoide-a-f0-di-A] [--fft 4096 1024 4096 4096]

- I due suoni vengono resi mono, portati alla stessa intensità RMS e alla stessa durata
  (B, se più corto, viene ripetuto con dissolvenze: va bene per suoni stazionari).
- --sinusoide-a-f0-di-A: ignora B e usa una sinusoide alla fondamentale stimata di A
  (passaggio di solo timbro, senza scivolamento d'altezza).
- --tenuta: secondi iniziali solo A e finali solo B.
"""
import argparse
import subprocess
import tempfile
from pathlib import Path

import librosa
import numpy as np
import soundfile as sf

CLI = Path.home() / "Documents/FluCoMa-CLI/bin/fluid-audiotransport"


def mono(y):
    return y.mean(axis=1) if y.ndim == 2 else y


def rms(y):
    return np.sqrt(np.mean(y ** 2))


def allunga(y, n, sr, dissolvenza=0.05):
    """Ripete y fino a n campioni con dissolvenze incrociate (per suoni stazionari)."""
    if len(y) >= n:
        return y[:n]
    d = int(dissolvenza * sr)
    out = y.copy()
    rampa = np.linspace(0, 1, d)
    while len(out) < n:
        coda, testa = out[-d:], y[:d]
        out = np.concatenate([out[:-d], coda * (1 - rampa) + testa * rampa, y[d:]])
    return out[:n]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("a"); ap.add_argument("b"); ap.add_argument("uscita")
    ap.add_argument("--passi", type=int, default=21)
    ap.add_argument("--tenuta", type=float, default=0.5)
    ap.add_argument("--dissolvenza", type=float, default=0.08, help="secondi di passaggio fra due gradini")
    ap.add_argument("--sinusoide-a-f0-di-A", action="store_true", dest="sin_a")
    ap.add_argument("--fft", nargs=4, type=int, default=[4096, 1024, 4096, 4096])  # finestra, salto, FFT, FFT massima
    args = ap.parse_args()

    a, sr = sf.read(args.a, dtype="float32"); a = mono(a)
    if args.sin_a:
        f0, voiced, _ = librosa.pyin(a, fmin=60, fmax=2000, sr=sr, frame_length=4096)
        f = float(np.median(f0[voiced]))
        t = np.arange(len(a)) / sr
        b = np.sin(2 * np.pi * f * t).astype("float32")
        print(f"sinusoide generata a {f:.1f} Hz ({librosa.hz_to_note(f)})")
    else:
        b, srb = sf.read(args.b, dtype="float32"); b = mono(b)
        assert srb == sr, "le due frequenze di campionamento devono coincidere"
        b = allunga(b, len(a), sr)
    n = len(a)
    b = b[:n] * (rms(a) / rms(b))           # stessa intensità media

    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        fa, fb = tmp / "a.wav", tmp / "b.wav"
        sf.write(fa, a, sr, subtype="FLOAT"); sf.write(fb, b, sr, subtype="FLOAT")
        valori = np.linspace(0, 1, args.passi)
        versioni = []
        for k, v in enumerate(valori):
            out = tmp / f"v{k:02d}.wav"
            subprocess.run([str(CLI), "-sourcea", str(fa), "-sourceb", str(fb),
                            "-destination", str(out), "-interpolation", f"{v:.4f}",
                            "-fftsettings", *map(str, args.fft)],
                           check=True, capture_output=True)
            if not out.exists():
                raise RuntimeError("fluid-audiotransport non ha scritto il file")
            y, _ = sf.read(out, dtype="float32")
            versioni.append(mono(y)[:n])
        m = min(len(v) for v in versioni)
        versioni = np.stack([v[:m] for v in versioni])

    # Livello: le versioni intermedie escono più deboli; ognuna viene portata all'RMS
    # interpolato fra A e B, così il passaggio non ha buchi d'intensità.
    ra, rb = rms(a[:m]), rms(b[:m])
    for k, v in enumerate(valori):
        versioni[k] *= ((1 - v) * ra + v * rb) / (rms(versioni[k]) + 1e-12)

    # Le versioni vicine non sono correlate fra loro: mescolarle a lungo darebbe un
    # effetto "doppio" (chorus). Quindi a gradini: ogni versione suona da sola per il suo
    # tratto, con un passaggio breve a potenza costante verso la successiva.
    t0, t1 = int(args.tenuta * sr), m - int(args.tenuta * sr)
    confini = np.linspace(t0, t1, args.passi).astype(int)   # inizio di ogni versione
    xf = int(args.dissolvenza * sr)
    y = np.zeros(m, dtype="float32")
    peso = np.zeros(m, dtype="float32")
    for k in range(args.passi):
        inizio = 0 if k == 0 else confini[k] - xf // 2
        fine = m if k == args.passi - 1 else confini[k + 1] + xf // 2
        g = np.ones(fine - inizio, dtype="float32")
        if k > 0:
            g[:xf] = np.sin(np.linspace(0, np.pi / 2, xf)) ** 2
        if k < args.passi - 1:
            g[-xf:] = np.cos(np.linspace(0, np.pi / 2, xf)) ** 2
        g = np.sqrt(g)                                    # potenza costante
        y[inizio:fine] += versioni[k, inizio:fine] * g
        peso[inizio:fine] += g ** 2

    # 21 gradini da 80 ms: misurato il 20 ottobre, artefatti sotto 300 Hz a -69 dB
    # (clarinetto originale -74 dB); con 61 gradini da 25 ms salivano a -55 dB.
    f = int(0.015 * sr)                      # dissolvenze di 15 ms contro i clic
    y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f)

    picco = np.abs(y).max()
    y = y / picco * 10 ** (-1 / 20)          # normalizza a -1 dBFS
    Path(args.uscita).parent.mkdir(parents=True, exist_ok=True)
    sf.write(args.uscita, y, sr, subtype="FLOAT")
    # controllo: intensità per secondo, per vedere se la dissolvenza crea buchi
    sec = [20 * np.log10(rms(y[k:k + sr]) + 1e-9) for k in range(0, m, sr)]
    print(f"scritto {args.uscita} ({m / sr:.2f} s); RMS per secondo (dB):",
          " ".join(f"{s:.1f}" for s in sec))


if __name__ == "__main__":
    main()
