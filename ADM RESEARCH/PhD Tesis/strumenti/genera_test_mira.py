#!/usr/bin/env python3
"""Segnali di prova 5.1 (L R C LFE Ls Rs, 48 kHz, 24 bit, 8 s) per osservare
come MiRA/Nebula e la nostra pipeline rappresentano posizione, larghezza e
spettro. Rumore rosa; 'coerente' = stesso segnale su più canali, 'decorrelato'
= rumori indipendenti."""
from pathlib import Path
import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt

FS, DUR = 48000, 8.0
N = int(FS * DUR)
L, R, C, LFE, LS, RS = range(6)
rng = np.random.default_rng(1)


def rosa(n=N):
    w = rng.standard_normal(n)
    X = np.fft.rfft(w)
    f = np.fft.rfftfreq(n, 1 / FS)
    X[1:] /= np.sqrt(f[1:])
    x = np.fft.irfft(X, n)
    return 0.1 * x / np.sqrt(np.mean(x ** 2))  # circa -20 dBFS RMS


def banda(x, lo=None, hi=None):
    if lo and hi:
        sos = butter(4, [lo, hi], "bandpass", fs=FS, output="sos")
    elif hi:
        sos = butter(4, hi, "lowpass", fs=FS, output="sos")
    else:
        sos = butter(4, lo, "highpass", fs=FS, output="sos")
    return sosfilt(sos, x)


def scrivi(nome, ch, out):
    y = np.zeros((N, 6))
    for k, v in ch.items():
        y[:, k] = v
    sf.write(out / f"{nome}.wav", y, FS, subtype="PCM_24")


def main(out=Path(__file__).parent / "test_mira"):
    out.mkdir(exist_ok=True)
    g = 10 ** (-3 / 20)
    n = rosa()
    scrivi("T1_solo_L", {L: n}, out)
    scrivi("T2_solo_Ls", {LS: n}, out)
    scrivi("T3_LR_coerente", {L: g * n, R: g * n}, out)
    scrivi("T4_LR_decorrelato", {L: g * rosa(), R: g * rosa()}, out)
    m = 10 ** (-7 / 20)  # 5 canali alla stessa potenza totale
    scrivi("T5_cinque_coerente", {k: m * n for k in (L, R, C, LS, RS)}, out)
    scrivi("T6_cinque_decorrelato", {k: m * rosa() for k in (L, R, C, LS, RS)}, out)
    scrivi("T7_bande_grave_L_medio_C_acuto_Rs",
           {L: banda(rosa(), hi=250), C: banda(rosa(), 250, 2000), RS: banda(rosa(), lo=2000)}, out)
    a = np.linspace(0, np.pi / 2, N)  # panning a potenza costante da L a Ls
    scrivi("T8_movimento_L_verso_Ls", {L: np.cos(a) * n, LS: np.sin(a) * n}, out)


if __name__ == "__main__":
    main()
