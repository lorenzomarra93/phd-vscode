---
name: project-icst-plugin-v2-carrier
description: "3 dic 2026 (v2.2 il 7 dic: Regola automatizzabile): plugin L2 v2, versione SEMPLICE COSTRUITA (tavola D, mappa 3D, 4 descrittori a spine, solo Distanza, carrier on/off, pulsante CALCOLA via ascoltatore); simulazione ok, pannello da aprire in REAPER; versione a moduli archiviata; combinazione dei descrittori NON decisa"
metadata:
  node_type: memory
  type: project
  originSessionId: c5629f0d-c307-4cc5-803e-be92e2b02917
  modified: 2026-12-03T13:51:17.393Z
---

Richiesta di Lorenzo (3 dic 2026, bozza Miro frame 8): mappa del timbro solo vista, descrittori → regole per connessione, spazio a destra, carrier che le altre seguono o no. Tre proposte sulla tela https://claude.ai/artifact/NoiQ9udLUM2qy4nLmLMUpq (§112).

**Scelte di Lorenzo (3 dic):** interfaccia C (moduli liberi con cavi + modulo Carrier); comportamento "guinzaglio ritardato"; mappa = primi 3 descrittori collegati; carrier mosso solo dalla sua automazione; sorgenti senza automazione partono dal punto fisso; segue anche in Z; solo due regole, Distanza e Segui.

**Costruito (3 dic, log `ICST_Zurich.md` §113):** `pipeline/timbro_spazio2.py` (analizza → v1; applica nuovo), `reaper/timbro_spazio2.lua`, `reaper/timbro_spazio2_pannello.jsfx` (installato in REAPER/Effects/ICST_regole), `timbro_spazio2_LEGGIMI.md`, `prove/finto_reaper_timbro_spazio2.py`. gmem/ExtState `ICST_timbro_spazio2`, cartella `timbro_spazio2_analisi/`. Modello: V = B + L·(C(t−τ) − C(inizio tratto)); L = |S|w, τ = RITARDO(1−w) in accordo (inverso in contraddizione); Distanza dal carrier se il cavo c'è, altrimenti fra tutte le coppie (v1). Verificati motore (errore 3e-5) e Lua in REAPER simulato; venv lupa in scratchpad (si ricrea, vedi LEGGIMI). Pannello aperto in REAPER il 3 dic (video 15:06): funziona. Descrittori a gradini = per evento + Tenuta minima (misurati 2,0 s esatti); modo continuo (finestra mobile) proposto, NON deciso (§114).

**Semplificazione (3 dic pomeriggio, §115):** Lorenzo preferisce la matrice a spine e poche cose: 4 descrittori (sovrapposizione spettrale, dinamica/andamento d'ampiezza, centroide o f0, rumorosità), solo Distanza, carrier = pulsante on/off + traccia + ritardo massimo. Tre tavole D (striscia + mappa 2D), E (colonne accordo/contraddizione), F (striscia + matrice delle coppie) sulla tela.

**Versione semplice COSTRUITA (3 dic, §116):** risposte di Lorenzo: dinamica = LUFS di un suono; Tenuta e Transizione restano (Liscio scartato); con carrier acceso la distanza si misura dal carrier. Tavola non scelta esplicitamente → costruita D, con mappa 3D (X centroide/f0, Y rumorosità, Z dinamica; sovrapposizione = linee fra i punti). Pulsante CALCOLA nel pannello: un JSFX non lancia script, quindi `reaper/timbro_spazio2_ascolta.lua` (defer) ascolta gmem 950 (952 vivo, 953 occupato); va lanciato una volta per sessione o da `Scripts/__startup.lua`. Senza selezione lo script usa tempo e tracce dell'ultimo calcolo (ExtState). Registro `registro/registro_semplice.csv`. Moduli archiviati in `reaper/archivio/v2_moduli_2026-12-03/`. Simulazione: 5 lanci ok; il finto REAPER ora rispetta i punti quadri.

Domanda 3 di Lorenzo (combinare più descrittori): proposta media quadratica pesata (attuale) + selettore "basta una differenza" (massimo); prodotto delle somiglianze e Mahalanobis dopo P1. NON deciso.

**Why:** L2 ([[project-icst-four-levels]]); il carrier riprende i modelli di movimento ([[project-icst-movement-models]]) e le funzioni nel tempo ([[project-icst-spatial-functions-ghisi]]).

**How to apply:** la v1.2 resta lo strumento dello studio ([[project-icst-timbre-space-tool]], [[project-icst-plan-dec-jan]]); la v2 entra negli schizzi solo con una nuova riga nel blocco 10 del protocollo. Non tenere pannello v1 e v2 nello stesso progetto (lo script v1 trova anche la v2). Prossimo: aprire il pannello semplice in REAPER (errori EEL2), primo ascolto con carrier, selettore di combinazione.

**7 dic 2026, v2.2 (Regola automatizzata):** problema di Lorenzo, l'automazione di Regola (+1 → −1) non cambiava le sorgenti: lo script leggeva solo il valore sotto il cursore. Ora legge l'inviluppo (regola.csv → `--regola-csv`), regola punto per punto con `risolvi_curva` in timbro_spazio2.py (v1.2 intatta) e carrier vettorizzato; pannello ignora i movimenti di Regola automatizzata (gmem 901); registro con colonna `regola_curva`. Simulazione ok (+0,25 → −0,13). Copia v2.1 in archivio/v2.1_prima_regola_curva_2026-12-07/. ICST_Zurich §121. **Da provare nel REAPER vero** (riaprire il pannello; controllare nel riassunto "Regola dall'automazione: da … a …").
