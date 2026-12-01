---
name: reference-waenderer-code
description: Codice di WÆnderer (Thibault/Piazza) clonato e analizzato il 29 ott 2026 — niente FluCoMa ma il suo set di descrittori riscritto in torch; il modo Wander è una funzione di costo a mano, non la GRU; OSC solo in entrata
metadata:
  type: reference
---

Clone in `ADM RESEARCH/PhD Tesis/strumenti/esterni/WAEnderer/` (github.com/LFO-lab/WAEnderer, commit 2e47f64 del 10 ott 2026, Apache 2.0); analisi completa in `strumenti/esterni/WAEnderer_analisi.md`. Non installato né eseguito (serve Python 3.12, torch 2.7.1).

- **FluCoMa non è una dipendenza.** `cli/preprocess.py` ricalcola in torch/numpy lo stesso set: i 7 di `fluid.spectralshape` nello stesso ordine, MFCC 1–13, chroma, pitch (confidenza finta, dal crest), loudness (log RMS, senza pesatura K), scaling robusto mediana/MAD, PCA di default o UMAP con seed 42. Pesi: MFCC 0,50, forma 0,22, texture 0,18 → spazio di colore, non di altezza.
- **Modo Wander dal vivo** = `runtime/wander_windows.py::_choose_next_unit`: costo pesato (grafo, distanza dall'attrattore, regione di Timbre Lock, lunghezza, ripetizione, cambio di file), scelta casuale deterministica fra i primi N. La GRU (`policy/latent_policy.py`) la usa solo il vecchio `perform.py`; il Train del browser addestra GRU + MLP delle transizioni (Reorganized).
- **OSC** solo in entrata (`/wander/*`, `/manual/xyz`…): per spazializzare la traiettoria timbrica va aggiunto un invio della posizione corrente → ADM-OSC. Nessuno dei due strumenti di Thibault fa questo passo; il precedente diretto è Einbond & Schwarz 2010 (già in §2.1 del paper ICST).

Collegati: [[reference-martini-elettrico-2026]], [[reference-flucoma-external-projects]], [[project-horizontal-rules]], [[project-icst-space-sound-paper]].

## Dettaglio spostato dall'indice MEMORY.md (11 nov 2026)
29 ott: clone + analisi in PhD Tesis/strumenti/esterni; niente FluCoMa (descrittori riscritti in torch), Wander = funzione di costo a mano, OSC solo in entrata

**23 nov 2026, INSTALLATO e verificato** (per mostrarlo nella classe di Toro Pérez): `uv` installato con brew; ambiente `WAEnderer/.venv` Python 3.12.16, torch 2.7.1 (~1 GB); pesi SAME-S in ~/.cache/huggingface senza account. Encode 44 s in 3 s (picco 2,9 GB), train 200 epoche in 37 s, server su :8080, decodifica su MPS fedele (corr. spettrale 0,93). Suite completa dei test uccisa per memoria (16 GB): usare test singoli. Lancio: `source .venv/bin/activate && waenderer-serve` dalla cartella del clone. Istruzioni in `esterni/WAEnderer_LEGGIMI_lezione.md`; script di render offline nello scratchpad della sessione (non conservato). Concettualmente: selezione concatenativa, resa neurale.
