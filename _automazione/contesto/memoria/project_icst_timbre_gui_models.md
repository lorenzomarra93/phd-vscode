---
name: project-icst-timbre-gui-models
description: "26 nov 2026: tre modelli di GUI per il plugin delle differenze di timbro; SCELTO C; DECISI base + scarto, coordinate X/Y/Z, max 8 suoni; tavole C2 e C3 (aspetto ICST) sulla tela"
metadata:
  type: project
---

26 nov 2026: prima di scrivere lo script delle quattro qualità ([[project-icst-timbre-difference-proposals]]), Lorenzo chiede la GUI: semplice come i plugin ICST, che faccia capire i controlli, con un visualizzatore, ragionando da compositore. Tela interattiva (privata, dati di esempio): https://claude.ai/artifact/7igYrFfZyArtz5hnPbgjmp. Log: `ICST_Zurich.md` §86.

- **A · Quadrante:** vista dall'alto come l'AmbiEncoder, linee = somiglianza, frecce = mascheramento; Regola, Che cosa conta, Soglia dei legami, Correzione, Suonano insieme.
- **B · Tavola delle qualità:** pesi per qualità, barre A–D, matrice 4×4, forma del gruppo, Sensibilità, Regola.
- **C · Timbro e spazio:** mappa del timbro (2 assi scelti, aloni dei gruppi) → mappa dello spazio (linee fra membri dello stesso gruppo), striscia degli stati a gradini, posizioni in gradi.
- Tutti: riga "Perché" in parole.

Raccomandazione di Claude: C. Realizzazione prevista in JSFX con @gfx, valori scritti dallo script come curve a gradini.

**26 nov: Lorenzo SCEGLIE C.** Problema sollevato da lui: le tracce hanno già automazioni. Parere di Claude (non ancora deciso): non riscrivere; automazione = base, regola = scarto che sposta il meno possibile; cursori Forza (0 = base, 1 = regola; riscrivere = caso limite) e Transizione; modo Mostra che misura accordo/contraddizione dell'automazione esistente; in Reaper parameter modulation con l'inviluppo come baseline (da verificare) o, in ripiego, corsia base nel pannello.

**26 nov, DECISO:** coordinate cartesiane X/Y/Z, fino a 8 suoni, base + scarto. Tavola **C2** sulla stessa tela: ○ automazione / ● dopo la regola + segmento dello scarto, Mostra/Applica, indicatori di accordo (correlazione distanze timbro–spazio) per base e finale, quanto sposta la regola per suono, Regola/Forza/Transizione/Sensibilità, Solo l'angolo, 8 corsie di stati. Scarto: stress minimo partendo dalla base con ancora debole, finale = base + Forza × (soluzione − base).

**26 nov, C3 · aspetto ICST** (richiesta di Lorenzo: copiare colori e aspetto dei plugin ICST): tema JUCE V4 scuro #323E44, radar #D3D3D3 con anelli #A9A9A9, caselle X/Y #006400, colori di traccia ICST, gruppi a stella con linee tratteggiate, tabella Sorgenti (riga selezionata blueviolet), barra di stato, timeline stile Animator; specifiche in `ICST_Zurich.md` §86. Il pannello JSFX deve riprodurre C3.

**26 nov: Lorenzo sceglie C3, etichette in italiano, colori ICST originali; costruito → [[project-icst-timbre-space-tool]].**

**How to apply (superato):** attendere il riscontro di Lorenzo su C3; poi script Python (4 qualità per evento) e pannello JSFX @gfx che riproduca C2; verificare in Reaper se la parameter modulation tiene l'inviluppo come baseline (altrimenti corsia base nel pannello). Collegato a [[project-icst-colour-session-1118]].
