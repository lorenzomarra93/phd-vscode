---
name: research-psychoacoustic-caveat
description: "Defense framing for the gap between the CRE's continuous geometric model and what is actually perceivable on real loudspeaker layouts; key psychoacoustic citations."
metadata: 
  node_type: memory
  type: project
  originSessionId: 8551194f-8025-4bc5-8683-1f5b6c421e7b
---

The CRE produces fine-grained continuous 3D positions, but real reproduction (e.g. Atmos 7.1.4) samples that space coarsely. Lorenzo raised this 2026-05-28 as a possible threat to the research.

**Decision / framing (the defense):** keep the architecture; separate two planes that must never be conflated:
- The **model** is a continuous, renderer-agnostic geometric specification (ADM (x,y,z)). This is the contribution — a transparent, deterministic score→space map. Its validity as a *compositional tool* does not depend on every nuance being audible.
- **Perceptual salience** is layout-dependent and is deferred to listening tests (already future work).

**Why:** an I3DA reviewer (psychoacoustics audience) will raise this. Owning the distinction strengthens credibility; conflating the two would sink the paper.

**How to apply:**
- Most robust cue = azimuth front-vs-surround at a *coarse* level (does the chord face or surround the listener). Fragile cues = fine rear azimuth (cone of confusion, unstable phantom images on the horizontal plane), R2's ±15% proximity (distance is level/DRR-driven, not geometric radius), octave-rank vertical micro-offsets.
- Lorenzo's priority caveat for the I3DA Discussion: **horizontal-plane phantom imaging + cone of confusion**, NOT elevation (he explicitly does not want to discuss elevation in this paper).
- Denser systems (HOA, WFS) reproduce lateral/rear localisation and ASW more faithfully — cite as the direction where distinctions sharpen.
- Implemented as the 4th limitation in the I3DA Discussion (paper.tex), 2026-05-28.
- For the **thesis** (not the I3DA deadline): worth reconsidering — calibrate effect magnitudes to perceptual thresholds; treat elevation as a broad gesture; consider decorrelation/spread for envelopment; declare target layouts.

**Key citation found 2026-05-28:** P. A. Ratliff, "Properties of hearing related to quadraphonic reproduction," BBC Research Department Report **BBC RD 1974/38** (Nov 1974) — canonical source of the "butterfly" phantom-image localization curves vs interchannel level difference in the 4-channel field. (Lorenzo's lecture slide labels it "BBC 1975"; the report is actually 1974/38.) Added to references.bib as `ratliff_quadraphonic`. See [[project-paper-i3da-architecture]].

## Dettaglio spostato dall'indice MEMORY.md (11 nov 2026)
model is renderer-agnostic vs perceptual salience layout-dependent; cone of confusion/phantom imaging; Ratliff BBC RD 1974/38
