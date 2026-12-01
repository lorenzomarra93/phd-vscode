---
name: project-icst-similarity-module-analysis
description: "16 nov 2026: analisi critica del modulo somiglianza.py (baricentro Bark + piattezza); difetto dimostrato col rumore, DECISO e fatto: colore in comune + sincronia, due curve separate"
metadata:
  type: project
---

File: `ADM RESEARCH/09_internship/ICST Zurich/analisi_modulo_somiglianza.md`. Lorenzo ha chiesto se il modulo è il modo migliore di giudicare la somiglianza e di applicarla allo spazio.

**Verdetto dato:** buon primo passo, non il migliore. Difetto dimostrato sui suoni di prova: triangolo + rumore rosa a −27 dB → somiglianza 0,24, a −20 dB → 0,00 (il baricentro calcolato sui bin pesa troppo gli acuti). Limiti di principio: due sole qualità; confronto istante per istante; soglie arbitrarie (1 Bark, 15 dB scelte da Claude); somiglianza di colore ≠ tendenza a fondersi (sincronia, armonicità); non vede l'identità della sorgente. Per lo spazio servono anche sovrapposizione spettrale, efficacia spaziale (energia sotto 1,5 kHz, transitori), isteresi.

**Proposta (NON decisa):** misura B "colore in comune" = intersezione dei profili di loudness sulle 24 bande Bark (provata: stessa coppia a −27 dB → 0,90; filtro che si chiude 0,98 → 0,53); brillantezza e rumorosità restano come spiegazione; sincronia come seconda curva; un cursore "Sensibilità" sul pannello; isteresi; taratura a orecchio su coppie del brano; CLAP solo come secondo parere. Principio: in ricerca practice-led meglio una misura leggibile e tarabile che la più accurata; gli errori dell'analisi sono un dato (D2).

Script del confronto: `ICST Zurich/pipeline/confronto_misure_somiglianza.py` (argomento: cartella dei suoni di prova).

**DECISO da Lorenzo il 16 nov e implementato:** nuova misura del colore, sincronia subito, due curve separate "per monitorare i descrittori". `somiglianza.py` v2: colore in comune (24 bande Bark, loudness^0,23, pavimento −60 dB, somma dei minimi, media 1 s) e sincronia (inviluppo passa-basso 25 Hz a 200 Hz, confronto delle variazioni su 0,5 s, zona morta 60 dB/s, risalita 2 s); CSV: tempo, colore, sincronia, valido, brillantezza e piattezza dei due suoni. Pannello v2: slider10 Sincronia, slider11 Peso della sincronia (default 1), slider12 Sensibilità del colore (esponente, default 1); gli script riconoscono il pannello v2 dal NOME del cursore 10 (il conteggio dei parametri JSFX inganna). Affinità = colore^γ × (1 − p(1 − sincronia)). Prove: note sfasate 80 ms → sincronia 0,10; tremolo → 0,07; rumore −27 dB → colore 0,90; con rumore rosa forte la sincronia scende a tratti (0,19). Simulazione ok; da provare in Reaper (ricaricare il pannello: Edit…, Cmd+S).

**Prima prova v2 in Reaper (16 nov sera):** pannello v2 riconosciuto, curve scritte. 05+06: colore a dente di sega 0,75–0,95, sincronia ~0,05 con picchi 0,25 nei decadimenti. Corretto: nel silenzio finale la sincronia saliva a 1 → ora tiene l'ultimo valore valido. Trappola ricorrente: curva Apertura bypassata o a 0 → regola spenta (proposto di portare il default a −1, Lorenzo non ha ancora risposto).

**How to apply:** prossimo passo = prova in Reaper e taratura a orecchio in studio (sensibilità, peso, soglia-moto); poi modello (c). Collegato a [[project-icst-tool-pipeline-rule1]], [[project-lezione-space-timbre]], [[project-icst-movement-models]].
