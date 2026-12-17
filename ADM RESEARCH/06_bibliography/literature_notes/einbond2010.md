---
title: "Spatializing Timbre with Corpus-Based Concatenative Synthesis"
authors: "Einbond, Aaron; Schwarz, Diemo"
year: 2010
venue: "Proceedings of the International Computer Music Conference (ICMC 2010), New York, 1-5 giugno 2010; pp. 72-75 secondo i riassunti dei motori di ricerca, non verificate sul volume"
citekey: einbond2010
strand: [compositivo]
tags: [spectral-descriptors, spatialization-tools]
status: letto
pdf: "accesso aperto. Copia su City Research Online https://openaccess.city.ac.uk/id/eprint/16732/1/Einbond10a.pdf ('published version'), letta per intero il 17 dic 2026, bibliografia compresa. Il PDF ha 5 pagine: la p. 1 è la copertina del deposito, l'articolo occupa le pp. 2-5 senza numeri stampati. Cito le pagine del PDF (2-5); se il volume parte da p. 72, p. 2 del PDF = p. 72. Testo anche su HAL (hal-01161253), che oggi blocca l'accesso automatico."
related: ["[[schwarz2007]]", "[[wessel1979]]", "[[einbond2017]]", "[[einbond2021instrumental]]", "[[kimboyle_spectral]]", "[[ghisi2017]]", "[[vismara2024]]", "[[MOC_filone_compositivo]]"]
---

# Einbond e Schwarz 2010, il timbro portato nella sala

*Nota dell'agente (17 dic 2026, pomeriggio). Serve al §2.3, al §5.1 e al §4.1 (chi ricava lo spazio dal suono). Le frasi della tesi su questo testo sono giuste. Attenzione però: metà dell'articolo tratta di zone e interpolazione nello spazio di navigazione di CataRT, non della sala. La parte sulla sala è breve (pp. 4-5), descrive due opere di Einbond e non contiene prove d'ascolto.*

## Riferimento completo
Einbond, A. e Schwarz, D. (2010). Spatializing Timbre with Corpus-Based Concatenative Synthesis. In *Proceedings of the International Computer Music Conference (ICMC 2010)*, New York, 1-5 giugno 2010. Einbond firma per il Computer Music Center della Columbia University, Schwarz per l'Ircam (p. 2). Quattro pagine, tre figure, 14 voci di bibliografia. Il lavoro è in parte finanziato dal progetto ANR Topophonie (p. 5).

**Discrepanze con i metadati.**
- Autori, titolo, anno, convegno e città coincidono con `tesi.bib`.
- In `tesi.bib` mancano le pagine. I riassunti di ricerca danno pp. 72-75 e un handle di Michigan Publishing (`hdl.handle.net/2027/spo.bbp2372.2010.014`). Non ho potuto aprire il record (errore 403): pagine da verificare prima di aggiungerle.
- Il campo `capitoli = {5}` è stretto: le bozze lo usano anche nel §2.3.
- La copertina di City scrive "Spatializing Timbre With Corpus-Based" (With maiuscolo); il PDF dell'articolo "SPATIALIZING TIMBRE WITH ..." tutto in maiuscolo. Va bene il titolo di `tesi.bib`.

## In una frase
Einbond e Schwarz usano lo spazio dei descrittori di CataRT come mappa della sala: ogni grano scelto viene messo, con WFS o VBAP, nel punto che corrisponde ai suoi valori di descrittore, così che chi ascolta sta "dentro" lo spazio del timbro.

