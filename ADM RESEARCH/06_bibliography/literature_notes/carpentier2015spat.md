---
title: "Twenty Years of Ircam Spat: Looking Back, Looking Forward"
authors: "Carpentier, T.; Noisternig, M.; Warusfel, O."
year: 2015
venue: "Proc. 41st International Computer Music Conference (ICMC), Denton, TX, settembre 2015, pp. 270–277"
citekey: carpentier_spat
strand: [standard, compositivo]
tags: [spatialization-tools, binaural, renderer-agnostic]
status: letta
pdf: "HAL hal-01247594, https://hal.science/hal-01247594/document (accesso aperto, licenza CC BY 3.0 dichiarata nel testo). Scaricato il 21 dic 2026 senza blocchi (il 12 dic HAL dava un controllo anti-bot). 9 pp. del PDF: p. 1 è la copertina HAL, le pp. 2–9 sono le pp. 270–277 degli atti. Uso le pagine degli atti. Letto per intero, bibliografia compresa. Nessun DOI."
related: ["[[carpentier2019steering]]", "[[carpentier2016]]", "[[zbyszynski2023admosc]]", "[[geier2017software]]", "[[garcia2015]]", "[[jot2021]]", "[[wolstanholme2023]]"]
---

# Carpentier, Noisternig e Warusfel 2015: vent'anni di Spat

*Nota del giro del pomeriggio, 12 dic 2026 (solo abstract, testo bloccato). Riscritta il 21 dic 2026 dopo la lettura del testo intero, scaricato da HAL. Capitolo del giorno: 2. Conservo le parti del 12 dic che restano valide: i passi dell'HDR di Carpentier 2024 e la verifica della citazione nel paper I3DA. Cercavo che cosa Spat sa fare, come si controlla e se dice qualcosa su chi decide lo spazio, per il §2.6 e il §2.1.*

## Riferimento completo
Carpentier, T., Noisternig, M. e Warusfel, O. (2015). Twenty years of Ircam Spat: looking back, looking forward. In *Proceedings of the 41st International Computer Music Conference (ICMC)*, Denton, TX, USA, settembre 2015, pp. 270–277. HAL: hal-01247594. Senza DOI.

**Discrepanze con i metadati.** `tesi.bib` (`carpentier_spat`) ha autori, titolo, anno e luogo giusti, ma non ha le pagine (270–277), il mese, il numero della conferenza (41st) né l'identificativo HAL. Il campo `capitoli` dice `4,2`; la nota propone anche §2.1 e §5.4 (già nel `perche`).

## In una frase
Il testo presenta Spat~ dopo la riscrittura della versione 4.x: una libreria modulare per la spazializzazione e il riverbero artificiale, con molti algoritmi di resa e un controllo del riverbero per fattori percettivi.

## Tesi / risultato centrale
Spat nasce nei primi anni Novanta come libreria per Max, con un motore di riverbero e un modulo di panning (p. 270). Fra il 2008 e il 2010 il gruppo la riscrive da zero in C++: prima era limitata a una sorgente e a una dozzina di uscite, ora ingressi e uscite vanno da 1 a 512 (p. 270). Il codice non dipende più da Max, quindi Spat esce anche come plugin per le DAW, in OpenMusic e in Matlab (p. 270). Il testo passa in rassegna le novità: riverbero a quattro segmenti con rete di ritardi più ricca (p. 271), un solo oggetto di panning per tutti gli algoritmi, ambisonia di ordine superiore, binaurale da vicino, TransPan per il 5.1 (pp. 271–272), le interfacce spat.viewer e spat.oper (pp. 272–273), la convoluzione e la misura delle risposte all'impulso (pp. 273–275), gli strumenti multicanale e il formato SOFA (pp. 275–276). Il futuro, per gli autori, è nelle risposte all'impulso direzionali e in un modello percettivo aggiornato (p. 276).

