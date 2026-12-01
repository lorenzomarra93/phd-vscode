---
name: reference-jsfx-eel2-pitfalls
description: Trappole di EEL2/JSFX trovate scrivendo i pannelli ICST: niente notazione scientifica, nomi senza maiuscole, assegnazioni nei ternari
metadata:
  type: reference
---

Scrivendo i pannelli JSFX non c'è modo di compilarli fuori da REAPER, quindi gli errori si vedono solo all'apertura (messaggio sopra i cursori, es. `@gfx:228: syntax error`; se @gfx non compila REAPER mostra solo i cursori).

- **Niente notazione scientifica:** `1e-6` è un errore di sintassi; scrivere `0.000001` (scoperto il 26 nov 2026 col pannello timbro e spazio).
- **Nomi di variabile senza distinzione fra maiuscole e minuscole:** `CX` e `cx` sono la stessa variabile; i parametri e i `local()` delle funzioni sono locali.
- **Assegnazioni dentro un ternario a due rami:** metterle tra parentesi, `c ? (a = 1;) : (a = 2;);`.
- **`sprintf` con `%+.2f`:** non verificato; usare una funzione che mette il segno a mano.
- Ricaricare dopo una modifica esterna: Edit… → Cmd+S, oppure togliere e rimettere il plugin.

Collegato a [[project-icst-timbre-space-tool]].
