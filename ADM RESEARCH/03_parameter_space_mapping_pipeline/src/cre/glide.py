"""glide.py -- interpolazione delle posizioni verso ogni attacco.

Decisione di livello L1 (4 nov 2026, rivista lo stesso giorno da Lorenzo):
la rampa ANTICIPA l'attacco e finisce esattamente su di esso. Per ogni attacco k > 0,
ogni oggetto va in linea retta (coordinate cartesiane) dalla posizione dell'attacco k-1
a quella dell'attacco k nell'intervallo [onset_k - glide_s, onset_k]; poi resta fermo.
Default: 0.25 s = 1/16 di battuta 4/4 a ♩ = 60 (una semicroma), il tempo del caso di studio:
quanto basta per togliere lo scatto.

La posizione è una funzione del solo timecode, quindi funziona con seek e rewind,
ed è la stessa funzione usata dal dispatcher MTC e dall'animazione per le slide.
Il taglio per Atmos (x, y in [-1, 1], z in [0, 1]) si applica alle posizioni degli attacchi
prima della rampa: le posizioni intermedie restano dentro l'intervallo.
"""

from __future__ import annotations

from typing import Dict, Tuple

import numpy as np
import pandas as pd

DEFAULT_GLIDE_S = 0.25
DEFAULT_RATE_HZ = 50.0
DEFAULT_HOLD_HZ = 10.0

Pos = Tuple[float, float, float]


def clip_atmos(x: float, y: float, z: float) -> Pos:
    return (max(-1.0, min(1.0, x)), max(-1.0, min(1.0, y)), max(0.0, min(1.0, z)))


class GlideTimeline:
    """Posizioni per oggetto in funzione del tempo, con rampa di `glide_s` che finisce su ogni attacco."""

    def __init__(self, timeline: pd.DataFrame, glide_s: float = DEFAULT_GLIDE_S,
                 clip: bool = True) -> None:
        self.glide_s = max(0.0, float(glide_s))
        self.onsets = np.array(sorted(timeline["timestamp_s"].unique()), dtype=float)
        self.index: Dict[str, int] = {}
        self.pos: Dict[str, np.ndarray] = {}     # oggetto -> (n_onset, 3)
        self.width: Dict[str, np.ndarray] = {}
        for obj, g in timeline.groupby("object_id"):
            g = g.set_index("timestamp_s").reindex(self.onsets).ffill().bfill()
            xyz = g[["x", "y", "z"]].to_numpy(dtype=float)
            if clip:
                xyz = np.array([clip_atmos(*p) for p in xyz])
            self.pos[obj] = xyz
            self.width[obj] = np.clip(g.get("spread", pd.Series(0.0, index=g.index))
                                      .fillna(0.0).to_numpy(dtype=float), 0.0, 1.0)
            self.index[obj] = int(g["object_index"].iloc[0])

    def ramp_start(self, k: int) -> float:
        """Inizio della rampa verso l'attacco k (mai prima dell'attacco precedente)."""
        return max(self.onsets[k] - self.glide_s, self.onsets[k - 1])

    def segment(self, t: float) -> Tuple[int, float]:
        """Attacco di destinazione al tempo t e avanzamento della rampa in [0, 1].

        (-1, 0) prima del primo attacco; (k, 1) quando l'oggetto è fermo sull'attacco k;
        (k, a < 1) durante la rampa che porta dall'attacco k-1 al k.
        """
        k = int(np.searchsorted(self.onsets, t, side="right")) - 1   # ultimo attacco <= t
        nxt = k + 1
        if self.glide_s > 0 and 0 < nxt < len(self.onsets):
            t0 = self.ramp_start(nxt)
            if t >= t0:
                dur = self.onsets[nxt] - t0
                return nxt, float(min(1.0, (t - t0) / dur)) if dur > 0 else 1.0
        if k < 0:
            return -1, 0.0
        return k, 1.0

    def position(self, obj: str, t: float) -> Pos | None:
        k, a = self.segment(t)
        if k < 0:
            return None
        p1 = self.pos[obj][k]
        if a >= 1.0 or k == 0:
            return tuple(p1)
        p0 = self.pos[obj][k - 1]
        return tuple(p0 + a * (p1 - p0))

    def target(self, obj: str, t: float) -> Pos | None:
        k, _ = self.segment(t)
        return None if k < 0 else tuple(self.pos[obj][k])
