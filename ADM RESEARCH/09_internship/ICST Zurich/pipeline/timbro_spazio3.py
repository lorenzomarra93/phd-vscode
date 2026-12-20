"""Timbro e spazio 3 (8 dicembre 2026, sera): due moduli in catena sopra l'automazione.

Decisioni di Lorenzo (proposta_timbro_spazio3_2026-12-08.md): mappa attorno all'automazione con un punto neutro
fisso, mappa comune a tutti i suoni, descrittori continui, regola del gruppo come il legame variabile v2.1
(+ accordo: chi si somiglia si unisce; - contraddizione: si uniscono i diversi), tempi di unione e separazione
visibili, Tenuta minima e Transizione non servono piu' (non ci sono stati).

Catena:  automazione B  ->  MODULO 1 (ogni suono per conto suo)  ->  P1  ->  MODULO 2 (il gruppo)  ->  P2
         uscita = P1 + Forza2 (P2 - P1); con il modulo 2 spento P1; con il modulo 1 spento P1 = B.
         Ai bordi della selezione lo scarto dall'automazione entra ed esce in 0,1 s (--rampa). Limiti -1..1.
Assi ICST: X sinistra/destra, Y dietro/davanti, Z elevazione (coordinate -1..+1).

ANALIZZA: per ogni traccia, 20 fotogrammi al secondo, valori 0..1 come la v1.2:
  attacco       baricentro temporale dell'ultimo attacco (v1.2), tenuto fino al prossimo; gli eventi d'inizio
                e d'entrata (attacco sconosciuto) tengono il valore dell'attacco precedente
  brillantezza  baricentro sulle 24 bande critiche (energia^0,3), 4..16 Bark; anche "riferita": per i
                fotogrammi armonici la ricetta delle armoniche riportata a 220 Hz (non sale con l'altezza)
  rumorosita'   HNR dal picco dell'autocorrelazione (finestra 2048), 30 dB -> 0, -5 dB -> 1
  densita'      attacchi della traccia negli ultimi 3 s (causale), scala logaritmica 1 in 3 s .. 8 al s
  dinamica      loudness pesata K su 100 ms centrati sul fotogramma, -54 .. -6 LUFS
  altezza       f0 (se il fotogramma e' armonico), 50 .. 1500 Hz in ottave
  inviluppo     (v3d) livello pesato K su finestre di 5 ms, 200 al secondo, -54 .. -6 LUFS come la dinamica,
                salvato a parte (E, tE): l'inseguitore si applica in APPLICA con il Rilascio scelto
  piu' il profilo sulle 24 bande (somiglianza.py) per la sovrapposizione spettrale e il livello.
  Nei silenzi (45 dB sotto il picco della traccia) si tiene l'ultimo valore valido. Altezza e brillantezza
  riferita passano per una mediana causale di 3 fotogrammi (salti d'ottava sugli attacchi).
     python timbro_spazio3.py analizza ANALISI.npz T1.wav T2.wav ... [--t0 0]

APPLICA:
  Modulo 1. Per ogni asse a con un descrittore q (menu comune a tutti i suoni) e ogni suono k:
     posizione_a = automazione_a + Forza1 * escursione_k * 2 (q - neutro_a) * segno_a
     (descrittori lisciati in modo causale, 0,15 s). Un descrittore che manca non sposta.
     Inviluppo (v3d): inseguitore con attacco istantaneo e Rilascio R (--rilascio, ms): sale subito sul colpo,
     scende al massimo con la costante R, nei silenzi continua a scendere; niente lisciatura ne' valori tenuti.
     Il campione su ogni punto della griglia e' il massimo dell'ultimo passo, cosi' il colpo non cade fra due punti.
  Modulo 2. Somiglianza di ogni coppia s = sovrapposizione spettrale (come differenza_spettro.py, Overlap).
     finestra g = clamp((s - Molti) / (Uno - Molti)), Molti = Sensibilita' - 0,25, Uno = Sensibilita' + 0,25;
     legame obiettivo Lr = R g (R >= 0, accordo) oppure |R| (1 - g) (R < 0, contraddizione);
     il legame L segue Lr guardando solo il passato: tempo di Unione quando sale, di Separazione quando scende.
     Carrier spento: ogni suono va verso la media pesata dei posti degli altri, pesi W = L / (2 - L)
        (con due suoni e' esattamente la v2.1: separazione (1 - L) D, distanza e altezza verso la media;
         con tutti i legami a 1 i suoni vanno nello stesso punto). L'azimut si muove lungo il cerchio.
     Carrier acceso: ogni suono va verso il carrier di L (con L = 1 lo raggiunge), inseguendo la sua posizione
        di tau secondi fa: tau = Ritardo (1 - g) in accordo, Ritardo g in contraddizione. Il carrier non si
        sposta. Al cambio di carrier si passa dal vecchio al nuovo nel tempo di Unione.
  Modulo 3 (v3f, 14 dic: TEMPORAL PROXIMITY, vicinanza temporale; sostituisce la correlazione degli inviluppi
     della v3e), dopo il modulo 2 e indipendente dalla sovrapposizione spettrale. Per ogni coppia e ogni istante:
     per ogni evento delle due tracce negli ultimi Memoria secondi (la Finestra del pannello) si prende la distanza
     dall'evento piu' vicino dell'altra traccia, nei due versi. La distanza si divide per meta' dell'intervallo
     tipico fra gli eventi DENTRO ciascuna traccia (mediana locale), con un tetto assoluto TETTO: entro T_INSIEME
     (35 ms) vale 1, a meta' fra due eventi (o oltre TETTO) vale 0, in mezzo lineare; poi la media. Non presuppone
     cicli: si rapporta alla densita' locale. Un evento conta T_INSIEME dopo il suo inizio (il compagno simultaneo
     ha il tempo di arrivare). Se in memoria una delle due tracce non ha eventi si tiene l'ultimo valore. Gli eventi
     sono quelli del rilevatore della v1.2, salvati nell'analisi (EV). Prototipo e confronto:
     prototipo_vicinanza_temporale_2026-12-14/. Poi come il
     modulo 2 senza carrier: finestra Molti/Uno attorno alla Sensibilita' del ritmo, Regola del ritmo (+ chi
     colpisce insieme si unisce, - chi si alterna si unisce), tempi di Unione e Separazione, ognuno verso la
     media pesata degli altri. uscita = P2 + Forza3 (P3 - P2).
     python timbro_spazio3.py applica ANALISI.npz BASE.csv USCITA.csv [opzioni: vedi main()]
"""
import argparse
import csv
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import timbro_spazio as v1  # noqa: E402
import somiglianza as sm  # noqa: E402

