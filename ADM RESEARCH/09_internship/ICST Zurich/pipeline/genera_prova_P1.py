"""Prova P1 (2 dicembre 2026): somiglianza di timbro e vicinanza nello spazio, brillantezza e rumorosita'.

Uso: python genera_prova_P1.py CARTELLA_PROVA [--seme 20261202] [--sincroni]

--sincroni (versione 1.1, 2 dic 2026, dopo le prove di pratica): i quattro suoni attaccano insieme, con un solo
ritmo comune; tutto il resto (altezze, timbri, livelli, posizioni, ordine, chiave) resta uguale a parita' di seme.
Motivo: con ritmi indipendenti le quattro voci restano sempre distinte per altezza e attacco, il punto di partenza
e' gia' "molti" e lo spazio cambia solo la forma dei gruppi (ICST_Zurich.md par. 105). La scheda cambia: una sola
domanda su come si dividono i quattro suoni (M / S / V / 3a / 3b / 4 / ?).

Scrive in CARTELLA_PROVA:
  stimoli/<qualita>_<ruolo>_s<n>.wav      16 stem mono da 12 s (2 qualita' x 2 ruoli x 4 sorgenti)
  stimoli/pratica_<qualita>_s<n>.wav       stem delle prove di pratica (trasposti di una quarta, altro ritmo)
  sessione/sorgente_<n>.wav               4 file mono con tutta la sessione, da mettere sulle sorgenti 1-4
  sessione/sessione_posizioni.csv         regioni, istanti di cambio e direzioni (indice 0-7) per sorgente
  chiave_SEGRETA.csv                      condizione di ogni prova (non aprire prima dell'ascolto)
  scheda_risposte.csv                     scheda vuota
  parametri_stimoli.csv                   parametri di sintesi e livelli di ogni stem

DISEGNO (vedi il documento Word della prova)
  4 sorgenti, altezze fisse per sorgente su una settima diminuita (intervalli uguali di 3 semitoni):
      s1 La3 220,00 Hz   s2 Do4 261,63 Hz   s3 Mib4 311,13 Hz   s4 Fa#4 369,99 Hz
  Due coppie di timbro, sempre "a incastro" (s1+s3 e s2+s4): nessuna coppia e' favorita dalla vicinanza
  d'altezza, e dentro ogni coppia l'intervallo e' lo stesso (tritono).
      brillantezza: classe A scura (armonici 1/k, passa-basso 500 Hz), classe B brillante (1/k^0,3, 12 kHz)
      rumorosita':  classe A tonica (armonici 1/k, passa-basso 1200 Hz), classe B rumorosa (stesso inviluppo
                    spettrale, 90 % della potenza in rumore modellato sull'inviluppo del tono)
      ruolo a: classe A su s1+s3, classe B su s2+s4; ruolo b: il contrario.
  Note ripetute: 0,30 s, attacco lineare 30 ms, decadimento esponenziale; intervalli fra 0,38 e 0,62 s, ritmi
  indipendenti fra le sorgenti, mai due attacchi a meno di 40 ms; gli stessi ritmi in tutte le prove, quindi
  fra le condizioni cambia solo il timbro (qualita', ruolo) o solo lo spazio (disposizione).
  Ogni stem e' portato a -30 LUFS (BS.1770, porte assoluta e relativa).

  Disposizioni (direzioni d = 0..7, d -> azimut = offset + 45 d, offset dal preset del decoder):
      C0 co-locate: tutte e quattro nella stessa direzione (R1: d0; R2: d7)
      A  accordo: le coppie di timbro su altoparlanti vicini (45 gradi), le due coppie opposte
      X  contraddizione: stesse quattro direzioni di A, ma ogni coppia di vicini mescola i due timbri;
         i due suoni simili stanno a 180 gradi. I vicini sono s1+s4 e s2+s3: ne' coppie di timbro ne'
         coppie di registro (s1+s2 gravi, s3+s4 acuti), cosi' lo spazio non coincide mai con l'altezza.
      R1: gruppi in d0-d1 e d4-d5 (classe A nel primo); R2: gruppi in d2-d3 e d6-d7 (classe A nel primo)
  Prove: 2 qualita' x 3 disposizioni x 2 rotazioni x 2 ruoli = 24, ripetute in due blocchi = 48,
  ordine casuale per blocco (seme annotato), mai due prove consecutive con la stessa qualita' e disposizione.
"""
import argparse
import csv
import math
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy.signal import lfilter

SR = 48000
ALTEZZE = [220.00, 261.63, 311.13, 369.99]
DUR = 12.0
NOTA = 0.30
ATT = 0.030
TAU = 0.15
IOI = (0.38, 0.62)
SEP_MIN = 0.040
LUFS_STEM = -30.0
LEAD, RISPOSTA = 2.0, 20.0              # silenzio prima dello stimolo e tempo per rispondere

