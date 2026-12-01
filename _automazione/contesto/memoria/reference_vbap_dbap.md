---
name: reference-vbap-dbap
description: "VBAP (Pulkki 1997, direzione, sweet spot, 2–3 altoparlanti) vs DBAP (Lossius et al. ICMC 2009, posizione, tutti gli altoparlanti, impianti irregolari); conseguenze per posizioni.csv e Salento"
metadata:
  node_type: memory
  type: reference
  originSessionId: 603bfb38-4a8d-493a-8e8e-c445dffdef05
  modified: 2026-10-19T12:44:49.046Z
---

Spiegato a Lorenzo il 19 ott 2026. VBAP = direzione per un ascoltatore al centro, terna/coppia di altoparlanti, niente distanza, larghezza variabile (MDAP la uniforma). DBAP = guadagni ∝ 1/distanza^a (a da rolloff dB per raddoppio; 6 dB → a=1), normalizzazione di potenza, blur, nessun sweet spot, sorgenti dentro l'impianto, immagine più diffusa.

**How to apply:** le X/Y/Z della pipeline ICST sono posizioni; con VBAP resta solo l'angolo, con DBAP diventano punti nella sala → esempio concreto per [[research-calibration-layout-aware]]; terzo termine l'ambisonics dell'AmbiEncoder. Per [[project-salento-installation]] (pubblico in movimento) DBAP è la scelta naturale. Confronto possibile in Spat/SpatGRIS allo studio ICST ([[project-icst-space-sound-paper]]).

## Dettaglio spostato dall'indice MEMORY.md (11 nov 2026)
direzione/sweet spot contro posizione/impianto irregolare; X/Y/Z della pipeline perdono la distanza con VBAP; DBAP per Salento
