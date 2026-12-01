"""Da un file audio a un'analisi additiva EaganMatrix (file "nome-AnalysisN.mid" da caricare col Drop di Loris).

Uso:
  python em_from_audio.py suono.wav --slot 11 [--start 1.6 --dur 4.4] [--res 30] [--min 8] [--out cartella]
  (--min = durata minima di un parziale in fette; 8 fette = ~70 ms su 4,4 s)

Passi:
 1. tracciamento dei parziali con Loris (loristrck, modello bandwidth-enhanced di Fitz & Haken);
 2. 512 fette su tutta la durata; ogni parziale campionato sulle fette in cui esiste;
 3. assegnazione ai 64 canali come nelle analisi "Raw" di Loris: un canale segue un parziale per tutta
    la sua durata e viene riusato da un altro solo dopo; si tengono i parziali più energici,
    scegliendo il canale libero con la frequenza più vicina (meno glissandi fra fette);
 4. ampiezze normalizzate (parziale più forte = valore 115, come nei file ufficiali);
    rumorosità = A * sqrt(bandwidth) sulla stessa scala logaritmica (IPOTESI da verificare all'ascolto);
 5. scrittura del file con em_analysis.write + anteprima audio risintetizzata dai 64 canali.
"""
import argparse, os, sys
import numpy as np
import soundfile as sf
import loristrck as lt
from scipy.signal import lfilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import em_analysis as E

NF, NC = E.N_FRAMES, E.N_PART
K_AMP = 0.08122942468
TARGET_MAX_BYTE = 115


def amp_to_byte(a):
    return np.clip(np.round(np.log(np.maximum(a, 0) * 65536 + 1) / K_AMP), 0, 127).astype(int)


def hz_to_word(f):
    nn = 69 + 12 * np.log2(np.maximum(f, 1e-6) / 440.0)
    return np.clip(np.round((nn + 43.234424) / 0.002746582), 0, 65535).astype(int)


def analyse(x, sr, res):
    return lt.analyze(np.ascontiguousarray(x, dtype=float), float(sr), float(res))


def slice_times(dur):
    """Fetta 0 = muta (porta l'altezza di riferimento), fette 1..511 coprono il suono."""
    t = np.full(NF, -1.0)
    t[1:] = np.linspace(0, dur, NF - 1)
    return t


def to_channels(partials, dur, min_slices=3):
    t = slice_times(dur)
    cand = []
    for p in partials:
        t0, t1 = p[0, 0], p[-1, 0]
        m = (t >= t0) & (t <= t1)
        if m.sum() < min_slices:
            continue
        f = np.interp(t[m], p[:, 0], p[:, 1])
        a = np.interp(t[m], p[:, 0], p[:, 2])
        bw = np.interp(t[m], p[:, 0], p[:, 4])
        idx = np.nonzero(m)[0]
        cand.append((float(np.sum(a ** 2)), idx, f, a, bw))
    cand.sort(key=lambda c: -c[0])
    F = np.zeros((NF, NC)); A = np.zeros((NF, NC)); B = np.zeros((NF, NC))
    busy = np.zeros((NF, NC), dtype=bool)
    lastf = np.zeros(NC)
    kept = dropped = 0
    for _, idx, f, a, bw in cand:
        lo, hi = max(idx[0] - 1, 0), min(idx[-1] + 2, NF)          # una fetta di guardia
        free = [c for c in range(NC) if not busy[lo:hi, c].any()]
        if not free:
            dropped += 1
            continue
        c = min(free, key=lambda c: abs(np.log2(f[0] / lastf[c])) if lastf[c] > 0 else 99)
        F[idx, c], A[idx, c], B[idx, c] = f, a, np.clip(bw, 0, 1)
        busy[idx, c] = True
        lastf[c] = f[-1]
        kept += 1
    return F, A, B, kept, dropped


def f0_track(x, sr, dur, fmin=60.0, fmax=2500.0):
    """Fondamentale per fetta (pYIN di librosa), interpolata sulle zone non intonate."""
    import librosa
    hop = 512
    f0, voiced, _ = librosa.pyin(x, fmin=fmin, fmax=fmax, sr=sr, frame_length=4096, hop_length=hop)
    tt = librosa.times_like(f0, sr=sr, hop_length=hop)
    ok = voiced & np.isfinite(f0)
    if ok.mean() < 0.3:
        return None, 0.0
    ts = slice_times(dur)
    f = np.interp(ts, tt[ok], f0[ok])
    return f, float(ok.mean())


