"""Timbro e spazio: cinque qualita' per evento e scarto sopra l'automazione (26 novembre 2026;
v1.1 del 1 dicembre 2026: l'altezza come quinta qualita').

Due comandi.

1. ANALIZZA: per ogni traccia trova gli eventi (attacchi) e misura quattro qualita' del timbro, il piu'
   possibile indipendenti dall'altezza, e l'altezza stessa come quinta qualita', ciascuna fra 0 e 1:
     attacco       0 morbido .. 1 secco       tempo d'attacco 10-90 % in scala logaritmica
                                              (500 ms -> 0, 3 ms -> 1)
     brillantezza  0 scuro .. 1 brillante     baricentro del profilo per banda critica (24 bande Bark,
                                              energia^0,3, bande oltre 60 dB sotto la piu' forte escluse).
                                              Suoni armonici: la 'ricetta' delle armoniche riportata a 220 Hz,
                                              cosi' la stessa ricetta a 110 o 440 Hz vale uguale (--brillantezza
                                              assoluta per il valore come si sente, che sale con l'altezza)
     rumorosita'   0 armonico .. 1 rumoroso   rapporto armonico/rumore HNR = 10 log10(r / (1 - r)), con r il picco
                                              dell'autocorrelazione normalizzata (periodi fra 0,67 e 20 ms), come
                                              in Praat; 30 dB -> 0, -5 dB -> 1
     forma fine    0 cavo .. 1 pieno          quota di energia delle armoniche pari (2, 4, 6..) sul totale
                                              delle armoniche dalla 2 in su; 1 = dente di sega, 0 = onda
                                              quadra. Vuota se l'evento non e' armonico o non ha armoniche
                                              sopra la fondamentale (sinusoide).
     altezza       0 grave .. 1 acuto         fondamentale f0 (autocorrelazione, la stessa della rumorosita'),
                                              in ottave fra 50 e 1500 Hz (un semitono = 0,017); vuota se il
                                              suono non e' armonico. Con la brillantezza 'riferita' le due
                                              qualita' sono separate: colore senza altezza, e altezza.
   Le misure spettrali si fanno sulla parte tenuta dell'evento (dal picco fino a 0,6 s dopo).
   Un suono gia' in corso all'inizio della selezione e' un evento d'INIZIO (attacco sconosciuto). Dentro un
   suono lungo, ogni 0,25 s si rimisurano brillantezza, rumorosita', forma e altezza: se una si sposta di
   almeno 0,15 (l'altezza di almeno 1 semitono, --soglia-altezza) e resta spostata anche nella finestra dopo,
   si apre uno stato nuovo (CAMBIO), con l'attacco dell'evento.
     python timbro_spazio.py analizza USCITA_eventi.csv T1.wav T2.wav ... [--t0 0]

2. APPLICA: dati gli eventi e l'automazione di base delle sorgenti (posizioni X/Y/Z nel tempo), calcola
   la posizione dopo la regola.
     - stato: ogni sorgente tiene le qualita' del suo ultimo evento; lo stato cambia solo a un attacco;
     - distanza di timbro d fra due sorgenti sulle qualita' scelte come assi della mappa 3D (X, Y, Z; Z puo'
       mancare), media quadratica, fra 0 e 1; con una transizione lineare di TRANSIZIONE ms quando
       lo stato cambia;
     - gruppi: due sorgenti stanno nello stesso gruppo se 1 - d >= SENSIBILITA' (catene comprese): sono le
       coppie che la regola avvicina;
     - somiglianza della coppia rispetto alla soglia SENSIBILITA': w = 0,5 + ((1 - d) - soglia) / 0,3, fra 0 e 1;
       sopra la soglia (w > 0,5) la coppia e' nello stesso gruppo;
     - TENUTA minima: uno stato dura almeno TENUTA ms; i cambiamenti piu' vicini si rimandano alla fine
       della tenuta (vale lo stato piu' recente);
     - distanza obiettivo = distanza della base x (1 - REGOLA x (2w - 1)): con l'accordo (regola > 0) i simili
       si avvicinano e i diversi si allontanano, con la contraddizione il contrario; vale da 2 sorgenti in su;
     - la regola sposta il meno possibile: partendo dalla base, si minimizza lo scarto fra distanze
       ottenute e distanze obiettivo, con un'ancora debole verso la base (piano orizzontale X/Y);
     - posizione finale = base + FORZA x (soluzione - base); con --solo-angolo si tiene la distanza
       dall'ascoltatore della base; lo scarto entra e esce in RAMPA secondi ai bordi della selezione;
     - accordo: media sulle coppie di (2w - 1) x (1 - distanza nello spazio): +1 i simili vicini e i diversi
       lontani, -1 il contrario (base e finale).
     python timbro_spazio.py applica EVENTI.csv BASE.csv USCITA.csv STATI.csv --regola 0.8 --forza 0.6
            [--transizione 300] [--sensibilita 0.8] [--ax 1] [--ay 2] [--az 0] [--solo-angolo] [--rampa 0.1] [--tenuta 0]
   Assi: 0 attacco, 1 brillantezza, 2 rumorosita', 3 forma, 4 altezza; per --az, 5 = nessuno.
   BASE.csv: t, x1, y1, z1, x2, y2, z2, ... (coordinate della scena fra -1 e 1; X destra, Y fronte, Z alto).
"""
import argparse
import csv
import math
import sys

