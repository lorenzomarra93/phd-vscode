"""Suoni continui per provare SOLO il colore spettrale (18 novembre 2026, sessione in studio).

Uso: python genera_suoni_colore.py CARTELLA

Tutti i suoni: WAV mono 48 kHz 24 bit, sintesi additiva, stesso inviluppo (entrata e uscita di 0,5 s),
nessun attacco, nessuna modulazione d'ampiezza, stessa loudness integrata (-23 LUFS). Quindi nelle coppie
la sincronia e' sempre 1 e cambia soltanto il colore.

Ogni suono ha fasi casuali proprie e un leggerissimo jitter di frequenza indipendente (+-1,5 cent,
lento): due suoni con lo stesso spettro NON sono la stessa forma d'onda, cosi' nello spazio non si
ricompongono come una copia coerente (immagine fantasma) ma restano due sorgenti con lo stesso colore.

Coppie statiche (10 s) -- il suono A e' sempre "A_dente220" (dente di sega a 220 Hz):
  C1 controllo        B = stesso spettro, fasi e jitter diversi
  C2a/b/c filtro      B = stesso dente di sega con passa-basso a 3000 / 1200 / 500 Hz
  C3a/b/c altezza     B = stesso dente di sega a 233 / 330 / 440 Hz (semitono, quinta, ottava)
  C4  formante        A' = dente 220 con formante a 500 Hz, B = con formante a 1500 Hz (coppia propria)
  C5  tono/rumore     A' = sinusoide 1 kHz, B = rumore stretto (120 Hz) centrato a 1 kHz (coppia propria)
Coppie che cambiano (40 s):
  S1 filtro           B = dente 220 con passa-basso che scende da 12 kHz a 300 Hz
  S2 rumore           B = dente 220 + rumore rosa che sale da -40 a 0 dB rispetto al dente
"""
import json
import sys
from pathlib import Path

import numpy as np
import pyloudnorm as pyln
import soundfile as sf

SR = 48000
RNG = np.random.default_rng(20261118)


def inviluppo(n, rampa=0.5):
    e = np.ones(n)
    k = int(rampa * SR)
    e[:k] = np.sin(np.linspace(0, np.pi / 2, k)) ** 2
    e[-k:] = e[:k][::-1]
    return e


def jitter(n, cent=1.5):
    """deriva lenta e indipendente, in rapporto di frequenza"""
    passi = max(4, n // (SR // 4))
    v = RNG.standard_normal(passi)
    v = np.convolve(v, np.ones(4) / 4, mode="same")
    v = v / (np.abs(v).max() + 1e-9) * cent
    return 2 ** (np.interp(np.arange(n), np.linspace(0, n - 1, passi), v) / 1200)


def additiva(f0, dur, peso):
    """peso(f, t) -> ampiezza; t in [0, 1]. Dente di sega 1/k, fasi casuali, jitter proprio."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    r = jitter(n)
    fase_ist = 2 * np.pi * f0 * np.cumsum(r) / SR
    x = np.zeros(n)
    tt = t / dur
    k = 1
    while k * f0 < 20000:
        a = peso(k * f0, tt) / k
        if np.max(a) > 1e-5:
            x += a * np.sin(k * fase_ist + RNG.uniform(0, 2 * np.pi))
        k += 1
    return x


def rumore(dur, forma):
    """forma(f) -> ampiezza dello spettro del rumore"""
    n = int(dur * SR)
    X = np.fft.rfft(RNG.standard_normal(n))
    f = np.fft.rfftfreq(n, 1 / SR)
    X *= forma(np.maximum(f, 1.0))
    return np.fft.irfft(X, n)


def lp(fc, ordine=4):
    return lambda f: 1 / np.sqrt(1 + (f / fc) ** (2 * ordine))


def formante(fc, larghezza_ott=0.6):
    return lambda f, t: 0.15 + np.exp(-0.5 * (np.log2(f / fc) / (larghezza_ott / 2)) ** 2)


METER = pyln.Meter(SR)


def scrivi(cartella, nome, x):
    x = x * inviluppo(len(x))
    x = pyln.normalize.loudness(x, METER.integrated_loudness(x), -23.0)
    if np.abs(x).max() > 0.98:
        x *= 0.98 / np.abs(x).max()
    sf.write(cartella / f"{nome}.wav", x, SR, subtype="PCM_24")
    return x


def main(cartella):
    cartella.mkdir(parents=True, exist_ok=True)
    D, DL = 10.0, 40.0
    piatto = lambda f, t: 1.0
    s = {}
    s["A_dente220"] = additiva(220, D, piatto)
    s["C1_dente220_copia"] = additiva(220, D, piatto)
    for nome, fc in (("C2a_dente220_lp3000", 3000), ("C2b_dente220_lp1200", 1200), ("C2c_dente220_lp500", 500)):
        g = lp(fc)
        s[nome] = additiva(220, D, lambda f, t, g=g: g(f))
    for nome, f0 in (("C3a_dente233", 233.08), ("C3b_dente330", 330.0), ("C3c_dente440", 440.0)):
        s[nome] = additiva(f0, D, piatto)
    s["C4_A_dente220_formante500"] = additiva(220, D, formante(500))
    s["C4_B_dente220_formante1500"] = additiva(220, D, formante(1500))
    n = int(D * SR)
    s["C5_A_sinusoide1000"] = np.sin(2 * np.pi * 1000 * np.cumsum(jitter(n)) / SR)
    s["C5_B_rumore_stretto1000"] = rumore(D, lambda f: (np.abs(f - 1000) < 60).astype(float))
    # sweep: passa-basso che scende in modo esponenziale da 12 kHz a 300 Hz
    def sweep(f, t):
        fc = 12000 * (300 / 12000) ** t
        return 1 / np.sqrt(1 + (f / fc) ** 8)
    s["SA_dente220_40s"] = additiva(220, DL, piatto)
    s["S1_dente220_filtro_scende"] = additiva(220, DL, sweep)
    base = additiva(220, DL, piatto)
    rosa = rumore(DL, lambda f: 1 / np.sqrt(f) * (f > 30))
    rms = lambda v: np.sqrt(np.mean(v ** 2))
    g_db = np.linspace(-40, 0, len(base))
    s["S2_dente220_rumore_sale"] = base + rosa / rms(rosa) * rms(base) * 10 ** (g_db / 20)
    for nome, x in s.items():
        scrivi(cartella, nome, x)
    print("scritti", len(s), "file in", cartella)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
