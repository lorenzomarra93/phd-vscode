"""Otto tracce di eventi per provare le quattro qualita' (26 novembre 2026).

Uso: python genera_eventi_prova.py CARTELLA [--durata 30]

Ogni traccia e' una sorgente con eventi di qualita' nota; l'altezza cambia da un evento all'altro
(per controllare che le qualita' non seguano l'altezza). WAV mono 48 kHz, 24 bit.

  1 dente_secco      dente di sega, attacco 3 ms            -> secco, brillante, armonico, pieno
  2 quadra_secca     onda quadra (solo armoniche dispari)   -> secco, armonico, CAVO
  3 dente_scuro      dente di sega con passa-basso 700 Hz, attacco 250 ms -> morbido, scuro
  4 rumore_secco     rumore bianco, attacco 2 ms            -> secco, brillante, RUMOROSO
  5 sinusoide        sinusoide, attacco 120 ms              -> scuro, armonico, forma non definita
  6 rumore_scuro     rumore passa-banda 300-900 Hz, attacco 40 ms -> rumoroso, scuro
  7 quadra_morbida   onda quadra con passa-basso 2500 Hz, attacco 200 ms -> morbido, cavo
  8 dente_rumore     dente di sega + rumore rosa a -6 dB, attacco 10 ms  -> in mezzo
Le altezze girano su 110, 147, 220, 294, 440 Hz. Le note durano 0,8-2,5 s, con pause.
"""
import argparse
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt

SR = 48000
ALTEZZE = [110.0, 147.0, 220.0, 294.0, 440.0]


def additiva(f0, n, rng, pari=True, taglio=None):
    t = np.arange(n) / SR
    y = np.zeros(n)
    k = 1
    while k * f0 < 0.45 * SR:
        if pari or k % 2 == 1:
            a = 1.0 / k
            if taglio:
                a /= np.sqrt(1 + (k * f0 / taglio) ** 4)       # passa-basso del secondo ordine
            y += a * np.sin(2 * np.pi * k * f0 * t + rng.uniform(0, 2 * np.pi))
        k += 1
    return y


def rumore(n, rng, banda=None):
    y = rng.standard_normal(n)
    if banda:
        sos = butter(4, banda, btype="bandpass", fs=SR, output="sos")
        y = sosfilt(sos, y)
    return y


def rosa(n, rng):
    X = np.fft.rfft(rng.standard_normal(n))
    f = np.fft.rfftfreq(n, 1 / SR)
    X[1:] /= np.sqrt(f[1:])
    X[0] = 0
    return np.fft.irfft(X, n)


def con_rumore(s, r, db):
    """s + rumore r a db dB rispetto a s (RMS)."""
    rs, rr = np.sqrt(np.mean(s * s)), np.sqrt(np.mean(r * r)) + 1e-12
    return s + r / rr * rs * 10 ** (db / 20)


def inviluppo(n, attacco_s, rilascio_s=0.15):
    e = np.ones(n)
    a = max(1, int(attacco_s * SR))
    r = max(1, int(rilascio_s * SR))
    a = min(a, n // 2)
    e[:a] = np.linspace(0, 1, a) ** 2 if attacco_s > 0.02 else np.linspace(0, 1, a)
    e[-r:] *= np.linspace(1, 0, r)
    return e


TRACCE = [
    ("dente_secco", 0.003, lambda f, n, g: additiva(f, n, g)),
    ("quadra_secca", 0.003, lambda f, n, g: additiva(f, n, g, pari=False)),
    ("dente_scuro", 0.25, lambda f, n, g: additiva(f, n, g, taglio=700)),
    ("rumore_secco", 0.002, lambda f, n, g: rumore(n, g)),
    ("sinusoide", 0.12, lambda f, n, g: np.sin(2 * np.pi * f * np.arange(n) / SR)),
    ("rumore_scuro", 0.04, lambda f, n, g: rumore(n, g, (300, 900))),
    ("quadra_morbida", 0.20, lambda f, n, g: additiva(f, n, g, pari=False, taglio=2500)),
    ("dente_rumore", 0.01, lambda f, n, g: con_rumore(additiva(f, n, g), rosa(n, g), -12.0)),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cartella")
    ap.add_argument("--durata", type=float, default=30.0)
    a = ap.parse_args()
    out = Path(a.cartella)
    out.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(20261126)
    tot = int(a.durata * SR)
    righe = ["traccia,nome,inizio_s,durata_s,f0_hz"]
    for k, (nome, att, gen) in enumerate(TRACCE, start=1):
        y = np.zeros(tot)
        t = rng.uniform(0.2, 2.0)
        i = 0
        while t < a.durata - 1.0:
            dur = rng.uniform(0.8, 2.5)
            n = int(min(dur, a.durata - t - 0.1) * SR)
            f0 = ALTEZZE[(i + k) % len(ALTEZZE)]
            s = gen(f0, n, rng)
            s = s / (np.max(np.abs(s)) + 1e-12) * 0.5 * inviluppo(n, att)
            i0 = int(t * SR)
            y[i0:i0 + n] += s
            righe.append(f"{k},{nome},{t:.3f},{n / SR:.3f},{f0:g}")
            t += dur + rng.uniform(0.3, 1.5)
            i += 1
        sf.write(out / f"{k}_{nome}.wav", y, SR, subtype="PCM_24")
    (out / "eventi_veri.csv").write_text("\n".join(righe) + "\n")
    print(f"scritte {len(TRACCE)} tracce in {out}, {len(righe) - 1} eventi")


if __name__ == "__main__":
    main()
