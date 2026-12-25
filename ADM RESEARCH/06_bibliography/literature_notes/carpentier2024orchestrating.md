---
title: "Orchestrating a software ecosystem for the creation, manipulation, and distribution of spatial audio"
authors: "Carpentier, Thibaut"
year: 2024
venue: "Mémoire di dottorato (VAE), Sorbonne Université, ED130 EDITE, STMS (IRCAM, CNRS, Ministère de la Culture), discusso il 19 dicembre 2024; HAL tel-05018624, 310 pp. nel PDF"
citekey: carpentier2024orchestrating
strand: [standard, compositivo]
tags: [spatialization-tools, object-based, renderer-agnostic, rules-as-composition]
status: letta
pdf: "https://theses.hal.science/tel-05018624/document (HAL, accesso aperto; scaricato il 25 dic 2026). Lettura parziale e mirata il 25 dic 2026: cap. 1 per intero (pp. 11-28), §3.2.4 (p. 54), §5.1.3 (p. 124), §6.1 (p. 153), §6.3.1-6.3.5 (pp. 164-165), cap. 7 (pp. 201-202). Non letti i capitoli tecnici (Ambisonics, FX, acustica sferica, sincronizzazione). Le pagine sono quelle stampate (PDF = stampata + 2)."
related: ["[[carpentier2015spat]]", "[[carpentier2019champs]]", "[[agger2017landschaften]]", "[[einbond2021instrumental]]", "[[garcia2015]]", "[[smalley2007]]", "[[barrett2002]]"]
---

# Carpentier 2024, l'ecosistema Spat

*Nota dell'agente (25 dic 2026, giro della sera, coda di riserva §11.1, capitolo 1). La mappa del cap. 1 del 16 dic la indicava come l'unica voce di `tesi.bib` che cita insieme film, strumenti e timbro. Letta in parte: è una raccolta di articoli già pubblicati, e per la tesi contano l'introduzione e le prospettive.*

## In una frase
Dieci anni di ricerca e sviluppo sulla spazializzazione all'IRCAM, raccolti intorno a un "ecosistema" di programmi (Spat, panoramix, ADMix, ToscA) che copre tutta la catena: codifica, trasformazione, decodifica, consegna a oggetti.

## Tesi / risultato centrale
Il contributo è tecnico e dichiarato tale: conoscenza scientifica, dati riutilizzabili e strumenti software per "the creation, manipulation, and distribution of spatialized sound scenes" (p. 11). Lo schema della catena di produzione (fig. 4, p. 25) vale, secondo l'autore, "in all application domains (music, cinema, VR, etc.)" (pp. 25-26). Il metodo è induttivo: dai progetti con i compositori l'autore cerca principi generali e "generic workflows that can be used by other artists" (p. 27). Il film compare solo come campo di applicazione: i risultati "may also be applied in other sectors such as cinema, virtual reality, etc." (p. 12).