def harmonic_share(partials, f0s, dur, tol_cents=25.0):
    """Quota dell'energia dei parziali che cade sugli armonici 1..64 della fondamentale stimata."""
    t = slice_times(dur); tot = harm = 0.0
    for p in partials:
        m = (t >= p[0, 0]) & (t <= p[-1, 0])
        if not m.any():
            continue
        f = np.interp(t[m], p[:, 0], p[:, 1]); e = np.interp(t[m], p[:, 0], p[:, 2]) ** 2
        h = np.round(f / f0s[m]); dev = np.abs(1200 * np.log2(f / np.maximum(h, 1) / f0s[m]))
        tot += e.sum(); harm += e[(h >= 1) & (h <= NC) & (dev <= tol_cents)].sum()
    return harm / (tot + 1e-20)


def to_harmonics(partials, f0s, dur, tol_cents=60.0):
    """Modo armonico (come le analisi ufficiali di voce e corno): canale k = armonico k+1."""
    t = slice_times(dur)
    F = np.zeros((NF, NC)); A = np.zeros((NF, NC)); B = np.zeros((NF, NC))
    for p in partials:
        m = (t >= p[0, 0]) & (t <= p[-1, 0])
        if not m.any():
            continue
        idx = np.nonzero(m)[0]
        f = np.interp(t[idx], p[:, 0], p[:, 1]); a = np.interp(t[idx], p[:, 0], p[:, 2])
        bw = np.interp(t[idx], p[:, 0], p[:, 4])
        h = np.round(f / f0s[idx]).astype(int)
        dev = np.abs(1200 * np.log2(f / (np.maximum(h, 1) * f0s[idx])))
        for i, s_ in enumerate(idx):
            if 1 <= h[i] <= NC and dev[i] <= tol_cents and a[i] > A[s_, h[i] - 1]:
                F[s_, h[i] - 1], A[s_, h[i] - 1], B[s_, h[i] - 1] = f[i], a[i], min(max(bw[i], 0), 1)
    # canali spenti: frequenza armonica teorica (lo schema degli armonici resta ordinato)
    harm = f0s[:, None] * np.arange(1, NC + 1)[None, :]
    F = np.where(A > 0, F, harm)
    F[:, (harm > 20000).all(0)] = 0
    return F, A, B


def hold_freqs(F, A):
    """Nelle fette spente un canale tiene la frequenza più vicina (niente glissandi da 0 Hz)."""
    F = F.copy()
    for c in range(NC):
        on = np.nonzero(A[:, c] > 0)[0]
        if len(on) == 0:
            continue
        F[:, c] = np.interp(np.arange(NF), on, F[on, c])
    return F


