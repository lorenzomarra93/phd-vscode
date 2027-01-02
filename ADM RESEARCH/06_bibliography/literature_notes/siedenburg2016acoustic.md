---
title: "Acoustic and Categorical Dissimilarity of Musical Timbre: Evidence from Asymmetries Between Acoustic and Chimeric Sounds"
authors: "Siedenburg, Kai; Jones-Mollerup, Kiray; McAdams, Stephen"
year: 2016
venue: "Frontiers in Psychology 6: 1977 (Original Research), pubblicato il 5 gennaio 2016; doi:10.3389/fpsyg.2015.01977. McGill University (CIRMMT) e University of Oldenburg."
citekey: siedenburg2016acoustic
strand: [percettivo]
tags: [spectral-descriptors, perceptual-eval]
status: letto
pdf: "https://www.frontiersin.org/articles/10.3389/fpsyg.2015.01977/pdf (Frontiers, versione editoriale, CC BY); scaricato il 2 gen 2027. 17 pagine. Le pagine citate sono quelle del PDF, che coincidono con i numeri stampati in fondo a ogni pagina; l'articolo ha solo il numero 1977. Testo estratto con pdftotext. Letto per intero, bibliografia compresa; figure e tabelle solo dove il testo le commenta. Esempi sonori nel materiale supplementare (p. 15), non ascoltati."
related: ["[[siedenburg2017four]]", "[[peeters2011]]", "[[elliott2013acoustic]]", "[[wessel1979]]", "[[tardieu2012]]", "[[MOC_percettivo]]"]
---

# Siedenburg, Jones-Mollerup e McAdams 2016: la dissomiglianza di timbro è acustica e di categoria

*Nota dell'agente (2 gen 2027, giro del mattino). Per §5.2, §5.3, §5.8 e §5.9. Voce `da-leggere` del cap. 5 in `tesi.bib`.*

**Metadati.** Autori, titolo, rivista, volume, anno e DOI corrispondono a `tesi.bib`. Due precisazioni. Il campo `pages` ha la forma `1977--1977`: è il numero dell'articolo, basta `1977`; il PDF ha 17 pagine. Il volume 6 è quello del 2015 (lo dice anche il DOI), ma l'articolo esce il 5 gennaio 2016 e la citazione proposta dalla rivista dice 2016: l'anno di `tesi.bib` va bene. Nel PDF il terzo autore firma "Stephen McAdams".

## In una frase
Tre esperimenti con musicisti in cuffia mostrano che il giudizio di dissomiglianza fra timbri dipende sia dall'acustica sia dalla categoria della sorgente (famiglia, modo di eccitazione); un modello con descrittori acustici e categorie insieme spiega i giudizi meglio di ciascuno da solo.

## Tesi / risultato centrale
Il metodo classico (MDS sui giudizi di dissomiglianza, poi descrittori per interpretare le dimensioni) dà per scontate due cose: che i giudizi siano simmetrici e che dipendano solo dall'acustica (p. 2). Gli autori mostrano casi in cui le due cose non valgono.
- Esperimento 1 (15 musicisti): 14 note registrate di strumenti (Mi bemolle 4, 311 Hz, 500 ms) e 70 "chimere". Ogni chimera prende la struttura fine di un suono e l'inviluppo spettro-temporale di un altro, con un banco di filtri gammatone a 24 bande. Le chimere meno familiari sono anche le meno identificabili (r = −0,88; p. 5).
- Esperimenti 2A e 2B (24 musicisti ciascuno): dissomiglianza a coppie su tre insiemi: registrazioni, chimere, insieme misto (pp. 6-7). Nelle registrazioni i gruppi seguono in parte le famiglie di strumenti e in parte la brillantezza (p. 10). Solo le coppie miste (registrazione e chimera) danno giudizi asimmetrici: la chimera seguita dalla registrazione sembra più diversa dell'ordine inverso (pp. 8-10). Nelle stesse coppie l'accordo fra ascoltatori scende da 0,6-0,8 a circa 0,3 (p. 10).
- Modello (pp. 11-14): 34 descrittori della Timbre Toolbox, regressione PLS. I soli descrittori spiegano il 79% della varianza per le registrazioni e si trasferiscono abbastanza bene ad altri insiemi (tabella 3, p. 12). Aggiungere quattro variabili di categoria (famiglia, due tipi di eccitazione, risonatore) porta il modello a R² = 0,88 (abstract, p. 1), circa 10 punti in più (p. 12). Le sole categorie spiegano già il 70% (p. 13). Due casi mostrano il punto: marimba e vibrafono sembrano più simili di quanto dica l'acustica; arpa e tromba più diverse (p. 12).

## Cosa citare (e dove nella mia tesi)
Citazioni copiate dal testo estratto e ricontrollate con una ricerca esatta; pagine del PDF.
- "Its basic idea is to yield a spatial configuration of the rated stimuli, the timbre space, in which spatial distance corresponds to rated dissimilarity." (p. 2) → §5.1 e §5.3: la definizione operativa dello spazio del timbro, in una riga. È l'ipotesi che la regola del §5.3 prende in prestito.
- "First, dissimilarity ratings are symmetric (none of the mentioned studies tested this empirically)." (p. 2) → §5.1 e §5.9: una distanza geometrica è simmetrica per definizione; il giudizio può non esserlo. Argomento per dire che la geometria è una scelta.
- "Because the marimba and the vibraphone are both percussion instruments, they were rated as more similar than would be predicted given their acoustic differences." (p. 12) → §5.8: un esempio pronto di dove l'analisi sbaglia. Una distanza calcolata solo dai descrittori può separare nello spazio due suoni che chi ascolta sente come parenti.
- "This indicates that in this type of comparison, raters lost a common frame of reference." (p. 10) → §5.7 e §5.9: quando si confrontano suoni di origine molto diversa (strumento e suono elettronico), gli ascoltatori non concordano più. Utile per leggere i disaccordi nell'ascolto con i colleghi.
- "The listening brain represents, simultaneously, “the sound” and “the idea” of a musical instrument." (p. 15) → §5.1 e §5.2: frase di chiusura per dire che il timbro ha due facce.

