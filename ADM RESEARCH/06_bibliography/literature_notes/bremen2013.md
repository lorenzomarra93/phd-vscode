---
title: "Weighting of Spatial and Spectro-Temporal Cues for Auditory Scene Analysis by Human Listeners"
authors: "Bremen, P.; Middlebrooks, J. C."
year: 2013
venue: "PLoS ONE 8(3): e59815, doi:10.1371/journal.pone.0059815"
citekey: bremenWeightingSpatialSpectroTemporal2013
strand: [percettivo]
tags: [perceptual-eval, binaural]
status: letto
pdf: "download_2026-10-20/Bremen_Middlebrooks_2013_PLOSONE.pdf; letto per intero il 5 dic 2026"
related: ["[[MOC_percettivo]]", "[[kendall2010]]", "[[siedenburg2026]]", "[[pilaszanovich2026]]"]
---

# Bremen e Middlebrooks 2013, quanto pesa lo spazio nell'analisi della scena

*Nota dell'agente (5 dic 2026). Voce `da-leggere` di `tesi.bib`, importata dalla libreria Zotero il 1 dic.*

## In una frase
In campo libero, in camera anecoica, tredici ascoltatori devono sentire un tono pulsato davanti a sé dentro un mascheratore di quattro toni posto in un'altra direzione; gli autori misurano quanto la separazione nello spazio aiuta rispetto agli indizi di tempo (attacchi sincroni o sfasati) e di spettro.

## Tesi / risultato centrale
La separazione spaziale aiuta poco quando segnale e mascheratore stanno nella stessa banda (mascheramento "energetico": circa 10 dB a 600 Hz, quasi nulla a 4000 Hz). Aiuta molto quando le bande sono diverse ma l'ascoltatore può confondere i due suoni (mascheramento "informativo"). Nelle basse frequenze, dove domina la differenza di tempo fra le orecchie (ITD), lo spazio pesa più degli attacchi sincroni; nelle alte, dove dominano le differenze di livello, pesano di più gli attacchi.

## Cosa citare (e dove nella mia tesi)
- "Substantial spatial release was observed in conditions in which the onsets of the signal and all masker components were synchronized, and spatial release was even greater under asynchronous conditions." (abstract, p. 1). → §5.3 e §5.8: la sincronia degli attacchi non annulla sempre lo spazio. Nella P1 v1.1 invece l'accordo sincrono si fonde anche a 180°: la differenza va spiegata.
- Il peso spaziale più alto (mediana 0,8) si trova con il segnale a 600 Hz e il mascheratore sotto 1,5 kHz: "In this condition spatial cues, i.e. predominantly ITDs, even outweighed temporal cues that are thought to be the strongest grouping cues" (p. 9). → §5.3.
- "our data show that the auditory system is capable of weighting spatial cues more strongly than onset cues, which have been deemed to be among the strongest cues for grouping" (p. 9). → §5.3, §5.8.
- Con mascheratore a banda larga bastano circa 20° di separazione, con mascheratore a banda limitata circa 15°, per un guadagno pari a quello del mascheramento energetico a 80° (p. 9). → §5.6 (quanto distanti devono stare due luoghi perché la separazione conti).
- Nel mascheramento energetico segnale e mascheratore restano un solo oggetto: "fusion of signal and masker was mandatory" (p. 10). → §5.3: la distinzione fra fusione obbligata e fusione per confusione.

## Metodo riusabile
Una regressione multipla con tre regressori standardizzati (tempo, incertezza spettrale, spazio) dà un peso relativo a ogni indizio (coefficienti di correlazione parziale, fig. 7). Lo stesso schema si potrebbe usare sulle risposte della P1 o di una sua ripresa: disposizione, sincronia, qualità del timbro come regressori.

## Come si collega al mio lavoro
La P1 v1.1 ha mostrato che con attacchi sincroni lo spazio non divide un accordo (Darwin e Hukin 1999). Bremen e Middlebrooks mostrano un caso in cui lo spazio vince sugli attacchi sincroni: quando i suoni stanno in bande diverse, nelle basse frequenze, e il compito è sentire un suono dentro un altro, non dire in quanti gruppi si divide. Le due cose non si contraddicono, ma dicono dove cercare la finestra di A1: compiti di rilevamento o di inseguimento più che di conteggio, materiali con l'energia sotto 1,5 kHz, timbri che non condividono le bande. Gli stimoli della P1 hanno f0 fra 220 e 370 Hz e i suoni scuri sono tagliati a 500 Hz (`studio_dati/prova_P1b_sincroni_2026-12-02/parametri_stimoli.csv`), quindi gli ITD c'erano: a decidere sono stati l'armonicità, l'altezza e la sincronia. Va con [[kendall2010]] (l'attacco fissa il luogo) e con [[siedenburg2026]] (lo spazio come attributo che viene dopo la fusione).

## Gap / limiti (spazio che lascio io)
Toni puri in camera anecoica, un solo segnale sempre davanti, solo l'emisfero destro fino a 80°, nessun suono musicale. Il compito è il rilevamento, non il giudizio sui gruppi. Nessuna sala, quindi niente su D3. La tesi può portare la domanda su suoni complessi, in sala e con un compito musicale.

## Bibliografia utile da inseguire
Kidd et al. 1994 e 1998 (mascheramento informativo e separazione spaziale, JASA); Middlebrooks e Onsan 2012 (`middlebrooks2012stream`, separazione dei flussi con pochi gradi); Darwin e Hukin 1999 (già in `tesi.bib`).
