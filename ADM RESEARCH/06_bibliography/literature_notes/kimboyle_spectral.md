---
title: "Spectral Spatialization - An Overview"
authors: "Kim-Boyle, David"
year: 2008
venue: "Proceedings of the International Computer Music Conference (ICMC 2008), Belfast; atti su CD-ROM, 7 pagine senza numeri stampati"
citekey: kimboyle_spectral
strand: [compositivo]
tags: [spatialization-tools, spectral-descriptors, phantom-imaging]
status: letto
pdf: "09_internship/Greenwich University/bibliography/Spectral_Spatialization_An_Overview.pdf (già nel repository; metadati del PDF: 'ICMC 2008 - CDROM Proceedings'). Letto per intero il 17 dic 2026, bibliografia compresa. Il PDF non ha numeri di pagina stampati: cito le pagine del PDF (1-7)."
related: ["[[normandeau2009_annotazioni]]", "[[timbre_spatialisation]]", "[[rossetti2020]]", "[[topper2002]]", "[[kendall2008]]", "[[einbond2010]]", "[[einbond2017]]", "[[catena2024]]", "[[MOC_filone_compositivo]]"]
---

# Kim-Boyle 2008, la spazializzazione spettrale

*Nota dell'agente (17 dic 2026, pomeriggio). Serve al §2.3 e alla practice review (§2.4), poi al §4.1 e al §5.1 come precedente. Attenzione: il titolo promette una rassegna, ma il testo descrive quasi solo le tecniche dell'autore. Nella maggior parte dei casi la posizione dei bin non viene dal timbro: viene da una simulazione (particelle, stormi, rumore). Il legame fra timbro e spazio compare in tre punti brevi, mai come sistema. Esiste già una nota più vecchia e più libera: `09_internship/Greenwich University/note_lettura_KimBoyle_Normandeau.md` (27 lug 2026).*

## Riferimento completo
Kim-Boyle, D. (2008). Spectral Spatialization - An Overview. In *Proceedings of the International Computer Music Conference (ICMC 2008)*, Belfast. L'autore firma per il Department of Music, University of Maryland, Baltimore County (p. 1). Articolo breve: sette pagine con molte figure (12), quattro sezioni, 16 voci di bibliografia.