CLASSI = {
    "brillantezza": {"A": dict(pendenza=1.0, taglio=500.0, rumore=0.0, nome="scura"),
                     "B": dict(pendenza=0.3, taglio=12000.0, rumore=0.0, nome="brillante")},
    "rumorosita": {"A": dict(pendenza=1.0, taglio=1200.0, rumore=0.0, nome="tonica"),
                   "B": dict(pendenza=1.0, taglio=1200.0, rumore=0.9, nome="rumorosa")},
}
RUOLI = {"a": {"A": (0, 2), "B": (1, 3)}, "b": {"A": (1, 3), "B": (0, 2)}}   # indici delle sorgenti


# ------------------------------------------------------------------------------------------------
# sintesi
# ------------------------------------------------------------------------------------------------
def tono(f0, n, rng, pendenza, taglio):
    t = np.arange(n) / SR
    y = np.zeros(n)
    k = 1
    while k * f0 < 0.45 * SR:
        a = k ** (-pendenza) / math.sqrt(1 + (k * f0 / taglio) ** 4)
        y += a * np.sin(2 * np.pi * k * f0 * t + rng.uniform(0, 2 * np.pi))
        k += 1
    return y / (np.sqrt(np.mean(y ** 2)) + 1e-12)


def rumore_come(y, f0, rng):
    """Rumore con l'inviluppo spettrale del tono (pettine degli armonici lisciato su una banda larga f0)."""
    n = len(y)
    M = np.abs(np.fft.rfft(y))
    w = max(3, int(round(f0 * n / SR)) | 1)
    Ml = np.sqrt(np.convolve(M ** 2, np.ones(w) / w, mode="same"))
    r = np.fft.irfft(Ml * np.exp(1j * rng.uniform(0, 2 * np.pi, len(Ml))), n)
    return r / (np.sqrt(np.mean(r ** 2)) + 1e-12)


def inviluppo(n):
    t = np.arange(n) / SR
    e = np.where(t < ATT, t / ATT, np.exp(-(t - ATT) / TAU))
    nr = int(0.02 * SR)
    e[-nr:] *= np.linspace(1, 0, nr)
    return e


def nota(f0, c, rng, durata=NOTA):
    n = int(durata * SR)
    y = tono(f0, n, rng, c["pendenza"], c["taglio"])
    if c["rumore"] > 0:
        y = math.sqrt(1 - c["rumore"]) * y + math.sqrt(c["rumore"]) * rumore_come(y, f0, rng)
    return y * inviluppo(n)


def ritmi(rng, n_sorg=4, durata=DUR, sincroni=False):
    """Attacchi per sorgente: intervalli casuali, mai due attacchi di sorgenti diverse a meno di SEP_MIN.
    Con sincroni=True un solo ritmo, uguale per tutte le sorgenti."""
    if sincroni:
        L, t = [], 0.15 + rng.uniform(0, 0.45)
        while t < durata - NOTA - 0.1:
            L.append(t)
            t += rng.uniform(*IOI)
        return [list(L) for _ in range(n_sorg)]
    tutti, R = [], []
    for s in range(n_sorg):
        L = []
        t = 0.15 + rng.uniform(0, 0.45)
        while t < durata - NOTA - 0.1:
            if any(abs(t - u) < SEP_MIN for u in tutti):
                t += 0.05
                continue
            L.append(t)
            tutti.append(t)
            t += rng.uniform(*IOI)
        R.append(L)
    return R


# ------------------------------------------------------------------------------------------------
# livello (BS.1770: pesatura K, blocchi di 400 ms con 75 % di sovrapposizione, porte -70 LUFS e -10 LU)
# ------------------------------------------------------------------------------------------------
def pesatura_k(x):
    # coefficienti a 48 kHz dalla raccomandazione ITU-R BS.1770-4
    b1, a1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1.0, -1.69065929318241, 0.73248077421585]
    b2, a2 = [1.0, -2.0, 1.0], [1.0, -1.99004745483398, 0.99007225036621]
    return lfilter(b2, a2, lfilter(b1, a1, x))


def lufs(x):
    y = pesatura_k(x)
    b, h = int(0.4 * SR), int(0.1 * SR)
    z = np.array([np.mean(y[i:i + b] ** 2) for i in range(0, len(y) - b + 1, h)])
    l = -0.691 + 10 * np.log10(z + 1e-20)
    z = z[l > -70]
    if not len(z):
        return -np.inf
    rel = -0.691 + 10 * np.log10(z.mean()) - 10
    z = z[-0.691 + 10 * np.log10(z) > rel]
    return -0.691 + 10 * np.log10(z.mean())


def a_lufs(x, obiettivo=LUFS_STEM):
    return x * 10 ** ((obiettivo - lufs(x)) / 20)


