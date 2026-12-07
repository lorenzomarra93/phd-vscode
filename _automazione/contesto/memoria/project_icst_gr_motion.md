---
name: project-icst-gr-motion
description: "7 dic 2026: GR-Motion 1.1 (granulatore M4L di Tegnander) usato per 4 tracce simultanee dell'étude ICST; analisi in ICST Zurich/GR-Motion/"
metadata:
  node_type: memory
  type: project
  originSessionId: c18375c8-250a-4b5b-93f6-5b5a0af02ac8
  modified: 2026-12-07T15:05:20.578Z
---

7 dic 2026: Lorenzo usa **GR-Motion 1.1** (`~/Desktop/gr-motion/`, Max for Live, Andreas Tegnander, 9 flussi da un campione) per generare quattro tracce multicanale in simultanea per l'étude ICST. Analisi: `ADM RESEARCH/09_internship/ICST Zurich/GR-Motion/analisi_GR-Motion_2026-12-07.md` + `estrai_amxd.py` (estrae un .amxd congelato mx@c); ICST_Zurich §120; paper §4.2.

Punti chiave: un solo gen~ per tutti i flussi, pool di 60 voci condiviso; Multi-CH = flusso i su uscite 2i+1/2i+2, prima di Out; uscite stereo (bilanciamento su sorgente stereo); Age e dropout comuni a tutte le uscite; casualità senza seme. Per stem mono: campione mono, Spread 0, Width 0, Age 0, Streams 4. Le tracce nascono già in rapporto: Distance ± ≈ colore in comune, Motion/Couple ≈ sincronia (i due fattori dell'affinità, [[project-icst-similarity-module-analysis]]).

**Why:** cambia il materiale rispetto alla decisione del 30 nov (sintesi modulare, [[project-icst-etude-modular-material]]) e tocca il controllo regola/mano/caso del protocollo ([[project-icst-plan-dec-jan]]).

**How to apply:** chiedere a Lorenzo: una istanza o quattro, da dove viene il campione, tracce mono nella pipeline o stereo larghe; ricordare di registrarlo come decisione nel registro e di conservare .amxd (SHA-256), campione, preset esportato e corsie.
