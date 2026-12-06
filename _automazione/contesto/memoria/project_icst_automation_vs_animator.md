---
name: project-icst-automation-vs-animator
description: "6 dic 2026: automazioni REAPER o regole dentro l'Animator? Lettura: non alternative, L2 = automazione X/Y/Z relative, Animator = L3 (punto/stretch del gruppo); NON deciso; domande per Johannes l'8 dic"
metadata:
  node_type: memory
  type: project
  originSessionId: 09af37b4-e7a0-437c-ab7f-755619ea19db
  modified: 2026-12-06T16:26:46.370Z
---

6 dic 2026, domanda di Lorenzo: continuare con il plugin che scrive automazioni in REAPER o implementare le regole (interazione nei gruppi via descrittori) nell'Animator degli AmbiPlugins 4? Log `09_internship/ICST_Zurich.md` §119.

**Lettura di Claude:** non sono alternative. Formula dell'encoder: assoluta = rotazione(relativa) × stretch + punto del gruppo; le regole scrivono la relativa (L2), l'Animator il gruppo (L3). Contro l'Animator ora: solo gruppi, figure geometriche in ms, valori non parametri host (niente correzione nelle corsie, protocollo regola/mano/caso), non portabile, servirebbe codice C++ contro il piano. A favore: Stretch = apertura "uno o molti" e conserva i rapporti; convive con l'automazione X/Y/Z delle sorgenti (dal codice, non ascoltato). Integrazione futura: affinità media del gruppo → Stretch scritto come XML.

**6 dic, DECISO da Lorenzo:** si resta con le automazioni in REAPER.

**Why:** Johannes aveva detto "potrebbe esistere dentro l'Animator" ([[reference-icst-ambiplugins-v4]]); piano con strumento congelato ([[project-icst-plan-dec-jan]]); quattro livelli ([[project-icst-four-levels]]).

**How to apply:** all'incontro con Johannes (8 dic 14:00) far chiedere: scena XML o codice; controllo della singola sorgente o clip con curva esterna; uso previsto di X/Y/Z sotto un gruppo animato. Dopo, registrare la risposta in §119 e qui. Collegato a [[project-icst-plugin-v2-carrier]], [[project-icst-timbre-space-tool]].