**Discrepanze con i metadati.**
- In `tesi.bib` il titolo è `Spectral spatialization --- an overview`, con un trattino lungo. Il PDF ha "SPECTRAL SPATIALIZATION - AN OVERVIEW" (p. 1) con un trattino semplice. Altri testi lo citano come "Spectral Spatialization: An Overview". Nel paper ICST la voce `kimboyle2008` porta "(titolo da verificare)": il titolo è giusto, si può togliere la riserva. La chiave nel paper (`kimboyle2008`) non coincide con quella di `tesi.bib` (`kimboyle_spectral`).
- Mancano le pagine nel volume degli atti. Il PDF non le stampa e non sono riuscito a trovarle (quod.lib.umich.edu ha rifiutato l'accesso). Anche "Belfast" non compare nel PDF; lo dà la voce di `tesi.bib` ed è la sede di ICMC 2008. OpenAlex data la voce al 2009: l'anno giusto resta 2008.
- Nella mappa del cap. 1 si legge "Kim-Boyle 2006 e 2008 (`kimboyle_spectral`, citata)". La chiave indica solo il testo del 2008; Kim-Boyle 2006 è un altro lavoro e non ha voce in `tesi.bib`.
- Il campo `perche` dice "primo precedente diretto delle regole timbro→posizione". È troppo forte: vedi sotto.
- Un errore interno al testo: l'oggetto `vbap` di Pulkki è citato come [4] (p. 3), che in bibliografia è Bregman 1990. Il rinvio giusto è [11].

## In una frase
Kim-Boyle descrive quattro modi di dare una posizione a ciascun bin di una FFT in tempo reale (ritardi spettrali, sistemi di particelle, stormi di boids, distribuzione casuale) e conclude che l'orecchio non segue il controllo fine: un rumore che sparpaglia i bin suona quasi come uno stormo.

## Tesi / risultato centrale
- **Il campo è poco esplorato.** Nel 2008 l'uso dell'elaborazione in frequenza per spazializzare è "comparably limited" (p. 1). Lo scopo dichiarato è timbrico: "spectral spatialization enables new timbral identities and morphologies to be explored." (p. 1). Tutto è fatto in Max/MSP e Jitter per il concerto dal vivo (p. 1).
- **Ritardi spettrali.** Ritardare alcuni bin su un canale sposta solo quelle frequenze (sotto circa 860 Hz nell'esempio, p. 1). L'effetto si basa sulla precedenza. L'autore nota che i suoni brevi e impulsivi si spazializzano peggio dei suoni continui (p. 2).
- **Particelle e boids.** Le coordinate di particelle (oggetti `jit.p.*`) o di uno stormo (oggetto `boids` di Eric Singer) diventano posizioni dei bin. Il panning è a seno su quattro canali, con prove anche in VBAP (p. 3). La coordinata z dà al più "a crude impression of depth" (p. 3).
- **Un "squish" che stringe lo spettro.** Con un fattore alto tutti i bin vanno in un punto e il suono torna una sorgente sola; cambiando il fattore lo spettro si apre nel piano (p. 5).
- **Il limite percettivo.** Oltre 256 bin non serve andare: le traiettorie si fondono in "complex spatial gestalts" (p. 5). Prove d'ascolto dell'autore dicono che più il controllo è fine, più l'orecchio ricompone i bin (pp. 5-6).
- **Il metodo casuale.** Un segnale di rumore assegna la posizione dei bin; pochi controlli globali (zona, spin, soglia). I bin sotto una soglia di ampiezza vanno a tutte le uscite (p. 5). All'orecchio il rumore vale quanto lo stormo (p. 6).

## Cosa citare (e dove nella mia tesi)
- Lo scopo timbrico: "spectral spatialization enables new timbral identities and morphologies to be explored." (p. 1) → §2.3: lo spazio non sposta un suono intero, cambia la sua identità. È la frase che altri testi riprendono.
- Il timbro che decide il ritardo: "it is possible to establish correlations between the strength of various harmonic components and the corresponding delay times for the FFT bins." (p. 2) → §2.3 e §4.1: primo dei tre punti in cui il suono decide lo spazio.
- Il timbro che decide la velocità: "Sounds with a high noise content might be mapped to low speeds and sounds with a more oscillatory content might cause the boids to move more quickly." (p. 5) → §2.3, §5.1: è un descrittore che pilota il moto. Ma "might": è una possibilità, non un sistema provato.
- L'opera: in *whisps* (2006) "bass clarinet multiphonics are analyzed with the strength of the harmonic components used to modify the spatial trajectories of the computer processed sounds." (p. 5) → §2.4 (practice review): l'unico caso compositivo descritto. Non dice quale regola lega forza delle armoniche e traiettoria.
- Il limite dell'orecchio: "there is little need to use FFT sizes much greater than 256 bins as the various individual trajectories cannot be discretely perceived but instead tend to coalesce into complex spatial gestalts." (p. 5) → §5.1 e §5.3: lavorare sul singolo bin supera ciò che si sente. Argomento per lavorare su suoni interi e sui loro rapporti.
- La stessa idea, dalle prove d'ascolto: "the tendency of the ear to coalesce spectral components into spatial images widely dispersed is greatly increased." (pp. 5-6) e "Perceptually, the use of a noise control source is virtually indistinguishable from the use of boids." (p. 6) → §5.1 e §2.3: la struttura fine della regola spaziale non arriva all'ascolto. Utile anche come cautela per la tesi.
- Il ritorno all'unità: "With a high squish factor, all the bins of the FFT can be spatially distributed to one point source - or in other words, the sound will simply appear to come from one location." (p. 5) → §5.3 (uno o molti): un comando solo fa passare da una sorgente a uno spettro sparso.
- La soglia: "the spatial mappings of bins is only implied if the magnitude of a bin exceeds a defined threshold. If the magnitude is less than the threshold it is mapped evenly to all outputs." (p. 5) → §5.1, come dettaglio tecnico: solo i bin forti ricevono una posizione.
- Il transitorio: "the spatialization of sharp, transient sounds not able to be perceived as clearly as the spatialization of sounds of a more continous, complex nature." (p. 2; "continous" è nel testo) → §5.3, con cautela: vale per i ritardi spettrali, non per il panning d'ampiezza (vedi sotto).

## Metodo riusabile
- **Soglia d'ampiezza per decidere chi si sposta** (p. 5): i componenti deboli restano diffusi, i forti ricevono un luogo. Si può provare come regola nella parte pratica (per esempio un suono di fondo diffuso e un primo piano localizzato).
- **Il fattore di compressione ("squish")** (p. 5) come parametro unico fra suono compatto e suono sparso.
- **Pochi controlli percepibili invece di molti parametri** (p. 6). È un principio di progetto per le interfacce di regole: ogni controllo deve sentirsi.

## Come si collega al mio lavoro
- **§2.3 e §2.4.** Con [[normandeau2009_annotazioni]] e [[timbre_spatialisation]] forma la famiglia "lo spettro distribuito negli altoparlanti". Normandeau lavora per bande fisse e a mano; Kim-Boyle per bin, in tempo reale, con simulazioni. [[rossetti2020]] e [[catena2024]] sono gli eredi più vicini. [[topper2002]] fa lo stesso con poche armoniche fisse e trova lo stesso effetto di fusione.
- **§4.1.** Fra i precedenti che "ricavano lo spazio dal suono", Kim-Boyle va messo con prudenza. Nella maggior parte dei casi lo spazio viene da un modello esterno al suono (stormi, particelle, rumore), e il suono subisce la spazializzazione. Il suono decide solo in tre punti: i ritardi (p. 2), la velocità degli stormi (p. 5), *whisps* (p. 5).
- **§5.1 e §5.3.** L'argomento più utile per la tesi è percettivo: sotto la scala del suono intero la struttura spaziale non si sente (pp. 5-6). Questo aiuta a giustificare la scelta di lavorare sui rapporti fra suoni distinti. Si lega a [[kendall2008]] (Kim-Boyle lo cita come Kendall 2007, p. 5; vedi la bibliografia in fondo) e a Bregman 1990.
- **[[einbond2010]].** Due anni dopo Einbond e Schwarz fanno il passo che qui manca: il descrittore decide direttamente la posizione di ogni grano.

## Discrepanze fra la tesi e il testo
- **Paper ICST, §2:** "Kim-Boyle fa lo stesso per singoli bin della trasformata di Fourier, e nota che l'orecchio ricompone i bin in un'unica figura". Due precisazioni. (1) "Lo stesso" di Normandeau solo in parte: Kim-Boyle non manda bande fisse ad altoparlanti fissi, muove i bin con simulazioni. (2) Non "un'unica figura": il testo dice "complex spatial gestalts" (p. 5) e "spatial images widely dispersed" (pp. 5-6). La verifica dell'11 dic in `salute_della_tesi.md` lo aveva già segnalato.
- **Bozza §2.3 (5 dic):** "Kim-Boyle (2008) passa in rassegna le tecniche di spazializzazione spettrale". **Bozza §2.4 (14 dic):** "raccoglie le tecniche di questa famiglia". Il testo presenta soprattutto le tecniche dell'autore. Degli altri cita solo Torchia e Lippe 2003 (p. 3), Davis e Rebelo 2005 sui boids (p. 3), e opere di Barreiro e Lippe nella bibliografia. Meglio: "descrive le proprie tecniche di spazializzazione spettrale".
- **`tesi.bib`, campo `perche`, e scheda del cap. 2 (riga 120: "Prior art timbro→spazio"):** "primo precedente diretto delle regole timbro→posizione" è troppo. Il legame timbro → spazio c'è in tre passi brevi, e uno è al condizionale ("might", p. 5). Nessuna regola è scritta in modo esplicito. Più giusto: precedente della spazializzazione *del* timbro, e solo in parte della spazializzazione *dal* timbro.
- **Mappa del cap. 4:** "Le regole del filone leggono: lo spettro del suono (Kim-Boyle, Normandeau)". Per Kim-Boyle lo spettro è ciò che viene spostato più che ciò che decide la posizione.
- **Nota di Greenwich (27 lug):** corretta nel complesso. La frase sulla velocità dei boids e il caso di *whisps* sono due passi distinti (p. 5): il secondo è un'opera, non solo un esperimento.

## Gap / limiti (spazio che lascio io)
- Nessuna regola esplicita fra descrittore e posizione. Il compositore guida le simulazioni a mano (mouse, inviluppi, traiettorie circolari, p. 4).
- Tutto lavora dentro un suono solo. Nessun rapporto fra suoni distinti decide lo spazio.
- Prove d'ascolto solo dell'autore, senza metodo descritto (p. 5).
- Uscita legata alla disposizione: quattro canali con panning a seno, VBAP accennato (p. 3). Niente oggetti né metadati.
- L'osservazione sui transitori (p. 2) vale per i ritardi spettrali e la precedenza, non per il panning d'ampiezza. Non va usata contro l'idea che i transitori si localizzino bene.
- Una piccola incoerenza a p. 5: un "squish" alto concentra lo spettro in un punto, ma subito dopo "As the squish factor is increased the spectrum can be dislocated". Il senso del parametro resta ambiguo.

## Bibliografia utile da inseguire
Torchia, R. H. e Lippe, C. 2003, "Techniques for Multi-Channel Real-Time Spatial Distribution Using Frequency-Domain Processing", ICMC Singapore, pp. 41-44; Kendall, G. 2007, "The Artistic Play of Spectral Organization: Spatial Attributes, Scene Analysis and Auditory Spatial Schemata", ICMC Copenhagen, pp. 63-68, così nella bibliografia di Kim-Boyle (p. 6). La nota [[kendall2008]] ha quasi lo stesso titolo ma "Spatial Organization" e anno 2008: probabilmente lo stesso testo in un'altra sede, oppure un errore di Kim-Boyle. Da controllare; Davis, T. e Rebelo, P. 2005, "Hearing Emergence", ICMC Barcelona, pp. 463-466; Wallach, Newman e Rosenzweig 1949, sulla precedenza, *American Journal of Psychology* 62(3); Bregman 1990.
