# Timbre Analysis as a Tool for Composing Immersive Space

Lorenzo Marra · meeting with Hanna Järveläinen, ICST · 21 December 2026

Online version (Claude Doc): https://claude.ai/artifact/KkoeNqBwjSbZ91k3xku266

## Research question

**What changes in composing when I let the relation between two sounds guide their spatial distance?**

The main question is compositional. I answer it through my own practice. For each passage I keep three things: a version spatialised by hand, the tool's proposal, and my decision (keep, adjust, reverse or discard) with its reason.

The listening test checks one consequence of this practice: whether listeners hear the relation I compose.

## What exists now

A REAPER tool, *Timbre and Space 3*, works with the ICST AmbiPlugins. It analyses two stems and writes the distance between them as automation on the AmbiEncoder.

| Measure | What it describes | Value |
| --- | --- | --- |
| Spectral overlap | How much spectrum two sounds share at each moment (24 Bark bands) | 0 to 1 |
| Temporal proximity | How close in time their events fall, relative to the local interval between events (within 35 ms counts as together) | 0 to 1 |

Both are mid-level descriptors: one value for a pair of sounds, not for a single sound.

The composer chooses the sign of the rule. **In agreement**, related sounds move closer. **In contradiction**, related sounds move apart.

## One listening question for January

**When the same passage is spatialised in agreement and in contradiction, do listeners hear a difference, and does it go in the predicted direction?**

The material comes from my own étude: two passages, each in three versions.

| Passage | Measure | a | b | c |
| --- | --- | --- | --- | --- |
| 1, harmonic | Spectral overlap | By hand (reference) | Agreement | Contradiction |
| 2, rhythmic, non-periodic | Temporal proximity | By hand (reference) | Agreement | Contradiction |

The main comparison is b against c: the sign is the only difference between them. I write down the predicted direction for each version (more fused or more distinct) before the test.

One confound I know of: spatial separation alone makes two sounds more distinct. The versions should therefore start and end at the same aperture and have the same mean separation (weighted by energy) and the same amount of movement. Otherwise listeners could answer from the separation or from the first second, not from the relation.

## Questions for you

1. **Task.** A forced choice between two versions, or a rating of coherence and clarity on a scale? Which result would tell us more?
2. **Control.** How can we rule out separation and amount of movement? A time-shifted control (same movement, no link to the sounds), matched energy-weighted aperture, or both?
3. **Practical setup.** How many listeners, which studio and decoder (third order), and what consent and data management the ZHdK requires.
4. **Reading.** A manual or paper you would recommend for designing a small perceptual test. I know Bech and Zacharov, *Perceptual Audio Evaluation* (2006).

## Timeline to 29 January

| When | Step |
| --- | --- |
| By 8 January | Freeze the passages and the three versions; check the decoded output in the studio |
| Mid-January | Pilot with one or two listeners; adjust the task if needed |
| By 29 January | Main sessions; rewrite one passage of the étude from the result |

Later, outside this visit: how stable the spatial writing stays across playback systems and rooms, and spatial form over longer spans.