## Cosa citare (e dove nella mia tesi)
- Definizione breve: "Ircam Spat is a software suite dedicated to sound spatialization and artificial reverberation." (abstract, p. 270). → §2.6, per presentare Spat in una riga.
- Una scena, molte rese: lo strumento "can be seamlessly adapted for various use cases (live concerts, mixing, post-production, virtual reality, interactive installations, etc.)" (p. 270) e si configura secondo il sistema di ascolto, cuffia o disposizione di altoparlanti, e secondo la potenza di calcolo (stessa pagina, parafrasi). → §2.6: Spat separa la scena dalla resa, come l'ADM; ma la configurazione resta dentro lo strumento, non in un file che viaggia.
- Il controllo percettivo: Spat ha "a high-level interface which includes perceptual features derived from psychoacoustic studies" (p. 270). spat.oper permette di muoversi lungo "perceptual factors", assi "mutually independent" (p. 273): tre per la sorgente (presenza, calore, brillantezza), tre per la sala, tre per il rapporto fra sorgente e sala, fra cui l'avvolgimento (p. 273). → §2.6 e §2.3: un precedente in cui il compositore controlla la sala con parole percettive e non con parametri fisici. È vicino all'idea della tesi di passare dai descrittori ai parametri, ma qui la scelta del valore resta a chi usa lo strumento.
- Molti algoritmi in un oggetto: "A wide range of spatialization algorithms are supported: traditional stereo techniques (AB, XY, MS), binaural synthesis, amplitude panning (e.g. VBAP in 2D or 3D [8], VBIP [9], DBAP [10], SPCAP [11]), etc." (p. 271). → §2.6.
- Radiazione e direttività per sorgente: oltre ai fattori percettivi, spat.oper controlla "the radiation of the sources (aperture and orientation of the radiation pattern)" e la legge di attenuazione con la distanza (p. 273). → §2.6: conferma, sul testo, che Spat gestisce orientamento e direttività della sorgente, cioè i parametri che la bozza del §2.6 mette nello "strato esteso" non portabile.
- La scena separata dal motore: spat.viewer "is not tied to the Spatialisateur rendering engine, and it could be used to operate other spatialization processors." (p. 273). Le posizioni si danno con messaggi in una sintassi "clear, human-readable" e in molti sistemi di coordinate (pp. 272–273). → §2.6, accanto ad ADM-OSC ([[zbyszynski2023admosc]]): l'idea che la descrizione della scena valga per più motori c'era già in Spat, dentro Max.
- Equilibrio fra strati regolato da curve: in TransPan il bilanciamento fra panning e strato binaurale/transaurale "can be adjusted manually or automatically based on empirical mixing curves that aim at maximizing the spatial impressions while minimizing the risk of tonal coloration" (p. 272). → §2.3: lo spazio e il timbro si toccano anche nella resa (la colorazione è un costo dello spazio).
- Ordini dell'ambisonia nella sala dell'IRCAM: i brani dell'Espace de Projection "typically use 7th order 3D HOA, thus encoding the sound field on 64 spherical harmonics." (p. 271). → §2.1, se serve un dato sulla pratica dei concerti all'IRCAM.
- Il limite dichiarato: il lavoro futuro chiede "further studies on spatial perception of sound fields" per aggiornare il modello dei fattori percettivi (p. 276). → §2.6, onestà sui limiti degli strumenti.

## Che cosa il testo NON dice (utile per evitare errori)
- Non parla di OSC, di ADM né di audio a oggetti nel senso dei formati di distribuzione. Il testo è precedente ad ADM-OSC.
- Non parla di regole, partiture o descrittori che decidono la posizione. Fra le interfacce c'è solo l'"authoring of spatial trajectories" (didascalia della fig. 9, p. 274), cioè traiettorie disegnate. Gli strumenti di scrittura sono rimandati a OpenMusic (p. 270).
- La riscrittura in C++ è quella della versione 4.x (2008–2010, p. 270), non quella di Carpentier 2018 (Spat 5, `carpentier2018implementation`). La bozza del §2.6 dice "riscritto per Max da Carpentier (2018) dopo vent'anni di sviluppo (Carpentier et al. 2015)": regge, ma conviene dire che le riscritture sono due.

## Metodo riusabile
Nessun metodo di ricerca: è una rassegna di software. Due idee si possono riusare. (1) La catena in tre moduli, ingresso, sala, uscita, con l'uscita che "decodes or transcodes the signals according to the playback system" (didascalia della fig. 3, p. 271): è lo stesso taglio della pipeline della tesi fra regole, scena e renderer. (2) La stima automatica dei fattori percettivi da una risposta all'impulso misurata (spat.rat, p. 275): un esempio di parametro di controllo ricavato da un'analisi, non da una scelta a mano.

