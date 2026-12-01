# Altri strumenti per un brano ambisonico: tre proposte (30 novembre 2026)

*Proposte, NON decise. Ricerca sul web del 30 novembre 2026; fonti in fondo.*

## Dove siamo con lo studio

I quattro strumenti di oggi (*Otto archi*, *Otto grani*, *Otto nastri*, *Otto armonici*) fanno tutti la stessa cosa dal punto di vista dello spazio: producono 8 voci separate, con timbri diversi e controllati (Morph, Spread), e lo spazio arriva dopo, in REAPER, dalla regola. Timbro e spazio nascono in due momenti diversi, e la regola li lega. È giusto per lo studio: il protocollo chiede proprio una sola regola che legge il timbro e decide la distanza, con il controllo regola / mano / caso.

Che cosa manca, per un brano ambisonico vero:
1. **la freccia inversa, dallo spazio al timbro**: strumenti in cui muovere una sorgente cambia il suo timbro, o il timbro degli altri. È l'asse di Greenwich (dallo spazio al suono, decisione del 21 ottobre) e lo "spatial timbre" di Gottfried;
2. **strumenti che lavorano nel campo ambisonico**, non su sorgenti puntiformi: oggi l'encoder ICST riceve 8 punti.

Le tre proposte vanno in queste due direzioni. Nessuna serve allo schizzo di domani; due hanno un posto naturale a Greenwich.

## 1. Gravità timbrica: la vicinanza cambia il timbro

**Che cos'è.** Le 8 voci di *Otto armonici* ricevono le proprie posizioni (OSC dall'AmbiEncoder ICST, che le manda già: `/icst/ambi/sourceindex/aed`). Quando due voci si avvicinano, i loro spettri si attraggono: le ampiezze degli armonici di ciascuna voce si spostano verso quelle delle vicine, con un peso che cala con la distanza (gaussiana, raggio e forza regolabili). Con la forza negativa si respingono: più sono vicine, più si differenziano.

**Che cosa c'è già.** Gli strumenti di composizione spaziale modellano la distanza come livello, ritardo e filtro rispetto all'ascoltatore (ViMiC); le Motion Map dell'ICST (Kristall) hanno interazioni per vicinanza fra sorgenti, ma su parametri di movimento e livello. Nella ricerca non ho trovato uno strumento in cui la vicinanza fra sorgenti produca uno scambio di timbro.

**Perché è nostra.** È la regola dello studio rovesciata e messa dentro lo strumento: lì il timbro decide la distanza, qui la distanza decide il timbro. Insieme formano un anello (regola + gravità) da cui possono nascere comportamenti emergenti: gruppi che si fondono e si separano da soli. "Accordo" diventa una proprietà fisica dello strumento, "contraddizione" una scelta (gravità negativa).

