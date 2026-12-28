---
title: "Making Machine Learning Musical: Reflections on a Year of Teaching FluCoMa"
authors: "Moore, Ted; Bradbury, James; Tremblay, Pierre Alexandre; Green, Owen"
year: 2025
venue: "Journal SEAMUS 32(1-2), pp. 24-38. Il fascicolo porta la data \"Spring/Fall 2021\", ma il file è caricato nel gennaio 2025 e il testo cita lavori del 2022; OpenAlex dà 2025 e solo tre autori (Bradbury, Green, Moore). Senza DOI (accademico.py cerca, 28 dic 2026: OpenAlex non dà DOI), quindi non in tesi.bib"
citekey: moore2025making
strand: [compositivo]
tags: [spectral-descriptors, spatialization-tools]
status: letto
pdf: "https://seamusonline.org/wp-content/uploads/2025/01/Journal_SEAMUS_vol_32_rev_1.pdf (fascicolo intero, 42 pp.; scaricato il 28 dic 2026). L'articolo è alle pp. 24-38 del fascicolo (pp. 27-41 del PDF: pagina stampata = pagina del PDF meno 3). Letto per intero, con la bibliografia."
related: ["[[tremblay2021]]"]
---

# Moore, Bradbury, Tremblay e Green, insegnare FluCoMa ai musicisti

*Nota dell'agente (28 dic 2026, pomeriggio). Serve al §2.6 (strumenti e dati: Max, FluCoMa), di lato al §5.4 (i descrittori che guidano lo spazio). Il tag `spatialization-tools` è largo: FluCoMa non spazializza, ma è uno degli strumenti del §2.6.*

## In una frase
Quattro membri del progetto FluCoMa raccontano come hanno insegnato il toolkit in più di trenta workshop: risorse a livelli, esempi che suonano, una lezione tipo con la rete neurale MLPRegressor, e gli ostacoli più comuni per chi impara.

## Tesi / risultato centrale
Per gli autori non basta dare gli strumenti: "The extent of the FluCoMa ecosystem stems from our belief that “providing the tools” is not enough to achieve FluCoMa’s mission" (p. 24). I materiali sono stati rifatti con i compositori commissionati e poi "used in over thirty workshops around the world" (p. 25). La lezione tipo insegna a controllare un sintetizzatore a dieci parametri da uno spazio di due, con pochi dati scelti dall'artista: "Using small, personalized, artist-created DataSets" (p. 29), sulla linea di Fiebrink, "“small data is beautiful data.”" (p. 28). Il resto del saggio elenca dove gli allievi inciampano: i buffer che tengono dati e non audio, la frequenza dei descrittori, gli oggetti che conservano uno stato, le scale, la distanza. Non c'è una valutazione: è un resoconto di chi insegna.

## Cosa citare (e dove nella mia tesi)
- **La frequenza dei descrittori.** Con un hop di 512 campioni a 44,1 kHz, "the features buffer that the analyses get written into will have a sample rate of 86.1328125 frames per second (44100 / 512)" (p. 31). Max e SuperCollider scrivono questa frequenza nel buffer, Pure Data no: "(Pure Data arrays don’t hold metadata)" (p. 31). → §2.6: i descrittori arrivano a una frequenza propria, diversa da quella delle automazioni e dei messaggi ADM-OSC. Il motore deve dire come passa dall'una all'altra.
- **Le impostazioni dell'analisi sono una scelta estetica.** "adjusting STFT settings (windowSize, hopSize, and fftSize) has an important aesthetic impact on the results" (p. 32). → §2.6 e §5.4: le impostazioni dell'analisi fanno parte della regola e vanno scritte nel registro, non lasciate ai valori di fabbrica.
- **La scala decide la distanza.** "(most of the FluCoMa tools use Euclidean Distance)" (p. 35); una scala sbagliata "may overly weight the importance of dimensions that have larger ranges" (p. 35); e i diversi scaler danno "different sonic results (and that those sonic results are not always predictable)" (p. 35). Per altezza e centroide FluCoMa offre l'unità in hertz o in note MIDI (p. 36). → §5.4: quando un descrittore diventa una posizione, normalizzare in un modo o nell'altro cambia lo spazio che si sente. Va dichiarato come parte della regola.
- **Ciò che sente la macchina non è ciò che sente l'orecchio.** "What perceptually might seem obvious to a human listener can be very challenging for a machine to discern." (p. 33). Nella prova del canto, gli allievi cantano solo le parti intonate, mentre "The machine listens to all of it (and reports back on all of it)." (p. 34). → §5.4 e §5.7: è la ragione per cui la tesi confronta i descrittori con l'ascolto.
- **L'orecchio dell'artista contro la verifica.** "as artists, we’re interested in artistically compelling experiences, so regardless of what the algorithm is or isn’t doing, if the user thinks it sounds good, we encourage them to keep it." (p. 36). Subito dopo consigliano comunque di verificare, perché "Validation can reveal our assumptions and/or misunderstandings about how things work" (p. 37). → §2.5 e §2.6: la tesi tiene insieme le due cose, ma con un ordine: regola scritta prima, ascolto dopo.
- **Un'eredità da Python.** Gli oggetti che conservano uno stato (Normalize dopo fit, la rete addestrata) seguono un modello preciso: "This interface design is based on many of the data processing objects in the Python sci-kit learn package." (p. 32). → §2.6: un ponte con il motore in Python. Lo stesso modo di lavorare (fit, poi transform) vale nei due ambienti.

