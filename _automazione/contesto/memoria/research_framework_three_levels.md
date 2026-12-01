---
name: research-framework-three-levels
description: "Three-level architectural model for the CRE paradigm — L1 patch design, L2 score composition, L3 algorithmic execution. Confirmed 2026-05-20 as central framing for the thesis."
metadata: 
  node_type: memory
  type: project
  originSessionId: 1b3abeb9-1c3f-4d27-a4b6-d43df18feee5
---

## The three-level model

The CRE paradigm separates the act of composing space into three levels:

| Level | Agent | What | Example |
|---|---|---|---|
| **L1 — Patch design** | Composer (abstract) | Choose which musical descriptors connect to which spatial parameters | "chroma → x, dynamics → y, register → z" |
| **L2 — Score composition** | Composer (concrete) | Write notes, dynamics, structure of the piece | The MusicXML score |
| **L3 — Rule execution** | Algorithm (mechanical) | Apply L1 to L2 deterministically | CRE produces per-voice ADM-OSC stream |

The composer owns **L1 and L2**. The algorithm owns **L3**.

## Why this matters

This dissolves the false dichotomy "composer works on macro / algorithm on micro". The composer works at TWO different levels of abstraction simultaneously (rule design AND score writing); the algorithm bridges them. This is the cleanest formalization of "designing rules is composing" for the thesis.

## Pärt as canonical example

Tintinnabuli technique:
- **L1**: the rule ("second voice is always the nearest chord tone of the underlying triad")
- **L2**: the cantus firmus (the melody the composer writes)
- **L3**: the second voice (mechanically derived by applying L1 to L2)

The composer's intelligence is at L1 + L2. The tintinnabuli voice emerges from L3.

## How to apply

Use this model:
- **In the I3DA paper**: introduce in Sec. III as the conceptual architecture of the CRE. Cite Pärt as canonical example (Fux, Xenakis, Stockhausen, spectralists as secondary).
- **In the thesis**: develop this as the central conceptual contribution. The thesis is about the legitimacy of L1 as compositional act (vs. L1 being seen as "engineering" or "configuration").

## Defense of "designing rules = composing"

Four arguments, in order of strength:
1. **Historical** (strongest): Fux 1725, Xenakis 1963, Stockhausen Formelkomposition 1970s, Pärt 1976, spectralists 1980s — long lineage of rule-based composition. The user extends this lineage to spatial parameters.
2. **Pragmatic**: ADM automation for N×M×T points is not scalable manually. Rule paradigm enables scalable spatialization.
3. **Aesthetic**: rule-derived results have audible coherence that hand-drawn doesn't.
4. **Epistemological** (most ambitious, thesis-only): a composition IS a set of decisions at various levels of abstraction; meta-level decisions (rules) are richer than base-level decisions.

For I3DA paper: 1 + 2 + brief 3. Argument 4 reserved for thesis.

Related: [[research-framework-conceptualization]]