## Fonte secondaria (dal 12 dic, ancora valida)
Carpentier 2024, HDR (`carpentier2024orchestrating`, p. 43): spat~ "is designed as a modular and scalable C++ library for sound spatialization and artificial reverberation, and is primarily distributed as a set of Max/MSP external objects. The software provides a unified framework for multichannel processing covering a wide range of spatialization algorithms [Carpentier et al., 2015], accessed through high-level perceptual control interfaces." Lo stesso HDR dice che nella versione 5 di spat~ "Communication is based on OSC messages and bundles" (p. 117, con rimando a Carpentier 2018b, non a questo testo). Ora l'HDR e il testo del 2015 dicono la stessa cosa: la frase dell'HDR riassume bene le pp. 270–271.

## Dove entra nella tesi
- **§2.6** (strumenti e dati): fonte primaria per Spat come suite di spazializzazione, con molti algoritmi, controllo percettivo, radiazione per sorgente e una vista della scena separata dal motore. Accanto a Carpentier 2018 (Spat in Max), Carpentier 2024 (HDR), [[geier2017software]] (gli strumenti ADM dell'Ircam) e [[jot2021]].
- **§2.1** e **§2.3**: il controllo per fattori percettivi come precedente del passaggio da parole o descrittori a parametri; ma il valore lo sceglie la persona.
- **Cap. 4.** Il testo del capitolo non cita Spat. La citazione sta nel paper I3DA (Marra 2026): il motore "emits ADM-aligned per-object parameters as OSC messages and delegates rendering to existing tools such as the Dolby Atmos Renderer or Ircam Spat" (`08_paper_i3da_2026/paper.tex`, r. 328–335; nella versione finale `main.tex` la citazione di Spat non compare). Nel cap. 4 la frase entrerebbe nel §4.1 o nel §4.9.
- **§5.4**: Spat come strumento delle sale dell'ICST e dell'IRCAM (vedi [[wolstanholme2023]]: VBAP con Spat~ su 16 canali).

## Verifica della citazione nel paper I3DA
**Confermata in parte.** Che Spat sia un renderer di spazializzazione lo dice il testo (p. 270). Che riceva parametri ADM-OSC il testo del 2015 non lo dice: non nomina né OSC né ADM. Per "Spat riceve messaggi OSC" conviene citare Carpentier 2018 o l'HDR (p. 117), e tenere Carpentier 2015 per "Spat come suite di spazializzazione".

## Come si collega al mio lavoro
Spat è uno dei renderer possibili a valle del motore a regole: le posizioni restano metadati, la resa è del renderer. Il testo mostra che all'IRCAM la separazione fra scena e resa c'è da tempo (spat.viewer, p. 273; modulo di uscita, p. 271), ma vive dentro Max e dentro Spat. La tesi porta la stessa separazione in un formato che il cinema legge, l'ADM. [[carpentier2019steering]] (comportamenti, distribuito con Spat~) è il precedente generativo dello stesso gruppo; [[garcia2015]] è la voce dei compositori che chiedono come scrivere lo spazio nel tempo.

## Gap / limiti (spazio che lascio io)
Spat è uno strumento di resa e di controllo, non di scrittura: non ricava lo spazio dalla partitura né dal suono. I fattori percettivi riguardano la sala e il rapporto fra sorgente e sala, non la posizione decisa dalla musica. Il testo non ha valutazioni d'ascolto: descrive funzioni (l'unica affermazione percettiva forte, sul riverbero ibrido "perceptually indistinguishable" da una convoluzione, p. 275, rimanda a un altro articolo). Niente film, niente metadati di distribuzione.

## Bibliografia utile da inseguire
- Jot e Warusfel 1995 (prima versione di Spat, ICMC Banff) e Jot 1997 (ACM Multimedia Systems): [2], [3] del testo.
- Jullien 1995 e Kahle e Jullien 1995 (origine dei fattori percettivi): [4], [5].
- Carpentier, Noisternig e Warusfel 2014 (DAFx, riverbero ibrido con controllo percettivo): [24].
- Noisternig, Carpentier e Warusfel 2012 (Espro 2.0, 350 altoparlanti nell'Espace de Projection): [13].
- Majdak et al. 2013 (SOFA): [26].
- Carpentier 2018, *Une nouvelle implémentation du Spatialisateur dans Max* (`carpentier2018implementation`, aperto su HAL).
- Carpentier 2024, HDR (`carpentier2024orchestrating`, copia locale in `06_bibliography/tesi_ircam/carpentier.pdf`).
