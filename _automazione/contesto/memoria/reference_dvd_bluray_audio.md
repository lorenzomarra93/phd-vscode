---
name: reference-dvd-bluray-audio
description: "Differenze audio fra DVD 5.1 e Blu-ray per le analisi musica–film (codifica con perdita, PAL a 25 fps, accoppiamento dei canali, mix diversi)"
metadata:
  node_type: memory
  type: reference
  originSessionId: f77cde52-0530-4e52-a863-94d145a06bb6
  modified: 2026-10-26T15:09:04.378Z
---

Il 26 ottobre 2026 Lorenzo ha chiesto se i DVD 5.1 valgono i Blu-ray presi in cineteca. Risposta: no, non per l'analisi spaziale.

- **Codifica.** Il DVD ha di solito Dolby Digital (AC-3) con perdita, a 384–448 kbps, oppure DTS con perdita, a 754 o 1509 kbps. Il Blu-ray ha spesso tracce senza perdita: Dolby TrueHD, DTS-HD MA o PCM a 24 bit, talvolta 7.1 o Atmos.
- **Accoppiamento in AC-3.** In alto il Dolby Digital fonde i canali (coupling): conserva gli inviluppi ma perde le differenze di fase fra i canali. Questo falsa correlazione, larghezza e decorrelazione, quindi le misure di "uno o molti".
- **PAL.** I DVD italiani sono a 25 fps invece di 24: durata −4 %, e spesso altezza +71 cent se non corretta. Grave per l'analisi della musica e per la sincronia con i timecode.
- **Mix e master diversi.** Un remaster o un remix 5.1 può distribuire diversamente lo spazio.
- **Doppiaggio.** Sui Blu-ray italiani la traccia italiana è spesso con perdita, mentre l'originale è senza perdita.
- **Uso.** Sempre la traccia in lingua originale senza perdita. Il DVD va bene solo per un controllo grossolano dell'assegnazione ai canali. Prima di tutto, controllare con ffprobe.

Collegati: [[project-thesis-arc-analysis]], [[reference-apple-spatial-audio]].

**Estrazione da .mkv (26 ottobre 2026).** ffmpeg 7.1.1 è in /opt/homebrew/bin.
1. `ffprobe` per elencare le tracce audio: codec, canali, layout, lingua.
2. `-map 0:a:N -c copy` per la copia senza perdita.
3. `-c:a pcm_s24le` per il WAV multicanale. Con AC-3 aggiungere `-drc_scale 0` prima di `-i`.
4. `channelsplit` con il layout esatto riportato da ffprobe, di solito 5.1(side), per avere file mono.
5. `-ss`/`-to` per una scena.
6. TrueHD Atmos: ffmpeg decodifica solo il nucleo 7.1.

**File da torrent (26 ottobre 2026).** Il file di Oppenheimer in Downloads (release GalaxyRG da TorrentGalaxy) ha un'unica traccia AC-3 5.1 a 320 kbps. È ricompressa dal Blu-ray, sotto la qualità di un DVD, e non è un accesso legittimo. Non usarla nella tesi, neanche come pilota: usare il Blu-ray della Cineteca.

## Dettaglio spostato dall'indice MEMORY.md (11 nov 2026)
26 ott: DVD = AC-3/DTS con perdita, coupling che falsa la correlazione fra canali, PAL +4 % e +71 cent; usare la traccia originale senza perdita del Blu-ray
