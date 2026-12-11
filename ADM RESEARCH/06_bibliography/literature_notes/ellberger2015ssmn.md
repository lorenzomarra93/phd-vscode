---
title: "A Paradigm for Scoring Spatialization Notation"
authors: "Ellberger, Emile; Toro Perez, Germán; Zoia, Giorgio; Cavaliero, Linda; Schuett, Johannes"
year: 2015
venue: "TENOR 2015, First International Conference on Technologies for Music Notation and Representation (Parigi, maggio 2015). Il PDF non riporta né la sede né i numeri di pagina degli atti"
citekey: ellberger_ssmn_2015
strand: [notazione, compositivo, film]
tags: [spatialization-tools, renderer-agnostic]
status: letto
pdf: "08_paper_i3da_2026/bibliography PAPER I3DA/15-Ellberger-SpacializationNotation.pdf. Letto per intero l'11 dic 2026, 5 pagine (pagine del PDF, non stampate)"
related: ["[[ellberger2014ssmn]]", "[[ellberger2016]]", "[[peters2012]]"]
---

# Ellberger et al. 2015, un paradigma per scrivere la spazializzazione in partitura

*Nota dell'agente (11 dic 2026, giro del pomeriggio, modulo B).*

Nota sulle pagine. Il PDF non ha numeri di pagina stampati. Qui "p." indica la pagina del PDF (1-5). Nota sul testo: gli autori stessi dicono che è una versione ridotta del paper ICMC|SMC 2014 ([[ellberger2014ssmn]]): "The present paper is a shortened version of the one presented at the ICMC/SMC2014 [1]" (abstract, p. 1). Le parti nuove rispetto al 2014 sono poche: un abstract più ampio sugli usi, qualche dettaglio sul caso *Urwerk*, il paragrafo 5 sulla comunicazione fra applicazioni e un cenno all'archivio nella conclusione.

## In una frase
Il paper riassume SSMN (tassonomia, simboli in MuseScoreSSMN, invio dei parametri via OSC a un motore di rendering) e la presenta come un "paradigma" per far sentire una partitura in diversi formati surround.

## Tesi / risultato centrale
Il paradigma è questo: simboli grafici scritti in partitura, parametri inviati via OSC, un motore di rendering che fa sentire la partitura "in divers Surround formats" (abstract, p. 1). Il compositore ha il controllo pieno e comunica le sue intenzioni a tutta la catena, dagli interpreti al tecnico del suono (p. 1). Struttura: tassonomia (p. 1), simboli (p. 2), MuseScoreSSMN (p. 2), comunicazione OSC (p. 3), motore di rendering (p. 3), due casi, *Urwerk* e *CHoreo* (p. 3), conclusione (p. 4). Nessuna valutazione formale.

## Cosa citare (e dove nella mia tesi)

**Verifica delle frasi del §4.1.** Le frasi sono confermate anche da questo testo. Per il §4.1 conviene però citare il paper 2014, che è più completo; il 2015 serve per due frasi in più (controllo del compositore, flusso verso il renderer).

- Il paradigma: SSMN "seeks to establish a paradigm wherein OSC (Open Sound Control) [2] and a Rendering Engine allow a musical score to be heard in divers Surround formats." (abstract, p. 1). → §4.1: conferma "inviati via OSC a un renderer".
- Controllo manuale del compositore: "Composers, utilizing dedicated graphic symbols integrated into a score editor, have full control over spatialization characteristics." (abstract, p. 1). → §4.1: è la frase più netta per la via "per iscrizione". Il compositore decide ogni carattere dello spazio con i simboli.
- Collocazione e parametri: "Once placed in the score, an Inspector window displays user-defined rendering parameters and flags specific to each type of symbol." (p. 2). → §4.1: conferma "colloca o parametrizza a mano".
- Le cinque categorie di simboli sono le stesse del 2014: caratteri della sala ("geometrical form, size, reverberance, inside/outside"), posizioni iniziali, "Localization and quality of sound sources", traiettorie, comunicazione OSC/MIDI (p. 2). → §4.1: conferma "traiettorie, posizioni e caratteri della sala".
- Flusso verso il renderer: "Typically, spatialization data from MuseScoreSSMN flows to an audio renderer-engine capable of spatializing in various output formats, e.g. Ambisonic B-Format, WFS, multi-channel encoded audio files." (p. 3). → §4.1.

**Simbolo e renderer / impianto.**
- Il simbolo vale per più uscite: "the symbols could be common to various types of outputs (score, cue sheet, sound design, video editors) and the associated rendering parameters can be freely edited in available and future tools." (p. 2). È la cosa più vicina a un'indipendenza dall'impianto, ma resta un'affermazione, senza discussione. → §7.3 (tema D).
- L'impianto lo sceglie l'utente al momento del rendering: "the user determines speaker configuration, designs the distance characteristics" (p. 3).
- La validità percettiva è una domanda aperta: "key questions being what can be perceived or not, and under which conditions." (pp. 1-2).
- Lo staff SSMN dedicato può mandare dati "independently of notation, to any software with OSC functionality" (p. 2). Qui "independently" vuol dire "senza note musicali", non "senza impianto".