## Metodo riusabile
- La lezione MLPRegressor (pp. 28-29): due dimensioni di controllo, dieci parametri, pochi punti scelti a mano, addestramento, ascolto. Si può adattare per provare dal vivo una mappa timbro-spazio, con le coordinate dell'oggetto al posto dei parametri del sintetizzatore.
- Il confronto dei vicini più prossimi con quattro scale (nessuna, Normalize, Standardize, RobustScale) sullo stesso punto, ascoltando il risultato (p. 35): una prova semplice da fare prima di fissare una regola del cap. 5.
- Il KMeans "seminato" a mano, "a “human in the loop” approach" (p. 36).

## Come si collega al mio lavoro
La bozza del §2.6 (`TESI /bozze/2026-12-07_cap2_§2.6.md`) usa FluCoMa a Zurigo dentro Max per due cose: controllare i descrittori del motore in Python e provare dal vivo le regole timbro-spazio. Citava [[tremblay2021]] solo dall'abstract. Questo saggio dà dettagli concreti per quella frase: la frequenza dei descrittori (p. 31), le impostazioni dell'analisi come scelta estetica (p. 32), il peso delle scale sulla distanza (p. 35). Sono tre punti che il registro delle decisioni del cap. 5 deve fissare. Il saggio aiuta anche il §2.5: la tensione fra "se suona, tienilo" e la verifica (pp. 36-37) è la stessa che la tesi risolve con le regole scritte prima e l'ascolto alla cieca.

## Gap / limiti (spazio che lascio io)
- Nessuna parola sullo spazio, sulla spazializzazione o sui formati multicanale: il controllo va a sintetizzatori, plug-in, tabelle d'onda.
- Nessuna valutazione dei workshop: niente numeri, niente questionari, solo osservazioni degli insegnanti.
- Gli esempi di mappa partono dal gesto (controller, TouchOSC, camera, p. 29), non dal suono stesso: la mappa "descrittore → posizione" resta da fare.
- Anno e autori incerti nelle fonti: il fascicolo dice 2021, OpenAlex 2025 e tre autori invece di quattro. Prima di citarlo, Lorenzo deve scegliere una data (meglio "vol. 32, 2021, pubblicato nel 2025").

## Bibliografia utile da inseguire
- Tremblay, Roma e Green 2022, *Enabling programmatic data mining as musicking*, Computer Music Journal 45(2) (già in `tesi.bib` come `tremblay2021enabling`, nota `tremblay2021.md`).
- Green, Tremblay e Roma 2019, *Interdisciplinary research as musical experimentation*, EMS 2019, Zenodo: i principi "Techno-Fluency" e "Divergence" (p. 25).
- Green et al. 2022, *Architecture about dancing*, PPIG 2022: il quadro comune ai tre ambienti.
- Snape e Born 2022, *Max, Music Software, and the Mutual Mediation of Aesthetics and Digital Technologies*: la cultura del copia-incolla (p. 25); utile anche per il §2.6.
- Fiebrink e Cook 2010, *The Wekinator*, ISMIR 2010.

## Note dell'agente (28 dic 2026, pomeriggio)
Letta per intero dal PDF del fascicolo (testo estratto con pdftotext), dall'introduzione alla bibliografia. Tutte le citazioni sono state controllate sul testo estratto, con la pagina. Il digest del 28 dic diceva che il fascicolo era del 2021 e non conteneva l'articolo: il fascicolo è proprio quello (vol. 32, nn. 1-2, sommario a p. 1), solo con la data del 2021. Nessun DOI (`accademico.py cerca` dà "DOI —"), quindi il testo non entra in `tesi.bib`. La chiave segue il primo autore del PDF (Moore), non l'ordine di OpenAlex. Era fra le "Fonti da verificare" del digest del 28 dic 2026 (per il §2.6).
