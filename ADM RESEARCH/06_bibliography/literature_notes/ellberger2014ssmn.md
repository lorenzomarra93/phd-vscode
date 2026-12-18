---
title: "Spatialization Symbolic Music Notation at ICST"
authors: "Ellberger, Emile; Toro Perez, Germán; Schuett, Johannes; Zoia, Giorgio; Cavaliero, Linda"
year: 2014
venue: "Proceedings ICMC|SMC 2014, Atene, 14-20 settembre 2014, pp. 1120-1125"
citekey: ellberger_ssmn_2014
strand: [notazione, compositivo, film]
tags: [spatialization-tools, renderer-agnostic]
status: letto
pdf: "08_paper_i3da_2026/bibliography PAPER I3DA/OS7-B07-SpatializationSymbolic.pdf (versione degli atti, con pagine stampate 1120-1125). Altra copia: 06_bibliography/06.1_musicological_sources/Spatialization-Symbolic-Music-Notation-at-ICST.pdf (versione precedente, senza numeri di pagina degli atti, testo un po' diverso). Lette per intero l'11 dic 2026, 6 pagine"
related: ["[[ellberger2015ssmn]]", "[[ellberger2016]]", "[[peters2012]]", "[[smalley1997]]", "[[smalley2007]]", "[[merlier2018]]"]
---

# Ellberger et al. 2014, la notazione SSMN all'ICST di Zurigo

*Nota dell'agente (11 dic 2026, giro del pomeriggio, modulo B).*

Nota sulle due copie. Le due copie nel repository non sono identiche. Quella in `08_paper_i3da_2026` è la versione degli atti (pagine stampate 1120-1125). Quella in `06.1_musicological_sources` è una versione precedente: alcune frasi cambiano (per esempio "rarely been addressed" invece di "rarely been explored"; elenco delle cinque categorie di simboli formulato in modo diverso) e manca il paragrafo della conclusione sui "cue sheet". Tutte le citazioni qui sotto vengono dalla versione degli atti.

## In una frase
Il paper presenta SSMN: una tassonomia dello spazio sonoro, una libreria di simboli grafici da mettere in partitura dentro un editor (MuseScoreSSMN) e un motore di rendering (Max/MSP, Ambisonics) che riceve i parametri dei simboli via OSC e fa sentire subito il risultato.

