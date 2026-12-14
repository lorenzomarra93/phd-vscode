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

**8 dic (sera), pannello a due tasti, DECISO da Lorenzo:** Preview in alto a sinistra (non scrive), WRITE in alto a destra (scrive); Mostra/Applica e CALCOLA tolti; da Actions = WRITE; tasto passato via gmem 954 → ascoltatore → globale TIMBRO3_TASTO. L'ascoltatore non era mai stato caricato in REAPER (va caricato E lanciato ogni sessione; proposto __startup.lua, non fatto). 35/35, protocollo "8 dic 2026 (6)".

**8 dic (sera), v3c modulo 1, DECISO da Lorenzo:** Z mai sotto l'ascoltatore (clip ≥ 0 dopo modulo 1 e in uscita; calibrazione Elevazione default 0, scelta mia per non schiacciare metà escursione); clic sul nome del descrittore = on/off (cursore negativo); brillantezza sempre riferita a f0, f0 descrittore separato "f0 (altezza)"; neutro → "calibrazione", croce 3D → "Asse Centrale"; escursione per suono → "forza" (tabella). 41/41, protocollo "8 dic 2026 (7)". Lorenzo: "Iniziamo a mettere a posto il plugin. Partiamo dal modulo 1" → probabilmente seguiranno modulo 2 e panner.

**How to apply (aggiornato):** al ritorno di Lorenzo: aprire il pannello in REAPER (eventuale `@gfx:riga: syntax error`), provarlo su track1/track2 e GR-Motion, confermare le scelte di dettaglio (escursione 0,5, neutro per asse, lisciatura 0,15 s, pesi L/(2−L)).


**8 dic sera, percussivi alternati:** su avanti/dietro il modulo 1 li sposta solo un po' (attacco = valore per evento). Lorenzo vuole attacco avanti / scia dietro. Proposto, NON costruito: descrittore «inviluppo» (attacco istantaneo, rilascio R 5 ms–1 s, 100 fps, senza lisciatura, continua nel silenzio); la dinamica attuale lo approssima male (20 fps, liscio 0,15 s, finestra centrata, silenzi tenuti). Divisione vera attacco/coda = due strati per suono su due encoder (F2 scia, [[project-icst-spatial-functions-ghisi]]). Altre idee: spazio come soglia ritmo unico/due flussi, luogo per colpo, stanza sui transitori, eco = canone, rumorosità = larghezza, brillantezza = quota. Dettaglio ICST_Zurich §129 fine, paper "8 dicembre (6)".

**v3d, inviluppo COSTRUITO (8 dic notte):** descrittore 7 "inviluppo" (K su 5 ms a 200 fps nell'analisi, chiave VERSIONE_AN v3d; inseguitore attacco istantaneo + Rilascio 5–1000 ms, slider32 `ril_ms` — NON `rilascio`, già usato per il rilascio del mouse nel @gfx; gmem p_rilascio 921). Passo griglia 0,01 s con inviluppo su un asse. Risultato: 14 colonne per sorgente (inv{k}); gmem ridisposta: q 300000 stride 7, leg 530000, ov 570000, carr 830000 (prima ov a 64/punto invadeva carr oltre ~1875 punti). Tabella a 7 colonne (passo 54 px), mappa colpo/coda, nota "mai sotto l'ascoltatore" spostata nel titolo del cubo. Simulatore 52/52; protocollo "8 dic 2026 (8)"; paper "8 dicembre (7)". Copie di prima nello scratchpad (*_prima_inviluppo.*). Da provare in REAPER sulle due percussioni alternate.

**8 dic notte, inviluppo "funziona molto bene" (Lorenzo).** Domanda: nel modulo 2 una regola per inviluppi/ritmi o una funzione di forma? Proposto (NON deciso): nessuna regola nuova, ma misura del modulo 2 selezionabile colore / ritmo / colore×ritmo; ritmo = correlazione degli inviluppi E (200 fps) su finestra breve → alternanza 0, indipendente 0,5, sincronia 1 (la sincronia decisa il 16 nov, [[project-icst-similarity-module-analysis]]). Contraddizione sul ritmo = hoquetus fuso in una linea. Forma = Regola disegnata a mano per ora ([[project-icst-form-functions-sciarrino]]). ICST_Zurich §129 fine.

**v3e, modulo 3 RITMO COSTRUITO (8 dic notte), richiesta di Lorenzo: modulo a parte, indipendente dalla sovrapposizione spettrale.** Catena M1 → M2 (colore) → M3 (ritmo) → uscita = P2 + Forza3 (P3 − P2). Misura `misura_ritmo`: correlazione causale degli inviluppi E su Finestra (0,5 s) → (r+1)/2 (insieme 1, alternati ~0,28, indipendenti 0,5); soglia RIT_SOGLIA 0,03. `gruppo_da(Pin, L)` generale (M2 e M3). Slider 33–39 (m3, regola3, forza3, sens3 0,5, unione3/separaz3 0,3, fin3); gmem rit 840000 (28/punto, coppie in ordine), legr 960000, p_ 940–947; CSV: r{i}_{j} e legr{k} in coda. Regola3 automatizzabile (regola3.csv). solo_gruppo = (m2 or m3) and not m1_attivo. Pannello 890 px, fascia Ritmo y 474–586, tabella da y 592. Spento di default. Simulatore 63/63; protocollo "8 dic 2026 (9)"; paper "8 dicembre (8)". Copie di prima: scratchpad *_prima_ritmo.*.

- **14 dic 2026, v3f:** il modulo 3 diventa TEMPORAL PROXIMITY (vicinanza temporale degli eventi, relativa all'intervallo locale con tetto 1 s; Finestra → Memoria 1,5 s), deciso da Lorenzo dopo il prototipo `prototipo_vicinanza_temporale_2026-12-14/`. 63/63 verifiche (REAPER simulato: serve lupa in una venv a parte). v3e in `archivio/timbro_spazio3_v3e_prima_della_v3f_2026-12-14/`.
