---
name: reference-reaper-command-line
description: Come far girare script Lua nel REAPER già aperto da riga di comando, senza clic (verificato il 20 dic 2026)
metadata:
  type: reference
---

`/Applications/REAPER.app/Contents/MacOS/REAPER -nonewinst /percorso/script.lua` esegue lo script dentro l'istanza aperta (nessuna seconda istanza, nessun dialogo). Lo script può leggere/scrivere lo stato (TrackFX_SetParam, SetProjExtState, gmem) e scrivere un file di risultato da leggere fuori. Usato il 20 dic 2026 per provare *Timbro e spazio 3* ([[project-icst-timbro-spazio3]]): impostare i cursori del pannello, simulare il tasto (gmem 954 = tasto, gmem 950 + 1) e fare `dofile` di timbro_spazio3.lua con `TIMBRO3_TASTO` globale. Pilota e banco di prova erano nello scratchpad (non durevoli). Trappola: i clic sui pulsanti FX della finestra principale via accessibilità non aprono le finestre; `reaper.TrackFX_Show(tr, fx, 3)` sì.

Ricaricare un JSFX modificato nel REAPER aperto: `SetTrackStateChunk` con lo stesso chunk NON lo ricompila. Funziona: `TrackFX_AddByName(tr, "JS:<cartella>/<file>.jsfx", false, -1)` (istanza nuova compilata dal file), copia dei valori con TrackFX_Get/SetParam, `TrackFX_CopyToTrack(..., true)` al posto del vecchio, `TrackFX_Delete` del vecchio, dentro un Undo block. Il nome mostrato viene dalla cache `reaper-jsfx.ini`, non dal `desc:` del file (verificato 20 dic 2026).