## Tesi / risultato centrale
Lo spazio non deve restare una fase di post-produzione. Va scritto in partitura fin dall'inizio, come gli altri parametri. Il paper descrive tre pezzi:
1. la tassonomia (descrittori della sala e delle sorgenti, semplici e composti, più operazioni di trasformazione; p. 1121);
2. i simboli, in cinque categorie (sala, posizioni iniziali, localizzazione, traiettorie, comunicazione OSC/MIDI; p. 1122) dentro MuseScoreSSMN;
3. il SSMN Rendering Engine (Ambisonics B-Format, poi 5.1, binaurale, stereo; altoparlanti scelti dall'utente; p. 1123).
Due casi: la musica del film d'animazione *Urwerk* di Vincent Gillioz e la coreografia *Choreo* (pp. 1123-1124). Nessuna valutazione formale: c'è solo il riscontro di un gruppo di utenti (p. 1124).

## Cosa citare (e dove nella mia tesi)

**Verifica delle frasi del §4.1.** Le frasi sono confermate nella sostanza. Due punti vanno precisati (vedi sotto).

- Obiettivo: SSMN "allows composers to integrate spatialization in musical notation from the onset of the creation process." (abstract, p. 1120). → §4.1: è la via "per iscrizione". Lo spazio si scrive in partitura come parametro.
- Il problema di partenza: le decisioni sullo spazio "are left to a post-production stage instead of being fully integrated throughout the composition process. This practice marginalizes spatialization to an ornamental aspect that could be adapted or reduced without affecting musical substance." (p. 1120). → §4.1 e cap. 1: SSMN condivide con la tesi la critica allo spazio come ornamento. Utile per dire che la tesi non è sola su questo punto.
- "Libreria di simboli grafici": confermato alla lettera. Abstract: "a collection of SSMN Symbols has been designed and implemented in a software library of graphical objects within MuseScoreSSMN" (p. 1120).
- "Traiettorie, posizioni e caratteri della sala": confermato. Le cinque categorie di simboli comprendono "Physical space characteristics of the performance area, e.g. geometrical form, size, reverberance, inside/outside", "Initial physical placements of performers, microphones, loud speakers and objects", "Localization of sound sources" e "Trajectories and/or displacement of sound sources, microphones, loud speakers, and objects" (p. 1122). La tassonomia distingue "room descriptors and descriptors of sound sources" (p. 1121).
- "Inviati via OSC a un renderer": confermato. MuseScoreSSMN "allows OSC communication of all parameters and values of the symbols to be transmitted to target software within the tool set" (p. 1122). Il Rendering Engine "is at the heart of OSC inter-application communication strategies" (abstract, p. 1120). Nella tabella 2 il messaggio dei simboli è `/aed i f f f i` (p. 1123).
- "Colloca o parametrizza a mano": confermato. "The user selects the desired symbol and drags it to the appropriate note or rest in the score." Poi una finestra mostra "user-defined parameters and flags specific to each type of symbol, i.e. start/end points, start/end radius, direction, number of reiterations, acceleration, amplitude, frequency, yaw, tilt, etc." (p. 1122). Nel caso *Urwerk* il compositore "placed the SSMN spatialization symbols" e poi "could now edit and modify various parameters of SSMN symbols to his taste" (p. 1124).
- Da precisare 1: le operazioni. La tassonomia prevede operazioni che trasformano o generano materiale: "Structural operations such as repetition, mirror and random as well as behavioral interactions such as imitation, attraction and repulsion (Dodge 2008) can be used to transform elements previously defined using descriptors or to generate new elements" (p. 1121; tabella 1: ripetizione, scala, rotazione, specchio, retrogrado, casuale...). Quindi SSMN non è solo collocazione a mano. Ma le operazioni agiscono su traiettorie già scritte, non ricavano lo spazio dalla partitura musicale. Il paper non dice se queste operazioni sono implementate nell'editor; l'ispettore mostra solo parametri come "number of reiterations, acceleration" (p. 1122). Nel §4.1 conviene scrivere "colloca e parametrizza a mano, con alcune operazioni di trasformazione sulle traiettorie", oppure lasciare la frase com'è e aggiungere una nota.
- Da precisare 2: "renderer". Nel paper il renderer è uno solo, il loro SSMN Rendering Engine in Max/MSP. Il testo dice però che i dati OSC possono andare a "any software with OSC functionality independent of notation" (p. 1122) e a DAW e ambienti di programmazione (p. 1123). "Un renderer" generico è quindi corretto.

**Simbolo e renderer / impianto.**
- La tassonomia vuole essere generale: "This taxonomy is primarily intended as being generic and universal." (p. 1121).
- Ma il testo ammette che la percezione dipende dall'impianto: i descrittori "are assumed to be perceptually relevant although definitive perception is dependent on the interaction between the actual sound and the actual spatial configuration." (p. 1121). → §7.3 (tema D): stessa tensione fra scrittura indipendente e ascolto dipendente dall'impianto.
- Il formato condiziona il simbolo: alcuni simboli, "for practical reasons (rendering, standard formats, etc.), are represented in two dimensions" (p. 1121).
- L'impianto si sceglie al momento del rendering: "the user has the ability of hearing his results in various audio output formats and speaker set-ups" (p. 1123); "Speaker set-ups: The user determines speaker configuration, e.g. number of speakers, placement of speakers, 2D/3D." (p. 1123). Il motore codifica in B-Format e decodifica verso "5.1, binaural, stereo" (p. 1123).
- Nella conclusione: "the symbols are common to various types of outputs (score, cue sheet, sound design and video editors) and the associated rendering parameters can be freely edited in available and possibly future tools." (p. 1124). È la frase più vicina a un'idea di indipendenza dall'impianto. Però non c'è una discussione esplicita: l'indipendenza si deduce dall'architettura (simbolo, poi OSC, poi un decodificatore Ambisonics scelto dall'utente), non viene teorizzata.

**Regole e automatismi.** Nessuna regola che ricavi lo spazio dalla musica (altezze, dinamiche, forma). Ci sono solo le operazioni della tassonomia (p. 1121, vedi sopra) e le "cross-domain interactions such as synchronization and delay" che "can be used to rule relationships between different media" (p. 1121). Il verbo "rule" qui vuol dire "regolare i rapporti", non un sistema di regole compositive.

**Film e musica applicata.**
- Caso *Urwerk*: "A case study of a film score Urwerk prepared by composer Vincent Gillioz revealed the interest of combining instrumental notation with 3D spatialization effects to be integrated into 3D cinema." (p. 1123). La partitura è per "9 instruments and electronics"; alla fine "the composition along with the animated movie and accompanying audio files were rendered onto an Ambisonic speaker system" (p. 1124). → cap. 4 e §4.1: precedente diretto di spazio scritto in partitura per un film. Da citare come vicino al mio caso, ma con il dettaglio che il risultato è Ambisonics, non ADM/Atmos.
- Il cinema 3D fra gli usi futuri: "3D cinema (with a great need for encapsulating height information into surround systems)" (p. 1124).

