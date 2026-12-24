---
title: "User-Defined Mappings for Spatial Sound Synthesis"
authors: "von Coler, Henrik; Lepa, Steffen; Weinzierl, Stefan"
year: 2020
venue: "Proceedings of the International Conference on New Interfaces for Musical Expression (NIME 2020), Birmingham, pp. 464-469, doi:10.5281/zenodo.4813476"
citekey: coler2020user
strand: [compositivo, standard]
tags: [spatialization-tools, rules-as-composition]
status: letta
pdf: "https://zenodo.org/record/4813477/files/nime2020_paper89.pdf (Zenodo, accesso aperto, CC BY 4.0; scaricato il 24 dic 2026). Letta per intero il 24 dic 2026, bibliografia compresa. Pagine: quelle stampate negli atti (pp. 464-469 = pp. 1-6 del PDF). Le figure non sono state viste, solo le didascalie e i numeri nel testo."
related: ["[[yang2023]]", "[[schumacher2010spatial]]", "[[einbond2010]]", "[[kendall2010]]", "[[lossius2009]]", "[[carinola2022notational]]", "[[MOC_filone_compositivo]]", "[[MOC_standard_tecnici]]"]
---

# von Coler, Lepa e Weinzierl 2020, il mapping dello spazio lasciato a chi suona

*Nota dell'agente (24 dic 2026). Voce `da-leggere` dei capp. 4 e 5 dal 19 dic. Serve soprattutto al §4.2 (esporre L1 a chi usa il sistema), poi al §4.4 e al §4.8. Breve articolo di convegno.*

## Riferimento completo
von Coler, H., Lepa, S. e Weinzierl, S. (2020). User-Defined Mappings for Spatial Sound Synthesis. In *Proceedings of the International Conference on New Interfaces for Musical Expression (NIME-20)*, Birmingham, pp. 464-469. https://doi.org/10.5281/zenodo.4813476. Audio Communication Group, TU Berlin (p. 464).

**Discrepanze con i metadati.** In `tesi.bib` la voce era `@misc` senza sede e senza pagine. L'ho corretta in `@inproceedings` con gli atti NIME 2020, Birmingham, pp. 464-469 (dati presi dall'intestazione e dai numeri di pagina del PDF). Piccola incoerenza interna: il parametro "Binary" delle valvole ha "24 = 16 steps" nel testo (cioè 2^4, p. 465), ma la Tabella 1 dà l'intervallo "0 ... 12" (p. 466).

## In una frase
Uno strumento digitale divide il suono di un violino sintetico in 24 bande di Bark, mette ogni banda su una sorgente puntiforme in Ambisonics di 5° ordine e lascia a 18 partecipanti trenta minuti per collegare a piacere i 9 parametri di un'interfaccia tattile ai parametri di sintesi e di spazio.

## Tesi / risultato centrale
- **Che cosa è la sintesi spaziale.** "Spatial sound synthesis refers to methods which perform an individual spatialization of single sound components at an early stage of of the synthesis process." (p. 464; "of of" è nel testo). Ne nasce una struttura nello spazio "with a geometry or distribution related to spectral and temporal properties of the sound." (p. 464).
- **Lo spazio entra nel modello dello strumento.** Il modello classico interfaccia, mapping, sintesi si allarga: "the sound reproduction system is regarded an equally important element of the instrument." (p. 464). Il mapping deve legare l'interfaccia sia alla sintesi sia alla spazializzazione (Figura 1).
- **L'impianto.** Cupola di 21 Genelec 8020C e due subwoofer, circa 6,5 m × 5 m × 3,5 m; Panoramix in Linux, Ambisonics di 5° ordine. Le 24 bande diventano 24 sorgenti puntiformi raggruppate in una sorgente virtuale con estensione. Quattro parametri di spazio: azimut (±180°), elevazione (±90°), distanza (1,3-10 m), estensione o spread (circa 0,01-5 m) (p. 466, Tabella 6).
- **Il compito.** In un patch Pure Data i partecipanti collegano i parametri di controllo a quelli di resa con il trascinamento, e possono invertire la polarità (p. 466). Le regole: ogni parametro di resa deve ricevere un controllo; uno a molti sì, molti a uno no (p. 467). La consegna: "The objective of this part is to create an enjoyable mapping, which offers the most expressive control over all synthesis and spatialization parameters." (p. 467).
- **Il risultato.** I collegamenti più frequenti sono quelli più ovvi: "Most prominent are the mappings between the control parameter IMU: Yaw and the spatialization parameter Azimuth (14/19) as well as between IMU: Pitch and Elevation (13/20)." (p. 468). Cioè girare l'interfaccia gira il suono, inclinarla lo alza. Il terzo angolo (Roll) non trova un uso comune; gli autori pensano che aggiunga troppa complessità (p. 468). La forza sulle valvole va più spesso all'intensità che all'intonazione prevista dai progettisti (p. 468).
- **Conclusione.** Alcuni parametri di controllo vengono scelti per compiti precisi; in parte come previsto, in parte no. Per l'uso in concerto servirebbe un'interfaccia migliore: "This includes additions, scaling, offsets and non-linear amplifications." (p. 469).