## Tesi / risultato centrale
- **Il modello è lo spazio del timbro.** Dagli studi di Wessel e Grey: "listeners’ grouping of sounds of disparate timbres is consistent with a low-dimensional spatial model" (p. 2). Da qui la proposta di usare quello spazio come punto di partenza per le traiettorie (p. 2).
- **Zone nello spazio di navigazione.** Il compositore disegna zone di forma libera; a ogni zona corrisponde un sotto-corpus. Un calcolo di distanze (vicino più prossimo su albero kD, legge del coseno) dice dove si trova il cursore rispetto alle zone (pp. 2-3). Fra le zone si interpola mescolando i suoni o scegliendo a caso con probabilità legate alla distanza (p. 4).
- **Due modelli per la sala.** Sorgente unica: l'uscita di CataRT è un solo "strumento" che si muove. Sorgenti multiple: il corpus è un insieme di strumenti fermi, ognuno nel suo posto, "suonati" da un corpo che si muove (p. 4).
- **Due opere.** *Break* (2008, saxofono baritono, WFS della TU Berlin): una sola sorgente WFS che si muove secondo l'analisi del saxofono dal vivo (p. 4). *What the Blind See* (2009, ensemble, Ircam, otto canali quasi in cerchio, VBAP): ogni grano ha una posizione sua per tutta la durata, e i grani si sovrappongono (p. 5).
- **Registrare lo spazio.** La scelta dei grani e i descrittori si possono salvare in un file SDIF e rileggere in tempo differito: è una tecnica per registrare e riprodurre traiettorie (p. 4).

## Cosa citare (e dove nella mia tesi)
- Lo scopo: "The goal is to place the listener in the midst of a virtual space of sounds organized by their descriptor data, simulating an immersion in timbre space." (p. 2) → §2.3 e §5.1: la frase più chiara sul passaggio dallo spazio del timbro allo spazio della sala.
- La proposta: "we propose timbre-space as the point of departure for the parametrization of spatial trajectories according to sonic descriptor data." (p. 2) → §2.3, §4.1.
- Il meccanismo, in una riga: "With each grain selection, descriptor coordinates are sent to the WFS system normalized to a range chosen by the user." (p. 4) → §5.1: la posizione nasce dal descrittore, ma la scala la sceglie l'utente. È una scelta soggettiva, come in [[einbond2017]] (p. 72 di quel testo).
- L'effetto in *Break*: "The effect is that of a virtual instrument moving through the concert hall in tandem with changes in its timbral content, realizing Wessel’s initial proposal." (p. 4) → §2.4 (practice review) e §5.1.
- Quali suoni funzionano: "Short samples containing rapid, dry attacks [...] were especially suitable for a convincing impression of motion of the single WFS source." (p. 4) e, per il modello a più sorgenti, "This model was well-suited to corpora of percussion samples, each grain with a sharp attack and long decay that continued playing as new grains were added." (p. 5) → §5.3: il tipo di suono decide se la mappa si sente. È un giudizio degli autori, non una prova.
- Le due metafore: sorgente unica come "an “instrument” with a moveable spatial location unique at any moment" e sorgenti multiple come "collection of instruments, each with a fixed location, excited by a metaphorical body moving through the space" (p. 4; nel PDF CataRT è in maiuscoletto) → §5.1 e §5.3: è la stessa scelta fra oggetto che si muove e voci ferme che la tesi affronta (vedi [[einbond2017]], p. 66).
- Il modello a più sorgenti: "Each grain was synthesized to occupy a distinct virtual position for its duration, in general overlapping with other grains in other positions." (p. 5) → §5.3.
- Oltre la mappa letterale: "Moving beyond a literal timbre space model, the tools described could be easily adapted to navigation spaces that rotate, deform, and respond live in performance, creating a dynamic approach to spatial mapping." (p. 5) → §5.1: gli autori stessi vedono la mappa diretta come punto di partenza, non come regola fissa.
- Registrare le traiettorie: "Using the spatial mapping described, this presents a technique for recording and reproducing spatial trajectories." (p. 4) → §4.1: un primo passo verso uno spazio che si può rileggere, anche se in un formato (SDIF) e non in una partitura.

