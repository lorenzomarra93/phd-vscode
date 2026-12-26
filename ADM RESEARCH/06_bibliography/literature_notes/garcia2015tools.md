---
title: "Tools and Applications for Interactive-Algorithmic Control of Sound Spatialization in OpenMusic"
authors: "Garcia, Jérémie; Bresson, Jean; Schumacher, Marlon"
year: 2015
venue: "inSONIC2015, Aesthetics of Spatial Audio in Sound, Music and Sound Art, Karlsruhe, 27-28 nov 2015; versione depositata su Goldsmiths Research Online (17294); senza DOI (cercato con accademico.py cerca il 26 dic 2026: OpenAlex non dà DOI), quindi non in tesi.bib"
citekey: garcia2015tools
strand: [compositivo, notazione]
tags: [spatialization-tools]
status: letto
pdf: "https://research.gold.ac.uk/17294/1/submission-140.pdf (accesso aperto; scaricato il 26 dic 2026). Letto per intero (4 pp., bibliografia compresa). Il PDF è la versione anonima inviata al convegno: il titolo stampato è 'Interactive-algorithmic control of sound spatialization' e al posto degli autori c'è 'Name of author'. Titolo completo e autori vengono dal record del deposito (via OpenAlex). Nessun numero di pagina degli atti: cito le pagine del PDF, 1-4."
related: ["[[garcia2015]]", "[[schumacher2010spatial]]", "[[bresson2011representation]]", "[[carpentier2015spat]]", "[[carpentier2014hybrid]]", "[[ellberger2015ssmn]]"]
---

# Garcia, Bresson e Schumacher 2015, controllo algoritmico e interattivo della spazializzazione in OpenMusic

*Nota dell'agente (26 dic 2026, pomeriggio). Serve al §5.4 (strumenti che portano il calcolo nello spazio; domanda §152.7 sui cursori) e al §2.6 (gli strumenti di scrittura dello spazio). Da non confondere con [[garcia2015]] (Garcia, Bresson e Carpentier 2015, 3DUI): è un altro testo dello stesso anno.*