## Cosa citare (e dove nella mia tesi)
Citazioni copiate dal testo estratto; pagine stampate degli atti.
- "Spatial and timbral attributes of the instrument can hence be controlled coherently." (p. 464) → §4.2 e §4.4: anche qui spazio e timbro vengono da una sola sorgente di decisione. Ma la sorgente è il gesto, non la partitura.
- "Thereby, spacial sound structures are created, with a geometry or distribution related to spectral and temporal properties of the sound." (p. 464; "spacial" è nel testo) → §4.1 e §4.3: un precedente in cui la geometria dipende dal materiale. Con [[yang2023]] è la linea "lo spazio dal segnale", accanto alla linea della tesi "lo spazio dalla partitura".
- "Most prominent are the mappings between the control parameter IMU: Yaw and the spatialization parameter Azimuth (14/19) as well as between IMU: Pitch and Elevation (13/20)." (p. 468) → §4.2: quando L1 è lasciato a chi suona, le scelte cadono sulle corrispondenze più ovvie, direzione con direzione. Una mia inferenza: un L1 esposto da solo non produce regole compositive nuove; serve una proposta del compositore.
- "This includes additions, scaling, offsets and non-linear amplifications." (p. 469) → §4.2 (lavoro futuro: file di regole, editor grafico): un collegamento uno a uno non basta. Le regole del §4.4 sono proprio scale, spostamenti e curve non lineari (R2 è una scala, R3 uno spostamento, la calibrazione del §4.5 una curva esponenziale).

## Metodo riusabile
Due cose. (1) Il patch con i parametri di controllo in alto, quelli di resa in basso, collegamenti a trascinamento e interruttore di polarità (p. 466): è un modello minimo per l'"editor grafico" di L1 promesso nel §4.2. Si potrebbe mettere sopra i descrittori della partitura ($t$, $\bar v$, $\bar p$) e sotto gli assi ADM. (2) La matrice dei collegamenti fra tutti i partecipanti (Figura 8) e il test χ² per riga (Tabella 7, p. 469): un modo semplice per vedere se compositori diversi, a parità di descrittori, scelgono le stesse regole. Le regole del gioco (ogni parametro di resa deve avere un ingresso, niente molti a uno) sono vicine all'idea della tesi che ogni asse dello spazio venga da un solo descrittore.

## Come si collega al mio lavoro
È il caso più vicino, fra quelli letti, a un L1 messo nelle mani di qualcuno che non lo ha scritto. La differenza con la tesi è netta. Qui il mapping va dal gesto in tempo reale allo spazio; nella tesi va dalla partitura scritta allo spazio, prima dell'esecuzione. Qui l'unità spaziale è la banda di frequenza di un solo strumento; nella tesi è l'accordo, con una voce per oggetto (§4.4). Si aggancia a [[schumacher2010spatial]] e a [[einbond2010]] (citati nel testo come [20] e [6]) per la sintesi spaziale, a [[kendall2010]] per la sorgente con estensione, a [[lossius2009]] per la resa che prende solo coordinate. Con [[carinola2022notational]] condivide l'idea che il mapping sia un luogo della scrittura. Il fatto che i progettisti avessero un mapping "previsto" e che gli utenti lo abbiano in parte smentito mostra che una regola è una proposta, non un dato.

## Gap / limiti (spazio che lascio io)
- **Nessun ascolto valutato.** La seconda parte dello studio (i gesti, la valutazione soggettiva) è rimandata (p. 467, p. 469). Non sappiamo se i mapping scelti suonano bene o si sentono nello spazio.
- **Dal gesto, non dalla scrittura.** Il controllo è un'interfaccia fisica; non c'è partitura né descrittori musicali. La tesi chiede invece che cosa succede se la regola legge note, dinamiche e registro.
- **Solo collegamenti diretti.** Niente formule, niente stato, niente sguardo sull'intero brano; la calibrazione del §4.5 non ha un equivalente.
- **Campione piccolo e tecnico.** 18 persone, quasi tutte studenti o ricercatori di audio spaziale, 15 uomini su 18 (p. 467); trenta minuti per costruire il mapping.
- **Un solo timbro e una sola sala.** Violino sintetico, una cupola a TU Berlin; nessun cambio di impianto.

## Bibliografia utile da inseguire
- Schumacher, M. e Bresson, J. 2010, "Spatial Sound Synthesis in Computer-Aided Composition", *Organised Sound* 15(3): 271-289 (nota [[schumacher2010spatial]]).
- Einbond, A. e Schwarz, D. 2010, "Spatializing Timbre with Corpus-Based Concatenative Synthesis", ICMC 2010 (nota [[einbond2010]]).
- Pysiewicz, A. e Weinzierl, S. 2017, "Instruments for spatial sound control in real time music performances. a review", in *Musical Instruments in the 21st Century*, Springer, pp. 273-296.
- Topper, D., Burtner, M. e Serafin, S. 2003, "Spatio-operational spectral (SOS) synthesis", ICMC 2003.
- McGee, R. 2015, "Spatial modulation synthesis", ICMC 2015.
- von Coler, H. 2019, "A Jack-based Application for Spectro-Spatial Additive Synthesis", LAC-19, Stanford.
