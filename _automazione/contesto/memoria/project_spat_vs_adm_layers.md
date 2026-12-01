---
name: project-spat-vs-adm-layers
description: "Decisione 27 set 2026: l'ADM/ADM-OSC resta la spina dorsale della pipeline; Spat entra come strato esteso via OSC nativo (direttività, stanza), dichiarato non portabile"
metadata:
  type: project
---

Deciso il 2026-09-27 dopo una serie di domande di Lorenzo su Spat vs Atmos (oggetti, dati di controllo vs metadati, VBAP/DBAP/HOA, distanza e stanza simulate). Dettaglio in `ADM RESEARCH/09_internship/ICST_Zurich.md` §23.

L'ADM-OSC non serviva solo al renderer Dolby: è ciò che tiene portabile la scena, e il piano ICST lo usa come ponte verso gli ICST Ambisonics Tools. Spat5 si aggiunge come **strato esteso** pilotato con il suo OSC nativo (orientamento, direttività, riverbero per sorgente, che l'ADM non trasporta). Le regole che scrivono lì vanno dichiarate non portabili.

**Why:** passare tutto a Spat avrebbe rotto il claim renderer-agnostic, il confronto con i mix professionali e la promessa del piano ICST (tool ICST come infrastruttura bersaglio).

**How to apply:** in tesi e paper distinguere *dati di controllo* (OSC in tempo reale) da *metadati* (ADM salvato con l'audio). Il limite dell'ADM ("codifica la geometria, non l'acustica della sorgente") è un argomento da usare. Spat Revolution non serve per il visiting, solo eventualmente per [[project-salento-installation]] o [[project-i3da-demo]]. Collegato a [[project-zhdk-visiting]], [[research-validation-three-levels]].

**Precisazione (stessa sessione):** l'ADM garantisce portabilità *dei dati*, non equivalenza percettiva (renderer diversi, coordinate polari vs cartesiane room-centric): è proprio la domanda da testare a ICST, vedi [[research-psychoacoustic-caveat]]. Il parametro solo-Spat non "si applica male" altrove: altrove non esiste. L'artefatto più portabile resta la **regola**, che può riderivare sia l'ADM sia lo strato esteso per ogni sistema (ICST_Zurich.md, argomento *Gesang*). ADM ≠ Atmos: ADM è lo standard aperto ITU/EBU, Atmos un prodotto che ne usa un profilo.

**Cose da fare a Zurigo** (checklist completa in `ICST_Zurich.md` §24): ottobre, verificare ADM-OSC in Spat Revolution/Spat5/ADMix e fare il PoC anche verso Spat5, fissare la convenzione di coordinate, definire gli indirizzi dello strato esteso; novembre, ponte ADM-OSC → tool ICST + ramo OSC nativo → Spat5, regole marcate portabili/estese; dicembre–gennaio, stessa scena su ICST HOA / Spat5 / Spat5+esteso (WFS opzionale), misura rE/rV, ascolto di cosa si perde senza strato esteso, traiettorie polari vs cartesiane; opzionale, contatto con Nadine Schütz.

**Architettura per la tesi (27 set):** le regole (L3, [[research-framework-three-levels]]) scrivono in un **modello di scena interno** più ricco dell'ADM; da lì dei *profili d'uscita* traducono per ogni sistema (ADM BWF/ADM-OSC, OSC esteso Spat, OSC dei tool ICST). Un parametro che il sistema non regge ha tre destini: scartato, approssimato (stampato nell'audio prima di Atmos, es. distanza → gain/EQ/riverbero) o rimappato. Precedente da citare: **SpatDIF** (Peters, Lossius, Schacher, CMJ 2013, nato in ambito ICST), stessa logica core + estensioni; l'SSMN lo nomina come further research. Ogni uscita è una *realizzazione* della stessa composizione.

**SpatDIF letto (27 set):** nota `06_bibliography/literature_notes/peters2012.md`. Punto chiave per la tesi: nel modello a sei strati lo **strato 6 (authoring) è vuoto** nel 2012; il rule layer lo riempie e genera lo strato 5 (la scena). Turenas = stesso argomento di *Gesang*. Occhio all'azimut: aed SpatDIF orario, ADM polare antiorario.

**Rifinitura manuale (27 set, idea di Lorenzo):** le regole danno direzione e forma generale della scena, il compositore rifinisce a mano. Decisione: la rifinitura va fatta **sul modello di scena**, non sull'uscita (non in Nuendo sul solo Atmos, altrimenti non arriva a Spat), e salvata come **strato separato non distruttivo** (offset/override con intervalli di tempo, come il Trim delle automazioni nei DAW), così rigenerare le regole non la cancella e si misura quanto il compositore ha corretto (dove le regole falliscono = dato di ricerca, anche per il paper Organised Sound). Coerente con "semi-generative" già scritto per ICST. Strumenti candidati per editare curve OSC: ossia score, IanniX, Reaper con envelope; Spat Revolution ha plugin DAW automatizzabili. Tutti da verificare.

**Correzione (27 set, decisione di Lorenzo):** la rifinitura manuale si fa **nella DAW**, sul render che si ascolta subito, perché il sistema non ha un editor. Si accetta che le modifiche siano legate all'uscita. Mitigazioni: tenere l'automazione generata dalle regole come versione separata (copia della traccia o playlist/versione di automazione in Nuendo); esportare l'**ADM BWF** dopo le modifiche, che resta portabile verso ogni renderer ADM; il confronto ADM rifinito vs ADM generato misura quanto ha corretto il compositore. Solo le modifiche allo strato esteso in Spat restano confinate a Spat. Supera la voce "rifinitura sul modello di scena" scritta sopra.

**ossia score (27 set):** candidato come sequencer/editor OSC per Spat (più parametri, curve modificabili, registrazione dell'OSC in ingresso, alberi di parametri via OSCQuery, anche audio in timeline). Da provare prima di Zurigo: registrare lo stream della pipeline con 10–20 oggetti, controllare densità delle curve dopo la registrazione, sincronia con il render, supporto OSCQuery lato Spat5 (pacchetto ossia-max) e Spat Revolution. Nulla ancora verificato sulla macchina.

## Dettaglio spostato dall'indice MEMORY.md (11 nov 2026)
ADM-OSC resta la spina dorsale (portabilità, tool ICST); Spat come strato esteso via OSC nativo, non portabile; checklist Zurigo in ICST_Zurich §24; SpatDIF = precedente (strato authoring vuoto)
