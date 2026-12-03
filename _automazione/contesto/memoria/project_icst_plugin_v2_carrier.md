---
name: project-icst-plugin-v2-carrier
description: "3 dic 2026: plugin L2 timbro e spazio v2 COSTRUITO (scelta C moduli+cavi, guinzaglio ritardato, Distanza+Segui, carrier); motore e Lua verificati in simulazione, pannello JSFX da provare in REAPER; combinazione dei descrittori NON decisa"
metadata:
  node_type: memory
  type: project
  originSessionId: c5629f0d-c307-4cc5-803e-be92e2b02917
  modified: 2026-12-03T13:51:17.393Z
---

Richiesta di Lorenzo (3 dic 2026, bozza Miro frame 8): mappa del timbro solo vista, descrittori → regole per connessione, spazio a destra, carrier che le altre seguono o no. Tre proposte sulla tela https://claude.ai/artifact/NoiQ9udLUM2qy4nLmLMUpq (§112).

**Scelte di Lorenzo (3 dic):** interfaccia C (moduli liberi con cavi + modulo Carrier); comportamento "guinzaglio ritardato"; mappa = primi 3 descrittori collegati; carrier mosso solo dalla sua automazione; sorgenti senza automazione partono dal punto fisso; segue anche in Z; solo due regole, Distanza e Segui.

**Costruito (3 dic, log `ICST_Zurich.md` §113):** `pipeline/timbro_spazio2.py` (analizza → v1; applica nuovo), `reaper/timbro_spazio2.lua`, `reaper/timbro_spazio2_pannello.jsfx` (installato in REAPER/Effects/ICST_regole), `timbro_spazio2_LEGGIMI.md`, `prove/finto_reaper_timbro_spazio2.py`. gmem/ExtState `ICST_timbro_spazio2`, cartella `timbro_spazio2_analisi/`. Modello: V = B + L·(C(t−τ) − C(inizio tratto)); L = |S|w, τ = RITARDO(1−w) in accordo (inverso in contraddizione); Distanza dal carrier se il cavo c'è, altrimenti fra tutte le coppie (v1). Verificati motore (errore 3e-5) e Lua in REAPER simulato; venv lupa in scratchpad (si ricrea, vedi LEGGIMI). Pannello mai aperto in REAPER.

Domanda 3 di Lorenzo (combinare più descrittori): proposta media quadratica pesata (attuale) + selettore "basta una differenza" (massimo); prodotto delle somiglianze e Mahalanobis dopo P1. NON deciso.

**Why:** L2 ([[project-icst-four-levels]]); il carrier riprende i modelli di movimento ([[project-icst-movement-models]]) e le funzioni nel tempo ([[project-icst-spatial-functions-ghisi]]).

**How to apply:** la v1.2 resta lo strumento dello studio ([[project-icst-timbre-space-tool]], [[project-icst-plan-dec-jan]]); la v2 entra negli schizzi solo con una nuova riga nel blocco 10 del protocollo. Non tenere pannello v1 e v2 nello stesso progetto (lo script v1 trova anche la v2). Prossimo: errori EEL2 dal REAPER vero, primo ascolto con carrier, selettore di combinazione.