**ADM e standard.** ADM non è mai nominato (né Atmos, né audio a oggetti). Gli standard citati sono OSC, MIDI, MusicXML e SpatDIF: le descrizioni OSC sono "also adaptable to other protocol context such as SpatDIF and MusicXML" (p. 1123); lavori futuri: "the integration within the MusicXML protocol and SpatDIF compatibility (Peters, Lossius and Schacher 2013)" (p. 1124). Il formato di registrazione nominato è il B-Format (p. 1123).

## Metodo riusabile
La tassonomia (descrittori della sala e delle sorgenti, semplici e composti, più operazioni; pp. 1121-1122) è una griglia utile per dire che cosa i metadati ADM della pipeline coprono e che cosa no. Per esempio: posizione e traiettoria sì; caratteri della sala (riverbero, forma) no, perché in ADM restano al renderer. Le operazioni della tabella 1 (rotazione, specchio, retrogrado, scala) si possono confrontare con le trasformazioni che le mie regole applicano.

## Come si collega al mio lavoro
È il riferimento principale per la via "per iscrizione" del §4.1, insieme alle partiture animate. SSMN condivide il punto di partenza della tesi: lo spazio è un parametro della composizione, non un ritocco finale (p. 1120). La differenza sta nel modo. In SSMN il compositore disegna simboli e ne regola i parametri; il simbolo è l'atto compositivo. Nella tesi le posizioni vengono da regole applicate alla partitura e sono scritte come metadati ADM; l'atto compositivo è la regola ([[MOC_filone_compositivo]], `rules-as-composition`). Il caso *Urwerk* è il punto di contatto più forte con il filone film. Per la questione dell'impianto, vedi anche [[ellberger2016]] e [[peters2012]] (SpatDIF).

## Gap / limiti (spazio che lascio io)
- Nessuna derivazione dello spazio dalla musica: niente regole che leggono altezze, dinamiche, struttura. Le operazioni lavorano solo su traiettorie già scritte.
- Nessun legame con ADM, con l'audio a oggetti o con Atmos. Il rendering è Ambisonics in un motore proprio. La tesi scrive metadati in uno standard di distribuzione (ITU-R BS.2076).
- L'indipendenza dall'impianto non è discussa: c'è solo nell'architettura e in una frase della conclusione (p. 1124).
- Nessuna valutazione percettiva né analisi: solo riscontri qualitativi di un gruppo di utenti (p. 1124). La verifica percettiva della tassonomia è annunciata ma non riportata (pp. 1121-1122).
- Nel caso film non si parla di narrazione o di rapporto con l'immagine, solo di "3D spatialization effects" e di "more coherent musical effects" (pp. 1123-1124).

## Bibliografia utile da inseguire
Titoli come nella lista dei riferimenti (p. 1125):
- Peters, Lossius and Schacher (2013). "The Spatial Sound Description Interchange Format: Principles, Specification, and Examples." Computer Music Journal 37 (1). (Già in [[peters2012]].)
- Dodge, Weibel and Lautenschutz (2008). "Towards taxonomy of movement patterns." Palgrave Macmillan Ltd. (Fonte delle operazioni "attraction and repulsion".)
- Merlier, Bertrand (2008). "Vocabulaire de l'espace en musiques électroacoustiques." Editions Delatour.
- Harley, M. (1993). "From Point to Sphere: Spatial Organization of Sound in Contemporary Music (after 1950)." Canadian University Music Review 13: 123-144.
- Smalley, Denis (2007). "Space-form and the acousmatic image." Organised Sound 12(1): 35-58. (Già in [[smalley2007]].)
- Patton, Kevin (2007). "Morphological notation for interactive electroacoustic music." Organised Sound 12(2): 123-128.
- Wyatt, Scott (2010). "Investigative Studies on Sound Diffusion/Projection at the University of Illinois: a report on an explorative collaboration."
- Malausséna, D. (2009). "Une spatialisation créative du second mouvement du quatuor 'La jeune fille et la Mort' de Franz Schubert." Tesi, École Nationale Supérieure Louis Lumière. (Spazializzazione di un'opera esistente: vicina al lavoro per regole su partiture date.)
