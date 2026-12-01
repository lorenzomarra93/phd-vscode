---
name: project-reaper-analysis-tool
description: Idea del 26 ott: strumento REAPER per analizzare file multicanale (spazio + spettro), Lua + Python come la catena ICST, più un misuratore JSFX tipo Nebula con coerenza; NON ancora costruito
metadata:
  type: project
---

Il 26 ottobre 2026 Lorenzo ha proposto uno script REAPER che analizzi un file multicanale e restituisca l'analisi di spazio e spettro. Ho proposto due parti, sullo schema già usato a Zurigo (`09_internship/ICST Zurich/reaper/`: Lua ↔ Python, audio accessor, `scrivi_automazioni.lua`):

1. **Analisi offline.**
   - Uno script Lua prende l'item selezionato (file e intervallo) e chiama il Python di `.venv`.
   - Il modulo Python è il test di `PhD Tesis/strumenti/` corretto: angoli ITU ±110°, baricentro e coerenza per banda, novità, cluster.
   - I risultati tornano in REAPER come regioni colorate per stato, marker sui confini, curve come automazioni di una traccia JSFX "lettura" allineate al video, più un CSV e i grafici.
2. **Misuratore JSFX in tempo reale:** baricentro per banda come Nebula, più la coerenza fra canali che Nebula non ha. Serve per l'ascolto e la didattica.

Stato: proposta, NON costruita. Conviene partire dalla parte 1.

**Why:** unisce lo strumento d'analisi dei film al flusso REAPER di Zurigo; è anche il possibile contributo software (vuoto negli strumenti esistenti).

Collegati: [[reference-multichannel-analysis-tools]], [[project-film-pipeline-test]], [[project-icst-space-sound-paper]].

## Dettaglio spostato dall'indice MEMORY.md (11 nov 2026)
26 ott: proposta Lua+Python offline (regioni, marker, curve come automazioni) + JSFX tipo Nebula con coerenza; NON costruito
