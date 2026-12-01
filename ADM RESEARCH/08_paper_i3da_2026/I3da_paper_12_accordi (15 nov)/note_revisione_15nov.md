# Paper I3DA, versione con il caso di studio dei 12 accordi (15 novembre 2026)

Versione di lavoro: `~/Desktop/i3da conference /Score_Driven_Spatial_Automation_…/` (scaricata da Overleaf).
Questa cartella ne è la copia nel progetto, con il PDF compilato (`main.pdf`, 10 pagine).
Versione di prima (caso di studio dei 13 accordi): `../backup paper 15 nov (prima del caso di studio 2)/`
e `../I3da_paper_Lorenzo_Marra_DEFINITIVO/` (testo identico).

## Cosa è cambiato

- **Caso di studio**: 12 accordi in 4/4 (`test 2 accordi/test2_44_*`), gli stessi del talk. Sezione IV riscritta.
- **Figure** (script: `test 2 accordi/make_paper_figures_test2.py`, stessi nomi di file di prima):
  - Fig. 3 `fig_descriptors_timeseries.png`: partitura + tre descrittori, a tutta pagina (`figure*`).
  - Fig. 4 `fig_score_to_objects.png`: battute 9 e 10, vista dall'alto e frontale.
  - Fig. 5 `fig_3d_scatter.png`: le 48 posizioni in 3D, colore = battuta.
  - Fig. 6 `fig_calibration_front.png`: prima e dopo la calibrazione. Nell'export di Overleaf mancava.
  - `fig3_per_chord_snapshots.png` e `fig_calibration_balance.png` non sono usate: si possono togliere da Overleaf.
- **Output Layer** riscritta in tre paragrafi brevi.
- **Discussion**, **Limitations** (i quattro limiti della slide + R1 e la tonalità + calibrazione), **Conclusion** nuova (prima non c'era).
- Prima di Output Layer solo ritocchi: abstract, contributi 3 e 4, trattini lunghi tolti, frase sui pesi (Minor 1),
  Δz del caso di studio, frase sull'altezza di R1, due personificazioni di R1 e della calibrazione.
- `\usepackage{pbalance}` per bilanciare le colonne dell'ultima pagina.
- Tolti perché valevano solo per il vecchio estratto: rotazione di 12°, sposta e comprime (0,53; 0,95→0,21), tonica Sol davanti (−0,41→−0,15).

## Numeri del testo e da dove vengono

Tutti da `test2_44_raw.csv`, `test2_44_calibrated.csv`, `test2_44_descriptors.csv` (rigenerati il 15 nov: identici byte per byte).

| Nel testo | Valore | Nota |
|---|---|---|
| tensione | 0,03 – 0,77 | 0,767 è il massimo con quattro voci e questi pesi (verificato su tutte le combinazioni) |
| altezza media | 51,8 → 87,8; Re2–Re7; p_mid 68 | Δz da −0,54 a +0,66 |
| b. 9 | Fa viola +1°, Re vl II +55°, due Si♭ a 87° sinistra, z 0,82 e 0,19 | |
| b. 10 | da 125° a sinistra a 155° a destra, z 0,22 – 1,11 | Δz di R3: 0,46 e 0,45 |
| b. 1 → 12 | x, y identici, z +1,20 | stessa dinamica |
| b. 5 → 9 | direzioni identiche, raggio 1,04 → 0,89, z +0,74…+0,85 | |
| La del vl II, bb. 1–3 | 60° → 71° → 101° a sinistra | |
| dietro, senza calibrazione | 10 su 48, bb. 3, 4, 6, 7, 10, 11 | i sei accordi con t ≤ 0,11 tutti davanti |
| sinistra/destra | 24/24, media x −0,06 | |
| entro ±30° | 19 % → 38 % (9 → 18 su 48) | |
| angolo mediano | 57° → 31° | mediana pesata di `front_share`; quella semplice dà 58° → 33° |
| angolo medio | consonanti 55° → 32°, t > 0,2: 81° → 61° | |
| dietro, con calibrazione | 6: b. 4 (vl II), b. 7 (vl I), b. 10 (tutte) | k resta 1,5 |
| scarti angolari fra le voci | 33° mediana, 60° massimo | |
| movimento fra accordi | −15 % | |
| sotto il piano | 24 su 48; bb. 1–4 intere; sopra il piano intere solo bb. 9–12 | b. 1: tre Re coincidono; b. 2: due Re |
| trasposizione nelle 12 tonalità | media x da −0,36 a +0,15; picco con 4 voci dietro in 2 tonalità, 0 in 4; consonanti dietro in 6 | |

Attenzione: con questa calibrazione l'ordine sinistra–destra dentro l'accordo NON si conserva sempre (2 coppie),
quindi il testo dice "on each side the voices keep their order from front to rear" (verificato: 0 violazioni).

## Commenti del revisore

| | Stato |
|---|---|
| Main 1, equazioni di R1 | risolto (Eq. 1–2, Tab. II) |
| Main 2, p_i contro p̄ | risolto (Score Analyser) |
| Main 3, dettagli ADM-OSC | risolto nel testo: 50 Hz, rampa 250 ms, ripetizione a 10 Hz, Nuendo 14, renderer interno, 7.1.4, ascolto binaurale in cuffia. **Da confermare da Lorenzo** |
| Main 4, cautela percettiva | risolto; Limitations si apre su questo |
| Minor 1, perché quei pesi | risolto con una frase. **Da confermare che rispecchi l'intenzione** |
| Minor 2, pause | risolto (Voice Rest Handling) |
| Minor 3, cosa cambia la calibrazione | risolto: angoli sì (33°/60°), distanze e altezze no |

## Da confermare o completare (Lorenzo)

1. I 12 accordi sono passati in Nuendo con suono? Il testo dice "A sample-based mock-up in Nuendo plays the four parts" e "Nuendo can record the updates as object automation" (non "are captured").
2. Dati della sessione: Nuendo 14, Renderer for Dolby Atmos interno, 7.1.4, cuffia con downmix binaurale, OSC Object Position Tracking.
3. "written for this work" / "We wrote the chords": va bene come descrizione dei dodici accordi?
4. Ringraziamento PNRR e URL del codice: nel .tex c'è solo un commento segnaposto prima della bibliografia.
5. 10 pagine (il CFP ne suggerisce 8–10).
