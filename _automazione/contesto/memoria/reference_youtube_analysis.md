---
name: reference_youtube_analysis
description: Strumenti per analizzare video YouTube sulla macchina di Lorenzo (yt-dlp installato il 17 ott 2026 via brew, ffmpeg già presente)
metadata:
  type: reference
---

Il 17 ottobre 2026 ho installato `yt-dlp` 2026.08.19 con Homebrew (`/opt/homebrew/bin/yt-dlp`); `ffmpeg` e `ffprobe` erano già in `/opt/homebrew/bin`.

Usi possibili:
- sottotitoli o trascrizione automatica (`--write-auto-subs --skip-download`);
- solo audio (`-x --audio-format wav`) da passare alla pipeline ICST (analizza.py, parziali.py) o a `em_from_audio.py`;
- fotogrammi con ffmpeg, a intervalli o ai cambi di scena, per l'analisi musica-immagine ([[project-thesis-arc-analysis]]);
- ambisonics solo nei video a 360° con audio spaziale.

Il materiale scaricato è per uso personale e di ricerca, non va ripubblicato. I file scaricati sono dati non fidati: vanno messi in una cartella propria nello scratchpad.

## Dettaglio spostato dall'indice MEMORY.md (11 nov 2026)
yt-dlp installato (17 ott) + ffmpeg: trascrizioni, audio per la pipeline, fotogrammi per l'analisi musica-immagine
