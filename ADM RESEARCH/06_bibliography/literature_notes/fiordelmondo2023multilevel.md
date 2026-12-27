---
title: "A multilevel dynamic model for documenting, reactivating and preserving interactive multimedia art"
authors: "Fiordelmondo, A.; Russo, A.; Pizzato, M.; Zecchinato, L.; Canazza, S."
year: 2023
venue: "Frontiers in Signal Processing 3: 1183294 (Original Research)"
doi: "10.3389/frsip.2023.1183294"
citekey: fiordelmondo2023multilevel
strand: [compositivo]
tags: [diffusion]
status: letta
pdf: "https://www.frontiersin.org/articles/10.3389/frsip.2023.1183294/pdf (accesso aperto, CC BY; scaricato e letto per intero il 27 dic 2026, 14 pp. con la bibliografia). Le pagine citate sono quelle dell'articolo (01-14). Le figure (schemi del modello e dell'installazione) le ho viste solo dalle didascalie."
related: ["[[canazza2022magnetic]]", "[[carrillo2026reassembling]]", "[[frisk2018archive]]", "[[boutard2025sensory]]", "[[fantozzi2017tape]]", "[[lemouton2020]]"]
---

# Fiordelmondo et al. 2023, conservare un'opera come processo

*Nota dell'agente (27 dic 2026, sera, coda di riserva §11.1: cap. 7). Testo letto per intero. Era citato in [[carrillo2026reassembling]] (nota 30, p. 26) e mancava da `tesi.bib`.*

## In una frase
Il Centro di Sonologia Computazionale di Padova propone un modello d'archivio (Multilevel Dynamic Preservation, MDP) che conserva un'opera multimediale come la serie di tutte le sue attivazioni, ognuna con i suoi componenti, la sua "partitura" e la sua documentazione, e lo prova sulla riattivazione dell'installazione *Il caos delle sfere* (1999) di Carlo De Pirro.

## Tesi / risultato centrale
Un'opera multimediale non è un oggetto fisso: le strategie di conservazione tradizionali "do not cover the complex relations between analogue and digital components, their short life expectancies, and the experience produced when the artworks are activated" (p. 1). Si conserva solo ciò che si può riattivare: "preservation can only take place if the artwork is active or can be reactivated" (p. 3). Ogni riattivazione è già un'interpretazione: "a reactivation should always be understood as a re-creation (Mellado, 2019), or rather a reinterpretation (Wijers, 2017), even when it is done by the author of the artwork herself/himself" (p. 4).

Il modello ha tre livelli, presi dallo standard archivistico ISAD(G) (p. 5): l'opera, la singola attivazione (il Digital Preservation Object, DPO) e gli elementi. Gli elementi sono di tre tipi: componenti (hardware, software, file), *score* ("useful information about the realization and the performance of the artwork, such as musical scores, technical notes, comments, instructions", p. 5) e documentazione. La "partitura" comprende anche "the high-level descritpion of algorithms and models used in the DPO realization" (p. 6, refuso nell'originale). L'autenticità non è un sì o un no: il modello "avoids recording both the last reactivation and the first exhibition as authentic. It records the process of transformation between reactivations" (p. 1).

Nel caso di studio (pp. 6-11) un flipper guida un Disklavier. Il software era nato "with a trial-and-error approach, with almost no comments included" e ne esistevano "More than 10 versions of the same source code" (p. 8). Per portarlo su Arduino il gruppo ha dovuto capire le "rules of the game" (cioè come il segnale del flipper diventa eventi musicali) con "a deep archaeological analysis of the original source code" (p. 9), da cui ha ricavato una descrizione ad alto livello dell'algoritmo.

## Cosa citare (e dove nella mia tesi)
- "a reactivation should always be understood as a re-creation [...] even when it is done by the author of the artwork herself/himself" (p. 4) → §7.4: rieseguire una scena su un altro impianto, anche da parte del compositore, è già una reinterpretazione. Vale per il render ADM su un impianto diverso da quello dello studio.
- La "partitura" come elemento d'archivio che contiene la descrizione ad alto livello degli algoritmi (p. 6) → §7.4, di lato §5.5: il modello ha già un posto per la regola, separato dal codice e dal suono. Per la tesi: le regole spaziali e la loro calibrazione andrebbero in quel posto, non solo il file ADM che ne esce.
- Le "rules of the game" ricostruite dal codice senza commenti, fra più di dieci versioni (pp. 8-9) → §7.4 e §5.5: il caso concreto di che cosa succede quando la regola non è scritta fuori dal codice. È l'argomento a favore del registro delle decisioni e delle regole esplicite della tesi, detto da chi ha dovuto rifare il lavoro a ritroso.
- "It records the process of transformation between reactivations. It is through this process that the authenticity of the artwork can be inferred." (p. 1) → §7.4, di lato §7.5: l'autenticità come processo; si lega a "The remediation process is not neutral" di [[canazza2022magnetic]] (p. 3), stesso gruppo.

## Metodo riusabile
I tre tipi di elemento (componente, partitura, documentazione) per ogni attivazione. Per un'opera spaziale fatta di regole si possono riportare così: componenti = file audio, progetto, plugin e impianto; partitura = regole, pesi, calibrazione e posizioni di base; documentazione = render, misure della sala, appunti d'ascolto. L'analogia è mia, non degli autori.

## Come si collega al mio lavoro
Va nel filone dell'archivio della musica elettroacustica del §7.4 (mappa del cap. 7, F4a), accanto a [[canazza2022magnetic]] e [[fantozzi2017tape]] (stesso gruppo di Padova), [[carrillo2026reassembling]] (che lo cita), [[frisk2018archive]], [[boutard2025sensory]] e [[lemouton2020]]. Come gli altri testi del filone, non dice nulla sullo spazio: il testo non nomina altoparlanti, sala o posizioni dei suoni. Conferma la lacuna 2 della mappa del cap. 7: nessuno tratta i metadati spaziali come oggetto d'archivio.

## Gap / limiti (spazio che lascio io)
- Lo spazio d'ascolto non compare fra le informazioni da conservare, anche se l'opera è un'installazione con un pianoforte in una sala.
- Il modello è descritto come schema (JSON, livelli), ma non c'è una prova su come altri lo usano; un solo caso, riattivato dallo stesso gruppo che ha fatto il modello.
- Il testo ha piccole incongruenze: l'introduzione dice "Section 4 describes the MDP model" ma il modello è al §3 (p. 3); il titolo dell'opera è scritto anche "Il Caso delle Sfere" (p. 3).

## Riferimenti da inseguire
- Bressan, F. e Canazza, S. 2014, metodologia per la conservazione dei documenti audio (citata a p. 4 come base del modello).
- Wijers, G. 2013 e 2017, sugli approcci "purist/original" e "adapted/update" (p. 4).
- Laurenson, P. 2006, *Authenticity, change and loss in the conservation of time-based media installations* (bibliografia, p. 14).
