"""Materiale sintetico per la prova aggregazione / separazione (2 dicembre 2026, ICST_Zurich §97 e §100).

Uso: python genera_prova_aggregazione.py CARTELLA [--durata 30]

Per ogni qualita' (brillantezza, rumorosita', attacco, densita') quattro tracce di note ripetute, mono 48 kHz.
Cambia solo quella qualita'; le altre restano uguali su tutte le tracce. In tre fasi di durata/3 le coppie
"alte" e "basse" si scambiano, cosi' la regola deve rifare i gruppi:
    fase A: 1+2 alte, 3+4 basse     fase B: 1+3 alte, 2+4 basse     fase C: 1+4 alte, 2+3 basse
Alto e basso stanno nelle categorie estreme (sotto 1/3 e sopra 2/3): con un solo livello di scarto e
Sensibilita' 0,75 la regola avvicinerebbe anche le coppie diverse (w ~ 0,7).
Altezze fisse per traccia: 110, 165, 220, 330 Hz. Scrive anche parametri.csv (valori per traccia e fase).
Serve a provare il disegno prima del modulare, e come materiale di riserva.
"""
import argparse
import csv
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt

SR = 48000
ALTEZZE = [110.0, 165.0, 220.0, 330.0]
ALTE = [{0, 1}, {0, 2}, {0, 3}]              # tracce alte nelle tre fasi (indici da 0)

# valori comuni (le qualita' che non si provano)
COMUNE = dict(taglio=1500.0, rumore=0.0, attacco=0.03, ritmo=2.0, pendenza=1.0)
# (basso, alto) della qualita' provata
PROVA = {
    "brillantezza": ("taglio", 350.0, 12000.0),     # l'alto ha anche pendenza 0,3 (vedi traccia())
    "rumorosita": ("rumore", 0.0, 0.9),
    "attacco": ("attacco", 0.2, 0.002),        # basso = lento (baricentro ~0,1 s, q ~0,2), alto = secco
    "densita": ("ritmo", 0.5, 8.0),
}


def nota(f0, durata, taglio, rumore, attacco, rng, pendenza=1.0):
    n = int(durata * SR)
    t = np.arange(n) / SR
    y = np.zeros(n)
    k = 1
    while k * f0 < 0.45 * SR:
        y += np.sin(2 * np.pi * k * f0 * t + rng.uniform(0, 2 * np.pi)) / k ** pendenza / np.sqrt(1 + (k * f0 / taglio) ** 4)
        k += 1
    y /= np.sqrt(np.mean(y ** 2)) + 1e-12
    if rumore > 0:
        r = sosfilt(butter(2, min(taglio * 1.5, 0.45 * SR), "low", fs=SR, output="sos"), rng.standard_normal(n))
        r /= np.sqrt(np.mean(r ** 2)) + 1e-12
        y = (1 - rumore) * y + rumore * r
    na = max(1, int(attacco * SR))
    env = np.ones(n)
    env[:min(na, n)] = np.linspace(0, 1, min(na, n))
    coda = np.exp(-np.maximum(t - attacco, 0) / max(0.25 * durata, 0.02))
    nr = int(0.01 * SR)
    env = env * coda
    env[-nr:] *= np.linspace(1, 0, nr)
    return 0.25 * y * env


def traccia(i, qualita, durata, rng):
    par, basso, alto = PROVA[qualita]
    x = np.zeros(int(durata * SR) + SR)
    righe = []
    fase_d = durata / 3
    for f in range(3):
        v = dict(COMUNE)
        v[par] = alto if i in ALTE[f] else basso
        if qualita == "brillantezza" and i in ALTE[f]:
            v["pendenza"] = 0.3                              # un dente di sega aperto da solo resta "medio"
        righe.append([i + 1, "ABC"[f], f * fase_d, v["taglio"], v["rumore"], v["attacco"], v["ritmo"]])
        passo = 1.0 / v["ritmo"]
        t = f * fase_d + rng.uniform(0, 0.05) + 0.07 * i     # piccole sfasature fra le tracce
        while t < (f + 1) * fase_d - 0.05:
            d = min(max(0.9 * passo, 0.12), 1.6, (f + 1) * fase_d - t)
            if d > 1.2 * v["attacco"]:
                y = nota(ALTEZZE[i], d, v["taglio"], v["rumore"], v["attacco"], rng, v["pendenza"])
                s = int(t * SR)
                x[s:s + len(y)] += y
            t += passo
    return x[:int(durata * SR)], righe


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cartella")
    ap.add_argument("--durata", type=float, default=30.0)
    a = ap.parse_args()
    rng = np.random.default_rng(2)
    radice = Path(a.cartella)
    for q in PROVA:
        cart = radice / q
        cart.mkdir(parents=True, exist_ok=True)
        tutte = []
        for i in range(4):
            x, righe = traccia(i, q, a.durata, rng)
            sf.write(cart / f"{q}_{i + 1}.wav", x, SR, subtype="PCM_24")
            tutte += righe
        with open(cart / "parametri.csv", "w", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(["traccia", "fase", "inizio_s", "taglio_hz", "rumore", "attacco_s", "note_al_s"])
            w.writerows(tutte)
        print(f"{q}: 4 tracce in {cart}")


if __name__ == "__main__":
    main()