VERSIONE = "2026-12-14-v3f"
FPS = 20.0
LISCIO_S = 0.15            # lisciatura causale dei descrittori (modulo 1)
GATE_DB = 45.0             # silenzio della traccia (come la v1.2)
GATE_COPPIA_DB = 50.0      # silenzio per la sovrapposizione (come differenza_spettro.py)
DIN_FINESTRA_S = 0.10
ENV_FPS = 200.0            # inviluppo (v3d): 200 valori al secondo su finestre di 5 ms
RIT_SOGLIA = 0.03          # (v3e, non piu' usato dal modulo 3) deviazione minima dell'inviluppo
T_INSIEME = 0.035          # v3f: eventi piu' vicini di cosi' sono simultanei (vicinanza 1)
TETTO = 1.0                # v3f: tetto assoluto della meta' intervallo: oltre 1 s due eventi non sono mai vicini
FINESTRA_DENS = 3.0
LARGHEZZA = 0.5            # finestra Molti/Uno attorno alla Sensibilita'
MIN_DIST = 0.05            # sotto questa distanza dal centro un posto non ha direzione
N_FFT = 4096
# colonne di Q: 0 attacco, 1 brillantezza assoluta, 2 brillantezza riferita, 3 rumorosita', 4 densita',
# 5 dinamica, 6 altezza; sulla griglia anche 7 inviluppo. Menu del pannello: 0 nessuno, 1 attacco,
# 2 brillantezza, 3 rumorosita', 4 densita', 5 dinamica, 6 altezza, 7 inviluppo.
NOMI_MENU = ["nessuno", "attacco", "brillantezza", "rumorosita'", "densita'", "dinamica", "f0 (altezza)", "inviluppo"]
N_DESCR = 7


def colonna(d, riferita):
    return {1: 0, 2: 2 if riferita else 1, 3: 3, 4: 4, 5: 5, 6: 6, 7: 7}[d]