import numpy as np
import soundfile as sf
import librosa

QUALITA = ["attacco", "brillantezza", "rumorosita", "forma", "altezza"]
NQ = len(QUALITA)
BARK_BORDI = [20, 100, 200, 300, 400, 510, 630, 770, 920, 1080, 1270, 1480, 1720, 2000, 2320, 2700,
              3150, 3700, 4400, 5300, 6400, 7700, 9500, 12000, 15500]
BRILL_MIN, BRILL_MAX = 4.0, 16.0          # baricentro in Bark che vale 0 e 1
ATT_LENTO, ATT_SECCO = 0.5, 0.003          # tempo d'attacco (s) che vale 0 e 1
HNR_ARMONICO, HNR_RUMORE = 30.0, -5.0       # rapporto armonico/rumore (dB) che vale 0 e 1
PARI_SEGA = 0.637                          # quota delle pari in un dente di sega (vale 1)
GATE_DB = 45.0                             # eventi piu' deboli di cosi' rispetto al picco della traccia: scartati
PASSO_CAMBIO = 0.25                        # finestre (s) per i cambi di timbro dentro un suono lungo
SOGLIA_CAMBIO = 0.15                       # spostamento di una qualita' (0..1) che apre uno stato nuovo
ALT_MIN, ALT_MAX = 50.0, 1500.0            # f0 (Hz) che vale 0 e 1 (in ottave): il campo dell'autocorrelazione
SOGLIA_ALT = 1.0                           # semitoni di spostamento dell'altezza che aprono uno stato nuovo
SEMITONI_SCALA = 12 * math.log2(ALT_MAX / ALT_MIN)   # semitoni fra 0 e 1 della qualita' altezza


# ------------------------------------------------------------------------------------------------
# analisi
# ------------------------------------------------------------------------------------------------
def carica(percorso):
    x, sr = sf.read(percorso, always_2d=True)
    return x.mean(axis=1).astype(np.float64), sr


