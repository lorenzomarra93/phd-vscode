"""Suoni di prova per la regola 1 (16 novembre 2026).

Uso: python genera_suoni_prova.py CARTELLA [--durata 28] [--f0 220]

Scrive WAV mono a 48 kHz, 24 bit, tutti alla stessa altezza e con lo stesso attacco:
  01_triangolo.wav                 onda triangolare a banda limitata (la portante)
  02_triangolo_filtro_chiude.wav   la stessa, con un passa-basso che si chiude da 12 kHz a 250 Hz
  03_triangolo_rumore_entra.wav    la stessa, con un rumore rosa che entra fino a superarla
  04_triangolo_identico.wav        copia della 01 (somiglianza 1 in ogni istante: controllo)
Con la 01 come portante, la 02 e la 03 danno un colore in comune che scende nel tempo.
Per la SINCRONIA (stesso colore, tempo diverso):
  05_triangolo_note.wav            note di 1,2 s ogni 2 s, attacco di 10 ms
  06_triangolo_note_sfasate.wav    le stesse note, 80 ms dopo (05 + 06: attacchi sfasati)
  07_triangolo_tremolo.wav         la 01 con un tremolo a 6 Hz (01 + 07: modulazione indipendente)
"""
import argparse
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy.signal import sosfilt, butter

SR = 48000


def triangolo(f0, n):
    t = np.arange(n) / SR
    x = np.zeros(n)
    k = 1
    while k * f0 < SR / 2 * 0.9:                    # solo armoniche dispari, ampiezza 1/k^2, segno alterno
        x += ((-1) ** ((k - 1) // 2)) * np.sin(2 * np.pi * k * f0 * t) / k ** 2
        k += 2
    return x / np.abs(x).max()


def inviluppo(n, attacco=0.02, rilascio=0.3):
    e = np.ones(n)
    a, r = int(attacco * SR), int(rilascio * SR)
    e[:a] = np.linspace(0, 1, a)
    e[-r:] = np.linspace(1, 0, r)
    return e


def filtro_che_si_chiude(x, f_da, f_a, blocco=256):
    """Passa-basso Butterworth del 4o ordine, frequenza di taglio esponenziale nel tempo."""
    y = np.zeros_like(x)
    n = len(x)
    zi = None
    for i in range(0, n, blocco):
        u = i / max(1, n - 1)
        fc = f_da * (f_a / f_da) ** u
        sos = butter(4, fc, btype="low", fs=SR, output="sos")
        if zi is None:
            zi = np.zeros((sos.shape[0], 2))
        y[i:i + blocco], zi = sosfilt(sos, x[i:i + blocco], zi=zi)
    return y


def rumore_rosa(n, seme=1):
    rng = np.random.default_rng(seme)
    X = np.fft.rfft(rng.standard_normal(n))
    f = np.fft.rfftfreq(n, 1 / SR)
    f[0] = f[1]
    y = np.fft.irfft(X / np.sqrt(f), n)
    return y / np.abs(y).max()


def principale():
    ap = argparse.ArgumentParser()
    ap.add_argument("cartella")
    ap.add_argument("--durata", type=float, default=28.0)
    ap.add_argument("--f0", type=float, default=220.0)
    a = ap.parse_args()
    out = Path(a.cartella)
    out.mkdir(parents=True, exist_ok=True)

    n = int(a.durata * SR)
    env = inviluppo(n)
    tri = triangolo(a.f0, n)
    livello = 0.5

    s1 = tri * env * livello
    s2 = filtro_che_si_chiude(tri, 12000, 250) * env
    s2 = s2 / np.abs(s2[: n // 10]).max() * livello          # stesso livello della 01 all'inizio
    quota = np.linspace(0, 1, n) ** 1.5                        # il rumore entra lentamente
    s3 = (tri * (1 - 0.6 * quota) + rumore_rosa(n) * 1.2 * quota) * env
    s3 = s3 / np.abs(s3).max() * livello

    # note ripetute: attacco 10 ms, decadimento esponenziale, una ogni 2 s
    def note(ritardo):
        e = np.zeros(n)
        nota = int(1.2 * SR)
        tt = np.arange(nota) / SR
        forma = np.minimum(tt / 0.010, 1.0) * np.exp(-tt / 0.35)
        forma[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR))
        for inizio in np.arange(0.5, a.durata - 1.5, 2.0):
            i = int((inizio + ritardo) * SR)
            e[i:i + nota] = forma[: max(0, min(nota, n - i))]
        return tri * e * livello
    s5, s6 = note(0.0), note(0.080)
    tsec = np.arange(n) / SR
    s7 = tri * env * livello * (1 - 0.7 * (0.5 + 0.5 * np.sin(2 * np.pi * 6 * tsec)))

    for nome, x in [("01_triangolo", s1), ("02_triangolo_filtro_chiude", s2),
                    ("03_triangolo_rumore_entra", s3), ("04_triangolo_identico", s1),
                    ("05_triangolo_note", s5), ("06_triangolo_note_sfasate", s6),
                    ("07_triangolo_tremolo", s7)]:
        sf.write(out / f"{nome}.wav", x.astype(np.float32), SR, subtype="PCM_24")
        print(f"{nome}.wav  picco {20 * np.log10(np.abs(x).max()):.1f} dBFS")


if __name__ == "__main__":
    principale()