## Metodo riusabile
- Distanza fra due suoni come differenza assoluta dei descrittori, coppia per coppia, poi regressione sui giudizi (p. 11). È vicino a quello che fa lo strumento del §5.4. Il testo suggerisce di controllare quanto pesa ogni descrittore e di aggiungere, dove serve, una variabile di categoria (stessa famiglia sì o no).
- Regressione PLS per descrittori molto correlati fra loro, con validazione incrociata e intervalli bootstrap sui coefficienti (pp. 11-12). In questi dati le mediane dei descrittori spettrali contano quasi tutte, gli scarti interquartili quasi mai (p. 13).
- Presentare ogni coppia nei due ordini (AB e BA) per vedere se il giudizio è simmetrico (pp. 7-8). Se il §5.7 chiede ai colleghi giudizi di somiglianza, conviene fare lo stesso.
- Le chimere (struttura fine di un suono, inviluppo di un altro, p. 4) come materiale di prova per separare acustica e categoria.

## Come si collega al mio lavoro
La regola del §5.3 usa la distanza di timbro come distanza nello spazio. Questo testo dice che la distanza "sentita" ha due parti: una acustica, che i descrittori colgono bene (circa 80%), e una di categoria, che i descrittori non vedono del tutto. Per gli strumenti acustici le due parti vanno quasi sempre insieme (p. 11). Con suoni elettronici o trasformati, tipici della musica applicata, si separano. Per Lorenzo è un argomento forte per il §5.8: dove la regola e l'ascolto non vanno d'accordo, la causa può essere la categoria, non la sala. Nell'insieme misto l'accordo fra ascoltatori crolla; lo stesso può succedere nell'ascolto con i colleghi del §5.7, quando si mescolano strumenti e suoni sintetici.

Per il §5.2 il testo rafforza l'idea di lavorare sui rapporti e non sui singoli suoni. Ma mostra anche un limite: il rapporto fra due suoni non è sempre simmetrico. Una regola "accordo o contraddizione" (§5.3) potrebbe dipendere dall'ordine in cui i suoni entrano (mia lettura, non del testo). Va con [[siedenburg2017four]] (stessa distinzione fra qualità e identità, in forma teorica), [[peeters2011]] (Timbre Toolbox), [[elliott2013acoustic]] e [[wessel1979]] in [[MOC_percettivo]].

## Gap / limiti (spazio che lascio io)
- Nessuno spazio fisico: cuffie, cabina silente, solo il canale sinistro dei campioni (pp. 4-5). Nessuna sala, nessuna posizione, nessuna spazializzazione.
- Note singole di 500 ms, tutte alla stessa altezza (311 Hz) e a mezzoforte (p. 4). Niente suoni simultanei, niente fusione, niente musica nel tempo.
- Solo musicisti (pp. 4, 6). Gli autori non chiedono di giudicare solo l'acustica: resta aperto se l'effetto della categoria si possa ridurre con le istruzioni (p. 14).
- Le categorie sono binarie e messe a posteriori (p. 12). Per le chimere non esistono, quindi nell'insieme misto il modello le codifica in modo grossolano (p. 13).
- Il testo misura la percezione della distanza di timbro. Non la usa per scrivere. La tesi fa il passo che qui manca: ricavare lo spazio dai rapporti di timbro, nella scrittura, e poi verificarlo in sale diverse.

## Bibliografia utile da inseguire
- Lakatos 2000, "A common perceptual space for harmonic and percussive timbres", *Perception & Psychophysics* 62: 1426-1439 (`lakatos2000common`, in `tesi.bib`).
- Giordano e McAdams 2010, "Sound source mechanics and musical timbre perception: evidence from previous studies", *Music Perception* 28: 155-168 (`giordano2010sound`, in `tesi.bib`).
- Lemaitre, Houix, Misdariis e Susini 2010, "Listener expertise and sound identification influence the categorization of environmental sounds", *Journal of Experimental Psychology: Applied* 16: 16-32 (il PDF abbrevia "J. Exp. Psychol."; non in `tesi.bib`). Somiglianza acustica, causale e semantica.
- Melara, Marks e Lesko 1992, "Optional processes in similarity judgments", *Perception & Psychophysics* 51: 123-133 (non in `tesi.bib`; c'è solo `melara1990interaction`).
- Tversky 1977, "Features of similarity", *Psychological Review* 84: 327-352 (non in `tesi.bib`): la critica classica alla somiglianza come distanza.
- Caclin, Giard, Smith e McAdams 2007, "Interactive processing of timbre dimensions: a Garner interference study", *Brain Research* 1138: 159-170.

## Note dell'agente (2 gen 2027)
Letto per intero (17 pagine). Otto stringhe cercate con una ricerca esatta sul testo estratto, pagina per pagina, con a capo e virgolette normalizzati: tutte trovate alla pagina indicata. Le cinque citazioni della nota sono fra queste. I numeri (partecipanti, r, R², accordo fra ascoltatori) sono parafrasati dalle pp. 1, 4-14. Le letture sull'ordine d'ingresso dei suoni nella regola del §5.3 e sulla categoria come causa dei disaccordi del §5.8 sono mie.
