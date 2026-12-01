"""Confronto fra la misura attuale (centroide Bark + piattezza) e alternative, sui suoni di prova."""
import sys, numpy as np, soundfile as sf, librosa
D = sys.argv[1]; FPS = 25; NFFT = 4096
def bark(f): return 26.81 * f / (1960.0 + f) - 0.53
def carica(n):
    x, sr = sf.read(f"{D}/{n}.wav"); return x.astype(float), sr
def spettro(x, sr):
    hop = sr // FPS
    S = np.abs(librosa.stft(x, n_fft=NFFT, hop_length=hop)) ** 2
    f = librosa.fft_frequencies(sr=sr, n_fft=NFFT)
    return S, f
def attuale(SA, SB, f):
    m = (f >= 30) & (f <= 16000); z = bark(f[m]); out = []
    for S in (SA, SB):
        P = S[m] + 1e-20; A = np.sqrt(P)
        c = (A * z[:, None]).sum(0) / A.sum(0)
        Pp = P + P.max(0) * 1e-6
        fl = np.clip(10 * np.log10(np.exp(np.log(Pp).mean(0)) / Pp.mean(0)), -60, 0)
        out.append((c, fl))
    d = np.sqrt((out[0][0] - out[1][0]) ** 2 + ((out[0][1] - out[1][1]) / 15) ** 2)
    return np.exp(-d ** 2), out[0][0], out[1][0]
def bande(S, f, n=24):
    z = bark(f); B = np.zeros((n, S.shape[1]))
    for b in range(n):
        m = (z >= b) & (z < b + 1)
        if m.any(): B[b] = S[m].sum(0)
    return B
def colore(SA, SB, f):
    """Profilo di loudness per banda critica (energia^0.23, Zwicker), normalizzato: quanta parte e' in comune."""
    out = []; sh = []
    for S in (SA, SB):
        N = bande(S, f) ** 0.23
        N[N < N.max(0) * 0.02] = 0            # sotto il 2 % della banda piu' forte: non udibile, mascherato
        p = N / (N.sum(0) + 1e-20); out.append(p)
        sh.append((p * (np.arange(24) + 0.5)[:, None]).sum(0))   # brillantezza sul profilo di loudness
    comune = np.minimum(out[0], out[1]).sum(0)
    return comune, sh[0], sh[1]
def mfcc_sim(xa, xb, sr):
    hop = sr // FPS
    Ma = librosa.feature.mfcc(y=xa, sr=sr, n_mfcc=13, n_fft=NFFT, hop_length=hop)[1:]
    Mb = librosa.feature.mfcc(y=xb, sr=sr, n_mfcc=13, n_fft=NFFT, hop_length=hop)[1:]
    d = np.sqrt(((Ma - Mb) ** 2).sum(0))
    return d
xa, sr = carica("01_triangolo")
for nome in ["02_triangolo_filtro_chiude", "03_triangolo_rumore_entra", "04_triangolo_identico"]:
    xb, _ = carica(nome)
    SA, f = spettro(xa, sr); SB, _ = spettro(xb, sr)
    s0, cA, cB = attuale(SA, SB, f)
    s1, shA, shB = colore(SA, SB, f)
    dm = mfcc_sim(xa, xb, sr)
    # livello relativo del rumore nella 03 (per leggere il risultato)
    print(f"\n== 01 contro {nome}")
    print("   t(s)  attuale  centr.B  | comune  brill.B(loud) | dist.MFCC")
    for t in [1, 3, 5, 7, 10, 14, 18, 22, 26]:
        i = t * FPS
        print(f"   {t:4d}   {s0[i]:5.2f}   {cB[i]:6.2f}  |  {s1[i]:5.2f}    {shB[i]:6.2f}      |  {dm[i]:6.1f}")
    print(f"   brillantezza portante: centroide {np.median(cA):.2f} Bark, sul profilo di loudness {np.median(shA):.2f} Bark")
# quanto rumore c'e' nella 03 ai vari istanti
n = len(xa); t = np.arange(n) / sr; q = np.linspace(0, 1, n) ** 1.5
print("\nquota di rumore nella 03 (ampiezza relativa al triangolo):", {int(tt): round(float(1.2 * q[int(tt * sr)] / (1 - 0.6 * q[int(tt * sr)])), 3) for tt in [1, 3, 5, 7, 10]})
