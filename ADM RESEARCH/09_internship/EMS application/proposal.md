# AdK / EMS Residency Application — Lorenzo Marra

## Project title

**Rules for Sound and Space: A Co-Parametric System for Modular Synthesis and Immersive Spatialization**

---

## Artist statement

I am a composer and doctoral researcher at the Conservatorio di Musica F. Venezze (Rovigo, Italy), working at the intersection of algorithmic composition, object-based audio, and spatial music. I have worked with modular synthesis as my primary compositional instrument for several years. In parallel, my PhD research has produced a rule-based system — the Compositional Rule Engine (CRE) — that derives immersive spatial coordinates (ADM/Dolby Atmos metadata) from compositional parameters extracted from a musical score.

Until now, these two practices have remained separate. This residency is the opportunity to bring them together.

---

## Project overview

The project is a new electroacoustic work for modular synthesis and immersive spatialization in which a shared rule layer governs both the timbral behavior of the synthesis and the spatial trajectory of the sound in real time.

The compositional system works as follows. A set of rules — designed in advance as a compositional act — maps musical parameters to two simultaneous output streams: MIDI/CV signals that drive the modular synthesizer via an Expert Sleepers FH-2 interface, and ADM-OSC messages that position the sound in a multichannel immersive system. Timbre and space are co-derived from the same source. A change in a single compositional parameter — harmonic tension, density, register — produces a correlated shift in both dimensions at once.

This is not audio-reactive spatialization, where the sound is analyzed and the space reacts to it. The rule layer acts upstream: it is designed before the performance, and it determines the relationship between synthesis and space as a compositional decision.

---

## Research context

My PhD thesis (XL cycle, curriculum B, Conservatorio di Vicenza) investigates space as a compositional parameter in music for film and concert, with a focus on object-based audio formats (Dolby Atmos, ADM). The CRE was developed as part of this research and presented in the paper *Score-Driven Spatial Automation: A Rule-Based Pipeline for Object-Based Audio Composition*, submitted to I3DA 2026.

The three-level compositional model at the core of the research distinguishes between:
- **L1** — the rule patch (designed by the composer)
- **L2** — the musical material (score or performance)
- **L3** — the execution (real-time derivation of spatial metadata)

The current pipeline takes a MusicXML score as input. The extension proposed here replaces the score with a live modular performance, using MIDI as the shared protocol between the rule engine and the synthesis hardware. The compositional logic of L1 remains the primary creative act; the modular performance becomes L2; the simultaneous output of CV and ADM-OSC is L3.

---

## Work at EMS Stockholm

At EMS I intend to:

- Develop and refine the co-parametric rule system in the context of live synthesis, integrating my own modular setup with EMS instruments and spatial audio infrastructure
- Compose the musical material (L2) for the final work, exploring the sonic possibilities specific to the EMS synthesis environment
- Test the system under performance conditions, calibrating the rule relationships between synthesis parameters and spatial behavior
- Conduct focused listening sessions to evaluate the perceptual coherence between timbral and spatial co-derivation — a question that my current research has only addressed analytically

---

## Work at AdK Berlin / KONTAKTE 2027

The residency at the Studio für Elektroakustische Musik at AdK Berlin will be dedicated to adapting the system to the spatial audio infrastructure of the studio and preparing the final performance. The new work will be presented at KONTAKTE 2027.

The piece is conceived for live performance: the composer performs on modular synthesizer while the rule engine derives spatial coordinates in real time, rendering the result through the multichannel system. The audience hears a single continuous sonic object whose timbral and spatial dimensions evolve according to the same compositional logic.

---

## Technical requirements

- Access to modular synthesis instruments and CV infrastructure at EMS
- Spatial audio playback system (HOA or multichannel, minimum 8 channels) at both EMS and AdK
- Computer running Max/MSP or Pure Data for the rule engine
- OSC-capable software for ADM-OSC output (compatible with renderer at AdK)
- I will bring: modular synthesizer (Eurorack), Expert Sleepers FH-2, laptop with CRE codebase

---

## Duration

Flexible, by agreement. Preferred: 4–6 weeks at EMS Stockholm (autumn 2026 or early 2027), followed by the AdK Berlin period in preparation for KONTAKTE 2027.

---

## About the applicant

Lorenzo Marra  
PhD researcher, Conservatorio di Musica F. Venezze, Rovigo — Conservatorio di Musica A. Pedrollo, Vicenza  
Supervisors: Prof. Marco Biscarini, Prof. Sergio Pellegrin  
lorenzomarra93@gmail.com  