def stem(f0, c, attacchi, rng, durata=DUR):
    x = np.zeros(int(durata * SR))
    for t in attacchi:
        y = nota(f0, c, rng)
        s = int(t * SR)
        x[s:s + len(y)] += y[:len(x) - s]
    nf = int(0.05 * SR)
    x[:nf] *= np.linspace(0, 1, nf)
    x[-nf:] *= np.linspace(1, 0, nf)
    return a_lufs(x)


# ------------------------------------------------------------------------------------------------
# disposizioni
# ------------------------------------------------------------------------------------------------
def disposizione(lay, rot, ruolo):
    """Direzione (0-7) di ciascuna delle 4 sorgenti."""
    A, B = RUOLI[ruolo]["A"], RUOLI[ruolo]["B"]
    d = [0] * 4
    if lay == "C0":
        return [0 if rot == "R1" else 7] * 4
    g1, g2 = ((0, 1), (4, 5)) if rot == "R1" else ((2, 3), (6, 7))
    if lay == "A":                      # coppie di timbro sui vicini
        d[A[0]], d[A[1]] = g1
        d[B[0]], d[B[1]] = g2
    else:                               # X: ogni gruppo di vicini = un A e un B; i simili a 180 gradi
        # vicini = {s1, s4} e {s2, s3}: ne' coppie di timbro (s1+s3, s2+s4) ne' coppie di registro (s1+s2, s3+s4)
        d[A[0]], d[B[1]] = g1           # g1 = (k, k+1)
        d[A[1]], d[B[0]] = g2           # g2 = (k+4, k+5): i due A a 180 gradi, i due B a 180 gradi
    return d


