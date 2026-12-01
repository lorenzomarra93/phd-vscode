---
name: reference-multichannel-analysis-tools
description: Strumenti esistenti per analizzare file multicanale (misuratori RTW/Logic/Nugen, Directional Loudness Maps, Avendano-Jot, script AES, CULT DSP): nessuno unisce morfologia e spazio nel tempo con raggruppamento
metadata:
  type: reference
---

Il 26 ottobre 2026 Lorenzo ha chiesto se esistono strumenti che fanno la sua analisi combinata. La ricognizione è in `PhD Tesis/arco_analisi_teoria_composizione.md`, sezione "Strumenti esistenti".

- **Misuratori in tempo reale**, senza serie esportabili: RTW Surround Sound Analyzer (posizione e larghezza fantasma, il più vicino), Logic Surround MultiMeter, Nugen Halo.
- **Metodi:**
  - Directional Loudness Maps (Delgado e Herre 2019), cioè loudness per direzione e banda: solo stereo, codice non trovato;
  - panning e coerenza per cella tempo-frequenza (Avendano e Jot);
  - rE/rV di Gerzon.
- **Studi AES** con script propri non pubblicati (Bourbon 2023, Murtezaoglu 2026).
- **CULT DSP** (AVARIG 2026): metadati Atmos/ADM, non segnale.

**Vuoto:** nessuno strumento unisce morfologia e spazio nel tempo, con cue e raggruppamento. Possibile contributo software (DAFx, ICMC, AES, JOSS).

Collegati: [[project-film-pipeline-test]], [[project-film-analysis-combined]].

**Flux MiRA Studio** (verificato il 26 ottobre 2026 sulle pagine Flux).
- Fino a 24 canali (Atmos, Auro3D, 22.2).
- **Nebula 3D**, uno spettrogramma spaziale (spettro × direzione): la visualizzazione più vicina alla dimensione spettro-spazio D3.
- Scope surround 2D e 3D, spettrogramma, RTA, loudness (R128, PLR, PSR), statistiche e storia delle misure, statistiche su lotti di file.
- **Nessuna esportazione di dati documentata** (CSV o testo), niente ADM, niente segmentazione né descrittori morfologici.
- Plugin MiRA Sample Grabber per la DAW (anche Nuendo).
- Prezzi: perpetua 330 €, 114 €/anno; sconto accademico 50 %; prova su richiesta; iLok.
- Uso proposto: compagno d'ascolto e validazione visiva delle misure in Nuendo, non sostituto della pipeline. Chiedere a Flux se Nebula esporta dati.

**Dentro MiRA (26 ottobre 2026).** La EULA Flux vieta decompilazione e reverse engineering, e i `.pye` sono Python cifrato: non vanno aperti.
- **Cosa si vede dai file leggibili:** interfaccia in Python incorporato (FluxPython), motore grafico OpenGL (GEngine), elaborazione nel binario. Moduli MeteringStats e **MeteringStatsTxtExport**, cioè esportazione in testo delle statistiche dei misuratori (non di Nebula); scope "Meter Stats Files" per lotti di file; esportazione della sessione e dell'audio catturato. Nelle preferenze ci sono parametri di integrazione, scala e smussatura.
- **Il 5.1 predefinito di MiRA ha L/R a ±45° e Ls/Rs a ±135°.**
- **Test dall'esterno:** segnali T1–T8 in `PhD Tesis/strumenti/test_mira/`, con LEGGIMI e protocollo per Nuendo.
- **Scoperte sulla nostra pipeline:**
  - Ls/Rs del 5.1 a ±90° invece dei ±110° ITU: da correggere dopo aver controllato l'I3DA;
  - lo spread non distingue un fantasma coerente da un campo decorrelato (T3 = T4): serve la coerenza, meglio per banda.

**Come funziona Nebula, dalla documentazione pubblica di Flux** (SPAT Revolution, "Signals visualization and ballistic"; Nebula è adattato da MiRA). Per ogni frequenza e ogni istante la posizione è il baricentro delle direzioni dei canali, pesato con l'ampiezza relativa del segnale in ciascun canale (2D in stereo, 3D in multicanale). Poi viene una mappa a colori, e i frame passati sfumano. Non sono documentati FFT, fase né coerenza.
- È lo stesso principio del baricentro della nostra pipeline, ma per frequenza.
- Prova del 26 ottobre con un baricentro per banda e angoli ITU: T7 dà −27°, +5° e +107° (corretto), ma T3 = T4.
- **Previsione:** Nebula non distingue un fantasma coerente da un campo decorrelato. Da verificare con gli screenshot di Lorenzo.

Il 26 ottobre Lorenzo ha chiesto di analizzare il codice di MiRA. **Ho rifiutato la decompilazione**: la EULA la vieta, e il diritto UE la consente solo per l'interoperabilità, mentre osservare il comportamento in uso normale è lecito.

## Dettaglio spostato dall'indice MEMORY.md (11 nov 2026)
26 ott: misuratori (RTW SSA il più vicino), Directional Loudness Maps, Avendano-Jot, script AES non pubblicati; nessuno unisce morfologia+spazio nel tempo → possibile contributo software
