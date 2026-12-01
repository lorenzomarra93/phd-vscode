---
title: "Comparative Quantitative Analysis of Immersive Mixing Practices: Tracking Spatial Trends in Award-Recognized and Top-Charting Music"
authors: "Murtezaoglu, C."
year: 2026
venue: "AES 160th Convention, Copenhagen (Express Paper)"
citekey: murtezaoglu2026
strand: [analitico]
tags: [atmos, mixing-practice, channel-correlation, spectral-descriptors, forward-bias, gap-narrative-vs-element]
status: letto
pdf: "AES 2026 papers/Can_Murtezaoglu_AES_160th_Convention_expressPaper (1).pdf"
related: ["[[bourbon2023]]", "[[MOC_filone_analitico]]", "[[barry2026]]"]
---

# Quantitative Analysis of Immersive Mixing Practices (Murtezaoglu, AES 2026)

> Seguito diretto di [[bourbon2023]]: stessa linea channel-based, ma con confronto qualità/commerciale invece che solo descrizione.

## In una frase

Confronto quantitativo signal-based di 30 tracce 7.1.4 (15 Grammy-recognized vs 15 Top-Charting Apple Music, 2021–2026) tramite loudness divergenza per set spaziale, correlazione RMS, centroide spettrale e occupancy di Center/LFE.

## Tesi / risultato centrale

Le tracce Top-Charting concentrano la loudness nel fronte/stereo-core e usano i canali posteriori e immersivi in modo molto più recesso rispetto alle tracce Grammy-recognized. La principale differenza tra i due gruppi riguarda la **distribuzione della loudness nello spazio** (non il comportamento timbrico o la coerenza temporale, che risultano statisticamente equivalenti). Il Center channel è il discriminatore più netto: i Grammy-recognized lo usano quasi sempre (96.3% presenza, −33.6 LUFS); i Top-Charting lo lasciano spesso vuoto (47.1%, −46.8 LUFS).

## Cosa citare (e dove nella mia tesi)

- **Forward-facing bias quantificato:** rear set (Sb): Top-Charting M=18.62 dB sotto il mix vs Grammy M=10.11 dB (U=36, p<.001, r=−.72); Immersive Extension (Si): 8.54 dB vs 5.58 dB (U=49, p=.003, r=−.62). → Cap. analitico, come benchmark della pratica corrente.
- **Center channel:** 96.3% vs 47.1% presenza; −33.6 vs −46.8 LUFS; (U=52, p=.004, r=.59; U=23, p<.001, r=.77). → Applicabile nel contesto film music (dialogo vs anchor).
- **Coerenza temporale e contrasto spettrale non significativi** (nessuna differenza tra i due gruppi per OSS e correlazione Pearson RMS): le differenze si misurano *dove* va il segnale, non *come* si comporta nel tempo. → Motiva l'aggiunta di descrittori temporali e di movimento nel mio indice.
- **Nota metodologica da citare contro:** il dataset cattura il render Apple Music tramite Loopback — è l'output del renderer, non i metadati ADM originali. → Fondamentale per distinguere il mio approccio.

## Metodo riusabile

