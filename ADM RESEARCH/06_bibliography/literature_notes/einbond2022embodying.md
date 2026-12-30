---
title: "Embodying Spatial Sound Synthesis with AI in Two Compositions for Instruments and 3-D Electronics"
authors: "Einbond, A.; Carpentier, T.; Schwarz, D.; Bresson, J."
year: 2022
venue: "Computer Music Journal 46(4), pp. 43-61 (fascicolo Winter 2022, uscito nel 2024), doi:10.1162/comj_a_00664"
citekey: einbond2022embodying
strand: [compositivo]
tags: [spatialization-tools, spectral-descriptors]
status: letta
pdf: "Versione editoriale (PDF MIT Press) nel repository di City, University of London: https://openaccess.city.ac.uk/id/eprint/31324/10/Einbond2022_comj_a_00664%20%28003%29.pdf (20 pagine: copertina del repository + pp. 43-61). Scaricato e letto per intero il 30 dic 2026, didascalie, ringraziamenti e bibliografia comprese; le figure sono immagini e ho letto solo le didascalie. Pagine: quelle stampate della rivista."
related: ["[[einbond2021instrumental]]", "[[einbond2017]]", "[[einbond2010]]", "[[wessel1979]]", "[[normandeau2009_annotazioni]]", "[[carpentier2024orchestrating]]", "[[bridges2022electroacoustic]]", "[[komachi2026takemitsu]]", "[[MOC_filone_compositivo]]"]
---

# Einbond, Carpentier, Schwarz e Bresson 2022, il timbro sceglie la radiazione, non la posizione

*Nota dell'agente (30 dic 2026). Voce `da-leggere` del cap. 5 dal 10 dic. Scelta al posto di Komachi 2026, che ha già una nota letta per intero (13 dic). Nella mappa del cap. 5 (29 dic) è una delle cinque voci che citano insieme lo spazio del timbro (Grey, Wessel, McAdams) e la composizione spaziale (Normandeau 2009). È il seguito, più lungo, di [[einbond2021instrumental]] (ICMC 2021, solo *Cosmologies*): qui si aggiungono *Prestidigitation*, l'altoparlante sferico IKO, l'improvvisazione del computer e il browser delle direttività.*

## Riferimento completo
Einbond, A., Carpentier, T., Schwarz, D. e Bresson, J. (2022). Embodying Spatial Sound Synthesis with AI in Two Compositions for Instruments and 3-D Electronics. *Computer Music Journal*, 46(4), 43-61. https://doi.org/10.1162/comj_a_00664. City, University of London; IRCAM (STMS); Ableton (p. 43).

**Discrepanze con i metadati.** Autori (e ordine), titolo, rivista, volume, numero, pagine e DOI coincidono con `tesi.bib`. L'anno 2022 è quello del fascicolo ("Winter 2022", p. 43), ma il testo è uscito dopo: copyright "© 2024" (p. 43), siti consultati "November 2023" (p. 60), cita Carpentier e Einbond 2023 (p. 60). Va bene citarlo come 2022, ma non usarlo come prova di priorità rispetto a testi del 2023. Il campo `perche` di `tesi.bib` (§4.1, §4.7, §5.4) va bene. Piccolo errore degli autori: a p. 55 "In “Prestidigitation,” separate cardioid condenser microphones are positioned in the piano case." Dal contesto si tratta di *Cosmologies* (il pianoforte).

## In una frase
Due brani per solista ed elettronica 3D (*Cosmologies*, pianoforte e cupola Ambisonics; *Prestidigitation*, percussioni e altoparlante sferico IKO): i descrittori del suono dal vivo scelgono grani da un corpus e, con un classificatore addestrato sulle direttività misurate di strumenti orchestrali (TU Berlin), danno a ogni grano un diagramma di radiazione; lo scopo è fondere sorgenti reali e virtuali.

