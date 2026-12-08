---
name: project-icst-timbro-spazio3
description: "8 dic 2026: Timbro e spazio 3 COSTRUITO (singolo suono attorno all'automazione | gruppo = regola 1 v2.1 | panner); 19/19 nel REAPER simulato; pannello non ancora aperto in REAPER"
metadata:
  type: project
---

8 dic 2026 (sera): Lorenzo vuole la "versione corretta" di Timbro e spazio. Sinistra = modulo dei singoli suoni (descrittori → Sx/Dx, Dietro/Davanti, Elevazione; on/off; Forza rispetto all'automazione). Centro = forma dei gruppi, solo accumulazione/rarefazione dal legame variabile v2.1 ([[project-icst-movement-models]]), con Forza, Sensibilità, carrier. Destra = panner 3D. In basso = tabella. Scala di grigi; Tenuta e Transizione al minimo e nascoste.

Proposta: `ICST Zurich/proposta_timbro_spazio3_2026-12-08.md`. A = una mappa assoluta per tutti, B = una mappa per strumento attorno all'automazione, C = catena a vista + curva di riempimento. ICST_Zurich §128. NON deciso, nessun codice.

**Why:** unisce la mappa timbro→spazio del singolo suono e le funzioni di forma ([[project-icst-form-functions-sciarrino]]) in un solo strumento.

**How to apply:** prima le risposte alle 7 domande del file (assoluta/scostamento, mappa per tutti o per strumento, "attacchi", evento o continuo, senso del cursore −1…+1, tempi unione/separazione, nome). Strumento nuovo accanto alla v1.2 congelata e alla v2 ([[project-icst-plan-dec-jan]]); riga nel blocco 10 se entra negli schizzi.

**8 dic (sera), decisioni:** 1 mappa attorno all'automazione, neutro fisso (automazione = punto 0); 2 mappa comune, escursione per suono; 3 menu dei 6 descrittori per asse; 4 continuo; 5 cursore accordo(+)/contraddizione(−) come v2.1 (Lorenzo aveva scelto i nomi di Sciarrino, poi è tornato indietro: "più accademica"); 6 tempi unione/separazione visibili; 7 nome «Timbro e spazio 3», 1180×780, scala di grigi.

**8 dic (sera), COSTRUITO:** `reaper/timbro_spazio3_pannello.jsfx` (installato in Effects/ICST_regole), `reaper/timbro_spazio3.lua` (azione Custom: timbro_spazio3.lua), `reaper/timbro_spazio3_ascolta.lua`, `pipeline/timbro_spazio3.py`, `reaper/timbro_spazio3_LEGGIMI.md`, prova `reaper/prove/finto_reaper_timbro_spazio3.py` 19/19 (con 2 suoni = v2.1 esatta). Lint EEL2 solo nello scratchpad (non durevole). ICST_Zurich §129, blocco 10 "8 dic 2026 (3)", paper "8 dicembre (4)", tesi cap. 5 Note di lavoro.

**8 dic (sera), prima prova in REAPER:** il pannello si apre e calcola. Bug apparente: suoni entrambi al centro + solo gruppo = curve piatte (ogni calcolo riparte dalla base; nessuna distanza). Aggiunto avviso Sì/No (Sì accende il modulo 1), simulatore 23/23, LEGGIMI, ICST_Zurich §129, protocollo "8 dic 2026 (4)". Osservazione: con tutti al centro l'accordo (+) conferma la mappa del modulo 1 (scarto 0,01), la contraddizione (−) la cambia.

**8 dic (sera), v3b, DECISO da Lorenzo:** con il modulo 1 spento il gruppo parte dalle curve presenti sull'encoder (non dalla base): `partenza_gruppo.txt` riusata finché le curve non cambiano (niente accumulo); base del modulo 1 intatta. Simulatore 33/33; protocollo "8 dic 2026 (5)".

**How to apply (aggiornato):** al ritorno di Lorenzo: aprire il pannello in REAPER (eventuale `@gfx:riga: syntax error`), provarlo su track1/track2 e GR-Motion, confermare le scelte di dettaglio (escursione 0,5, neutro per asse, lisciatura 0,15 s, pesi L/(2−L)).