def preview(F, A, B, dur, sr=48000, seed=0):
    """Risintesi bandwidth-enhanced semplificata: (sqrt(1-bw) + sqrt(2 bw) * rumore) * A * cos(fase)."""
    n = int(dur * sr)
    ts = np.linspace(0, NF - 1, n)
    rng = np.random.default_rng(seed)
    y = np.zeros(n)
    k = np.exp(-2 * np.pi * 300 / sr)                                # rumore passa-basso ~300 Hz
    for c in range(NC):
        if not A[:, c].any():
            continue
        f = np.interp(ts, np.arange(NF), F[:, c])
        a = np.interp(ts, np.arange(NF), A[:, c])
        bw = np.interp(ts, np.arange(NF), B[:, c])
        ph = 2 * np.pi * np.cumsum(f) / sr
        nz = lfilter([1 - k], [1, -k], rng.standard_normal(n))    # rumore passa-basso a un polo
        nz /= (np.std(nz) + 1e-12)
        y += (np.sqrt(1 - bw) + np.sqrt(2 * bw) * nz) * a * np.cos(ph)
    return y / (np.max(np.abs(y)) + 1e-12) * 0.9, sr


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("audio"); ap.add_argument("--slot", type=int, required=True)
    ap.add_argument("--start", type=float, default=0.0); ap.add_argument("--dur", type=float, default=None)
    ap.add_argument("--res", type=float, default=30.0); ap.add_argument("--min", type=int, default=8); ap.add_argument("--name", default=None)
    ap.add_argument("--mode", choices=["auto", "harmonic", "raw"], default="auto")
    ap.add_argument("--noise", type=float, default=1.0, help="moltiplica la quota di rumore (0 = solo sinusoidi)")
    ap.add_argument("--maxpart", type=int, default=64, help="tiene solo i primi N canali")
    ap.add_argument("--ref", type=float, default=0.0, help="altezza di riferimento in Hz (default: mediana della fondamentale)")
    ap.add_argument("--out", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "prove"))
    g = ap.parse_args()

    x, sr = sf.read(g.audio, always_2d=True)
    x = x.mean(axis=1)
    i0 = int(g.start * sr); i1 = len(x) if g.dur is None else min(len(x), i0 + int(g.dur * sr))
    x = x[i0:i1]
    dur = len(x) / sr
    if dur > 10:
        sys.exit(f"durata {dur:.1f} s: Loris accetta al massimo 10 s (meglio 2-4 s). Usa --start/--dur.")
    x = x / (np.max(np.abs(x)) + 1e-12) * 0.9

    parts = analyse(x, sr, g.res)
    mode, ref_hz = g.mode, 0.0
    if mode in ("auto", "harmonic"):
        f0s, voiced = f0_track(x, sr, dur)
        if f0s is None and mode == "harmonic":
            sys.exit("nessuna altezza stabile trovata: usa --mode raw")
        share = harmonic_share(parts, f0s, dur) if f0s is not None else 0.0
        print(f"altezza: voiced {voiced:.2f}, energia sugli armonici {share * 100:.0f}%")
        if mode == "auto":
            mode = "harmonic" if share >= 0.8 else "raw"
    if mode == "harmonic":
        F, A, B = to_harmonics(parts, f0s, dur)
        ref_hz = g.ref or float(np.median(f0s[1:]))
        kept = int((A > 0).any(0).sum()); dropped = 0
        Fh = F
    else:
        F, A, B, kept, dropped = to_channels(parts, dur, min_slices=g.min)
    scale = (np.exp(TARGET_MAX_BYTE * K_AMP) - 1) / 65536 / (A.max() + 1e-12)
    A *= scale
    if mode == "raw":
        Fh = hold_freqs(F, A)
    A[0] = 0                                                        # fetta 0 muta
    amp_b = amp_to_byte(A)
    noise_b = amp_to_byte(A * np.minimum(np.sqrt(B) * g.noise, 1.0)) * (amp_b > 0)
    if g.maxpart < NC:
        amp_b[:, g.maxpart:] = 0; noise_b[:, g.maxpart:] = 0
    freq_w = np.where(Fh > 0, hz_to_word(Fh), 0)
    freq_w[0] = freq_w[1]                                           # fetta 0: frequenze della prima fetta...
    freq_w[0, 0] = hz_to_word(ref_hz) if ref_hz > 0 else 0          # ...e l'altezza di riferimento (nnRef)
    data = E.encode_raw(amp_b, noise_b, freq_w)

    name = g.name or os.path.splitext(os.path.basename(g.audio))[0].replace(" ", "_")
    os.makedirs(g.out, exist_ok=True)
    mid = os.path.join(g.out, f"{name}-Analysis{g.slot}.mid")
    E.write(mid, g.slot, data)
    back = E.read(mid)                                              # rilettura di controllo

    y, psr = preview(Fh, back["amp"], B, dur)
    wav = os.path.join(g.out, f"{name}-Analysis{g.slot}_anteprima.wav")
    sf.write(wav, y, psr)

    act = amp_b > 0
    print(f"audio: {os.path.basename(g.audio)}  {g.start:.2f}-{g.start + dur:.2f} s ({dur:.2f} s, una fetta ogni {dur / (NF - 1) * 1000:.1f} ms)")
    print(f"modo: {mode}" + (f", riferimento {ref_hz:.1f} Hz" if ref_hz else ""))
    print(f"parziali trovati da Loris: {len(parts)}; tenuti nei 64 canali: {kept}; scartati: {dropped}")
    print(f"canali usati: {int(act.any(0).sum())}/64; parziali attivi per fetta: media {act.sum(1).mean():.1f}, max {act.sum(1).max()}")
    print(f"ampiezza max (byte) {amp_b.max()}, rumorosità media (bw) {B[A > 0].mean():.2f}")
    print("file analisi:", mid)
    print("anteprima:  ", wav)


if __name__ == "__main__":
    main()