## Metodo riusabile
- **La normalizzazione dei descrittori sulla sala** (p. 4): ogni asse del descrittore va su un asse della sala, in un intervallo scelto. È il livello 1 dei quattro livelli della tesi (descrittore → asse).
- **Zone disegnate con interpolazione** (pp. 2-4): utile se una regola deve passare in modo continuo da un gruppo di suoni a un altro.
- **Sorgente unica contro sorgenti multiple** (p. 4) come scelta esplicita da dichiarare per ogni regola.

## Come si collega al mio lavoro
- **§2.3 e §5.1.** È il passaggio diretto da [[wessel1979]] (lo spazio del timbro come struttura di controllo) e [[schwarz2007]] (CataRT) alla sala. Prepara [[einbond2017]] (*Cartographies*, cupola dello ZKM) e [[einbond2021instrumental]] (diagrammi di radiazione scelti dai descrittori).
- **§4.1.** Va nella famiglia "descrittori che decidono lo spazio", con [[vismara2024]] e [[ghisi2017]]. Qui la posizione viene davvero dal suono, a differenza di [[kimboyle_spectral]], dove viene quasi sempre da una simulazione.
- **La lacuna della tesi.** La mappa usa i valori di ogni grano preso da solo. Nessuna regola guarda il rapporto fra suoni diversi. Le zone (pp. 2-4) organizzano sotto-corpora, ma servono a scegliere i grani, non a decidere la distanza fra loro nella sala. Questo conferma la lacuna del §5.1.

## Discrepanze fra la tesi e il testo
- **Bozza §2.3 (5 dic):** "usano la posizione di un frammento nello spazio dei descrittori per decidere la sua posizione nello spazio fisico". Giusto (p. 4). Si può aggiungere che la scala la sceglie l'utente.
- **Bozza §5.1 (9 dic):** "Einbond e Schwarz portano quel piano nella sala". Giusto.
- **Paper ICST, §2:** "proiettano lo spazio dei descrittori di un corpus nello spazio fisico della sala, con WFS e VBAP". Giusto. Precisazione: WFS in *Break* (sorgente unica), VBAP su otto canali in *What the Blind See* (sorgenti multiple). Non sono due sistemi della stessa opera.
- **Precisazione utile per il §4.1.** In *Break* i grani vengono da un corpus registrato prima, scelti e mossi secondo la "descriptor analysis of the live saxophone" fatta in tempo reale (p. 4). Lo stesso schema che la verifica del 10 dic aveva segnalato per [[einbond2017]] (campioni preregistrati guidati dal vivo).
- **L'abstract** parla di opere "for instruments, electronics, and sound installation" (p. 2). L'installazione (*Grainstick* di Jodlowski) è solo annunciata come lavoro futuro (p. 5).

## Gap / limiti (spazio che lascio io)
- Nessuna prova d'ascolto. "Convincing" (p. 4) e "well-suited" (p. 5) sono giudizi degli autori.
- La mappa è diretta, un descrittore per asse. Non legge rapporti fra suoni, né forma, né armonia.
- Tutto è in tempo reale o registrato come dati (SDIF). Non c'è una regola scritta né una partitura dello spazio.
- Uscita legata al sistema (WFS della TU, otto canali in cerchio). Niente oggetti né metadati indipendenti dalla disposizione.
- La sezione sulle zone è tecnica e serve alla scelta dei grani più che allo spazio della sala.

## Bibliografia utile da inseguire
Wessel 1979, "Timbre space as a musical control structure", *Computer Music Journal* 3(2) ([[wessel1979]]); Grey 1977, *JASA* 61; Schwarz 2007, *IEEE Signal Processing Magazine* 24(2) ([[schwarz2007]]); Einbond, Schwarz e Bresson 2009, "Corpus-based transcription as an approach to the compositional control of timbre", ICMC Montréal; Momeni e Wessel 2003, NIME, sui modelli geometrici per il controllo; Leslie et al. 2010, *Grainstick*, ICMC New York.
