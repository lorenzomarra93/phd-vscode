---
type: MOC
strand: analitico
---

# MOC — Filone analitico

> Analisi **quantitativa/descrittiva** di come lo spazio è usato in produzioni immersive reali: mix Atmos/7.1.4, metadati ADM, descrittori. Fornisce la base empirica e il gap che motiva la parte compositiva.

## Tesi del filone
Misurare la pratica corrente dimostra che lo spazio è usato in modo **element-driven** (distribuzione di elementi dal mix stereo) e non narrativo. Questo apre lo spazio alla mia proposta compositiva a regole + all'analisi via metadati ADM (non solo via segnale a canali).

## Argomenti chiave e fonti
### Template metodologico (analisi del render a canali)
- [[bourbon2023]] — analisi di 100 mix Atmos 7.1.4: % uso canali, correlazione (RMS), loudness (ITU-R BS.1770-4), brillantezza (centroide). **Pipeline riusabile.** Contiene la frase-gap (`gap-narrative-vs-element`).
- [[murtezaoglu2026]] — seguito 2026 di Bourbon: confronto Grammy-recognized vs Top-Charting (N=30). Risultato chiave: rear (Sb) e Immersive Extension (Si) significativamente più recessi nei Top-Charting (p<.001, r=−.72); Center channel il discriminatore più netto. Stesso limite di Bourbon: channel-based, non ADM. PDF ricevuto 2026-07-08.

### Strumenti di analisi
- [[barry2026]] — Binaspect, azimuth maps ITD/ILR in Python; utile per analizzare/diagnosticare il rendering. Tag `python-tool`.
- `06.3_data_analysis_sources/`: librosa (audio analysis Python), machine learning for spatial audio.

### Il mio angolo distintivo
- Analisi **object/metadata-based (ADM)** vs **channel-based** (Bourbon, Murtezaoglu): leggo le posizioni dichiarate degli oggetti, non le deduco dal segnale. → tag `ADM`, `object-based`.

## Come si collega agli altri filoni
- Fornisce la motivazione empirica a [[MOC_filone_compositivo]].
- Gli strumenti di analisi toccano i limiti di rendering → [[MOC_percettivo]].
- Dipende dagli standard di metadati → [[MOC_standard_tecnici]].

## Buchi da colmare
- Nessun lavoro analizza ancora i **metadati ADM** (posizioni oggetti) di musica per film con descrittori compositivi — è lo spazio del mio paper I3DA.