**Partizione spaziale in 4 investigazioni** (adattabile all'analisi per zona di oggetti ADM):
- A Longitudinal: Front (L,R,C,Ltf,Rtf) vs Back (Lrs,Rrs,Ltr,Rtr)
- B Elevation: Ear-Level vs Height
- C Lateral: Left vs Right
- D Dependency: Stereo Core (L,C,R) vs Immersive Extension (Ls,Rs,Lrs,Rrs,Ltf,Rtf,Ltr,Rtr)

**δset,i = LUFScombined,i − LUFSset,i** → divergenza loudness per set; utile come baseline per confrontare colonne sonore.

**OSS = log₂(SCset_A / SCset_B)** → contrasto timbrico in ottave tra set spaziali.

Correlazione RMS Pearson su envelope (finestra 50ms, hop 10ms — coincide con la mia griglia 10ms). STFT centroide: n_fft=2048, hop_length=512, Hann window (stessi parametri di `extract_features.py`).

Statistica: Mann-Whitney U + Brown-Forsythe (varianza) + power analysis post-hoc (target 0.80).

## Come si collega al mio lavoro

- **Baseline empirica del filone analitico:** insieme a [[bourbon2023]] stabilisce che la pratica corrente è front-weighted ed element-driven. Supporta il tag `gap-narrative-vs-element`.
- **Il mio angolo metodologico è superiore:** Murtezaoglu legge il render a 7.1.4 (decisioni del renderer); io leggo i metadati ADM (posizioni dichiarate degli oggetti = intenzione compositiva). Questa distinzione va esplicitata nel cap. metodologico. → [[MOC_filone_analitico]].
- **Film music completamente assente:** nella Sezione 3.1 nota che l'uso del LFE nei Grammy-recognized *"is closer to practices commonly associated with cinematic content"* — riconosce implicitamente che il cinema funziona in modo diverso, ma non ci entra. È il mio spazio. → [[MOC_film_music]].
- **Il mio Indice di Immersività** (entropia spaziale + varianza spettrale + densità di movimento) è complementare al suo δset: lui misura quanto è recesso ogni set (misura statica di zona), io misuro quanto lo spazio si muove nel tempo per oggetto (misura dinamica, compositiva).

## Gap / limiti (spazio che lascio io)

1. **Channel-based, non ADM/object-based**: legge output del renderer, non intenzioni compositore/mixer.
2. **Solo Pop/R&B/Pop-Rock**: nessuna musica per film, nessuna musica contemporanea, nessun lavoro commissionato per immersive.
3. **Nessuna dimensione temporale compositiva**: i descrittori sono aggregati sull'intera traccia o per set statici; non c'è analisi di come gli oggetti si muovono in relazione a struttura narrativa o forma.
4. **N=30 borderline** per alcune analisi (Sb richiederebbe N=45 per gruppo); riconosce il limite e prospetta ampliamento.
5. **Nessun collegamento a partitura o intenzione drammaturgica**: è un audit del segnale, non un'analisi compositiva.

## Bibliografia utile da inseguire

- Dockwray & Moore (2010) "Configuring the sound-box 1965–1972" [1] — concetto di sound-box esteso al 3D.
- Rumsey (2001) *Spatial Audio* [18] — frontal-image stability, Center channel.
- Zagorski-Thomas (2014) *The Musicology of Record Production* [20] — "industrial negotiation" tra qualità e commerciabilità.
- Kim, King & Kamekawa (2015) "Cross-cultural comparison of salient perceptual characteristics of height channels" [7].
- Delgado & Herre (2019) "Objective assessment of spatial audio quality using directional loudness maps" [10] — vicino al mio approccio per oggetti.

## Riletto il 26 ottobre 2026, per l'analisi dei film
- **Correzione alla nota precedente.** Per i film l'ADM non è reperibile: anche la mia analisi legge un render a canali (Blu-ray 5.1/7.1). Il vantaggio non è "metadati contro render". È l'analisi **nel tempo, per scena, morfologia più spazio, relazioni fra suoni e forma**.
- È un Express Paper: la sintesi è stata rivista, il manoscritto no. Va citato con cautela.
- La "correlazione" è fra inviluppi RMS di gruppi sommati in mono, non coerenza del segnale: non distingue fantasma coerente da campo decorrelato. Per la larghezza serve la coerenza per banda.
- Da riprendere: il δ per gruppo di canali (reso serie temporale), la presenza di centro e LFE con soglia a −60 dBFS, il calcolo del centroide canale per canale per evitare la somma di fase.
- Sintesi della risposta in `PhD Tesis/arco_analisi_teoria_composizione.md`, sezione del 26 ottobre.