def livello_fine(x, sr):
    """Inviluppo grezzo (v3d): livello pesato K su finestre di 5 ms, ENV_FPS al secondo, 0..1 come la dinamica."""
    hop = int(round(sr / ENV_FPS))
    yk = v1.pesatura_k(x, sr)
    cs = np.concatenate([[0.0], np.cumsum(yk * yk)])
    centri = np.arange(1 + len(x) // hop) * hop
    a = np.clip(centri - hop // 2, 0, len(x))
    b = np.clip(centri + hop // 2, 0, len(x))
    ms = (cs[b] - cs[a]) / np.maximum(b - a, 1)
    return np.nan_to_num(scala(-0.691 + 10 * np.log10(np.maximum(ms, 1e-12)), v1.DIN_MIN, v1.DIN_MAX), nan=0.0)


def misura_ritmo(ea, eb, n):
    """Modulo 3: correlazione degli inviluppi su n campioni che guardano solo il passato, riportata a 0..1.
    Restituisce (s, ok): s = (r + 1) / 2, NaN dove una delle due tracce e' ferma."""
    def somma(v):
        c = np.concatenate([[0.0], np.cumsum(v)])
        idx = np.arange(1, len(v) + 1)
        lo = np.maximum(idx - n, 0)
        return c[idx] - c[lo], idx - lo
    ea = np.asarray(ea, dtype=float)
    eb = np.asarray(eb, dtype=float)
    sa, m = somma(ea)
    sb, _ = somma(eb)
    saa, _ = somma(ea * ea)
    sbb, _ = somma(eb * eb)
    sab, _ = somma(ea * eb)
    ma, mb = sa / m, sb / m
    va = np.maximum(saa / m - ma * ma, 0.0)
    vb = np.maximum(sbb / m - mb * mb, 0.0)
    cov = sab / m - ma * mb
    ok = (va > RIT_SOGLIA ** 2) & (vb > RIT_SOGLIA ** 2) & (m >= max(2, n // 2))
    r = np.where(ok, cov / np.sqrt(np.maximum(va * vb, 1e-12)), np.nan)
    return np.where(ok, np.clip((r + 1) / 2, 0, 1), np.nan), ok


def vicinanza_temporale(ea, eb, t, memoria):
    """Modulo 3 (v3f): temporal proximity di due tracce sugli istanti t, guardando solo il passato.
    ea, eb: istanti degli eventi (s). Restituisce valori 0..1, NaN dove non si puo' dire (da tenere)."""
    ea = np.sort(np.asarray(ea, dtype=float))
    eb = np.sort(np.asarray(eb, dtype=float))
    out = np.full(len(t), np.nan)
    if len(ea) == 0 or len(eb) == 0:
        return out

    def vicini(x, y):
        """Per ogni x, distanza dall'elemento piu' vicino di y (ordinato, non vuoto)."""
        i = np.searchsorted(y, x)
        sx = np.abs(x - y[np.clip(i - 1, 0, len(y) - 1)])
        dx = np.abs(y[np.clip(i, 0, len(y) - 1)] - x)
        return np.minimum(sx, dx)

    for k, tk in enumerate(t):
        tc = tk - T_INSIEME
        A = ea[: np.searchsorted(ea, tc, side="right")]
        B = eb[: np.searchsorted(eb, tc, side="right")]
        if len(A) == 0 or len(B) == 0:
            continue
        Am = A[A > tc - memoria]
        Bm = B[B > tc - memoria]
        if len(Am) == 0 or len(Bm) == 0:
            continue
        d = np.concatenate([vicini(Am, B), vicini(Bm, A)])
        ioi = np.concatenate([np.diff(A[A > tc - 2 * memoria]), np.diff(B[B > tc - 2 * memoria])])
        ioi = ioi[ioi > T_INSIEME]
        meta = float(np.clip(np.median(ioi) / 2, T_INSIEME + 1e-3, TETTO)) if len(ioi) else TETTO
        r = np.where(d <= T_INSIEME, 1.0, np.clip(1 - (d - T_INSIEME) / (meta - T_INSIEME), 0, 1))
        out[k] = float(r.mean())
    return out


def insegui(e, dt, rilascio_s):
    """Inseguitore: attacco istantaneo, rilascio esponenziale con costante rilascio_s."""
    ar = 1 - math.exp(-dt / max(rilascio_s, 1e-4))
    out = np.empty_like(e)
    prec = e[0]
    for i, v in enumerate(e):
        prec = v if v >= prec else prec + ar * (v - prec)
        out[i] = prec
    return out


def scala(v, a, b):
    v = np.asarray(v, dtype=float)
    return np.where(np.isfinite(v), np.clip((v - a) / (b - a), 0, 1), np.nan)


# ------------------------------------------------------------------------------------------------
# analisi
# ------------------------------------------------------------------------------------------------
def periodicita(x, sr, centri, n=2048, blocco=512):
    """Picco dell'autocorrelazione normalizzata (con la correzione della finestra) e f0 per fotogramma,
    come v1.aperiodicita ma su una finestra per fotogramma. centri: campioni dei centri."""
    win = np.hanning(n)
    rw = np.correlate(win, win, "full")[n - 1:]
    rw = np.maximum(rw / rw[0], 1e-3)
    lmin, lmax = int(sr / 1500), min(int(sr / 50), n // 2)
    xp = np.pad(x, (n, n))
    R = np.full(len(centri), np.nan)
    F0 = np.full(len(centri), np.nan)
    for a in range(0, len(centri), blocco):
        c = centri[a:a + blocco]
        idx = (c - n // 2 + n)[:, None] + np.arange(n)[None, :]
        fr = xp[idx]
        fr = fr - fr.mean(1, keepdims=True)
        en = (fr * fr).sum(1)
        X = np.fft.rfft(fr * win, 2 * n, axis=1)
        r = np.fft.irfft(np.abs(X) ** 2, axis=1)[:, :n]
        r0 = np.where(r[:, :1] > 0, r[:, :1], 1.0)
        r = r / r0 / rw
        seg = r[:, lmin:lmax]
        top = seg.max(1)
        mid = seg[:, 1:-1]
        lm = (mid >= seg[:, :-2]) & (mid >= seg[:, 2:]) & (mid >= 0.9 * top[:, None])
        k = np.where(lm.any(1), np.argmax(lm, 1) + 1, np.argmax(seg, 1))
        L = (lmin + k).astype(float)
        dentro = (k >= 1) & (k < seg.shape[1] - 1)
        ii = np.nonzero(dentro)[0]
        a0, b0, c0 = seg[ii, k[ii] - 1], seg[ii, k[ii]], seg[ii, k[ii] + 1]
        den = a0 - 2 * b0 + c0
        ok = den != 0
        L[ii[ok]] += 0.5 * (a0[ok] - c0[ok]) / den[ok]
        rv = np.minimum(top, 1.0)
        rv[en <= 1e-12] = np.nan
        R[a:a + blocco] = rv
        F0[a:a + blocco] = np.where(en > 1e-12, sr / L, np.nan)
    return R, F0


def analizza_traccia(x, sr, hop):
    """Descrittori grezzi (F, 7), profili (24, F), livello (F) di una traccia."""
    import librosa
    p, _, _, liv = sm.colore(x, sr, FPS)
    F = p.shape[1]
    centri = np.arange(F) * hop
    S = np.abs(librosa.stft(x, n_fft=N_FFT, hop_length=hop, center=True))[:, :F]
    f = librosa.fft_frequencies(sr=sr, n_fft=N_FFT)
    E = np.zeros((24, F))
    for b in range(24):
        m = (f >= v1.BARK_BORDI[b]) & (f < v1.BARK_BORDI[b + 1])
        if m.any():
            E[b] = (S[m] ** 2).sum(0)
    E[E < E.max(0, keepdims=True) * 0.000001] = 0
    w = E ** 0.3
    ws = w.sum(0)
    br = np.where(ws > 0, (w * (np.arange(24) + 0.5)[:, None]).sum(0) / np.where(ws > 0, ws, 1), np.nan)
    q_br = scala(br, v1.BRILL_MIN, v1.BRILL_MAX)

    R, F0 = periodicita(x, sr, centri)
    armonico = np.isfinite(R) & (R >= 0.7) & np.isfinite(F0)
    Rc = np.clip(np.nan_to_num(R, nan=0.0), 1e-6, 1 - 1e-6)
    hnr = np.clip(10 * np.log10(Rc / (1 - Rc)), -20, 60)
    q_rum = np.where(np.isfinite(R), scala(hnr, v1.HNR_ARMONICO, v1.HNR_RUMORE), np.nan)
    q_alt = np.where(armonico, scala(np.log2(np.where(armonico, F0, 1.0)), math.log2(v1.ALT_MIN), math.log2(v1.ALT_MAX)), np.nan)

    # brillantezza riferita: ricetta delle armoniche a 220 Hz (v1.brillantezza_riferita), solo fotogrammi armonici
    q_rif = q_br.copy()
    df = sr / N_FFT
    banda_k = np.full(41, -1)
    for kk in range(1, 41):
        fk = kk * 220.0
        for b in range(24):
            if v1.BARK_BORDI[b] <= fk < v1.BARK_BORDI[b + 1]:
                banda_k[kk] = b
                break
    for i in np.nonzero(armonico)[0]:
        f0 = F0[i]
        Eh = np.zeros(24)
        kk = 1
        while kk <= 40 and kk * f0 < 0.45 * sr:
            c = kk * f0
            h = max(0.03 * c, df)
            lo, hi = int(math.ceil((c - h) / df)), int(math.floor((c + h) / df))
            if hi >= lo and banda_k[kk] >= 0:
                v = float(S[lo:hi + 1, i].max())
                Eh[banda_k[kk]] += v * v
            kk += 1
        if Eh.max() > 0:
            Eh[Eh < Eh.max() * 0.000001] = 0
            wh = Eh ** 0.3
            q_rif[i] = float(np.clip(((wh * (np.arange(24) + 0.5)).sum() / wh.sum() - v1.BRILL_MIN) / (v1.BRILL_MAX - v1.BRILL_MIN), 0, 1))

    # dinamica: loudness pesata K su DIN_FINESTRA_S centrati
    yk = v1.pesatura_k(x, sr)
    cs = np.concatenate([[0.0], np.cumsum(yk * yk)])
    mezza = int(DIN_FINESTRA_S * sr / 2)
    a = np.clip(centri - mezza, 0, len(x))
    b = np.clip(centri + mezza, 0, len(x))
    ms = (cs[b] - cs[a]) / np.maximum(b - a, 1)
    q_din = scala(-0.691 + 10 * np.log10(np.maximum(ms, 1e-12)), v1.DIN_MIN, v1.DIN_MAX)

    # attacco e densita' dagli eventi della v1.2
    ev = v1.eventi(x, sr)
    tf = centri / sr
    q_att = np.full(F, np.nan)
    attacchi = np.array([s / sr for s, _, _ in ev])
    for s, fine, tipo in ev:
        v = np.nan
        if tipo == "attacco":
            atc = v1.baricentro_attacco(x, sr, s, fine)
            v = float(scala(math.log10(atc), math.log10(v1.ATC_LENTO), math.log10(v1.ATC_SECCO))) if np.isfinite(atc) else np.nan
        q_att[tf >= s / sr - 1e-9] = v              # vale dal suo inizio fino al prossimo evento
    q_den = np.zeros(F)
    for i, t in enumerate(tf):
        n = int(((attacchi > t - FINESTRA_DENS) & (attacchi <= t + 1e-9)).sum()) if len(attacchi) else 0
        L = max(min(FINESTRA_DENS, t), 1.0)
        q_den[i] = float(scala(math.log2(max(n, 1) / L), math.log2(v1.DENS_MIN), math.log2(v1.DENS_MAX)))

    Q = np.stack([q_att, q_br, q_rif, q_rum, q_den, q_din, q_alt], axis=1)
    return Q, p, liv


def cmd_analizza(a):
    Qs, Ps, Ls, Es, EVs, Fn = [], [], [], [], [], None
    sr0 = None
    for k, w in enumerate(a.tracce, start=1):
        x, sr = v1.carica(w)
        if sr0 is None:
            sr0 = sr
        elif sr != sr0:
            print("ERRORE: frequenze di campionamento diverse", file=sys.stderr)
            sys.exit(2)
        hop = int(round(sr / FPS))
        if np.max(np.abs(x)) == 0:
            F = 1 + len(x) // hop
            Q, p, liv = np.full((F, 7), np.nan), np.zeros((24, F)), np.full(F, -200.0)
            print(f"traccia {k}: silenziosa")
        else:
            Q, p, liv = analizza_traccia(x, sr, hop)
            print(f"traccia {k}: {Q.shape[0]} fotogrammi, armonici {int(np.isfinite(Q[:, 6]).sum())}")
        Es.append(livello_fine(x, sr))
        EVs.append(a.t0 + np.array([s / sr for s, _, _ in v1.eventi(x, sr)]) if np.max(np.abs(x)) > 0 else np.zeros(0))
        Qs.append(Q)
        Ps.append(p)
        Ls.append(liv)
        Fn = Q.shape[0] if Fn is None else min(Fn, Q.shape[0])
    Q = np.stack([q[:Fn] for q in Qs])
    P = np.stack([p[:, :Fn] for p in Ps]).astype(np.float32)
    L = np.stack([liv[:Fn] for liv in Ls])
    t = a.t0 + np.arange(Fn) / FPS
    FE = min(len(e) for e in Es)
    E = np.stack([e[:FE] for e in Es]).astype(np.float32)
    tE = a.t0 + np.arange(FE) / ENV_FPS
    EV = np.full((len(EVs), max(1, max(len(e) for e in EVs))), np.nan)     # v3f: eventi per la vicinanza temporale
    for k, e in enumerate(EVs):
        EV[k, :len(e)] = e
    np.savez_compressed(a.uscita, t=t, Q=Q, P=P, L=L, E=E, tE=tE, EV=EV, versione=VERSIONE)
    print(f"analisi {VERSIONE}: {len(Qs)} tracce, {Fn} fotogrammi ({Fn / FPS:.1f} s)")


# ------------------------------------------------------------------------------------------------
# applica
# ------------------------------------------------------------------------------------------------
def tieni(v, ok):
    """Tiene l'ultimo valore valido (e riempie l'inizio con il primo); tutto NaN se non ce n'e' nessuno."""
    ok = ok & np.isfinite(v)
    if not ok.any():
        return np.full(len(v), np.nan)
    idx = np.where(ok, np.arange(len(v)), 0)
    np.maximum.accumulate(idx, out=idx)
    out = v[idx]
    out[:np.argmax(ok)] = v[np.argmax(ok)]
    return out


def mediana3(v):
    """Mediana causale su 3 fotogrammi (il fotogramma e i due prima): toglie i salti d'ottava di un solo
    fotogramma sugli attacchi, con 50 ms di ritardo."""
    if len(v) < 3:
        return v
    m = np.stack([v, np.concatenate([v[:1], v[:-1]]), np.concatenate([v[:2], v[:-2]])])
    return np.median(m, axis=0)


def liscia(v, dt, tau):
    if tau <= 0 or not np.isfinite(v).any():
        return v
    a = 1 - math.exp(-dt / tau)
    out = v.copy()
    for g in range(1, len(v)):
        out[g] = out[g - 1] + a * (v[g] - out[g - 1])
    return out


def wrap(g):
    return (g + 180.0) % 360.0 - 180.0


def segue(Lr, dt, tu, ts):
    """Legame causale con due tempi: Lr (G, P) -> L (G, P)."""
    au = 1.0 if tu <= 1e-6 else 1 - math.exp(-dt / tu)
    asp = 1.0 if ts <= 1e-6 else 1 - math.exp(-dt / ts)
    L = np.empty_like(Lr)
    L[0] = Lr[0]
    for g in range(1, len(Lr)):
        a = np.where(Lr[g] > L[g - 1], au, asp)
        L[g] = L[g - 1] + a * (Lr[g] - L[g - 1])
    return L


def lista(s, n, default):
    v = [float(x) for x in s.split(",")] if s else []
    return np.array((v + [default] * n)[:n])


def leggi_curva(percorso, t, valore, lo, hi):
    if percorso:
        tt, vv = [], []
        with open(percorso) as fh:
            for r in list(csv.reader(fh))[1:]:
                if len(r) >= 2:
                    tt.append(float(r[0]))
                    vv.append(float(r[1]))
        if tt:
            return np.clip(np.interp(t, tt, vv), lo, hi)
    return np.full(len(t), float(np.clip(valore, lo, hi)))


def cmd_applica(a):
    t, B = v1.leggi_base(a.base)
    G, N, _ = B.shape
    dt = (t[-1] - t[0]) / max(G - 1, 1)
    an = np.load(a.analisi)
    ta, Qa, Pa, La = an["t"], an["Q"], an["P"], an["L"]
    if Qa.shape[0] < N:
        print(f"ERRORE: l'analisi ha {Qa.shape[0]} tracce, la base {N}", file=sys.stderr)
        sys.exit(2)
    riferita = a.brillantezza == "riferita"

    # descrittori sulla griglia: silenzi tenuti, poi lisciatura causale
    Qg = np.full((G, N, 8), np.nan)
    for k in range(N):
        ok = La[k] > La[k].max() - GATE_DB
        for c in range(7):
            v = tieni(Qa[k, :, c], ok)
            if c in (2, 6):                                            # dipendono da f0: salti d'ottava
                v = mediana3(v)
            if np.isfinite(v).any():
                Qg[:, k, c] = liscia(np.interp(t, ta, v), dt, LISCIO_S)

    # inviluppo (v3d): inseguitore a 200 al secondo, poi il massimo dell'ultimo passo su ogni punto della griglia
    assi = [int(round(v)) for v in lista(a.assi, 3, 0)]
    if 7 in assi and a.mod1 and "E" not in an.files:
        print("ERRORE: l'analisi non contiene l'inviluppo (analisi vecchia): rifai l'analisi", file=sys.stderr)
        sys.exit(2)
    if "E" in an.files:
        Ea, tE = an["E"].astype(float), an["tE"]
        dtE = 1.0 / ENV_FPS
        i1 = np.searchsorted(tE, t, side="right")
        i0 = np.minimum(np.searchsorted(tE, t - dt, side="right"), i1 - 1)
        for k in range(N):
            env = insegui(Ea[k], dtE, a.rilascio / 1000.0)
            v = np.interp(t, tE, env)
            for g in range(G):
                if 0 <= i0[g] < i1[g] <= len(env):
                    v[g] = max(v[g], env[max(i0[g], 0):i1[g]].max())
            Qg[:, k, 7] = v

    # MODULO 1
    segni = np.where(lista(a.segni, 3, 1) < 0, -1.0, 1.0)
    neutri = np.clip(lista(a.neutri, 3, 0.5), 0, 1)
    esc = np.clip(lista(a.escursioni, N, 0.5), 0, 1)
    P1 = B.copy()
    # v3g (20 dic, sperimentale): calibrazione automatica e mappa polare. Spente = v3f identica.
    #   auto_cal "comune": per ogni asse la calibrazione e' la mediana del descrittore nella selezione (tutti i suoni
    #     insieme, solo mentre suonano) e l'escursione intera va dal 5o al 95o percentile; "suono": lo stesso, per suono.
    #     Sull'Elevazione si parte dal 5o percentile (mai sotto l'ascoltatore).
    #   polare: Sx/Dx = rotazione attorno all'ascoltatore (+ = orario, fino a az_max gradi), Dietro/Davanti =
    #     distanza (+ = vicino, verso 0,15; - = lontano, verso 1), Elevazione = angolo (fino a el_max gradi).
    suona = np.stack([np.interp(t, ta, (La[k] > La[k].max() - GATE_DB).astype(float)) > 0.5 for k in range(N)], 1)
    DEV = np.zeros((G, N, 3))
    centro = [-1.0, -1.0, -1.0]          # v3g: calibrazione usata con auto_cal "comune" (per il pannello), -1 = nessuna
    if a.mod1:
        for ax in range(3):
            d = assi[ax]
            if 1 <= d <= N_DESCR:
                q = Qg[:, :, colonna(d, riferita)]
                if a.auto_cal == "off":
                    dev = 2 * (q - neutri[ax])
                else:
                    dev = np.full_like(q, np.nan)
                    gruppi = [list(range(N))] if a.auto_cal == "comune" else [[k] for k in range(N)]
                    for gr in gruppi:
                        vals = q[:, gr][suona[:, gr] & np.isfinite(q[:, gr])]
                        if vals.size < 3:
                            continue
                        lo, me, hi = np.percentile(vals, [5, 50, 95])
                        if a.auto_cal == "comune":
                            centro[ax] = float(lo if ax == 2 else me)
                        if ax == 2:
                            dev[:, gr] = np.clip((q[:, gr] - lo) / max(hi - lo, 1e-3), 0, 1)
                        else:
                            dev[:, gr] = np.clip((q[:, gr] - me) / max((hi - lo) / 2, 1e-3), -1, 1)
                DEV[:, :, ax] = np.nan_to_num(dev * segni[ax], nan=0.0)
                if a.liscio1 > 0 and d != 7:          # v3g: lisciatura causale del gesto (l'inviluppo resta veloce)
                    for k in range(N):
                        DEV[:, k, ax] = liscia(DEV[:, k, ax], dt, a.liscio1)
        k1 = a.forza1 * esc[None, :]
        if a.polare:
            xb, yb, zb = B[:, :, 0], B[:, :, 1], B[:, :, 2]
            rb = np.sqrt(xb ** 2 + yb ** 2 + zb ** 2)
            azb = np.degrees(np.arctan2(xb, yb))
            elb = np.degrees(np.arctan2(zb, np.maximum(np.hypot(xb, yb), 1e-9)))
            az = azb + k1 * DEV[:, :, 0] * a.az_max
            dv = np.clip(k1 * DEV[:, :, 1], -1, 1)
            r = np.where(dv >= 0, rb - dv * np.maximum(rb - 0.15, 0), rb + (-dv) * np.maximum(1.0 - rb, 0))
            el = np.clip(elb + k1 * DEV[:, :, 2] * a.el_max, 0, 85)
            P1[:, :, 0] = r * np.cos(np.radians(el)) * np.sin(np.radians(az))
            P1[:, :, 1] = r * np.cos(np.radians(el)) * np.cos(np.radians(az))
            P1[:, :, 2] = r * np.sin(np.radians(el))
        else:
            P1 = B + k1[:, :, None] * DEV
    P1 = np.clip(P1, -1, 1)
    P1[:, :, 2] = np.maximum(P1[:, :, 2], 0.0)          # v3c: mai sotto l'ascoltatore (encoder ICST)

    # sovrapposizione spettrale di ogni coppia, sulla griglia
    S = np.full((G, N, N), np.nan)
    for i in range(N):
        S[:, i, i] = 1.0
        for j in range(i + 1, N):
            valido = ((La[i] > La[i].max() - GATE_COPPIA_DB) & (La[j] > La[j].max() - GATE_COPPIA_DB)
                      & (Pa[i].sum(0) > 0) & (Pa[j].sum(0) > 0))
            s = tieni(np.minimum(Pa[i], Pa[j]).sum(0).astype(float), valido)
            if np.isfinite(s).any():
                S[:, i, j] = S[:, j, i] = np.clip(np.interp(t, ta, s), 0, 1)

    # MODULO 2
    R = leggi_curva(a.regola_csv, t, a.regola, -1, 1)
    molti = float(np.clip(a.sensibilita - LARGHEZZA / 2, 0, 1))
    uno = float(np.clip(a.sensibilita + LARGHEZZA / 2, 0, 1))
    I, J = np.triu_indices(N, 1)
    s_c = S[:, I, J]                                                   # (G, P)
    if a.auto_sens:                       # v3g: Sensibilita' come percentile della somiglianza osservata nella selezione
        vv = s_c[suona[:, I] & suona[:, J] & np.isfinite(s_c)]
        if vv.size >= 3:
            molti = float(np.quantile(vv, np.clip(a.sensibilita - LARGHEZZA / 2, 0, 1)))
            uno = float(np.quantile(vv, np.clip(a.sensibilita + LARGHEZZA / 2, 0, 1)))
    if uno > molti + 1e-6:
        gw = np.clip((s_c - molti) / (uno - molti), 0, 1)
    else:
        gw = (s_c >= molti).astype(float)
    Rp = R[:, None]
    Lr = np.where(Rp >= 0, Rp * gw, -Rp * (1 - gw))
    Lr = np.where(np.isfinite(s_c), Lr, 0.0)                          # coppia mai misurabile: nessun legame
    gw = np.where(np.isfinite(gw), gw, 0.0)
    Lp = segue(Lr, dt, max(0.0, a.unione), max(0.0, a.separazione))
    Lm = np.zeros((G, N, N))
    Gm = np.zeros((G, N, N))
    Lm[:, I, J] = Lm[:, J, I] = Lp
    Gm[:, I, J] = Gm[:, J, I] = gw

    carr = np.zeros(G, dtype=int)
    if a.segui and a.carrier_csv:
        with open(a.carrier_csv) as fh:
            vals = [int(round(float(r[1]))) for r in list(csv.reader(fh))[1:] if r]
        for g in range(min(G, len(vals))):
            carr[g] = vals[g] if 0 <= vals[g] <= N else 0

    x1, y1, h1 = P1[:, :, 0], P1[:, :, 1], P1[:, :, 2]
    r1 = np.hypot(x1, y1)
    az1 = np.degrees(np.arctan2(x1, y1))
    cpeso = np.clip(r1 / MIN_DIST, 0, 1)

    def polare_a_xyz(az, r, h):
        return np.stack([r * np.sin(np.radians(az)), r * np.cos(np.radians(az)), h], axis=-1)

    def gruppo_da(Pin, Lmat):
        """Ognuno verso la media pesata dei posti degli altri, pesi W = L / (2 - L) (moduli 2 e 3)."""
        xa, ya, ha = Pin[:, :, 0], Pin[:, :, 1], Pin[:, :, 2]
        ra = np.hypot(xa, ya)
        aza = np.degrees(np.arctan2(xa, ya))
        cp = np.clip(ra / MIN_DIST, 0, 1)
        W = Lmat / (2 - Lmat)                                          # L <= 1 -> W <= 1
        D = np.zeros((G, N, N))
        for i in range(N):
            for j in range(i + 1, N):
                d = np.unwrap(wrap(aza[:, j] - aza[:, i]), period=360.0)
                D[:, i, j], D[:, j, i] = d, -d
        Wc = W * cp[:, None, :]
        num = (Wc * D).sum(2)
        den = cp + Wc.sum(2)
        az = aza + np.where(den > 1e-9, num / np.where(den > 1e-9, den, 1), 0.0)
        sw = 1 + W.sum(2)
        r = (ra + (W * ra[:, None, :]).sum(2)) / sw
        h = (ha + (W * ha[:, None, :]).sum(2)) / sw
        return polare_a_xyz(az, r, h), Lmat.max(2)

    def gruppo():
        return gruppo_da(P1, Lm)

    def verso_carrier(c):
        """Tutti verso il carrier c (0-based), che resta fermo; restituisce posizioni e legami."""
        out = P1.copy()
        leg = np.zeros((G, N))
        rit = a.ritardo / 1000.0
        for i in range(N):
            if i == c:
                continue
            L = Lm[:, i, c]
            gi = Gm[:, i, c]
            tau = rit * np.where(R >= 0, 1 - gi, gi)
            tg = np.clip(t - tau, t[0], t[-1])
            cx = np.interp(tg, t, P1[:, c, 0])
            cy = np.interp(tg, t, P1[:, c, 1])
            ch = np.interp(tg, t, P1[:, c, 2])
            caz = np.degrees(np.arctan2(cx, cy))
            cr = np.hypot(cx, cy)
            d = np.unwrap(wrap(caz - az1[:, i]), period=360.0)
            az = az1[:, i] + L * d
            r = r1[:, i] + L * (cr - r1[:, i])
            h = h1[:, i] + L * (ch - h1[:, i])
            out[:, i, :] = polare_a_xyz(az, r, h)
            leg[:, i] = L
        return out, leg

    if a.mod2:
        sol = {}
        sol[0] = gruppo()
        for c in sorted(set(carr.tolist()) - {0}):
            sol[c] = verso_carrier(c - 1)
        P2 = np.empty_like(P1)
        LEG = np.zeros((G, N))
        nx = max(1, int(round(max(a.unione, 0.05) / max(dt, 1e-9))))
        for g in range(G):
            P2[g], LEG[g] = sol[carr[g]][0][g], sol[carr[g]][1][g]
        # al cambio di carrier: dal vecchio al nuovo nel tempo di Unione
        for g in range(1, G):
            if carr[g] != carr[g - 1]:
                vecchio = sol[carr[g - 1]][0]
                for u in range(nx):
                    if g + u >= G or carr[g + u] != carr[g]:
                        break
                    w = (u + 1) / (nx + 1)
                    P2[g + u] = (1 - w) * vecchio[g + u] + w * P2[g + u]
        F = P1 + a.forza2 * (P2 - P1)
    else:
        LEG = np.zeros((G, N))
        F = P1.copy()

    # MODULO 3 (v3f): vicinanza temporale degli eventi, sulle posizioni uscite dal modulo 2
    F = np.clip(F, -1, 1)
    F[:, :, 2] = np.maximum(F[:, :, 2], 0.0)
    P2u = F.copy()
    RT = np.full((G, len(I)), np.nan)
    LEGR = np.zeros((G, N))
    R3 = leggi_curva(a.regola3_csv, t, a.regola3, -1, 1)
    molti3 = float(np.clip(a.sensibilita3 - LARGHEZZA / 2, 0, 1))
    uno3 = float(np.clip(a.sensibilita3 + LARGHEZZA / 2, 0, 1))
    if "EV" in an.files:
        EVa = an["EV"]
        memoria = max(0.05, a.finestra3)
        for p_, (i, j) in enumerate(zip(I, J)):
            ei, ej = EVa[i][np.isfinite(EVa[i])], EVa[j][np.isfinite(EVa[j])]
            v_ = vicinanza_temporale(ei, ej, t, memoria)
            v = tieni(v_, np.isfinite(v_))
            if np.isfinite(v).any():
                RT[:, p_] = np.clip(v, 0, 1)
    elif a.mod3:
        print("ERRORE: l'analisi non contiene gli eventi (analisi precedente alla v3f): rifai l'analisi", file=sys.stderr)
        sys.exit(2)
    if a.mod3 and a.auto_sens3:
        vv = RT[suona[:, I] & suona[:, J] & np.isfinite(RT)]
        if vv.size >= 3:
            molti3 = float(np.quantile(vv, np.clip(a.sensibilita3 - LARGHEZZA / 2, 0, 1)))
            uno3 = float(np.quantile(vv, np.clip(a.sensibilita3 + LARGHEZZA / 2, 0, 1)))
    if a.mod3:
        if uno3 > molti3 + 1e-6:
            g3 = np.clip((RT - molti3) / (uno3 - molti3), 0, 1)
        else:
            g3 = (RT >= molti3).astype(float)
        R3p = R3[:, None]
        Lr3 = np.where(R3p >= 0, R3p * g3, -R3p * (1 - g3))
        Lr3 = np.where(np.isfinite(RT), Lr3, 0.0)
        Lp3 = segue(Lr3, dt, max(0.0, a.unione3), max(0.0, a.separazione3))
        Lm3 = np.zeros((G, N, N))
        Lm3[:, I, J] = Lm3[:, J, I] = Lp3
        P3, LEGR = gruppo_da(P2u, Lm3)
        F = P2u + a.forza3 * (P3 - P2u)

    if a.rampa > 0:
        rw = np.clip(np.minimum(t - t[0], t[-1] - t) / a.rampa, 0, 1)[:, None, None]
        P1 = B + rw * (P1 - B)
        P2u = B + rw * (P2u - B)
        F = B + rw * (F - B)
    F = np.clip(F, -1, 1)
    P1 = np.clip(P1, -1, 1)
    F[:, :, 2] = np.maximum(F[:, :, 2], 0.0)            # v3c: elevazione mai sotto l'ascoltatore
    P1[:, :, 2] = np.maximum(P1[:, :, 2], 0.0)
    d1 = np.linalg.norm(P1 - B, axis=2)
    d2 = np.linalg.norm(P2u - P1, axis=2)
    d3 = np.linalg.norm(F - P2u, axis=2)

    with open(a.uscita, "w", newline="") as fh:
        fh.write(f"# {VERSIONE} mod1={int(a.mod1)} forza1={a.forza1:g} assi={a.assi} segni={a.segni} neutri={a.neutri} "
                 f"brillantezza={a.brillantezza} escursioni={a.escursioni} mod2={int(a.mod2)} "
                 f"regola={'curva' if a.regola_csv else f'{a.regola:g}'} forza2={a.forza2:g} sensibilita={a.sensibilita:g} "
                 f"molti={molti:g} uno={uno:g} unione_s={a.unione:g} separazione_s={a.separazione:g} segui={int(a.segui)} "
                 f"ritardo_ms={a.ritardo:g} liscio_s={LISCIO_S:g} rilascio_ms={a.rilascio:g} mod3={int(a.mod3)} "
                 f"regola3={'curva' if a.regola3_csv else f'{a.regola3:g}'} forza3={a.forza3:g} sensibilita3={a.sensibilita3:g} "
                 f"unione3_s={a.unione3:g} separazione3_s={a.separazione3:g} finestra3_s={a.finestra3:g} "
                 f"auto_cal={a.auto_cal} polare={a.polare} az_max={a.az_max:g} el_max={a.el_max:g} "
                 f"auto_sens={a.auto_sens} auto_sens3={a.auto_sens3} liscio1={a.liscio1:g} "
                 f"molti3={molti3:g} uno3={uno3:g} centro={'/'.join(f'{c:.4f}' for c in centro)}\n")
        w = csv.writer(fh)
        intest = ["t", "carrier"]
        for k in range(1, N + 1):
            intest += [f"x{k}", f"y{k}", f"z{k}", f"x1_{k}", f"y1_{k}", f"z1_{k}", f"legame{k}",
                       f"att{k}", f"brill{k}", f"rum{k}", f"dens{k}", f"din{k}", f"alt{k}", f"inv{k}"]
        intest += [f"s{i + 1}_{j + 1}" for i, j in zip(I, J)]
        intest += [f"r{i + 1}_{j + 1}" for i, j in zip(I, J)]               # v3e: somiglianza di ritmo
        intest += [f"legr{k}" for k in range(1, N + 1)]                    # v3e: legame del modulo 3
        w.writerow(intest)
        cb = colonna(2, riferita)
        for g in range(G):
            r = [f"{t[g]:.4f}", int(carr[g])]
            for k in range(N):
                q = Qg[g, k]
                vals = [q[0], q[cb], q[3], q[4], q[5], q[6], q[7]]
                r += [f"{F[g, k, 0]:.5f}", f"{F[g, k, 1]:.5f}", f"{F[g, k, 2]:.5f}",
                      f"{P1[g, k, 0]:.5f}", f"{P1[g, k, 1]:.5f}", f"{P1[g, k, 2]:.5f}", f"{LEG[g, k]:.4f}"]
                r += [("" if not np.isfinite(v) else f"{v:.4f}") for v in vals]
            r += [("" if not np.isfinite(v) else f"{v:.4f}") for v in S[g, I, J]]
            r += [("" if not np.isfinite(v) else f"{v:.4f}") for v in RT[g]]
            r += [f"{v:.4f}" for v in LEGR[g]]
            w.writerow(r)

    print(f"sorgenti {N}, punti {G}, passo {dt:.3f} s")
    if a.mod1:
        mappa = ", ".join(f"{n} <- {NOMI_MENU[d]}{'' if segni[i] > 0 else ' (invertito)'} calibrazione {neutri[i]:.2f}"
                          for i, (n, d) in enumerate(zip(["Sx/Dx", "Dietro/Davanti", "Elevazione"], assi)) if d)
        print(f"modulo 1: forza {a.forza1:.2f}; {mappa or 'nessun asse collegato'}; brillantezza {a.brillantezza}"
              + (f"; calibrazione automatica {a.auto_cal}" if a.auto_cal != "off" else "")
              + (f"; mappa polare (rotazione {a.az_max:g} gradi, quota {a.el_max:g} gradi)" if a.polare else "")
              + (f"; rilascio dell'inviluppo {a.rilascio:g} ms" if 7 in assi else ""))
    else:
        print("modulo 1: spento")
    print("scarto del modulo 1 per suono (medio/massimo): " + "; ".join(f"{k + 1}: {d1[:, k].mean():.3f}/{d1[:, k].max():.3f}" for k in range(N)))
    if a.mod2:
        print(f"modulo 2: regola {'curva da %+.2f a %+.2f' % (R.min(), R.max()) if a.regola_csv else '%+.2f' % R[0]}, "
              f"forza {a.forza2:.2f}, molti {molti:.2f}, uno {uno:.2f}, unione {a.unione:g} s, separazione {a.separazione:g} s, "
              f"carrier {'acceso' if a.segui else 'spento'}")
        ss = s_c[np.isfinite(s_c)]
        if ss.size:
            print(f"somiglianza delle coppie: min {ss.min():.2f}, mediana {np.median(ss):.2f}, max {ss.max():.2f}")
            if ss.max() < molti:
                print("NOTA: la somiglianza non arriva mai a Molti: in accordo nessuno si unisce (abbassa la Sensibilita').")
            if ss.min() > uno:
                print("NOTA: la somiglianza resta sempre sopra Uno: in accordo sono sempre uniti (alza la Sensibilita').")
        print("legame per suono (medio/massimo): " + "; ".join(f"{k + 1}: {LEG[:, k].mean():.2f}/{LEG[:, k].max():.2f}" for k in range(N)))
        print("scarto del modulo 2 per suono (medio/massimo): " + "; ".join(f"{k + 1}: {d2[:, k].mean():.3f}/{d2[:, k].max():.3f}" for k in range(N)))
    else:
        print("modulo 2: spento")
    if a.mod3:
        print(f"modulo 3 (vicinanza temporale): regola {'curva da %+.2f a %+.2f' % (R3.min(), R3.max()) if a.regola3_csv else '%+.2f' % R3[0]}, "
              f"forza {a.forza3:.2f}, molti {molti3:.2f}, uno {uno3:.2f}, memoria {a.finestra3:g} s, tetto {TETTO:g} s, "
              f"unione {a.unione3:g} s, separazione {a.separazione3:g} s")
        rr = RT[np.isfinite(RT)]
        if rr.size:
            print(f"vicinanza temporale delle coppie (1 insieme, 0 a meta' fra due eventi): min {rr.min():.2f}, "
                  f"mediana {np.median(rr):.2f}, max {rr.max():.2f}")
        else:
            print("NOTA: nessuna coppia ha eventi in comune nella memoria (tracce ferme o silenziose): il modulo 3 non sposta niente.")
        print("legame di vicinanza temporale per suono (medio/massimo): " + "; ".join(f"{k + 1}: {LEGR[:, k].mean():.2f}/{LEGR[:, k].max():.2f}" for k in range(N)))
        print("scarto del modulo 3 per suono (medio/massimo): " + "; ".join(f"{k + 1}: {d3[:, k].mean():.3f}/{d3[:, k].max():.3f}" for k in range(N)))
    else:
        print("modulo 3 (vicinanza temporale): spento")


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "analizza":
        ap = argparse.ArgumentParser()
        ap.add_argument("cmd")
        ap.add_argument("uscita")
        ap.add_argument("tracce", nargs="+")
        ap.add_argument("--t0", type=float, default=0.0)
        cmd_analizza(ap.parse_args())
        return
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("applica")
    p.add_argument("analisi")
    p.add_argument("base")
    p.add_argument("uscita")
    p.add_argument("--mod1", type=int, default=1)
    p.add_argument("--forza1", type=float, default=1.0)
    p.add_argument("--assi", default="0,1,2", help="descrittore per Sx/Dx, Dietro/Davanti, Elevazione (0..7)")
    p.add_argument("--segni", default="1,1,1")
    p.add_argument("--neutri", default="0.5,0.5,0.5")
    p.add_argument("--brillantezza", choices=["riferita", "assoluta"], default="riferita")
    p.add_argument("--escursioni", default="", help="per suono, 0..1 (predefinito 0,5)")
    p.add_argument("--mod2", type=int, default=1)
    p.add_argument("--regola", type=float, default=1.0)
    p.add_argument("--regola-csv", default="")
    p.add_argument("--forza2", type=float, default=1.0)
    p.add_argument("--sensibilita", type=float, default=0.6)
    p.add_argument("--unione", type=float, default=1.0)
    p.add_argument("--separazione", type=float, default=0.3)
    p.add_argument("--segui", action="store_true")
    p.add_argument("--carrier-csv", default="")
    p.add_argument("--ritardo", type=float, default=1500.0)
    p.add_argument("--rampa", type=float, default=0.1)
    p.add_argument("--rilascio", type=float, default=150.0, help="inviluppo: tempo di rilascio in ms (v3d)")
    p.add_argument("--mod3", type=int, default=0, help="modulo 3, ritmo (v3e)")
    p.add_argument("--regola3", type=float, default=1.0)
    p.add_argument("--regola3-csv", default="")
    p.add_argument("--forza3", type=float, default=1.0)
    p.add_argument("--sensibilita3", type=float, default=0.5)
    p.add_argument("--unione3", type=float, default=0.3)
    p.add_argument("--separazione3", type=float, default=0.3)
    p.add_argument("--finestra3", type=float, default=1.5, help="memoria della vicinanza temporale (s), v3f")
    # v3g (20 dic 2026), opzioni sperimentali: spente = comportamento della v3f
    p.add_argument("--auto-cal", choices=["off", "comune", "suono"], default="off")
    p.add_argument("--polare", type=int, default=0)
    p.add_argument("--az-max", type=float, default=90.0)
    p.add_argument("--el-max", type=float, default=60.0)
    p.add_argument("--auto-sens", type=int, default=0)
    p.add_argument("--auto-sens3", type=int, default=0)
    p.add_argument("--liscio1", type=float, default=0.0, help="lisciatura del singolo suono (s), v3g")
    a = ap.parse_args()
    a.forza1 = float(np.clip(a.forza1, 0, 1))
    a.forza2 = float(np.clip(a.forza2, 0, 1))
    a.forza3 = float(np.clip(a.forza3, 0, 1))
    a.finestra3 = float(np.clip(a.finestra3, 0.05, 5.0))
    cmd_applica(a)


if __name__ == "__main__":
    main()
