---
title: "Instrumental Radiation Patterns as Models for Corpus-Based Spatial Sound Synthesis: Cosmologies for Piano and 3D Electronics"
authors: "Einbond, A.; Bresson, J.; Schwarz, D.; Carpentier, T."
year: 2021
venue: "Proceedings of the International Computer Music Conference (ICMC 2021), Santiago, Chile: 148–153. Senza DOI (HAL: hal-03348826)."
citekey: einbond2021instrumental
strand: [compositivo]
tags: [spatialization-tools, spectral-descriptors]
status: letto
pdf: "accesso aperto, HAL: https://hal.science/hal-03348826/file/einbond-icmc2021.pdf (7 pagine PDF: copertina HAL + pp. 148–153 degli atti). Letto per intero il 14 dic 2026, riferimenti compresi. Le pagine sotto sono quelle degli atti."
related: ["[[einbond2017]]", "[[schwarz2007]]", "[[garcia2015]]", "[[bresson2011representation]]"]
---

# Einbond et al. 2021, Cosmologies: la direttività degli strumenti come modello di spazio

*Nota dell'agente (14 dic 2026, pomeriggio). Letto per intero (pp. 148–153, figure e bibliografia comprese). Gli autori sono quattro: oltre a Einbond, Bresson e Schwarz c'è Thibaut Carpentier. Né il PDF né la pagina HAL riportano un DOI del paper (l'unico DOI sulla pagina HAL è quello del logo CoreTrustSeal). Serve a §2.3 (descrittori che collocano i grani), §2.4 (practice review), §4.1 (chi ricava lo spazio dal suono) e §5 (timbro e posizione). È il seguito di [[einbond2017]] (Cartographies).*

## In una frase
Un pianoforte preparato dal vivo pilota una sintesi concatenativa per corpus; ogni grano riceve in HOA di 4° ordine il diagramma di radiazione di uno strumento orchestrale, scelto da un classificatore che confronta i descrittori del suono dal vivo con un database di direttività misurate (TU Berlin).

## Tesi / risultato centrale
Il progetto vuole mettere l'ascoltatore "dentro" un pianoforte a coda virtuale. La spazializzazione non deve venire da processi simbolici ma da fenomeni acustici misurati (p. 148). Le fonti di spazio sono due: (1) il database di direttività della TU Berlin, 41 strumenti, 32 microfoni, coefficienti armonici sferici di 4° ordine (25), mediati in 31 bande di terzo d'ottava (p. 149); (2) registrazioni del pianoforte preparato con l'Eigenmike EM32, anche come amplificazione 3D dal vivo (p. 149).

La catena dal vivo (pp. 150–151): segmentazione per onset del segnale dei microfoni nel pianoforte; analisi con loudness, centroide spettrale e RSL (Relative Specific Loudness) su 31 bande scelte per coincidere con quelle del database; `mubu.knn` sceglie nel corpus il segmento più simile; un GMM (`mubu.gmm`), addestrato su 1788 campioni di 21 strumenti, classifica il segmento dal vivo come uno strumento; poi registro (da RSL) e dinamica (da loudness) scelgono il diagramma preciso. `mubu.concat~` duplica il grano in 25 canali e li scala con i coefficienti della direttività: ogni grano ha il suo diagramma di radiazione, e i grani si sommano in una "polifonia spaziale".

Lo spazio qui non è una posizione ma una forma di radiazione rovesciata: la sfera di microfoni attorno allo strumento diventa una sfera di altoparlanti attorno all'ascoltatore. Gli autori la chiamano "eversion" (p. 153).

## Cosa citare (e dove nella mia tesi)
- Scopo dichiarato: "one of the main challenges in this project is to drive sound spatialization not by artificial symbolic processes, but to root it in natural acoustic phenomena." (p. 148) → §4.1: posizione opposta alla mia (spazio da regole sulla partitura); è il caso più netto di spazio ricavato dal suono.
- "Most AI applications assume an audio output of stereo loudspeakers or headphones, flattening the listening experience." (p. 148) → §2.4, come motivazione della practice review.
- Descrittori dal vivo: "the descriptors chosen for the performance patch were loudness, spectral centroid, and RSL." (p. 151) → §2.3: elenco concreto di descrittori che decidono lo spazio dei grani.
- La scelta del diagramma: "a specific radiation pattern of that instrument is further selected according to register, based on RSL values, and dynamic, based on loudness." (p. 151) → §2.3 e §5: il timbro decide la forma spaziale.
- Esito musicale del mapping: "a superball drawn along low piano strings was mapped to tuba, contrabass, and trombone while knitting needles on the high strings (see Figure 8) were mapped to violin, flute, and oboe." (p. 151) → §5: registro e timbro si traducono in direttività diverse.
- Limite di valutazione: "there is no objective “ground truth” against which to judge the accuracy of the matches." (p. 151) → §2.4 e §7: la validità del mapping è solo soggettiva.
- Banda singola contro 31 bande: gli autori hanno confrontato la spazializzazione di ogni banda separata con quella dell'intero campione secondo la banda più forte; hanno scelto la seconda perché la prima "had the effect of averaging out spatial differences to produce a more omni-directional result." (p. 150) → §5: più dettaglio spettrale non dà più spazio percepito.
- Scelte del compositore dentro il sistema: la finestra di verosimiglianza del GMM (da 5 a 1) "was varied dynamically during performance for dramatic effect" (p. 151); il warping HOA serve "to focus the 3D image toward the live piano and performer on stage, and away from the back of the concert hall" (p. 152). → §4.1 e §2.4: anche lo spazio "naturale" passa per decisioni compositive e di regia.
- Compromesso tecnico: per i grani lunghi (fino a 2 s) gli autori passano al 1° ordine per limiti di CPU; i risultati restano convincenti perché quei grani, dal registro grave, finivano su diagrammi più omnidirezionali (p. 152, parafrasi). → §5: legame fra registro grave e scarsa direzionalità.
- La "eversion": i diagrammi del database "are turned inside-out to become diffusion patterns when applied to samples synthesized and rendered in the loudspeaker dome" (p. 153) → §4.1 e §5, come idea di spazio ricavato dal modello acustico.

## Metodo riusabile
- La catena descrittori → classificazione → parametro spaziale è riusabile come termine di confronto per §5: loudness e centroide sono gli stessi descrittori che posso usare per decidere posizione o ampiezza di un oggetto.
- Il trucco di allineare le bande del descrittore (RSL a 31 terzi d'ottava) alle bande del modello spaziale (p. 151) è un buon principio: il descrittore va misurato nella stessa scala del parametro che pilota.
- La prova "banda per banda contro banda dominante" (p. 150) è un piccolo esperimento che posso ripetere in ADM (oggetti per banda contro un solo oggetto).

## Come si collega al mio lavoro
È il seguito diretto di [[einbond2017]]: là i descrittori del pianoforte guidavano posizioni su 43.4 canali nel Kubus; qui guidano diagrammi di radiazione in HOA. La base tecnica è la sintesi per corpus di [[schwarz2007]] e l'ambiente OM# con Spat ([[garcia2015]], [[bresson2011representation]]). Per §2.3 è un esempio chiaro di descrittori che collocano i grani. Per §4.1 rappresenta il polo "lo spazio viene dal suono e dall'acustica misurata", contro il mio polo "lo spazio viene dalla partitura per regole". Per §5 mostra un modo di legare timbro e spazio che non passa per la posizione ma per la direttività. Nel filone compositivo ([[MOC_filone_compositivo]]) è un caso di sistema in cui il compositore progetta il mapping e poi lascia decidere la macchina.

## Gap / limiti (spazio che lascio io)
- Lo spazio è derivato dall'audio dal vivo, non dalla partitura. La partitura stessa viene da mosaici audio (p. 149), quindi la scrittura segue il suono e non viceversa.
- Il mapping non è per regole esplicite: è un classificatore GMM addestrato. Gli autori stessi dicono che non c'è un criterio oggettivo per giudicarlo (p. 151). Le scelte che contano (21 strumenti su 41, finestra di verosimiglianza, warping, orientamento del microfono) sono fatte a mano.
- Formato solo scene-based (HOA 4° ordine), legato a cupole specifiche (27.2 al Centre Pompidou, 43.4 nel Kubus per la versione binaurale di Cosmologies III, p. 152). Non ci sono oggetti, né metadati, né ADM; la portabilità su altri layout non è discussa.
- Nessuna valutazione percettiva: i giudizi sono "subjectively" (p. 151) e "perceptually convincing" (p. 152) senza test d'ascolto.
- Lo spazio non è una posizione ma una forma di radiazione: non dice dove sta un suono nella scena, che è la domanda centrale del mio motore ADM.

## Bibliografia utile da inseguire
Einbond 2017, *Mapping the Klangdom Live*, CMJ 41(1) (già nota: [[einbond2017]]); Einbond, Schwarz, Bresson 2009, *Corpus-Based Transcription as an Approach to the Compositional Control of Timbre*, ICMC (rif. [12]); Shabtai et al. 2017, database di radiazione di 41 strumenti, JASA 141(2): 1246–1256 (rif. [6]); Weinzierl et al. 2017, database TU Berlin (rif. [5]); Noisternig, Zotter, Katz 2011, *Reconstructing Sound Source Directivity in Virtual Acoustic Environments* (rif. [3]); Zotter 2009, tesi su radiazione e array sferici (rif. [2]); Garcia, Carpentier, Bresson 2016, *Interactive-Compositional Authoring of Sound Spatialization*, JNMR 46 (rif. [15]); Zotter et al. 2017, IKO, CMJ 41(3) (rif. [20]); Pomberger e Zotter 2011, warping HOA (rif. [19]).