**Regole e automatismi.** Nessuna regola che ricavi lo spazio dalla musica. Restano, in forma più breve del 2014, le operazioni della tassonomia: "Structural operations and behavioral interactions can be used to transform elements previously defined using descriptors or to generate new elements." (p. 1). Nuovo rispetto al 2014: i descrittori entrano nel software solo se servono: "Descriptors are progressively being implemented in the project when proven to be of general user interest." (p. 1).

**Film e musica applicata.**
- Abstract: "film and video can be enhanced with 3D sound effects and spatialized scores." (p. 1).
- *Urwerk*: "A first SSMN case study consisted of a film score, which revealed the combining of instrumental notation with 3D spatialization effects to be integrated into 3D cinema." (p. 3). Dettaglio nuovo e utile: "Interestingly, Gillioz had little experience in spatialization at first and began by creating erratic sound movements – skips and wide jumps at 8thnote-120BPM rate. His esthetics obliged him to modify the displacement rate (speed and distance)." (p. 3). → cap. 4 o §5.5: esempio concreto di correzione a orecchio dopo l'ascolto. Mostra che la scrittura a mano del movimento richiede molte prove. Il video binaurale di *Urwerk* era online (nota 2, p. 3: http://blog.zhdk.ch/ssmn/movies/; non verificato se esiste ancora).
- Fra gli usi elencati: "3D cinema (with a great need for encapsulating height information into surround systems)" (p. 4).

**ADM e standard.** ADM non è nominato, né l'audio a oggetti. Standard citati: OSC, MIDI, MusicXML, SVG, SpatDIF. "At this time exporting possibilities include MusicXML and SVG." (p. 3). Lavori futuri: "the integration within the MusicXML protocol and SpatDIF compatibility (Peters, Lossius and Schacher 2013)" (p. 4). Nella sez. 6 c'è un refuso: "SpatDIF and MusicXMuse-SoreML" (p. 3), da leggere come MusicXML.

**Archivio (nuovo rispetto al 2014).** "There also appears to be a need within musicological research for archiving and assuring the perennity of electroacoustic music, transcribed with symbols for study purposes." (p. 4); già nell'abstract: "the perennity of spatialization in early electroacoustic music" (p. 1). → §7.4: la notazione dello spazio come strumento d'archivio. Si lega a [[mason2016requirements]] e [[boutard2020]], ma qui senza metadati né formati.

## Metodo riusabile
—. Il testo è una presentazione del sistema. Per la griglia della tassonomia vedi [[ellberger2014ssmn]].

## Come si collega al mio lavoro
Conferma la via "per iscrizione" del §4.1 con la frase sul "full control" del compositore (p. 1). È utile come contrasto: in SSMN il controllo è nel simbolo scritto a mano; nella tesi il controllo è nella regola, e le posizioni sono un risultato. Il caso *Urwerk* raccontato qui (movimenti troppo rapidi, poi corretti dopo l'ascolto, p. 3) aiuta a mostrare il costo della scrittura a mano, che le regole riducono. Il cenno all'archivio (p. 4) dà un aggancio al §7.4. Per la versione più matura della tassonomia vedi [[ellberger2016]].

## Gap / limiti (spazio che lascio io)
- È una versione ridotta del 2014: poco materiale nuovo.
- Nessuna derivazione dello spazio dalla partitura con regole.
- Nessun legame con ADM, audio a oggetti, Atmos. I formati sono B-Format, WFS e file multicanale (p. 3).
- L'indipendenza dall'impianto è solo dichiarata (p. 2), mai discussa o verificata.
- Nessuna valutazione percettiva; il caso film non tocca la narrazione.
- Il PDF non ha numeri di pagina e non indica la sede: per citare servono i dati degli atti TENOR 2015 (da controllare in Zotero).

## Bibliografia utile da inseguire
Titoli come nella lista dei riferimenti (pp. 4-5):
- [1] Ellberger, Toro-Perez, Schuett, et al., "Spatialization Symbolic Music Notation at ICST", Proceedings ICMC|SMC, Athens, 2014, pp. 1120-25. (Vedi [[ellberger2014ssmn]]; conferma le pagine.)
- [4] Cont, Giavitto, and Jacquemard, "From Authored to Produced Time in Computer-Musician Interactions", CHI 2013 Workshop. (Antescofo: tempo scritto e tempo eseguito.)
- [6] Fober, Orlarey, and Letz, "Inscore - Un environnement pour la conception de Live Partitions", BAC 2012. (Partiture animate, utile per il passaggio su Hope 2017 nel §4.1.)
- [3] Agon, Assayag, and Bresson (Eds.), The OM Composer's Book Vol. 1, Delatour/IRCAM, 2006. (OpenMusic: composizione assistita, possibile ponte verso la via per regole.)
