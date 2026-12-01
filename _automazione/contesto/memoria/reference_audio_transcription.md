---
name: reference-audio-transcription
description: Come trascrivere registrazioni di lezioni in locale (mlx-whisper nel venv ~/.venvs/whisper), opzioni contro le allucinazioni sulla musica, trappola della lingua forzata
metadata:
  type: reference
---

Installato il 29 ott 2026: **mlx-whisper** in un venv separato `~/.venvs/whisper` (Python 3.13 del framework; il 3.15 di Homebrew è troppo nuovo per MLX). Modello `mlx-community/whisper-large-v3-turbo` in cache HF (1,6 GB, scaricato una volta). 47 min di audio = ~6 min su M1 Pro; il 31 ott 2 h 41 min (Barrett) in ~10 min, cioè ~16× il tempo reale.

Comando usato:
```
ffmpeg -i in.m4a -ac 1 -ar 16000 in16k.wav
~/.venvs/whisper/bin/mlx_whisper in16k.wav --model mlx-community/whisper-large-v3-turbo --language en \
  --output-format all --condition-on-previous-text False --word-timestamps True --hallucination-silence-threshold 2
```
Le ultime tre opzioni servono per i passaggi di sola musica: con queste niente loop, i buchi restano vuoti.

**Trappola:** non forzare la lingua senza averla verificata. Il 29 ott ho forzato `it` su una lezione in inglese (Thibault al Martini Elettrico): Whisper ha tradotto male e generato un loop di 40 s. Se non si sa, ascoltare l'inizio o lasciare il rilevamento automatico.

Dopo: `PhD Tesis/strumenti/trascrizione_paragrafi.py <json> <out.md>` raggruppa in paragrafi con i tempi, marca i vuoti >5 s come esempi sonori e corregge i termini tecnici (RAVE, VAE, FluCoMa, Buchla…). Dal 31 ott accetta un terzo argomento: un TSV regex<TAB>sostituzione per la lezione (es. `strumenti/correzioni_barrett.tsv`); senza, usa la lista di Thibault. Per trovare gli errori: elencare le parole maiuscole rare e leggerle nel contesto. Whisper non separa i parlanti.

Prima trascrizione: [[reference-martini-elettrico-2026]] → `PhD Tesis/masterclass/2026-10-29_Thibault_Martini_Elettrico/`. Seconda: [[reference-barrett-piacenza]] → `PhD Tesis/masterclass/2026-10-30_Barrett_CRM_Piacenza/`.

**Trappola del monitoraggio:** per avvisare a metà non cercare il totale dei frame scritto a mano nella barra di tqdm (il 31 ott ho sbagliato di 5 frame e l'avviso non è mai partito): leggere il rapporto x/y così com'è.

## Dettaglio spostato dall'indice MEMORY.md (11 nov 2026)
mlx-whisper in ~/.venvs/whisper, ~16× tempo reale, non forzare la lingua; script paragrafi + TSV di correzioni per lezione in PhD Tesis/strumenti