## Tesi / risultato centrale
- **Lo scopo è la fusione.** Le due fonti di suono spaziale (il microfono sferico em32 che riprende lo strumento e la sintesi) sono "intentionally overlapped and fused so the listener cannot easily distinguish or segregate the sources." (p. 44).
- **Tre agenti.** Ascolto automatico con descrittori; sintesi concatenativa per corpus (CBCS) con ricerca k-NN; un modello che dà la radiazione; in *Prestidigitation* anche un Audio Oracle che improvvisa (pp. 46-47, 53-54).
- **Lo spazio timbrico come ispirazione dichiarata.** Grey, Wessel e McAdams: uno spazio "in which relative distances between sounds in each spatial dimension are comparable to dissimilarity judgments about relative timbre by listening subjects" (p. 46). Qui la distanza nello spazio timbrico serve a *scegliere grani simili*, non a collocarli.
- **Dal timbro alla radiazione.** Segmenti di 100 ms, descrittore RSL in 31 bande di terzo d'ottava, un modello a misture gaussiane (GMM) addestrato su 1.788 campioni di 21 strumenti e voce (p. 50). Il suono dal vivo viene classificato come uno strumento e riceve la sua radiazione nella banda più forte (p. 53). Accuratezza 92 % sul set di prova, ma "Classification accuracy was not a primary artistic concern in the two compositions, however." (p. 50). Il risultato: "Subjectively, the classification nevertheless leads to plausible associations between sample timbres and radiation patterns." (p. 53), per esempio la Superball sulle corde gravi → tuba e contrabbasso, le conchiglie acute → oboe e violino (p. 53).
- **Filtrare in bande.** Tre bande, ciascuna con la propria radiazione: "Subjectively, spatial motion within three bands could be described as more complex and multifaceted, whereas spatialization with a single radiation pattern sounded more directional and abrupt." (p. 56). Con 31 bande il cambio da grano a grano si sentiva poco (p. 56).
- **Uno spazio delle direttività.** Con la correlazione sferica fra coppie di radiazioni (Carpentier e Einbond 2023) e l'MDS, gli autori costruiscono una mappa delle 41 direttività per una nota (fig. 8, p. 58), che raggruppa gli strumenti per tipo di radiazione (p. 57). Finora serve solo alla scelta prima di comporre; in futuro potrebbe addestrare un modello di regressione (p. 60).
- **Ascolto e sala.** Tutto è giudicato a orecchio: "subjective listening to the sounding result during rehearsals and performances was necessary to shape the spatial gestures in situ." (p. 54). Nella sala del Centre Pompidou il suono veniva percepito troppo dal fondo e il campo HOA è stato spostato verso il palco (p. 55). In *Prestidigitation* il pubblico si muove intorno all'IKO (p. 59).

## Cosa citare (e dove nella mia tesi)
Citazioni copiate dal testo estratto e ricontrollate con grep; pagine stampate.
- "In the machine-listening process, similarity is evaluated as proximity of audio descriptor values; and, as we argue above, our choice of descriptors has a decisive effect on the musical outcome." (p. 48) → §5.1 e §5.4: la scelta dei descrittori è già composizione. Si lega a "what is measured by “similarity” is not a neutral decision, but instead “aesthetically situated”" (p. 46, citando Gioti et al. 2022).
- "intentionally overlapped and fused so the listener cannot easily distinguish or segregate the sources." (p. 44) → §5.3 ("uno o molti"): un caso in cui la composizione cerca il polo "uno" fra reale e virtuale. La fusione si ottiene dando a ciò che è simile la stessa radiazione, non la stessa posizione.
- "Subjectively, the classification nevertheless leads to plausible associations between sample timbres and radiation patterns." (p. 53) → §5.3 e §5.8: un precedente di "timbro → forma spaziale" valutato solo a orecchio dal compositore. Utile per dire che cosa la regola aggiunge (una previsione esplicita che si può sbagliare).
- "Subjectively, spatial motion within three bands could be described as more complex and multifaceted, whereas spatialization with a single radiation pattern sounded more directional and abrupt." (p. 56) → §5.2 e §5.6: dividere un suono in bande e dar loro direzioni diverse cambia il carattere spaziale; tocca la fusione interna di un suono (il caso di Normandeau).
- Il browser delle direttività con MDS (p. 57, fig. 8 p. 58) → §5.1: gli stessi strumenti dello spazio timbrico (distanze di coppia, MDS) usati per costruire uno spazio delle *forme spaziali*. Mostra che una geometria si può costruire anche dal lato dello spazio.
- Lo scopo nel rapporto fra esecutore e computer: il computer reagisce "in a way that at times fuses or confuses them and at times underscores their difference." (p. 57) → §5.3: fusione e differenza come scelte del compositore, caso per caso, senza regola.

