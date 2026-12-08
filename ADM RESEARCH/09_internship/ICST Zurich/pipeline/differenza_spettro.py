"""Differenza di spettro fra due suoni nel tempo, in due misure (18 novembre 2026, versione minimale).

Uso:
  python differenza_spettro.py SUONO_A.wav SUONO_B.wav USCITA.csv [--t0 0] [--liscio 1.0]

--liscio: secondi della media mobile centrata (predefinito 1, come prima). Con 0 le due misure escono
fotogramma per fotogramma: la lisciatura la fa chi le usa (legame v2.1, causale, 8 dicembre 2026).
Stampa anche "identici_s X": per quanti secondi i due segnali coincidono (differenza sotto -60 dB rispetto al piu' forte).

Profili: come il "colore in comune" di somiglianza.py (STFT 4096, hop 40 ms, 24 bande Bark, soglia -60 dB
rispetto alla banda piu' forte del fotogramma, compressione ^0,23, normalizzazione a somma 1).

Due misure, fotogramma per fotogramma, poi media mobile di 1 s:
  SOVRAPPOSIZIONE  = somma dei minimi banda per banda (1 = stesso profilo, 0 = nessuna banda in comune);
                     differenza = 1 - sovrapposizione.
  SPOSTAMENTO      = di quante bande, in media, va spostata l'energia di un profilo per ottenere l'altro
                     (distanza di Wasserstein / earth mover's distance sull'asse delle bande);
                     differenza = spostamento / 8 bande, limitata a 1.
Nei silenzi (un suono piu' di 50 dB sotto il suo picco) si tiene l'ultimo valore valido.

Uscita: una riga di commento con le costanti usate, l'intestazione, poi 25 righe al secondo:
  tempo_s, diff_sovrapposizione, diff_spostamento, sovrapposizione, spostamento_bande, valido
"""
import argparse
import sys

import numpy as np

import somiglianza as sm

FPS = 25.0
LISCIO_S = 1.0
GATE_DB = 50.0
SCALA_BANDE = 8.0


def tieni_ultimo(v, valido):
    v = v.copy()
    ultimo = v[np.argmax(valido)]
    for i in range(len(v)):
        if valido[i]:
            ultimo = v[i]
        else:
            v[i] = ultimo
    return v


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("a")
    ap.add_argument("b")
    ap.add_argument("uscita")
    ap.add_argument("--t0", type=float, default=0.0)
    ap.add_argument("--liscio", type=float, default=LISCIO_S)
    a = ap.parse_args()

    xa, sr = sm.carica(a.a)
    xb, srb = sm.carica(a.b)
    if sr != srb:
        print("ERRORE: frequenze di campionamento diverse", file=sys.stderr)
        sys.exit(2)
    m = min(len(xa), len(xb))
    pA, _, _, lA = sm.colore(xa[:m], sr, FPS)
    pB, _, _, lB = sm.colore(xb[:m], sr, FPS)
    n = min(pA.shape[1], pB.shape[1])
    pA, pB, lA, lB = pA[:, :n], pB[:, :n], lA[:n], lB[:n]
    valido = (lA > lA.max() - GATE_DB) & (lB > lB.max() - GATE_DB) & (pA.sum(0) > 0) & (pB.sum(0) > 0)
    if not valido.any():
        print("ERRORE: uno dei due suoni e' silenzioso nella selezione", file=sys.stderr)
        sys.exit(2)

    sovr = np.minimum(pA, pB).sum(0)
    spost = np.abs(np.cumsum(pA, 0) - np.cumsum(pB, 0)).sum(0)     # Wasserstein 1D, in bande
    k = max(1, int(round(a.liscio * FPS)))
    sovr = np.clip(sm.media_mobile(tieni_ultimo(sovr, valido), k), 0, 1)
    spost = np.maximum(sm.media_mobile(tieni_ultimo(spost, valido), k), 0)
    d_sovr = 1 - sovr
    d_spost = np.clip(spost / SCALA_BANDE, 0, 1)
    t = a.t0 + np.arange(n) / FPS

    with open(a.uscita, "w") as fh:
        fh.write(f"# soglia_db={sm.PAVIMENTO_DB:g} esponente=0.23 bande={sm.N_BANDE} n_fft={sm.N_FFT} "
                 f"lisciatura_s={a.liscio:g} scala_spostamento_bande={SCALA_BANDE:g}\n")
        fh.write("tempo_s,diff_sovrapposizione,diff_spostamento,sovrapposizione,spostamento_bande,valido\n")
        for i in range(n):
            fh.write(f"{t[i]:.3f},{d_sovr[i]:.4f},{d_spost[i]:.4f},{sovr[i]:.4f},{spost[i]:.3f},{int(valido[i])}\n")

    # segnali identici: differenza fra i due sotto -60 dB rispetto al piu' forte, a blocchi di 40 ms
    hop = int(round(sr / FPS))
    nb = m // hop
    if nb > 0:
        A = xa[:nb * hop].reshape(nb, hop)
        B = xb[:nb * hop].reshape(nb, hop)
        e_d = np.sqrt(np.mean((A - B) ** 2, axis=1))
        e_r = np.maximum(np.sqrt(np.mean(A ** 2, axis=1)), np.sqrt(np.mean(B ** 2, axis=1)))
        ident = (e_r > 1e-6) & (e_d <= e_r * 10 ** (-60 / 20))
        print(f"identici_s {ident.sum() / FPS:.2f}")
    print(f"fotogrammi {n}, validi {int(valido.sum())}")
    print(f"sovrapposizione: min {sovr.min():.2f}, mediana {np.median(sovr):.2f}, max {sovr.max():.2f}")
    print(f"spostamento (bande): min {spost.min():.2f}, mediana {np.median(spost):.2f}, max {spost.max():.2f}")


if __name__ == "__main__":
    main()
