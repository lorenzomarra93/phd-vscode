---
name: project-film-pipeline-test
description: Test del 26 ott sulla catena spazio+spettro+clustering su Oppenheimer intero (file AC-3 non legittimo, solo prova): 52 s per 3 h, assi spazio e spettro, tre stati, falso accoppiamento con l'LFE; script in PhD Tesis/strumenti
metadata:
  type: project
---

Il 26 ottobre 2026 ho fatto un test di fattibilità su Oppenheimer intero, dal file AC-3 a 320 kbps in Downloads. È solo una prova: il file non è legittimo e non va usato nella tesi.
- Script: `ADM RESEARCH/PhD Tesis/strumenti/test_cluster_spazio_spettro.py`. Legge a blocchi di 1 s, riusa `build_vectors` ITU della pipeline, aggiunge lo spettro e fa il k-means con la silhouette. Va lanciato con il Python di `ADM RESEARCH/.venv`.
- Il WAV 5.1 completo (RF64, 9,35 GB) è nella cartella del film in Downloads; Lorenzo voleva provarlo in Nuendo.

**Risultati:**
- 52 s per 3 ore di film.
- PC1 = spazio (centro ↔ aperto), PC2 = spettro.
- k = 3: centro (64 %), aperto e chiaro (18 %), aperto e scuro con LFE (18 %). Silhouette 0,26: un continuo più che tipi netti.
- L'apertura correla con l'LFE (+0,44) solo per confusione con il dialogo; senza il centro conta il livello (+0,42).
- Aperture concentrate fra 90 e 120 minuti e alla fine.

**Lezione:** servono la separazione degli stem e la segmentazione in cue prima di raggruppare.

**Why:** dimostra che la catena regge su film interi e mostra le trappole prima del pilota vero.

**How to apply:** ripetere sul Blu-ray (Sicario o Oppenheimer della Cineteca) con stem musicale e cue. Dettagli in `arco_analisi_teoria_composizione.md`, sezione "Test di fattibilità".

Collegati: [[project-film-corpus-quantitative]], [[project-film-analysis-combined]], [[reference-dvd-bluray-audio]].

**Spettro e surround** (stesso giorno). Il surround non dipende dallo spettro (quota uguale nei terzili, ρ +0,12) ma dal livello. Lo spettro decide l'LFE. Lieve gradiente con il fronte più chiaro (62–69 %). Ipotesi per il corpus: il surround come parametro d'intensità; gradiente fronte chiaro / surround scuro come norma. Gli usi per gli studenti sono in `arco_analisi_teoria_composizione.md`.

## Dettaglio spostato dall'indice MEMORY.md (11 nov 2026)
26 ott: spazio+spettro+k-means su film intero in 52 s; assi spazio/spettro, 3 stati, falso accoppiamento con LFE; solo prova, file non legittimo; script in PhD Tesis/strumenti