## In una frase
Un testo breve che presenta gli strumenti per la spazializzazione in OpenMusic (OM-Spat, OMPrisma, Spat-SDIF-Player, l'app *Trajectoires*) e due esempi di patch "reattive": una traiettoria disegnata a mano su tablet entra in OpenMusic, viene trasformata da un algoritmo e torna subito all'app e al motore di resa.

## Tesi / risultato centrale
C'è un vuoto fra gli strumenti per comporre lo spazio e quelli per eseguirlo: "a real gap exists in practice between the authoring and spatialization tools used during early compositional stages, and those actually used in production, either on stage or during recording sessions." (p. 1). Il problema è doppio: "it is hard to compose music using spatial structures and movements without a structured representation of time (as in scores or in CAC environments), and equally hard to think and design spatialization without efficient audio-visual feedback." (p. 1). La risposta proposta è un sistema a strati, con OpenMusic che riceve e manda dati via OSC: "As the patch is reactive, this transformation operates immediately and automatically as soon as a trajectory is received" (p. 3). Gli esempi sono una rotazione (fig. 3) e un'interpolazione fra due traiettorie (fig. 4), pp. 3-4.

## Cosa citare (e dove nella mia tesi)
- **Il vuoto fra scrittura e resa** (p. 1, citato sopra). → §2.6 e §5.4: lo stesso vuoto che il plugin *timbro e spazio* prova a chiudere stando dentro REAPER, dove si fa il mix.
- **Tempo scritto e ascolto subito** (p. 1, citato sopra). → §5.4 e §5.5: il ciclo Preview/WRITE del pannello risponde alla seconda metà della frase (ascoltare subito); la prima metà (il tempo) la dà la timeline di REAPER.
- **Il gesto da solo non basta ai compositori.** "Other approaches focus on gestural controllers to manipulate complex sets of parameters with rich and expressive possibilities [7, 8] but they are generally limited to performance application and composers can rarely take advantage of such devices or interactions." (p. 1). → §2.6: un argomento per tenere insieme regola e mano.
- **Che cosa controlla un oggetto di scena.** La spat-matrix è "an array of parameters specifying the position, orientation, aperture, reverberation of an arbitrary number of sound sources." (p. 2). → §5.4 (§152.7): i nomi dei parametri sono quelli tecnici di Spat (posizione, orientamento, apertura, riverbero), non nomi percettivi.
- **La sintesi spaziale.** OMPrisma dà parametri spaziali a ogni parte di una sintesi, "an approach referred to as “spatial sound synthesis” [2]" (p. 2). → §5.4 (un suono e le sue parti): rimanda a [[schumacher2010spatial]].
- **Il tempo dei punti.** Se i punti 3D non hanno un tempo scritto, "their time-stamp is interpolated from surrounding points’ timing at rendering" (p. 2). → §5.4: una scelta tecnica simile a quella del pannello, che scrive automazioni continue a partire da valori calcolati nel tempo.
- **Il vantaggio della CAC.** "This is also where computer-aided composition systems can make the difference as compared to other authoring tools anchored in real-time DSP frameworks." (p. 2). → §2.6: la gestione del tempo come punto di forza degli ambienti di composizione assistita.

## Metodo riusabile
La catena "disegno a mano → trasformazione algoritmica → ritorno immediato a chi ascolta" (pp. 3-4). Per *timbro e spazio* è un modello per un uso misto: la versione a mano (A dello studio d'ascolto, §148 del log) potrebbe entrare nel calcolo come base, e la regola aggiungere lo scarto. Le curve generate "can be assigned to different sources and “played”" (p. 3), cioè mandate insieme come messaggi OSC al motore di resa.

## Come si collega al mio lavoro
Per il §5.4 il testo è un termine di confronto chiaro. In OpenMusic la traiettoria nasce dalla mano o da un algoritmo scelto dal compositore; la trasformazione è geometrica (rotazione, interpolazione). Nel plugin *timbro e spazio* il movimento nasce dai descrittori del suono e dai rapporti fra suoni. Sulla domanda del §152.7 il testo aiuta poco ma in modo preciso: anche qui le operazioni si chiamano con nomi geometrici (rotazione, interpolazione, posizione, orientamento) e non con nomi di effetti sentiti. Questo appoggia, senza deciderla, l'idea di chiamare i cursori della mappa polare *Rotation / Distance / Height*: sono nomi di operazioni, come in OpenMusic. Il controllo per nomi percettivi resta quello di Spat ([[carpentier2014hybrid]], [[carpentier2015spat]]). Per il §2.6 il testo sta accanto a [[garcia2015]] (la voce dei compositori), [[bresson2011representation]] (lo scambio dei dati spaziali) e [[ellberger2015ssmn]] (SSMN, rif. [5], citato a p. 1).

## Gap / limiti (spazio che lascio io)
- Testo di presentazione: nessuna valutazione, nessun compositore intervistato, nessun brano.
- Le trasformazioni sono geometriche; il suono non entra nel calcolo della traiettoria (salvo OMPrisma, dove lo spazio segue i parametri di sintesi, p. 2).
- Lo scenario d'uso è immaginato ("We will consider a work session where a composer uses OpenMusic", p. 3), non osservato.
- Versione anonima del convegno: il titolo stampato è più corto di quello del deposito e non ci sono numeri di pagina degli atti.

## Bibliografia utile da inseguire
- Bresson 2014, "Reactive Visual Programs for Computer-Aided Music Composition" (IEEE VL/HCC, Melbourne), rif. [15]: le patch reattive.
- Favory, Garcia e Bresson 2015, "Trajectoires : une application mobile pour le contrôle et l'écriture de la spatialisation sonore" (IHM, Tolosa), rif. [17].
- Bascou 2010, "Adaptive Spatialization and Scripting Capabilities in the Spatial Trajectory Editor Holo-Edit" (SMC, Barcellona), rif. [9].
- Peters et al. 2009, "A Stratified Approach for Sound Spatialization" (SMC, Porto), rif. [11].
- Carpentier 2015, "ToscA: an OSC communication plugin for object-oriented spatialization authoring" (ICMC, Denton), rif. [6]: il ponte fra DAW e Spat.

## Note dell'agente (26 dic 2026, pomeriggio)
Letto per intero il PDF depositato a Goldsmiths (4 pp., testo estratto con pdftotext). Tutte le citazioni sono state controllate sul testo estratto. Il PDF è anonimo: titolo e autori della nota vengono dal record del deposito, non dal PDF. Nessun DOI trovato (`accademico.py cerca`), quindi il testo non entra in `tesi.bib`. File nuovo con nome diverso per non toccare [[garcia2015]].