**Costo.** 1–2 giorni sopra *Otto armonici* (le ampiezze sono già numeri: lo scambio è un'interpolazione). Ricezione OSC in Max, matrice delle distanze nel gen~.

**Attenzione per lo studio.** Se si usa nei passaggi di controllo, la regola e la gravità si confondono (lo spazio cambia il timbro che la regola legge). Va tenuta fuori dal confronto regola / mano / caso, o usata in un passaggio dichiarato a parte. Collocazione naturale: Greenwich.

## 2. Modulazione spaziale: il movimento diventa timbro

**Che cos'è.** Una sorgente percorre orbite periodiche attorno all'ascoltatore a velocità crescente. Sotto i 10–15 Hz si sente un movimento; a velocità audio il movimento si trasforma in modulazione d'ampiezza e di frequenza (Doppler), cioè in timbro, con bande laterali distribuite nello spazio. In Ambisonics, ruotare il campo a velocità audio equivale a modulare ad anello le componenti armoniche sferiche.

**Che cosa c'è già.** Ryan McGee, *Spatial Modulation Synthesis* (ICMC 2015) e la tesi *Scanning Spaces* (UCSB 2015): FM e AM ottenute con la spazializzazione ad alta velocità su orbite periodiche, Doppler FM fino a indici estremi. Un lavoro recente sul movimento spaziale nella composizione elettroacustica nota che l'effetto richiede aggiornamenti a velocità audio (gli strumenti che aggiornano la posizione a blocchi sono troppo lenti) e che in HOA le componenti armoniche sferiche si possono sintetizzare per modulazione ad anello.

**Perché è nostra.** Rende udibile la soglia fra movimento e timbro, una soglia percettiva come quella fra uno e molti: lo stesso gesto, accelerando, smette di essere "dove" e diventa "che cosa". È il punto in cui spazio e timbro non si possono più separare: il cuore della cornice timbro–spazio–forma della tesi.

**Costo.** 2–3 giorni: un encoder in gen~ che calcola le armoniche sferiche a ogni campione (ordine 3, 16 canali, ACN/SN3D come l'ICST) per 1–4 sorgenti, con il ritardo variabile per il Doppler; l'uscita B-format entra nel bus *Bformat-Master* del progetto ICST. Le automazioni dell'AmbiEncoder ICST sono troppo lente per questo.

**Per lo studio.** Fuori dal perimetro (non è la regola 1). Ottimo candidato per Greenwich o per il brano dopo lo studio.

## 3. Lo spazio latente come spazio della sala

**Che cos'è.** Un modello neurale del timbro (RAVE, con `nn~` in Max) ha uno spazio latente in cui suoni simili stanno vicini. Si riducono le sue dimensioni a tre (PCA) e quelle tre coordinate diventano X/Y/Z nella cupola: un solo gesto muove insieme il timbro e la posizione. Con la mappa specchiata, timbri vicini finiscono lontani (contraddizione).

**Che cosa c'è già.** IRCAM, *Latent Terrain* (Zheng 2025): oggetti Max (`nn_terrain`) per navigare lo spazio latente di modelli RAVE accanto a `nn~`. NEBULA (SMC 2025): la PCA dello spazio latente di RAVE rende l'esplorazione più prevedibile e musicale di UMAP o t-SNE. Un sistema del 2026 (Scientific Reports) unisce embedding, VAE, diffusione, DDSP e resa ambisonica, ma tratta lo spazio come uno strato di controllo separato. Non ho trovato un lavoro che porti la somiglianza timbrica di RAVE nella posizione ambisonica.

**Perché è nostra.** È la regola 1 portata al limite: non più "il timbro decide la distanza fra due suoni", ma "lo spazio dei timbri È lo spazio della sala". Fa da caso estremo e da confronto per la tesi (regole esplicite e leggibili contro una geometria appresa).

**Costo e rischi.** Installare `nn~` e uno o più modelli RAVE preaddestrati (addestrarne uno sui propri materiali richiede GPU e ore); 8 istanze di `nn~` pesano sulla CPU; i parametri non sono più "noti" nel senso del protocollo. 3–5 giorni con un modello già pronto.

## Idea tenuta da parte

**Risonatore modale spaziale ("dentro la campana", come *Mortuos Plango* di Harvey):** un banco di risonatori in cui ogni modo irradia da una direzione propria, eccitato da *Otto nastri* o dallo Strike. La sintesi modale considera raramente la forma spaziale dei modi (CCRMA); i lavori vicini sono la risintesi modale della riverberazione nel dominio delle armoniche sferiche e le figure di radiazione dei modi di uno strumento (veena). Tocca però l'idea di spazializzare le parti di un solo suono, che Lorenzo ha escluso dal lavoro ICST il 19 ottobre: resta per dopo.

## Consiglio

Per lo studio di dicembre non serve un quinto strumento: *Otto armonici* (o *Otto nastri*) con Spread e Freeze copre i passaggi (a), (b), (c). La proposta 1 è la più vicina alla domanda della ricerca e la più nuova (nessun precedente trovato); la 2 è la più ambisonica e la più adatta a Greenwich; la 3 è la più rischiosa. Ordine suggerito: 1 dopo lo studio, 2 a Greenwich, 3 in parcheggio.

## Fonti

- Scanned synthesis: Verplank, Mathews, Shaw, ICMC 2000 (https://quod.lib.umich.edu/i/icmc/bbp2372.2000.235?rgn=main%3Bview%3Dfulltext); The Wablet, DAFx 2012 (https://dafx12.york.ac.uk/papers/dafx12_submission_18.pdf); Physical modeling for spatial sound synthesis (https://www.researchgate.net/publication/241642187_Physical_modeling_for_spatial_sound_synthesis).
- Modulazione spaziale: McGee, Spatial Modulation Synthesis, ICMC 2015 (https://quod.lib.umich.edu/cgi/p/pod/dod-idx/spatial-modulation-synthesis.pdf?c=icmc&format=pdf&idno=bbp2372.2015.050); McGee, Scanning Spaces, UCSB 2015 (https://alexandria.ucsb.edu/lib/ark:/48907/f38g8k79); Spatial Motion in Electroacoustic Composition (https://www.researchgate.net/publication/396649280_Spatial_Motion_in_Electroacoustic_Composition_-_Theory_and_Creative_Practice); Kronlachner e Zotter, Spatial transformations for the enhancement of Ambisonic recordings (https://www.matthiaskronlachner.com/wp-content/uploads/2013/01/ICSA2014_KronlachnerZotter_AmbisonicTransformations.pdf).
- Modale e radiazione: CCRMA, Modal Expansion (https://ccrma.stanford.edu/~jos/pasp/Modal_Expansion.html); Spatial Filter Bank Design in the Spherical Harmonic Domain (https://www.researchgate.net/publication/354495375_Spatial_Filter_Bank_Design_in_the_Spherical_Harmonic_Domain); Sarasvati Veena (https://www.extrica.com/article/23505).
- Spazio latente: Zheng, Latent Terrain, IRCAM Forum (https://forum.ircam.fr/article/detail/latent-terrain-dissecting-the-latent-space-of-neural-audio-autoencoder-by-shuoyang-jasper-zheng/); NEBULA, SMC 2025 (https://tamlab.kunstuni-linz.at/wp-content/uploads/2025/09/SMC2025_NEBULA_small.pdf); Perceptually coherent sound-space traversal, Scientific Reports 2026 (https://www.nature.com/articles/s41598-026-60196-4).
- Granulazione a sciame: Wilson, Spatial swarm granulation, ICMC 2008 (https://research.birmingham.ac.uk/portal/en/publications/spatial-swarm-granulation(5712577b-4be1-445a-948a-392864fef683).html); Bates e Furlong, AES 2009 (https://www.aes.org/e-lib/browse.cfm?elib=14957); Lecomte e Fernandez, Ambitools, 2024 (https://faust.grame.fr/community/ifc/2024/Spatial_Granular_Synthesis_With_Ambitools_And_Supercollider.pdf); Riedel, Frank, Zotter 2023 (https://arxiv.org/pdf/2301.10210).
- Vicinanza e timbro: ViMiC (https://cnmat.berkeley.edu/sites/default/files/attachments/2011_Sound_Spatialization_Across_Disciplines_Using_Virutal_Microphone_Control_(ViMiC).pdf); Composing space in the space (https://www.researchgate.net/publication/333943921_Composing_space_in_the_space_an_Augmented_and_Virtual_Reality_sound_spatialization_system).
