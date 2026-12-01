"""Compositional Rule Engine — paper-aligned implementation (I3DA 2026).

This module implements the three serial rules described in the I3DA 2026 paper
"Score-Driven Spatial Automation: A Rule-Based Pipeline for Object-Based Audio
Composition" (Marra, 2026).

Architecture: each chord event is treated as a 3D geometric entity. Three rules
are applied in series, R1 -> R2 -> R3:

    R1: harmonic tension t -> angular + vertical voicing geometry per voice
    R2: mean velocity v_bar -> radial scaling around the listener
    R3: mean pitch p_bar -> height translation along z

The harmonic tension t is computed from the chord's interval vector weighted by
perceptual dissonance coefficients, key-independent (no tonal centre assumed).

References (paper equations):
    eq:r1theta theta_i(t) = (1-t) * (pi * pc_i / 11) + t * (2*pi * pc_i / 12)
    eq:r1x     x_i^(1) = cos(theta_i(t))
    eq:r1y     y_i^(1) = sin(theta_i(t))
    eq:r1z     z_i^(1) = t * sin(2*theta_i(t) + 0.7*i) + 0.3 * (p_i - p_bar) / 12
    eq:r2      (x,y,z)^(2) = s * (x,y,z)^(1),   s = 1 + 0.3 * (0.5 - v_bar)
    eq:r3      z^(3) = z^(2) + Delta_z,         Delta_z = 2*(p_bar - p_mid)/p_range

This module is intentionally minimal and pure: no MusicXML parsing, no OSC
streaming. It exposes pure functions that take chord data and return per-voice
Cartesian positions, ready to be fed to an ADM-OSC emitter.
"""

from __future__ import annotations

from dataclasses import dataclass
from math import cos, sin, pi
from typing import List, Optional, Sequence, Tuple


# ---------------------------------------------------------------------------
# CONSTANTS  --  paper Section III.C, Score Analyser
# ---------------------------------------------------------------------------

# Perceptual dissonance coefficients per interval class (1..6).
# Position i-1 holds the weight for interval class i.
#   ic1 (m2/M7) = 1.00 -- most dissonant
#   ic2 (M2/m7) = 0.70
#   ic3 (m3/M6) = 0.20
#   ic4 (M3/m6) = 0.15
#   ic5 (P4/P5) = 0.05 -- most consonant
#   ic6 (tritone) = 0.85
DISSONANCE_WEIGHTS: Tuple[float, ...] = (1.00, 0.70, 0.20, 0.15, 0.05, 0.85)


# ---------------------------------------------------------------------------
# TYPES
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Voice:
    """A single voice in a chord event.

    pitch    -- MIDI pitch number (e.g. 60 = C4). Required for register and
                pitch-class computation.
    velocity -- normalised dynamic in [0, 1] (e.g. p -> 0.375, ff -> 0.875).
    """
    pitch: int
    velocity: float


@dataclass(frozen=True)
class ChordDescriptors:
    """Chord-level descriptors precomputed once per event."""
    tension: float       # harmonic tension t in [0, 1]
    mean_velocity: float # v_bar in [0, 1]
    mean_pitch: float    # p_bar (MIDI)


@dataclass(frozen=True)
class Position3D:
    """A point in the listener-centred Cartesian space (ADM-OSC convention)."""
    x: float
    y: float
    z: float

    def as_tuple(self) -> Tuple[float, float, float]:
        return (self.x, self.y, self.z)


# ---------------------------------------------------------------------------
# CHORD-LEVEL DESCRIPTORS  --  paper Section III.C
# ---------------------------------------------------------------------------

def interval_class(semitones: int) -> int:
    """Map a signed/unsigned semitone distance to an interval class in 1..6.

    Interval class 0 (unison/octave) is treated as 0 here -- it contributes no
    weight in the tension calculation.
    """
    s = abs(int(semitones)) % 12
    if s > 6:
        s = 12 - s
    return s


def compute_harmonic_tension(pitches: Sequence[int]) -> float:
    """Compute t in [0, 1] from a simultaneity of MIDI pitches.

    The interval vector is computed implicitly: for every unordered pair of
    pitches, the interval class is identified and its dissonance weight is
    accumulated. The total is then normalised by the maximum possible weight
    (number_of_pairs * max_weight) so that the result lies in [0, 1] regardless
    of the number of voices.

    With a single voice the tension is undefined and conventionally set to 0.
    """
    n = len(pitches)
    if n < 2:
        return 0.0

    total_weight = 0.0
    for i, p_i in enumerate(pitches):
        for p_j in pitches[i + 1:]:
            ic = interval_class(p_j - p_i)
            if ic == 0:
                continue  # unison/octave -- no contribution
            total_weight += DISSONANCE_WEIGHTS[ic - 1]

    n_pairs = n * (n - 1) / 2
    max_total = n_pairs * max(DISSONANCE_WEIGHTS)  # = n_pairs * 1.00
    return total_weight / max_total if max_total > 0 else 0.0