## Metodo riusabile
- **Prototipi in un ambiente di composizione assistita (OM#) con anteprima binaurale** prima della sala (p. 49). Lo stesso schema dello strumento del §5.4.
- **Correlazione sferica + MDS sulle direttività** (p. 57; `carpentier2023spherical` in `tesi.bib`, `da-leggere`): una distanza fra forme spaziali. Se la regola un giorno volesse confrontare la distanza di timbro con una distanza fra radiazioni (e non solo fra posizioni), il metodo c'è già.
- **Annotare i giudizi soggettivi come tali.** Gli autori scrivono sempre "subjectively" quando giudicano all'ascolto (pp. 53, 55, 56). Buona pratica per il registro delle decisioni (§5.5).

## Come si collega al mio lavoro
**È un precedente della regola? No, ma è il vicino più prossimo dal lato degli strumenti.** Il timbro decide lo spazio, come nella regola, ma in un altro modo:
1. La mappa è *per singolo suono*: il descrittore di ogni grano sceglie una classe di strumento e quindi una radiazione (p. 53). Non c'è una distanza fra due suoni che diventa una distanza nello spazio.
2. Lo spazio deciso è la *direttività* (come il suono irradia), non la *posizione*: tutti i grani escono dalla stessa cupola o dallo stesso IKO.
3. Lo scopo è uno solo, fondere reale e virtuale (p. 44). La regola di Lorenzo invece prevede i due versi: suoni vicini nel timbro vicini nello spazio (fusione), lontani lontani (separazione), più il "segno" (contraddizione voluta). Einbond e colleghi passano dalla fusione alla differenza solo a mano o lasciando fare all'improvvisazione del computer (p. 57).
4. Nessuna prova d'ascolto: solo giudizi del compositore e poche testimonianze (pp. 58-59).

Due elementi però sono vicini alla tesi. Primo, il paper usa la prossimità nello spazio timbrico come criterio esplicito (p. 46), e nella stessa frase associa timbri "simili" a radiazioni "simili" (la Superball → tuba, p. 53): è una corrispondenza fra somiglianza di timbro e somiglianza spaziale, anche se mediata dalla classe di strumento. Secondo, costruisce una geometria delle forme spaziali con le distanze di coppia (p. 57). Messi insieme, i due pezzi sono quasi la regola: manca solo il passo di collegare direttamente le due distanze. Gli autori non lo fanno. Per il §5.3 conviene citarlo come "il timbro sceglie la forma spaziale di ogni suono" e distinguerlo dalla regola "la distanza fra due timbri sceglie la distanza fra due suoni". Per la mappa del cap. 5: conferma la lacuna del 29 dic. Si aggiunge al gruppo "descrittori che collocano o formano il singolo suono" del paper ICST §2.1 ([[einbond2010]], [[einbond2017]], [[einbond2021instrumental]]).

## Gap / limiti (spazio che lascio io)
- Nessun rapporto fra suoni: ogni grano riceve la sua forma da solo.
- Solo direttività, nessuna regola sulla posizione o sulla distanza.
- Un solo scopo percettivo (fusione), mai verificato con ascoltatori; "Anecdotally" è la parola usata a p. 58.
- Database senza pianoforte né percussioni: la radiazione non imita lo strumento in scena (p. 50).
- La sala entra solo come correzione a orecchio (p. 55); il paper stesso dice che l'interazione con la sala "not the focus of this study" (p. 59).

## Bibliografia utile da inseguire
- Carpentier, T. e Einbond, A. 2023, "Spherical Correlation as a Similarity Measure for 3D Radiation Patterns of Musical Instruments", *Acta Acustica* 7, 40 (p. 60; già in `tesi.bib` come `carpentier2023spherical`, `da-leggere`, PDF aperto).
- Gioti, A.-M., Einbond, A. e Born, G. 2022, "Composing the Assemblage: Probing Aesthetic and Technical Dimensions of Artistic Creation with Machine Learning", *Computer Music Journal* 46(4): 1-19 (p. 60). La similarità "aesthetically situated".
- Hagan, K. L. 2017, "Textural Composition", *Computer Music Journal* 41(1): 34-45 (p. 60; già in `tesi.bib` come `hagan2017textural`).
- Shabtai, N. R. et al. 2017, database delle radiazioni di 41 strumenti, *JASA* 141(2): 1246-1256 (p. 61).
- Hohl, F. e Zotter, F. 2010, "Similarity of Musical Instrument Radiation-Patterns in Pitch and Partial" (p. 60).
- Zotter, F. et al. 2017, "A Beamformer to Play with Wall Reflections: The Icosahedral Loudspeaker", *Computer Music Journal* 41(3): 50-68 (p. 61).
