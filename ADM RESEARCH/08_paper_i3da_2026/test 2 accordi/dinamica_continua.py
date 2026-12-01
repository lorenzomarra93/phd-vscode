"""dinamica_continua.py -- dinamica continua nelle forcelle per il test 2 (versione 4/4).

18 nov 2026, su richiesta di Lorenzo, SOLO per il video della slide 11 e l'immagine della
slide 10 del talk I3DA. La pipeline del paper legge la dinamica una volta per accordo,
all'attacco; qui invece v(t) segue le forcelle istante per istante, e il raggio di R2
s(t) = 1 + 0.3 (1/2 - v(t)) cambia con lei. Paper, pipeline e CSV non cambiano.

v(t): costante fra le indicazioni scritte; dentro una forcella (b0..b1) va in linea retta
dal valore dell'attacco di b0 a quello dell'attacco di b1 + 1. I valori agli attacchi
sono quelli di test2_44_descriptors.csv, quindi coincidono con la pipeline sugli attacchi.

Posizioni: R1 ed R3 restano per accordo. Dalla timeline grezza si toglie R3 e R2
dell'attacco (B_k = (x, y, z - dz_k) / s_k), poi si riapplica s(t):
    P(t) = s(t) * B_k + (0, 0, dz_k)
Fra due accordi resta la rampa di 250 ms che finisce sull'attacco, fra le due posizioni
calcolate con s(t) ai suoi estremi.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "03_parameter_space_mapping_pipeline" / "src"))
from cre.glide import clip_atmos, DEFAULT_GLIDE_S  # noqa: E402
import genera_test2_44 as g  # noqa: E402

KAPPA = 0.3
BAR_S = 4.0
DESC = pd.read_csv(HERE / "test2_44_descriptors.csv")
ONSETS = DESC["time_s"].to_numpy(dtype=float)
V_ON = DESC["mean_velocity"].to_numpy(dtype=float)
_allp = [int(p) for s in DESC["pitches"] for p in str(s).split(",")]
P_MID = (min(_allp) + max(_allp)) / 2.0            # 68, come run_paper_pipeline
P_RANGE = max(max(_allp) - min(_allp), 1.0)        # 60
DZ = 2.0 * (DESC["mean_pitch"].to_numpy(dtype=float) - P_MID) / P_RANGE

# punti di controllo di v(t): (tempo, valore); fuori dalle forcelle gradini sugli attacchi
_HP = [(ONSETS[b0 - 1], ONSETS[b1] if b1 < len(ONSETS) else ONSETS[-1] + BAR_S, b0, b1)
       for _, b0, b1 in g.HAIRPINS]


def velocity(t: float) -> float:
    """Dinamica continua v(t) in [0, 1]."""
    for t0, t1, b0, b1 in _HP:
        if t0 <= t < t1:
            v0 = V_ON[b0 - 1]
            v1 = V_ON[b1] if b1 < len(V_ON) else V_ON[-1]
            return float(v0 + (v1 - v0) * (t - t0) / (t1 - t0))
    k = int(np.searchsorted(ONSETS, t, side="right")) - 1
    return float(V_ON[max(k, 0)])


def scale(t: float) -> float:
    return 1.0 + KAPPA * (0.5 - velocity(t))


def check() -> None:
    """Agli attacchi v(t) deve ridare i valori della pipeline (il CSV ha 3 decimali)."""
    for t, v in zip(ONSETS, V_ON):
        assert abs(velocity(t) - v) < 1e-3, (t, velocity(t), v)


class ContinuousTimeline:
    """Stessa interfaccia di cre.glide.GlideTimeline (segment, position, target)."""

    def __init__(self, raw: pd.DataFrame, glide_s: float = DEFAULT_GLIDE_S, clip: bool = True):
        self.glide_s, self.clip = glide_s, clip
        self.onsets = ONSETS
        s_on = 1.0 + KAPPA * (0.5 - V_ON)
        self.base = {}
        for obj, grp in raw.groupby("object_id"):
            grp = grp.set_index("timestamp_s").reindex(ONSETS)
            xyz = grp[["x", "y", "z"]].to_numpy(dtype=float)
            xyz[:, 2] -= DZ
            self.base[obj] = xyz / s_on[:, None]

    def _at(self, obj: str, k: int, t: float) -> np.ndarray:
        p = scale(t) * self.base[obj][k]
        p[2] += DZ[k]
        return np.array(clip_atmos(*p)) if self.clip else p

    def segment(self, t: float):
        k = int(np.searchsorted(self.onsets, t, side="right")) - 1
        nxt = k + 1
        if self.glide_s > 0 and 0 < nxt < len(self.onsets):
            t0 = max(self.onsets[nxt] - self.glide_s, self.onsets[k])
            if t >= t0:
                return nxt, float(min(1.0, (t - t0) / (self.onsets[nxt] - t0)))
        return (-1, 0.0) if k < 0 else (k, 1.0)

    def position(self, obj: str, t: float):
        k, a = self.segment(t)
        if k < 0:
            return None
        if a >= 1.0 or k == 0:
            return tuple(self._at(obj, k, t))
        t0 = max(self.onsets[k] - self.glide_s, self.onsets[k - 1])
        p0, p1 = self._at(obj, k - 1, t0), self._at(obj, k, self.onsets[k])
        return tuple(p0 + a * (p1 - p0))

    def target(self, obj: str, t: float):
        k, _ = self.segment(t)
        return None if k < 0 else tuple(self._at(obj, k, max(t, self.onsets[k])))


if __name__ == "__main__":
    check()
    raw = pd.read_csv(HERE / "test2_44_raw.csv")
    # R1 mette ogni voce sul cerchio unitario: |(x, y)| / s_k deve valere 1
    ct = ContinuousTimeline(raw, clip=False)
    r = np.concatenate([np.hypot(b[:, 0], b[:, 1]) for b in ct.base.values()])
    print("raggio di R1 ricostruito: min %.6f  max %.6f" % (r.min(), r.max()))
    # sugli attacchi la posizione continua coincide con la timeline grezza
    err = 0.0
    for obj, grp in raw.groupby("object_id"):
        for t, row in grp.set_index("timestamp_s").iterrows():
            err = max(err, np.abs(np.array(ct.position(obj, t)) - row[["x", "y", "z"]].to_numpy(float)).max())
    print("scarto massimo sugli attacchi: %.2e" % err)
    for t in (4, 6, 8, 10, 12, 14, 16, 30, 34, 38, 43.9, 44):
        print(f"t = {t:5.1f} s   v = {velocity(t):.3f}   s = {scale(t):.3f}")