def chord_descriptors(voices: Sequence[Voice]) -> ChordDescriptors:
    """Extract (t, v_bar, p_bar) from the list of active voices in a chord."""
    if not voices:
        return ChordDescriptors(tension=0.0, mean_velocity=0.0, mean_pitch=0.0)

    pitches = [v.pitch for v in voices]
    velocities = [v.velocity for v in voices]

    t = compute_harmonic_tension(pitches)
    mean_v = sum(velocities) / len(velocities)
    mean_p = sum(pitches) / len(pitches)

    return ChordDescriptors(tension=t, mean_velocity=mean_v, mean_pitch=mean_p)


# ---------------------------------------------------------------------------
# R1 -- HARMONIC TENSION  ->  3D VOICING GEOMETRY  (paper eq. 1a-1c)
# ---------------------------------------------------------------------------

def r1_voicing_geometry(voices: Sequence[Voice], tension: float,
                        phase_indices: Optional[Sequence[int]] = None) -> List[Position3D]:
    """Generate the per-voice 3D configuration that encodes the chord.

    R1 maps harmonic tension to a 3D geometry through *two* coupled effects,
    leaving the chord's overall distance from the listener to R2:

    1. Angular distribution. Each voice's azimuth is a tension-dependent blend
       of two canonical mappings:

           theta_front(pc)   = pi * pc / 11        (pc -> front semicircle [0, pi])
           theta_natural(pc) = 2*pi * pc / 12      (pc -> full circle)
           theta_i(t)        = (1-t) * theta_front + t * theta_natural

       At t = 0 every voice lies in the front semicircle (y >= 0): the chord is
       arranged "in front of" the listener. As t grows, voices migrate toward
       their full-circle natural angle -- voices with pc in [7..11] cross
       behind the listener (y < 0); pc 6 reaches the left side (y = 0). Dissonance therefore literally "wraps
       around" the listener. Voices sit on the unit circle; the chord's radial
       extent is set later by R2 (dynamics), not by tension.

    2. Vertical structure. z_i has two components:

           z_i = t * sin(2*theta_i + 0.7*i) + 0.3 * (p_i - p_bar) / 12

       The first term is a tension-driven asymmetric perturbation: at t = 0
       the chord stays planar; as t grows, voices are displaced vertically
       in a voice-specific way, so high tension lifts the chord off the
       horizontal plane. The second term is an octave-rank offset within the
       chord: voices above the chord's mean pitch are lifted, voices below
       are lowered. This term separates voices that double at the octave
       (same pitch class, different absolute pitch) and restores the intuitive
       low-instrument-below / high-instrument-above ordering *inside* a chord,
       complementing R3's chord-level vertical translation.
    """
    positions: List[Position3D] = []
    # Chord-internal mean pitch for the octave-rank z offset.
    if voices:
        p_bar_chord = sum(v.pitch for v in voices) / len(voices)
    else:
        p_bar_chord = 60.0
    OCTAVE_RANK_COEFF = 0.3

    for i, voice in enumerate(voices):
        # k: fixed per-instrument phase index (paper Eq. 2). Falls back to the
        # enumeration index when no fixed indices are given.
        k = phase_indices[i] if phase_indices is not None else i
        pc = voice.pitch % 12
        theta_front = pi * pc / 11.0
        theta_natural = 2.0 * pi * pc / 12.0
        theta = (1.0 - tension) * theta_front + tension * theta_natural
        x = cos(theta)
        y = sin(theta)
        z_perturbation = tension * sin(2.0 * theta + 0.7 * k)
        z_octave_rank = OCTAVE_RANK_COEFF * (voice.pitch - p_bar_chord) / 12.0
        z = z_perturbation + z_octave_rank
        positions.append(Position3D(x=x, y=y, z=z))

    return positions


# ---------------------------------------------------------------------------
# R2 -- MEAN VELOCITY  ->  RADIAL SCALING  (paper eq. 2)
# ---------------------------------------------------------------------------

def r2_radial_scaling(
    positions: Sequence[Position3D],
    mean_velocity: float,
) -> List[Position3D]:
    """Rescale the configuration around the origin (listener position).

        s = 1 + 0.3 * (0.5 - v_bar)        (s in [0.85, 1.15])
        (x, y, z)^(2) = s * (x, y, z)^(1)

    The scaling is centred on v_bar = 0.5 (mp/mf neutral): forte chords
    contract toward the listener (s < 1), piano chords expand outward toward
    the loudspeakers (s > 1). The amplitude 0.3 is deliberately kept small so
    that R2 modulates -- rather than overwhelms -- the radial range produced
    by R1.
    """
    s = 1.0 + 0.3 * (0.5 - mean_velocity)
    return [Position3D(x=p.x * s, y=p.y * s, z=p.z * s) for p in positions]