def ordina(rng, prove, vietato_primo=None):
    """Ordine casuale senza due prove consecutive con la stessa qualita' e disposizione."""
    for _ in range(10000):
        p = [prove[i] for i in rng.permutation(len(prove))]
        chiave = [(q["qualita"], q["disposizione"]) for q in p]
        if vietato_primo and chiave[0] == vietato_primo:
            continue
        if all(chiave[i] != chiave[i + 1] for i in range(len(p) - 1)):
            return p
    raise RuntimeError("ordine non trovato")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cartella")
    ap.add_argument("--seme", type=int, default=20261202)
    ap.add_argument("--sincroni", action="store_true")
    a = ap.parse_args()
    radice = Path(a.cartella)
    (radice / "stimoli").mkdir(parents=True, exist_ok=True)
    (radice / "sessione").mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(a.seme)

    # stimoli sperimentali: stessi ritmi per tutti
    R = ritmi(np.random.default_rng(a.seme + 1), sincroni=a.sincroni)
    stems, righe_par = {}, []
    for q, cl in CLASSI.items():
        for ruolo, mappa in RUOLI.items():
            for classe, idx in mappa.items():
                for i in idx:
                    x = stem(ALTEZZE[i], cl[classe], R[i], np.random.default_rng(a.seme + 100 + 10 * i))
                    stems[(q, ruolo, i)] = x
                    f = radice / "stimoli" / f"{q}_{ruolo}_s{i + 1}.wav"
                    sf.write(f, x, SR, subtype="PCM_24")
                    righe_par.append([f.name, q, ruolo, i + 1, ALTEZZE[i], classe, cl[classe]["nome"],
                                      cl[classe]["pendenza"], cl[classe]["taglio"], cl[classe]["rumore"],
                                      len(R[i]), f"{lufs(x):.2f}", f"{20 * np.log10(np.abs(x).max()):.2f}"])
    # pratica: una quarta sopra, altro ritmo
    Rp = ritmi(np.random.default_rng(a.seme + 2), sincroni=a.sincroni)
    pratica = {}
    for q, cl in CLASSI.items():
        for classe, idx in RUOLI["a"].items():
            for i in idx:
                x = stem(ALTEZZE[i] * 2 ** (5 / 12), cl[classe], Rp[i], np.random.default_rng(a.seme + 200 + i))
                pratica[(q, i)] = x
                sf.write(radice / "stimoli" / f"pratica_{q}_s{i + 1}.wav", x, SR, subtype="PCM_24")

    with open(radice / "parametri_stimoli.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["file", "qualita", "ruolo", "sorgente", "f0_hz", "classe", "nome_classe", "pendenza",
                    "taglio_hz", "quota_rumore", "note", "lufs", "picco_dbfs"])
        w.writerows(righe_par)

    # prove
    base = [dict(qualita=q, disposizione=l, rotazione=r, ruolo=u)
            for q in CLASSI for l in ("C0", "A", "X") for r in ("R1", "R2") for u in ("a", "b")]
    b1 = ordina(rng, base)
    b2 = ordina(rng, base, vietato_primo=(b1[-1]["qualita"], b1[-1]["disposizione"]))
    pratica_prove = [dict(qualita="brillantezza", disposizione="A", rotazione="R1", ruolo="a"),
                     dict(qualita="rumorosita", disposizione="X", rotazione="R2", ruolo="a"),
                     dict(qualita="brillantezza", disposizione="C0", rotazione="R2", ruolo="a"),
                     dict(qualita="rumorosita", disposizione="A", rotazione="R2", ruolo="a")]

    # sessione
    eventi = []                                     # (nome, t_regione_inizio, t_regione_fine, t_cambio, d[4], audio)
    t = 0.0
    # calibrazione: rumore rosa sulla sorgente 1, una direzione alla volta (0-7)
    rosa = lfilter([0.049922035, -0.095993537, 0.050612699, -0.004408786], [1, -2.494956002, 2.017265875, -0.522189400],
                   np.random.default_rng(7).standard_normal(int(1.0 * SR)))
    nf = int(0.02 * SR)
    rosa[:nf] *= np.linspace(0, 1, nf)
    rosa[-nf:] *= np.linspace(1, 0, nf)
    rosa = a_lufs(rosa, -30.0)
    for k in range(8):
        eventi.append((f"CAL-{k + 1}", t, t + 1.5, t, [k, 0, 0, 0], {0: rosa}, t + 0.25))
        t += 1.5
    t += 3.0
    for j, p in enumerate(pratica_prove, 1):
        d = disposizione(p["disposizione"], p["rotazione"], p["ruolo"])
        aud = {i: pratica[(p["qualita"], i)] for i in range(4)}
        eventi.append((f"PROVA {j}", t, t + LEAD + DUR + RISPOSTA, t, d, aud, t + LEAD))
        t += LEAD + DUR + RISPOSTA
    chiave = []
    for blocco, ordine in ((1, b1), (2, b2)):
        if blocco == 2:
            eventi.append(("PAUSA", t, t + 30.0, t, [0, 0, 0, 0], {}, t))
            t += 30.0
        for p in ordine:
            n = len(chiave) + 1
            d = disposizione(p["disposizione"], p["rotazione"], p["ruolo"])
            aud = {i: stems[(p["qualita"], p["ruolo"], i)] for i in range(4)}
            nome = f"T{n:02d}"
            eventi.append((nome, t, t + LEAD + DUR + RISPOSTA, t, d, aud, t + LEAD))
            chiave.append([nome, blocco, p["qualita"], p["disposizione"], p["rotazione"], p["ruolo"],
                           f"{t + LEAD:.2f}"] + d)
            t += LEAD + DUR + RISPOSTA
    durata = t + 2.0

    tracce = [np.zeros(int(durata * SR) + SR) for _ in range(4)]
    for nome, ti, tf, tc, d, aud, ta in eventi:
        s = int(round(ta * SR))
        for i, x in aud.items():
            tracce[i][s:s + len(x)] += x
    picco = max(np.abs(x).max() for x in tracce)
    for i in range(4):
        sf.write(radice / "sessione" / f"sorgente_{i + 1}.wav", tracce[i][:int(durata * SR)], SR, subtype="PCM_24")

    with open(radice / "sessione" / "sessione_posizioni.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["regione", "inizio_s", "fine_s", "cambio_s", "d1", "d2", "d3", "d4"])
        for nome, ti, tf, tc, d, aud, ta in eventi:
            w.writerow([nome, f"{ti:.3f}", f"{tf:.3f}", f"{tc:.3f}"] + d)
    with open(radice / "chiave_SEGRETA.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["prova", "blocco", "qualita", "disposizione", "rotazione", "ruolo", "stimolo_s",
                    "d1", "d2", "d3", "d4"])
        w.writerows(chiave)
    with open(radice / "scheda_risposte.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        if a.sincroni:
            testa = ["prova", "qualita_sentita(B/R)", "divisione(M/S/V/3a/3b/4/?)", "separazione(1-7)",
                     "rapporto(con/contro/senza/?)", "note"]
        else:
            testa = ["prova", "qualita_sentita(B/R)", "coppia_1_scuri_o_tonici(0/1/2)",
                     "coppia_2_brillanti_o_rumorosi(0/1/2)", "gruppi(1-4)", "separazione(1-7)",
                     "rapporto(con/contro/senza/?)", "note"]
        w.writerow(testa)
        for j in range(1, 5):
            w.writerow([f"PROVA {j}"] + [""] * (len(testa) - 1))
        for c in chiave:
            w.writerow([c[0]] + [""] * (len(testa) - 1))
    print(f"sessione: {durata / 60:.1f} min, picco {20 * np.log10(picco):.1f} dBFS, seme {a.seme}")
    print(f"stimoli: {len(stems)} stem + {len(pratica)} di pratica; prove {len(chiave)}")


if __name__ == "__main__":
    main()
