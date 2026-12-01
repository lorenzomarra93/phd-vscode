import sys, numpy as np
sys.path.insert(0, "/Users/lorenzomarra/Desktop/PHD - VScode/ADM RESEARCH/09_internship/ICST Zurich/pipeline")
import somiglianza as sm
D = "/Users/lorenzomarra/Desktop/PHD - VScode/ADM RESEARCH/09_internship/ICST Zurich/suoni_prova/colore_2026-11-18/"
xa, sr = sm.carica(D + "SA_dente220_40s.wav"); xb, _ = sm.carica(D + "S1_dente220_filtro_scende.wav")
m = min(len(xa), len(xb)); xa, xb = xa[:m], xb[:m]
pA, *_ = sm.colore(xa, sr, 25); pB, *_ = sm.colore(xb, sr, 25)
n = min(pA.shape[1], pB.shape[1]); k = np.minimum(pA[:, :n], pB[:, :n]).sum(0)
k = sm.media_mobile(k, 25); t = np.arange(n) / 25
s = sm.sincronia(xa, xb, sr, 0.5, 2.0, 60.0)
print("sr", sr, "dur", m / sr)
for tt in [2, 5, 10, 15, 20, 25, 30, 35, 38]:
    print(tt, round(float(k[int(tt * 25)]), 3))
print("sync min/med", s.min(), np.median(s))
np.savez("/private/tmp/claude-501/-Users-lorenzomarra-Desktop-PHD---VScode/c381169d-cb99-47ea-8ded-ca8d849d8f80/scratchpad/slide_pipeline/dati.npz", pA=pA[:, :n], pB=pB[:, :n], k=k, t=t, s=s)
# second pair: notes vs offset notes for synchrony
S = "/Users/lorenzomarra/Desktop/PHD - VScode/ADM RESEARCH/09_internship/ICST Zurich/suoni_prova/"
x5, sr5 = sm.carica(S + "05_triangolo_note.wav"); x6, _ = sm.carica(S + "06_triangolo_note_sfasate.wav")
mm = min(len(x5), len(x6)); x5, x6 = x5[:mm], x6[:mm]
e5, e6 = sm.inviluppo_db(x5, sr5), sm.inviluppo_db(x6, sr5)
s56 = sm.sincronia(x5, x6, sr5, 0.5, 2.0, 60.0)
print("pair 05/06 dur", mm / sr5, "sync median", np.median(s56))
np.savez("/private/tmp/claude-501/-Users-lorenzomarra-Desktop-PHD---VScode/c381169d-cb99-47ea-8ded-ca8d849d8f80/scratchpad/slide_pipeline/sinc.npz", e5=e5, e6=e6, s56=s56)
