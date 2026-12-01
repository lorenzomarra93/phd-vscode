---
name: reference-homebrew-macos152
description: Homebrew su macOS 15.2 — il bottle di freetype 2.15.0 richiede /usr/lib/libhvf.dylib che non c'è; ogni brew install aggiorna le dipendenze e può rompere ffmpeg/tesseract
metadata:
  type: reference
---

Il Mac di Lorenzo è su **macOS 15.2** (Darwin 24.2). Il 2 nov 2026 `brew install tectonic poppler` ha aggiornato a cascata ~20 dipendenze, tra cui freetype 2.13.3 → 2.15.0. Il bottle di freetype 2.15.0 linka `/usr/lib/libhvf.dylib`, che su 15.2 non esiste: ffmpeg, tesseract, cairo, pdftoppm e tectonic non partivano più.

Rimedio applicato: `brew reinstall --build-from-source freetype` (un minuto). Effetto collaterale: Homebrew ha aggiornato anche ffmpeg 7.1.1 → 9.0.2 (+ x264, x265, lame…) e cancellato la versione vecchia. Dopo il fix funzionano ffmpeg 9.0.2, tesseract 5.5.4, pdftoppm, tectonic 0.17, pandoc 3.13; i venv Python (3.13.4) non sono toccati.

**How to apply:** prima di `brew install`/`upgrade`, mettere in conto l'aggiornamento delle dipendenze; dopo, controllare `otool -L` dei dylib nuovi per `libhvf` e provare `ffmpeg -version`. Se un bottle nuovo chiede librerie di sistema assenti, ricompilarlo dai sorgenti. Soluzione stabile: aggiornare macOS all'ultima 15.x (o `brew pin freetype`). Collegato a [[reference-youtube-analysis]] e [[reference-pdf-extraction-workflow]], che usano ffmpeg e tesseract.

## Dettaglio spostato dall'indice MEMORY.md (11 nov 2026)
2 nov: bottle freetype 2.15 chiede libhvf assente, ricompilato dai sorgenti; brew install aggiorna a cascata (ffmpeg 7→9)