## Cosa citare (e dove nella mia tesi)
- "Some formal theories of spatial composition have progressively emerged, although they are (yet) not as codified as the vertical and horizontal dimensions of music." (p. 12) → §1.1 e §2.4: un ingegnere dell'IRCAM, nel 2024, dice che la composizione dello spazio non ha ancora una teoria codificata. È la premessa del cap. 4.
- L'autore elenca molti saggi di compositori sul proprio lavoro con lo spazio, "through a practice-based methodology often centred on case studies" (p. 13), e aggiunge: "To the best of my knowledge, there is no comprehensive survey of this literature yet" (p. 13). → §2.1 e §2.2: l'assenza di una rassegna è dichiarata da chi conosce il campo. Le due liste (pp. 13) sono una miniera per la bibliografia del cap. 2: Smith 2018, Robusté 2018, Hagan 2017, Giannini 2023 e molte altre sono già in `tesi.bib`.
- Nell'audio a oggetti "the actual placement of audio objects can vary over time and is not necessarily predefined during the sound production" (p. 20); i suoni con posizione assegnata dal pan esistono già negli studi, ma la consegna a oggetti fino all'ascoltatore "has only gained (industrial) interest in recent years" (p. 20). → §1.1 e §4.1: lo spazio si decide ancora nel mix.
- Prospettive: l'audio a oggetti "are yet to be exploited to their full potential"; il suo uso nella produzione "remains extremely limited", e le applicazioni "in cinemas, music streaming platforms, or live venues" non sfruttano le capacità del rendering; gli strumenti restano "too anchored to the paradigm of linear content and to channel-based formats" (p. 202). → §1.1 e §3.1: la frase più utile per dire che il cinema in Atmos usa gli oggetti come canali.
- "their spatial writing is partly influenced by the tools at their disposal. It is therefore necessary to develop new creative programs or interfaces [...] At the same time, this highlights the need for means to notate spatial intent, e.g. through score-based symbolic representations." (p. 202) → §4.1 e §7.4: la scrittura dello spazio dipende dagli strumenti; serve un modo di annotare l'intenzione spaziale. È la porta da cui entra la proposta delle regole.
- Dalla conclusione del §3.2 (residenze nella sala Espro): l'invito a passare da "sounds as points" a "sounds as images" e "a concern for the perceptual interdependency between spatial and sonic form"; la composizione per grandi impianti "could greatly benefit from more high-level authoring tools which take the psychoacoustic and multimodal context surrounding listener apprehension into account" (p. 54). → §1.1 e §5.1: chi ha gli strumenti chiede strumenti di livello alto che tengano conto del rapporto fra forma spaziale e forma del suono. È quasi la domanda del cap. 5.
- §5.1.3: correlazione sferica fra diagrammi di radiazione degli strumenti per ricavare "spatial descriptors to complement other audio features" nella sintesi concatenativa basata sul corpus (p. 124), usata da Einbond come "browser" precompositivo. → §5.2: il precedente IRCAM più vicino a "dal suono allo spazio", ma il descrittore è spaziale (la radiazione), non timbrico, e non decide la posizione.
- §6.3: ADMix legge e scrive BW64 con metadati ADM e ne fa "sanity checks"; supporta solo una parte della norma, senza più "audio programmes" né elementi annidati (p. 165). → §4.4: uno strumento aperto per controllare i file ADM prodotti dal sistema.

## Metodo riusabile
L'approccio "empirical and inductive" (p. 27): dai casi singoli con i compositori a principi e moduli riutilizzabili. È un modello vicino alla ricerca guidata dalla pratica, detto da un ingegnere. Utile per il §2.3 come esempio di come una tesi su strumenti dichiara il proprio metodo.

## Come si collega al mio lavoro
Conferma la lacuna della mappa del cap. 1 dal lato degli strumenti: il film è citato come applicazione, mai studiato; lo spazio musicale è descritto con le liste di compositori, ma la teoria è "not as codified". Le prospettive del cap. 7 (oggetti poco usati, scrittura legata agli strumenti, bisogno di notare l'intenzione spaziale) coincidono con le premesse del cap. 4. Vicina a [[carpentier2019champs]] (regole spaziali locali), [[agger2017landschaften]] (spettro mappato sull'elevazione) e [[einbond2021instrumental]]. Filoni: strumenti (F3) e spazio come forma (F1) nella mappa `TESI /mappe/cap1_mappa.md`.

## Gap / limiti (spazio che lascio io)
- Il film e la musica per l'immagine non sono mai oggetto di studio: il cinema è un settore a cui i risultati "may also be applied" (p. 12).
- Nessuna regola che ricavi la posizione dal rapporto fra due suoni; il legame suono-spazio arriva solo come descrittore della radiazione (p. 124) o come auspicio (p. 54).
- Lettura parziale: i capitoli tecnici non sono stati letti. Le liste di citazioni a p. 13 vanno controllate una per una prima di usarle.

## Bibliografia utile da inseguire
- Jot et al. 2023 sugli "Acoustic Object" (p. 202): oggetti con metadati di riverbero e riflessione.
- Roads 2015, *Composing Electronic Music*, citato per la frase sulla struttura spaziale "of equal or greater aesthetic importance than its organization in terms of pitch, rhythm, or timbre" (p. 12; citazione di seconda mano).
- Gohon 2022 su Boulez e lo spazio come "structural necessity" (p. 13).
- Geier et al. 2017, l'articolo da cui viene il §6.3.
- La lista dei saggi di compositori a p. 13 (Hewes 2013, Henriksen 2002, Lyon 2014, Sannicandro 2014, Papatrechas 2021, Frisoli 2022, Corah 2023…).
