"""Latent-state tracker for inactive voices (I3DA 2026 paper, §III.D).

Policy:
    * active voice  -> update state with the freshly computed position
    * resting voice -> return the last computed position (held)
    * never sounded -> return the centre of the listening space (0, 0, 0)

This avoids positional jumps at re-entry and keeps the chord's spatial
figure coherent during passages with partial voicing.
"""

from __future__ import annotations

from typing import Dict

from .paper_rules import Position3D


CENTER: Position3D = Position3D(0.0, 0.0, 0.0)


class VoiceStateTracker:
    """Holds the last computed Position3D per voice (keyed by object_id)."""

    def __init__(self) -> None:
        self._state: Dict[str, Position3D] = {}

    def update(self, object_id: str, pos: Position3D) -> None:
        self._state[object_id] = pos

    def get(self, object_id: str) -> Position3D:
        return self._state.get(object_id, CENTER)

    def has_sounded(self, object_id: str) -> bool:
        return object_id in self._state
