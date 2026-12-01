---
name: reference-apple-spatial-audio
description: "Apple Music audio spaziale: ADM BWF → DD+ JOC 768 kbps a 12–16 cluster → renderer binaurale Apple sul telefono; le distanze binaurali Dolby del mixer sono ignorate"
metadata:
  node_type: memory
  type: reference
  originSessionId: 603bfb38-4a8d-493a-8e8e-c445dffdef05
  modified: 2026-09-30T12:30:54.646Z
---

Spiegato a Lorenzo il 2026-09-29. Percorso: ADM BWF dall'etichetta → Dolby Digital Plus JOC a 768 kbps (spatial coding, 12–16 cluster) → decodifica e renderer binaurale **di Apple** sull'iPhone (HRTF personalizzato, tracciamento della testa dalle AirPods) → due canali alle cuffie. I metadati si consumano sul telefono. Apple ignora le binaural render mode Dolby (Off/Near/Mid/Far); Amazon Music e Audible no. Spatialize Stereo = upmix senza metadati.

**Ascolto su 7.1.4 (30 set):** Amazon differisce da Apple solo in cuffia (rendering binaurale Dolby); sui diffusori ogni servizio passa DD+ JOC a un ricevitore Atmos. Per ADM BWF: Dolby Atmos Renderer o DAW con renderer, oppure EBU ADM Renderer (EAR, open, ITU-R BS.2127, consigliato per la ricerca), con interfaccia a 12+ uscite; per streaming/Blu-ray: box HDMI → ricevitore 7.1.4. Priorità: taratura (livelli, ritardi, bass management, angoli).

**DG Stage+ (30 set):** concerti e album in Atmos, app per iPhone, iPad, Apple TV e Vision Pro; su 7.1.4 via Apple TV 4K (Dolby MAT in HDMI) verso un ricevitore. Stessi limiti: cluster, DRM. Utile come riferimento d'ascolto per l'Atmos di musica acustica, non come corpus.

**Fonti di Atmos veri senza DRM (30 set):** 2L (shop.2l.no, Morten Lindberg): TrueHD Atmos, 7.1.4 PCM discreto e, almeno per i file di test 7.1.4, Dolby ADM → unica fonte legale di ADM musicali trovata, verificare per gli album. NativeDSD e Immersive Audio Album: TrueHD in MKV (cluster, leggibili legalmente con truehdd/Cavern). Community: QuadraphonicQuad (thread Atmos Music on Blu-ray), AVS Forum, Audiophile Style (lista siti TrueHD).

**How to apply:** esempio concreto per "il renderer adatta il segnale, non la composizione" (slide 3 del deck ICST, [[project-icst-presentation-miro]], [[research-calibration-layout-aware]]). Non è una fonte di analisi (DRM). Nota completa in `ADM RESEARCH/PhD Tesis/note_apple_spatial_audio.md`.

**21 ott 2026, film Atmos su Apple TV:** come Apple Music, Dolby Digital Plus JOC (con perdita, nucleo 5.1 + oggetti ricostruiti come cluster di spatial coding), cifrati FairPlay anche quando scaricati; su Apple TV 4K → HDMI (Dolby MAT, HDCP) → ricevitore che rende i canali; su Mac/AirPods rendering binaurale Apple. Ottenibile: ascolto e analisi qualitativa in Atmos; al massimo le uscite già rese di un ricevitore (registrazione dalle uscite analogiche = stessa zona grigia del Blu-ray); mai ADM né oggetti del mixer. Per l'analisi dei rapporti suono–spazio bastano i canali resi, che sono ciò che misura multichannel_motion_analysis.py.

## Dettaglio spostato dall'indice MEMORY.md (11 nov 2026)
cluster DD+ JOC, renderer binaurale Apple sul telefono, distanze binaurali del mixer ignorate; ascolto 7.1.4 (EAR), Stage+, fonti legali di Atmos (2L anche ADM)
