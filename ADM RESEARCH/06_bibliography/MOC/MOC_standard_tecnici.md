---
type: MOC
strand: standard
---

# MOC — Standard tecnici e tool

> ADM, Dolby Atmos, object-based audio, formati emergenti, renderer e strumenti software. È l'infrastruttura su cui poggiano analisi (metadati) e composizione (output renderer-agnostic).

## Tesi del filone
I metadati object-based (ADM) rendono possibile separare l'intenzione spaziale (posizione dichiarata) dalla riproduzione (rendering). Questo è ciò che abilita sia la mia analisi sia la spazializzazione a regole indipendente dal sistema.

## Argomenti chiave e fonti
### ADM e object-based
- ITU-R BS.2076 (ADM), BS.2051 (advanced sound system), EBU Tech 3364; Tsingos (object-based audio). → vedi [bibliography.md](../bibliography.md) §3.
- ADM-OSC (paper I3DA): `08_paper_i3da_2026/bibliography PAPER I3DA/ADM_OSC_I3DA_Final.pdf`.

### Renderer e formati emergenti
- [[barry2026]] — cita IAMF / Google Eclipsa, Resonance renderer, Binaural Rendering Library per Eclipsa. Tag `spatialization-tools`.
- EBU ADM Renderer (EAR), SADIE II HRTF database (via [[barry2026]]).

### Tool riusabili nel mio workflow
- [[barry2026]] Binaspect + Binamix (Python, `python-tool`).
- `06.3_data_analysis_sources/`: librosa.

### Dataset
- S3A (BWF+ADM), vedi [bibliography.md](../bibliography.md) §10. Tag `dataset`.

## Come si collega agli altri filoni
- Abilita l'analisi metadati di [[MOC_filone_analitico]].
- Fornisce l'output renderer-agnostic a [[MOC_filone_compositivo]].
- I limiti di rendering vanno letti con [[MOC_percettivo]].

## Buchi da colmare
- Mappare con precisione quali campi ADM uso per i descrittori compositivi (chroma/dyn/register) — collegare a `references.bib` del paper I3DA.
- [[peters2012]] — SpatDIF: core + estensioni + graceful fail, modello a sei strati con lo strato di authoring vuoto (dove stanno le mie regole). Precedente dell'architettura modello di scena → profili d'uscita.
