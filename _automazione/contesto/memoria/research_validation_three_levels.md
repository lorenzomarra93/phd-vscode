---
name: research-validation-three-levels
description: "Come si valida il rule layer layout-aware senza uno studio percettivo: misura sul segnale renderizzato, ascolto strutturato in cieco, panel di esperti; e la pipeline di analisi ADM puntata sul proprio output."
metadata: 
  node_type: memory
  type: project
  originSessionId: 3842158e-7a40-4dd9-86f6-c0f3bf151b2d
  modified: 2026-08-11T11:29:52.913Z
---

Deciso l'11 agosto 2026 preparando la call ICST. Risponde alle domande «che test vuoi fare?» e «come lo validi?», e all'obiezione che in tre mesi non si recluta un gruppo di ascoltatori.

**Livello 1, misura senza ascoltatori (è la risposta vera).** Il claim di [[research-calibration-layout-aware]] è che la relazione musicale sopravvive al cambio di impianto: definita con numeri, diventa misurabile. Si decodifica lo stesso ADM su ogni layout e si misura sul **segnale renderizzato**: direzione e modulo del vettore energia rE (e rV) contro la direzione voluta, separazione angolare effettiva fra oggetti dopo il rendering, bilancio di energia dx/sx e fronte/retro, correlazione fra canali come indice di larghezza. Confronto mapping ingenuo contro regole layout-aware: se la deviazione cala, il claim regge. Linguaggio di casa a ICST (Gerzon, Daniel) e interamente sotto controllo.

**Livello 2, ascolto strutturato del compositore.** Legittimo se non si chiama validazione: *documented studio evaluation*, con stessi estratti, condizioni fisse e **cieco su se stessi** (render A/B randomizzati da uno script che tiene la chiave, log scritto, chiave aperta dopo).

**Livello 3, panel di esperti.** Quattro-sei colleghi venti minuti dopo il colloquium, tre domande scritte. Giudizio esperto, n piccolo, qualitativo. Lo studio percettivo formale resta future work, eventualmente con loro.

**Regola che protegge dal revisore**: la misura valida il claim tecnico, l'ascolto informa le decisioni compositive. Mai «test» o «validation» per l'ascolto personale.

**La pipeline di analisi ADM come misura (intuizione Lorenzo).** Legge i *metadati* (posizioni volute), non il segnale: non sostituisce la misura rE/rV, perché l'ADM è layout-independent. Ma serve a tre cose: (1) verificare che il rule engine abbia prodotto la scena che le regole descrivono; (2) **collocare le scene generate nello stesso spazio di descrittori dei mix Atmos professionali già analizzati**, quindi con un metro esterno e non circolare — è l'unico punto in cui il ramo analitico e quello compositivo del dottorato si toccano; (3) quantificare quanto la scrittura cambia da un impianto all'altro. Limite da dichiarare per primi: misura la coerenza del sistema, non la qualità né la percezione.

**Frase che tiene insieme il canvas**: lo strumento analitico e lo strumento compositivo sono lo stesso strumento puntato in due direzioni.

**Why:** toglie dal piano dei tre mesi la dipendenza dal reclutamento di ascoltatori e mette la validazione su terreno controllabile e misurabile.

**How to apply:** vale per la call ICST, per il paper che ne uscirà e per la tesi. Dettagli e frasi EN pronte in `ADM RESEARCH/09_internship/ICST_Zurich.md` §18–19.

**Aggiunta 27 set 2026 (domanda: serve un pool di ascoltatori a Zurigo? No):** possibile livello intermedio fra misura e ascolto: registrazioni con testa artificiale/binaurali nelle tre stanze ICST analizzate con **modelli uditivi di localizzazione** (Auditory Modeling Toolbox: modelli per azimut e piano sagittale, da verificare quali). Predicono la direzione percepita senza soggetti, e le stesse registrazioni servono per la lezione a Londra. Un eventuale test formale con ascoltatori resta future work, forse a Greenwich (studenti CSI).

## Dettaglio spostato dall'indice MEMORY.md (11 nov 2026)
misura su rE/rV senza ascoltatori, ascolto in cieco, panel; la pipeline ADM puntata sul proprio output e il confronto col corpus film