# ---------------------------------------------------------------------------
# R3 -- MEAN PITCH  ->  HEIGHT TRANSLATION  (paper eq. 3)
# ---------------------------------------------------------------------------

def r3_height_translation(
    positions: Sequence[Position3D],
    mean_pitch: float,
    pitch_mid: float,
    pitch_range: float,
) -> List[Position3D]:
    """Translate the entire configuration along z.

        Delta_z = 2 * (p_bar - p_mid) / p_range
        z^(3) = z^(2) + Delta_z

    Delta_z is intended to span [-1, +1] when p_bar sweeps the score's full
    register; the caller must precompute p_mid and p_range from the score.
    """
    if pitch_range <= 0:
        delta_z = 0.0
    else:
        delta_z = 2.0 * (mean_pitch - pitch_mid) / pitch_range
    return [Position3D(x=p.x, y=p.y, z=p.z + delta_z) for p in positions]


# ---------------------------------------------------------------------------
# PIPELINE  --  R1 -> R2 -> R3 in series
# ---------------------------------------------------------------------------

def apply_pipeline(
    voices: Sequence[Voice],
    pitch_mid: float,
    pitch_range: float,
    analysis_voices: Optional[Sequence[Voice]] = None,
    phase_indices: Optional[Sequence[int]] = None,
) -> Tuple[List[Position3D], ChordDescriptors]:
    """Apply R1 -> R2 -> R3 in series to a chord event.

    Returns (positions, descriptors) where:
        positions   -- one Position3D per voice after the full pipeline
        descriptors -- the chord-level descriptors used (t, v_bar, p_bar)

    pitch_mid and pitch_range are piece-global constants computed once over
    the whole score (paper Section III.C).

    analysis_voices, if given, replaces ``voices`` for the chord descriptors
    only: double stops then count in t and p_bar with every pitch, while each
    object still gets one position from its representative voice.
    """
    desc = chord_descriptors(analysis_voices if analysis_voices else voices)
    pos = r1_voicing_geometry(voices, desc.tension, phase_indices)
    pos = r2_radial_scaling(pos, desc.mean_velocity)
    pos = r3_height_translation(pos, desc.mean_pitch, pitch_mid, pitch_range)
    return pos, desc


# ---------------------------------------------------------------------------
# DEMO  --  exercise the rule set on canonical chords
# ---------------------------------------------------------------------------

def _format_positions(label: str, positions: Sequence[Position3D],
                      desc: ChordDescriptors) -> str:
    lines = [
        f"{label}",
        f"  descriptors: t={desc.tension:.3f}  v_bar={desc.mean_velocity:.3f}  "
        f"p_bar={desc.mean_pitch:.1f}",
    ]
    for i, p in enumerate(positions):
        lines.append(f"  voice {i}: ({p.x:+.3f}, {p.y:+.3f}, {p.z:+.3f})")
    return "\n".join(lines)


def _demo() -> None:
    """Print spatial output for canonical chord examples (verification)."""

    # Piece-global register span: use a four-octave window centred at A3.
    PIECE_MIN, PIECE_MAX = 36, 84            # C2 .. C6
    P_MID = (PIECE_MIN + PIECE_MAX) / 2.0    # 60.0  (=> C4)
    P_RANGE = PIECE_MAX - PIECE_MIN          # 48 semitones

    cases = [
        ("C major triad (C4 mf, E4 mf, G4 mf)",
         [Voice(60, 0.625), Voice(64, 0.625), Voice(67, 0.625)]),

        ("C-F#-A (tritone+m3, C4 mf, F#4 mf, A4 mf)",
         [Voice(60, 0.625), Voice(66, 0.625), Voice(69, 0.625)]),

        ("Chromatic cluster (C4..E4 mf)",
         [Voice(60, 0.625), Voice(61, 0.625), Voice(62, 0.625),
          Voice(63, 0.625), Voice(64, 0.625)]),

        ("C major triad - forte (ff)",
         [Voice(60, 0.875), Voice(64, 0.875), Voice(67, 0.875)]),

        ("C major triad - piano (pp)",
         [Voice(60, 0.250), Voice(64, 0.250), Voice(67, 0.250)]),

        ("High register triad (C5, E5, G5 mf)",
         [Voice(72, 0.625), Voice(76, 0.625), Voice(79, 0.625)]),

        ("Low register triad (C3, E3, G3 mf)",
         [Voice(48, 0.625), Voice(52, 0.625), Voice(55, 0.625)]),
    ]

    print(f"PIECE: pitch_mid={P_MID:.1f}, pitch_range={P_RANGE:.1f}")
    print("=" * 70)
    for label, voices in cases:
        pos, desc = apply_pipeline(voices, P_MID, P_RANGE)
        print(_format_positions(label, pos, desc))
        print("-" * 70)


if __name__ == "__main__":
    _demo()
