---
name: project-icst-meeting-deck
description: Deck PowerPoint per l'institute meeting ICST del 10 nov 2026 (9 slide, estetica I3DA), dove sta e come si rigenera
metadata:
  type: project
---

9 nov 2026: su richiesta di Lorenzo creato il deck .pptx per l'institute meeting ICST (mar 10 nov 2026, ore 11, aula 5.F02), con gli stessi font ed estetica del deck I3DA.
- File: `ADM RESEARCH/09_internship/presentazione ICST/ICST2026_Marra_InstituteMeeting.pptx` + PDF; script `build_deck_icst.py` (python-pptx sul modello I3DA 2026 senza le sue slide, così Keynote apre le note); immagini in `immagini/`.
- Nove slide nell'ordine chiesto: titolo, sound-space-form, mappa metodologica, analisi dei film, Book of Waters, I3DA (score to space), one or many (sound to space), pipeline Reaper+Lua+Python, Londra (space to sound).
- Note del relatore in inglese, frasi corte da leggere, tempi ~14 min; domande probabili nella nota dell'ultima slide.
- Colori: blu = analisi, arancio = composizione (come il board Overview Research); R1/R2/R3 rosso/blu/verde come nel deck I3DA.
- Verifica: export PDF da PowerPoint via AppleScript (cartella dentro ~/Library/Containers/com.microsoft.Powerpoint/Data/), validate.py ok.

- 10 nov 2026: il .pptx è stato rimaneggiato a mano da Lorenzo (salvato 10 nov 01:09, ora 10 slide, testi suoi): `build_deck_icst.py` NON lo rispecchia più, rigenerarlo cancellerebbe le modifiche. Fatto controllo dell'inglese (slide + note): errori ricorrenti = domande senza inversione ("How sound morphology can…?"), "menage" per manage/organise, "compositive", "Genuary", "Phython", titolo slide 6 duplicato; correzioni date in chat, non applicate (file aperto in PowerPoint).

**Why:** Lorenzo ha scelto le slide al posto del canvas/Miro per la presentazione.
**How to apply:** dal 10 nov modificare il .pptx direttamente (python-pptx sui run, a file chiuso) e non rigenerare dallo script; prima si cambiava `build_deck_icst.py` e si rigenerava (poi ri-esportare il PDF); non toccare il deck I3DA. Dettagli in ICST_Zurich.md §46.9. Vedi [[project-zhdk-visiting]], [[project-i3da-talk-slides]], [[project-icst-presentation-miro]].

## Dettaglio spostato dall'indice MEMORY.md (11 nov 2026)
9 nov: .pptx in 09_internship/presentazione ICST; 10 nov rimaneggiato a mano (10 slide), lo script non lo rigenera più; controllo inglese fatto