def inviluppo_rms(x, sr, passo_s=0.001, finestra_s=0.002):
    h = max(1, int(round(passo_s * sr)))
    w = max(h, int(round(finestra_s * sr)))
    if len(x) < w:
        x = np.pad(x, (0, w - len(x)))
    n = max(1, (len(x) - w) // h + 1)
    idx = np.arange(n) * h
    c = np.concatenate([[0.0], np.cumsum(x * x)])
    e = (c[idx + w] - c[idx]) / w
    return np.sqrt(np.maximum(e, 0)), h


def eventi(x, sr):
    """Inizio e fine (in campioni) degli eventi di una traccia.

    Le tracce sono stem separati: un attacco e' una salita di livello. Si cerca dove il livello
    (inviluppo a 5 ms) sale di almeno SALITA_DB rispetto al minimo dei 30 ms precedenti, sopra la soglia
    della traccia; l'inizio si riporta indietro al minimo che precede la salita. Gli attacchi lenti
    contano una volta sola: si unisce cio' che cade a meno di 100 ms o dentro la stessa salita.
    """
    SALITA_DB = 9.0
    env, h = inviluppo_rms(x, sr, 0.005, 0.010)
    if env.max() <= 0:
        return []
    db = 20 * np.log10(env + 1e-12)
    picco = db.max()
    soglia = picco - GATE_DB
    db_c = np.maximum(db, soglia - 20)                 # sotto la soglia conta come silenzio
    L = 6                                              # 30 ms
    on = []
    k = L
    while k < len(db_c):
        salita = db_c[k] - db_c[k - L:k].min()
        if salita >= SALITA_DB and db_c[k] > soglia:
            # inizio: l'ULTIMO punto vicino al minimo prima della salita (fino a 300 ms indietro)
            a = max(0, k - 60)
            seg = db_c[a:k + 1]
            k0 = a + int(np.nonzero(seg <= seg.min() + 1.0)[0][-1])
            # fine della salita: dove il livello smette di crescere
            k1 = k
            while k1 + 1 < len(db_c) and db_c[k1 + 1] >= db_c[k1] - 0.5:
                k1 += 1
            if not on or k0 * h - on[-1] > int(0.1 * sr):
                on.append(k0 * h)
            k = k1 + 1
        else:
            k += 1
    buoni = [int(s) for s in on]
    # suono gia' in corso all'inizio della selezione: evento d'inizio (il suo attacco non si conosce)
    inizio = bool(db_c[:L].max() > soglia) and (not buoni or buoni[0] > int(0.05 * sr))
    if inizio:
        buoni.insert(0, 0)
    out = []
    for i, s in enumerate(buoni):
        fine = buoni[i + 1] if i + 1 < len(buoni) else len(x)
        k0, k1 = s // h, max(s // h + 1, min(len(db), fine // h))
        pk = db[k0:k1].max()
        sotto = np.nonzero(db[k0:k1] < pk - 50)[0]
        # fine anticipata: il suono si spegne prima del prossimo attacco
        if len(sotto):
            kp = k0 + int(np.argmax(db[k0:k1]))
            dopo = sotto[sotto + k0 > kp]
            if len(dopo):
                fine = min(fine, (k0 + dopo[0]) * h)
        if fine - s >= int(0.03 * sr):                    # eventi piu' corti di 30 ms: scartati
            out.append((s, fine, "inizio" if (inizio and i == 0) else "attacco"))
    return out


def tempo_attacco(x, sr, s, fine):
    """Tempo d'attacco 10-90 %. Il livello di riferimento e' il massimo dell'inviluppo lisciato (20 ms),
    cosi' le fluttuazioni di un rumore non spostano il picco; le soglie si leggono sull'inviluppo fine."""
    env, h = inviluppo_rms(x[s:min(fine, s + sr)], sr, 0.001, 0.002)
    if len(env) < 2 or env.max() <= 0:
        return float("nan"), s
    k = max(1, int(round(0.02 * sr / h)))
    liscio = np.convolve(env, np.ones(k) / k, mode="same")
    kp = int(np.argmax(liscio))
    P = liscio[kp]
    k10 = int(np.argmax(env >= 0.1 * P))
    k90 = int(np.argmax(env >= 0.9 * P))
    if k90 < k10:
        k90 = k10
    return max((k90 - k10) * h / sr, 0.001), s + max(kp, k90) * h


def banda_tenuta(x, sr, s, picco, fine):
    a = max(picco, s + int(0.01 * sr))
    b = min(fine, picco + int(0.6 * sr))
    if b - a < int(0.04 * sr):
        a, b = s, fine
    return x[a:b]


def brillantezza(y, sr):
    n_fft = 4096
    if len(y) < n_fft:
        y = np.pad(y, (0, n_fft - len(y)))
    S = np.abs(librosa.stft(y, n_fft=n_fft, hop_length=1024, center=False)) ** 2
    P = S.mean(axis=1)
    f = librosa.fft_frequencies(sr=sr, n_fft=n_fft)
    E = np.zeros(24)
    for b in range(24):
        m = (f >= BARK_BORDI[b]) & (f < BARK_BORDI[b + 1])
        if m.any():
            E[b] = P[m].sum()
    if E.max() <= 0:
        return float("nan")
    E[E < E.max() * 1e-6] = 0
    w = E ** 0.3
    return float((w * (np.arange(24) + 0.5)).sum() / w.sum())


def aperiodicita(y, sr):
    """1 - picco dell'autocorrelazione normalizzata (con la correzione della finestra), e f0."""
    n = 2048
    if len(y) < n:
        y = np.pad(y, (0, n - len(y)))
    win = np.hanning(n)
    rw = np.correlate(win, win, "full")[n - 1:]
    rw = rw / rw[0]
    lmin, lmax = int(sr / 1500), min(int(sr / 50), n // 2)
    picchi, f0s, pesi = [], [], []
    for a in range(0, len(y) - n + 1, 1024):
        fr = y[a:a + n] - y[a:a + n].mean()
        en = float((fr * fr).sum())
        if en <= 1e-12:
            continue
        X = np.fft.rfft(fr * win, 2 * n)
        r = np.fft.irfft(np.abs(X) ** 2)[:n]
        r = r / r[0] / np.maximum(rw, 1e-3)
        seg = r[lmin:lmax]
        # periodo: il PRIMO massimo locale alto quasi quanto il massimo assoluto (evita l'ottava sotto,
        # che ha lo stesso picco perche' anche 2T e' un periodo)
        top = float(seg.max())
        k = int(np.argmax(seg))
        for c in range(1, len(seg) - 1):
            if seg[c] >= seg[c - 1] and seg[c] >= seg[c + 1] and seg[c] >= 0.9 * top:
                k = c
                break
        rv = float(min(top, 1.0))
        L = lmin + k
        if 1 <= k < len(seg) - 1:                      # interpolazione parabolica del periodo
            a0, b0, c0 = seg[k - 1], seg[k], seg[k + 1]
            den = a0 - 2 * b0 + c0
            if den != 0:
                L = L + 0.5 * (a0 - c0) / den
        picchi.append(rv)
        f0s.append(sr / L)
        pesi.append(en)
    if not picchi:
        return float("nan"), float("nan"), 0.0
    o = np.argsort(picchi)
    cw = np.cumsum(np.array(pesi)[o])
    r_med = float(np.array(picchi)[o][np.searchsorted(cw, cw[-1] / 2)])
    armonici = [f for f, p in zip(f0s, picchi) if p >= 0.7]
    f0 = float(np.median(armonici)) if armonici else float("nan")
    return 1.0 - r_med, f0, r_med


def armoniche(y, sr, f0, k_max=40):
    """Ampiezze delle armoniche 1..k_max (fino a 0,45 sr)."""
    n_fft = 16384
    if len(y) < n_fft:
        y = np.pad(y, (0, n_fft - len(y)))
    S = np.abs(librosa.stft(y, n_fft=n_fft, hop_length=4096, center=False)).mean(axis=1)
    f = librosa.fft_frequencies(sr=sr, n_fft=n_fft)
    A = {}
    k = 1
    while k <= k_max and k * f0 < 0.45 * sr:
        m = (f >= k * f0 * 0.97) & (f <= k * f0 * 1.03)
        A[k] = float(S[m].max()) if m.any() else 0.0
        k += 1
    return A


def quota_pari(A):
    if 1 not in A or A[1] <= 0:
        return float("nan")
    pari = sum(v * v for kk, v in A.items() if 2 <= kk <= 16 and kk % 2 == 0)
    dispari = sum(v * v for kk, v in A.items() if 3 <= kk <= 16 and kk % 2 == 1)
    if pari + dispari < 1e-4 * A[1] ** 2:              # niente sopra la fondamentale: sinusoide
        return float("nan")
    return pari / (pari + dispari)


def brillantezza_riferita(A, f_rif=220.0):
    """Baricentro in Bark della 'ricetta' delle armoniche riportata a una fondamentale fissa: la stessa
    ricetta suonata a 110 o a 440 Hz da' lo stesso valore (solo timbro, non altezza)."""
    if not A:
        return float("nan")
    E = np.zeros(24)
    for k, v in A.items():
        fk = k * f_rif
        for b in range(24):
            if BARK_BORDI[b] <= fk < BARK_BORDI[b + 1]:
                E[b] += v * v
                break
    if E.max() <= 0:
        return float("nan")
    E[E < E.max() * 1e-6] = 0
    w = E ** 0.3
    return float((w * (np.arange(24) + 0.5)).sum() / w.sum())


def scala(v, a, b):
    return float(np.clip((v - a) / (b - a), 0, 1)) if np.isfinite(v) else float("nan")


def misura(y, sr, modo_brill):
    """Brillantezza, rumorosita' e forma fine di un tratto di suono (valori grezzi e 0..1)."""
    br = brillantezza(y, sr)
    ap, f0, rmed = aperiodicita(y, sr)
    armonico = np.isfinite(rmed) and rmed >= 0.7 and np.isfinite(f0)
    A = armoniche(y, sr, f0) if armonico else {}
    pq = quota_pari(A) if armonico else float("nan")
    br_rif = brillantezza_riferita(A) if armonico else float("nan")
    # suoni armonici: brillantezza della ricetta (indipendente dall'altezza); gli altri: assoluta
    br_q = br_rif if (modo_brill == "riferita" and np.isfinite(br_rif)) else br
    hnr = float(np.clip(10 * np.log10(max(rmed, 1e-6) / max(1 - rmed, 1e-6)), -20, 60)) if np.isfinite(rmed) else float("nan")
    liv = 20 * np.log10(np.sqrt(np.mean(y * y)) + 1e-12)
    alt = scala(math.log2(f0), math.log2(ALT_MIN), math.log2(ALT_MAX)) if armonico else float("nan")
    q = [scala(br_q, BRILL_MIN, BRILL_MAX), scala(hnr, HNR_ARMONICO, HNR_RUMORE), scala(pq, 0.0, PARI_SEGA), alt]
    grezzi = [br, br_rif, hnr, pq, f0 if armonico else float("nan"), liv]
    return grezzi, q


def scarto_q(q1, q2):
    """Differenza massima fra due misure (brillantezza, rumorosita', forma, altezza). L'altezza e' pesata
    in modo che SOGLIA_ALT semitoni valgano SOGLIA_CAMBIO. Una qualita' che c'e' in una e manca nell'altra
    (armonico <-> non armonico) conta come cambio pieno."""
    d = 0.0
    for i, (a, b) in enumerate(zip(q1, q2)):
        if np.isfinite(a) and np.isfinite(b):
            peso = SOGLIA_CAMBIO * SEMITONI_SCALA / SOGLIA_ALT if i == 3 else 1.0
            d = max(d, abs(a - b) * peso)
        elif np.isfinite(a) != np.isfinite(b):
            d = max(d, 1.0)
    return d


def cambi_di_timbro(x, sr, da, fine, q0, modo_brill):
    """Dentro un suono lungo: finestre di PASSO_CAMBIO s; uno stato nuovo quando le qualita' si spostano
    di almeno SOGLIA_CAMBIO dallo stato corrente e restano spostate anche nella finestra dopo."""
    w = int(PASSO_CAMBIO * sr)
    misure = []
    a = da
    while a + w <= fine:
        misure.append((a, misura(x[a:a + w], sr, modo_brill)))
        a += w
    out, qc, i = [], q0, 0
    while i + 1 < len(misure):
        a, (g1, q1) = misure[i]
        _, (g2, q2) = misure[i + 1]
        if scarto_q(q1, qc) >= SOGLIA_CAMBIO and scarto_q(q2, qc) >= SOGLIA_CAMBIO and scarto_q(q1, q2) < SOGLIA_CAMBIO:
            g, q = misura(x[a:a + 2 * w], sr, modo_brill)       # misura sulle due finestre insieme
            out.append((a, g, q))
            qc = q
            i += 2
        else:
            i += 1
    return out


def cmd_analizza(a):
    righe = []
    for k, percorso in enumerate(a.tracce, start=1):
        x, sr = carica(percorso)
        if np.max(np.abs(x)) == 0:
            print(f"traccia {k}: silenziosa", file=sys.stderr)
            continue
        ev = eventi(x, sr)
        n_att = n_cambi = 0
        for s, fine, tipo in ev:
            if tipo == "inizio":
                at, picco = float("nan"), s                    # attacco avvenuto prima della selezione
            else:
                at, picco = tempo_attacco(x, sr, s, fine)
            y = banda_tenuta(x, sr, s, picco, fine)
            g, q4 = misura(y, sr, a.brillantezza)
            q_att = scala(math.log10(at) if np.isfinite(at) else float("nan"), math.log10(ATT_LENTO), math.log10(ATT_SECCO))
            righe.append([k, a.t0 + s / sr, a.t0 + fine / sr, at * 1000] + g + [q_att] + q4 + [tipo])
            n_att += 1
            da = max(picco, s + int(0.01 * sr)) + int(0.6 * sr)    # dopo il tratto gia' misurato
            for c, gc, qc in cambi_di_timbro(x, sr, da, fine, q4, a.brillantezza):
                righe.append([k, a.t0 + c / sr, a.t0 + fine / sr, at * 1000] + gc + [q_att] + qc + ["cambio"])
                n_cambi += 1
        print(f"traccia {k}: {n_att} eventi, {n_cambi} cambi di timbro")
    righe.sort(key=lambda r: (r[0], r[1]))
    with open(a.uscita, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["# brill_bark=%g..%g att_s=%g..%g hnr_db=%g..%g pari_sega=%g gate_db=%g brillantezza=%s "
                    "passo_cambio_s=%g soglia_cambio=%g altezza_hz=%g..%g soglia_altezza_semitoni=%g"
                    % (BRILL_MIN, BRILL_MAX, ATT_LENTO, ATT_SECCO, HNR_ARMONICO, HNR_RUMORE, PARI_SEGA, GATE_DB,
                       a.brillantezza, PASSO_CAMBIO, SOGLIA_CAMBIO, ALT_MIN, ALT_MAX, SOGLIA_ALT)])
        w.writerow(["traccia", "inizio_s", "fine_s", "attacco_ms", "baricentro_bark", "baricentro_riferito_bark",
                    "hnr_db", "quota_pari", "f0_hz", "livello_db",
                    "q_attacco", "q_brillantezza", "q_rumorosita", "q_forma", "q_altezza", "tipo"])
        for r in righe:
            w.writerow([r[0]] + [("" if not np.isfinite(v) else f"{v:.4f}") for v in r[1:-1]] + [r[-1]])


# ------------------------------------------------------------------------------------------------
# applica
# ------------------------------------------------------------------------------------------------
def leggi_eventi(percorso, n_sorgenti):
    ev = {k: [] for k in range(1, n_sorgenti + 1)}
    with open(percorso) as fh:
        righe = [r for r in fh if not r.startswith("#")]
    for r in csv.DictReader(righe):
        k = int(r["traccia"])
        if k in ev:
            q = [float(r.get("q_" + nome) or "nan") for nome in QUALITA]   # eventi v1: altezza vuota
            ev[k].append((float(r["inizio_s"]), q))
    for k in ev:
        ev[k].sort(key=lambda e: e[0])
    return ev


def leggi_base(percorso):
    with open(percorso) as fh:
        righe = [r for r in fh if not r.startswith("#")]
    R = list(csv.reader(righe))
    dati = np.array([[float(v) for v in r] for r in R[1:]])
    t = dati[:, 0]
    n = (dati.shape[1] - 1) // 3
    B = dati[:, 1:1 + 3 * n].reshape(len(t), n, 3)
    return t, B


def distanze_timbro(Q, assi):
    """Q: (N, NQ); assi: le qualita' della mappa (2 o 3, senza ripetizioni).
    Restituisce la matrice N x N (NaN dove non si puo' dire)."""
    N = Q.shape[0]
    D = np.full((N, N), np.nan)
    for i in range(N):
        D[i, i] = 0.0
        for j in range(i + 1, N):
            d = [(Q[i, k] - Q[j, k]) ** 2 for k in assi if np.isfinite(Q[i, k]) and np.isfinite(Q[j, k])]
            if d:
                D[i, j] = D[j, i] = math.sqrt(sum(d) / len(d))
    return D


def gruppi(D, sens):
    N = D.shape[0]
    par = list(range(N))

    def f(x):
        while par[x] != x:
            x = par[x]
        return x
    for i in range(N):
        for j in range(i + 1, N):
            if np.isfinite(D[i, j]) and 1 - D[i, j] >= sens:
                par[f(i)] = f(j)
    radici = {}
    for i in range(N):
        radici.setdefault(f(i), []).append(i)
    G = sorted(radici.values(), key=lambda g: (-len(g), g[0]))
    gid = np.zeros(N, dtype=int)
    for k, g in enumerate(G):
        for i in g:
            gid[i] = k + 1 if len(g) > 1 else 0          # 0 = da solo
    return G, gid


def forma_gruppo(G, N):
    if len(G) == 1:
        return "tutti uno"
    if len(G) == N:
        return "tutti distinti"
    return " + ".join(str(len(g)) for g in G)


AMPIEZZA = 0.15      # intorno alla soglia (Sensibilita') la somiglianza passa da "si allontanano" a "si avvicinano"
S_RIF = 1.0          # distanza nello spazio (unita' della scena) che conta come neutra per l'accordo
S_MIN = 0.25         # distanza minima da cui partire quando la regola deve separare due suoni sovrapposti


def somiglianza(Dt, sens):
    """w fra 0 e 1 per ogni coppia, dalla somiglianza 1 - d e dalla soglia SENS (la Sensibilita' del pannello):
    w = 0,5 alla soglia, 1 quando la coppia e' piu' simile della soglia di AMPIEZZA o oltre, 0 quando e' meno
    simile di AMPIEZZA o oltre. NaN dove non si puo' dire. Con w > 0,5 la coppia sta nello stesso gruppo."""
    sim = 1 - np.nan_to_num(Dt)
    return np.where(np.isfinite(Dt), np.clip(0.5 + (sim - sens) / (2 * AMPIEZZA), 0, 1), np.nan)


def risolvi(B, Dt, r, f, solo_angolo, sens, iterazioni=500, passo=0.05, ancora=0.04):
    """B: (G, N, 2) base; Dt: (G, P) distanze di timbro per coppia (NaN = non note).

    Distanza obiettivo per ogni coppia: base x (1 - r (2w - 1)), w dalla soglia SENS (somiglianza()). Con r > 0
    (accordo) le coppie sopra la soglia (w = 1) si avvicinano, quelle sotto (w = 0) si allontanano, quelle sulla
    soglia (w = 0,5) restano; con r < 0
    (contraddizione) il contrario. Vale da 2 sorgenti in su. Poi, partendo dalla base, si cerca la
    disposizione piu' vicina che rispetta le distanze obiettivo (ancora debole verso la base)."""
    Gn, N, _ = B.shape
    I, J = np.triu_indices(N, 1)
    P = len(I)
    M = np.zeros((N, P))
    M[I, np.arange(P)] = 1.0
    M[J, np.arange(P)] = -1.0
    S = np.linalg.norm(B[:, I] - B[:, J], axis=2)                      # (G, P) distanze della base
    w = somiglianza(Dt, sens)
    fattore = np.where(np.isfinite(w), 1 - r * (2 * np.nan_to_num(w) - 1), 1.0)
    T = np.where(fattore > 1, np.maximum(S, S_MIN), S) * fattore
    X = B.copy()
    if f > 0 and abs(r) > 0 and P > 0:
        for _ in range(iterazioni):
            d = X[:, I] - X[:, J]                                          # (G, P, 2)
            L = np.maximum(np.linalg.norm(d, axis=2), 1e-4)
            e = (L - T) / L
            g = np.einsum("np,gpc->gnc", M, e[:, :, None] * d)
            X -= passo * (g + ancora * (X - B))
    F = B + f * (X - B)
    if solo_angolo:
        rb = np.linalg.norm(B, axis=2)
        rf = np.maximum(np.linalg.norm(F, axis=2), 1e-9)
        F = F * (rb / rf)[:, :, None]
    return F, T


def accordo(Dt_riga, dist_riga, sens):
    """+1 = i simili vicini e i diversi lontani; -1 = il contrario; 0 = indifferente.
    Media sulle coppie note di (2w - 1) x (1 - distanza / S_RIF), limitata a -1..+1."""
    w = somiglianza(Dt_riga, sens)
    m = np.isfinite(w)
    if not m.any():
        return 0.0
    v = (2 * w[m] - 1) * (1 - dist_riga[m] / S_RIF)
    return float(np.clip(v.mean(), -1, 1))


def tenuta_minima(t0, t1, tempi, tenuta):
    """Istanti in cui si apre uno stato. Uno stato dura almeno TENUTA secondi: un cambiamento che arriva prima
    si rimanda alla fine della tenuta (e li' vale lo stato piu' recente); nessun cambiamento si perde."""
    tenuti = [t0]
    if tenuta <= 0:
        return tenuti + list(tempi)
    ultimo, in_attesa, i = t0, False, 0
    while i < len(tempi):
        c, permesso = tempi[i], ultimo + tenuta
        if c >= permesso - 1e-9:
            if in_attesa and permesso < c - 1e-9:
                tenuti.append(permesso)
                ultimo, in_attesa = permesso, False
                continue
            tenuti.append(c)
            ultimo, in_attesa = c, False
        else:
            in_attesa = True
        i += 1
    if in_attesa and ultimo + tenuta <= t1:
        tenuti.append(ultimo + tenuta)
    return tenuti


def cmd_applica(a):
    t, B3 = leggi_base(a.base)
    G, N, _ = B3.shape
    ev = leggi_eventi(a.eventi, N)
    t0, t1 = t[0], t[-1]

    # stati: ogni attacco di una sorgente qualsiasi apre uno stato nuovo
    cambi = sorted({e[0] for k in ev for e in ev[k] if t0 - 1e-9 <= e[0] <= t1})
    cambi = tenuta_minima(t0, t1, [c for c in cambi if c > t0 + 1e-6], a.tenuta / 1000.0)

    def qualita_a(tt):
        Q = np.full((N, NQ), np.nan)
        for k in range(1, N + 1):
            L = ev[k]
            if not L:
                continue
            ult = None
            for e in L:
                if e[0] <= tt + 1e-9:
                    ult = e
                else:
                    break
            Q[k - 1] = (ult or L[0])[1]
        return Q
    QS = [qualita_a(c) for c in cambi]
    assi = []
    for q in (a.ax, a.ay, a.az):
        if 0 <= q < NQ and q not in assi:
            assi.append(q)
    DS = [distanze_timbro(Q, assi) for Q in QS]
    GS = [gruppi(D, a.sensibilita) for D in DS]

    # distanze di timbro per ogni punto della griglia, con la transizione
    I, J = np.triu_indices(N, 1)
    Dt = np.zeros((G, len(I)))
    stato = np.zeros(G, dtype=int)
    tr = max(a.transizione / 1000.0, 1e-6)
    for g in range(G):
        s = max(0, int(np.searchsorted(cambi, t[g] + 1e-9)) - 1)
        stato[g] = s
        Dn = DS[s][I, J]
        if s > 0 and a.transizione > 0:
            u = min(1.0, (t[g] - cambi[s]) / tr)
            Dp = DS[s - 1][I, J]
            Dn = np.where(np.isfinite(Dp) & np.isfinite(Dn), (1 - u) * Dp + u * Dn, Dn)
        Dt[g] = Dn

    B = B3[:, :, :2]
    F, T = risolvi(B, Dt, a.regola, a.forza, a.solo_angolo, a.sensibilita)
    # rampa ai bordi della selezione: lo scarto entra ed esce senza salti
    if a.rampa > 0:
        w = np.clip(np.minimum(t - t0, t1 - t) / a.rampa, 0, 1)
        F = B + w[:, None, None] * (F - B)
    F = np.clip(F, -1, 1)
    scarto = np.linalg.norm(F - B, axis=2)

    acc_b = np.array([accordo(Dt[g], np.linalg.norm(B[g, I] - B[g, J], axis=1), a.sensibilita) for g in range(G)])
    acc_f = np.array([accordo(Dt[g], np.linalg.norm(F[g, I] - F[g, J], axis=1), a.sensibilita) for g in range(G)])

    with open(a.uscita, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow([f"# regola={a.regola:g} forza={a.forza:g} transizione_ms={a.transizione:g} "
                    f"sensibilita={a.sensibilita:g} ax={a.ax} ay={a.ay} az={a.az} solo_angolo={int(a.solo_angolo)} rampa_s={a.rampa:g} "
                    f"tenuta_ms={a.tenuta:g}"])
        intest = ["t", "stato", "accordo_base", "accordo_finale"]
        for k in range(1, N + 1):
            intest += [f"x{k}", f"y{k}", f"z{k}", f"scarto{k}"]
        w.writerow(intest)
        for g in range(G):
            r = [f"{t[g]:.4f}", stato[g], f"{acc_b[g]:.4f}", f"{acc_f[g]:.4f}"]
            for k in range(N):
                r += [f"{F[g, k, 0]:.5f}", f"{F[g, k, 1]:.5f}", f"{B3[g, k, 2]:.5f}", f"{scarto[g, k]:.5f}"]
            w.writerow(r)

    with open(a.stati, "w", newline="") as fh:
        w = csv.writer(fh)
        intest = ["stato", "t", "forma", "gruppi"]
        for k in range(1, N + 1):
            intest += [f"gruppo{k}"] + [f"{q}{k}" for q in QUALITA]
        w.writerow(intest)
        for s, c in enumerate(cambi):
            Gr, gid = GS[s]
            testo = "|".join(" ".join(str(i + 1) for i in g) for g in Gr)
            r = [s, f"{c:.4f}", forma_gruppo(Gr, N), testo]
            for k in range(N):
                r += [int(gid[k])] + [("" if not np.isfinite(v) else f"{v:.4f}") for v in QS[s][k]]
            w.writerow(r)

    print(f"sorgenti {N}, punti {G}, stati {len(cambi)}")
    print(f"accordo della base: media {acc_b.mean():+.2f}; dopo la regola: media {acc_f.mean():+.2f}")
    print(f"scarto: medio {scarto.mean():.3f}, massimo {scarto.max():.3f}")


def main():
    global SOGLIA_ALT
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("analizza")
    p.add_argument("uscita")
    p.add_argument("tracce", nargs="+")
    p.add_argument("--t0", type=float, default=0.0)
    p.add_argument("--soglia-altezza", type=float, default=SOGLIA_ALT,
                   help="semitoni di spostamento dell'altezza che aprono uno stato nuovo (default 1)")
    p.add_argument("--brillantezza", choices=["riferita", "assoluta"], default="riferita",
                   help="riferita: per i suoni armonici la ricetta delle armoniche portata a 220 Hz (default); "
                        "assoluta: il baricentro come si sente, che sale con l'altezza")
    p = sub.add_parser("applica")
    p.add_argument("eventi")
    p.add_argument("base")
    p.add_argument("uscita")
    p.add_argument("stati")
    p.add_argument("--regola", type=float, default=0.8)
    p.add_argument("--forza", type=float, default=0.6)
    p.add_argument("--transizione", type=float, default=300.0)
    p.add_argument("--sensibilita", type=float, default=0.8)
    p.add_argument("--ax", type=int, default=1)
    p.add_argument("--ay", type=int, default=2)
    p.add_argument("--az", type=int, default=0, help="terzo asse della mappa (5 = nessuno)")
    p.add_argument("--solo-angolo", action="store_true")
    p.add_argument("--rampa", type=float, default=0.1)
    p.add_argument("--tenuta", type=float, default=0.0, help="durata minima di uno stato (ms)")
    a = ap.parse_args()
    if a.cmd == "analizza":
        SOGLIA_ALT = max(a.soglia_altezza, 0.05)
        cmd_analizza(a)
    else:
        cmd_applica(a)


if __name__ == "__main__":
    main()
