---
title: "Sound Shapes and Spatial Texture: Frequency-Space Morphology"
authors: "James, Stuart (nel PDF: \"James Stuart\"; in tesi.bib: Stuart, James)"
year: 2014
venue: "Proceedings ICMC|SMC|2014 (International Computer Music Conference e Sound and Music Computing Conference), Atene, 14-20 settembre 2014, a cura di A. Georgaki e G. Kouroupetroglou, vol. 2, pp. 1437-1443. doi:10.5281/zenodo.850885."
citekey: stuart2014sound
strand: [compositivo]
tags: [spatialization-tools, diffusion]
status: letta
pdf: "http://speech.di.uoa.gr/ICMC-SMC-2014/images/VOL_2/1437.pdf (PDF degli atti, accesso aperto, indicato da OpenAlex e da accademico.py aperto; scaricato il 21 dic 2026). Letto per intero il 21 dic 2026, bibliografia compresa. 7 pagine, con i numeri degli atti stampati (1437-1443): le pagine sotto sono quelle. Altre copie indicate: Zenodo 850885 e 850886, Research Online ECU (ecuworkspost2013/72), non aperte."
related: ["[[james2013timbral]]", "[[timbre_spatialisation]]", "[[normandeau2009_annotazioni]]", "[[kimboyle_spectral]]", "[[topper2002]]", "[[lossius2009]]", "[[smalley1997]]", "[[catena2024]]", "[[MOC_filone_compositivo]]"]
---

# James 2014, forme sonore e tessitura spaziale con i terreni d'onda

*Nota dell'agente (21 dic 2026, pomeriggio, modulo B). Prima nota su questa voce. Stuart 2014 è citato nella bozza del §2.3 (5 dic) e nelle fonti del §5.1 solo dall'abstract: ora il testo è letto. Sul nome: il PDF stampa "James Stuart" (email sgj@...), `tesi.bib` ha cognome Stuart. La nota [[james2013timbral]] chiama l'autore Stuart James, sempre Edith Cowan University, sempre wave terrain e spazializzazione timbrica. Con buona probabilità è la stessa persona e il cognome è James: da verificare prima di correggere `tesi.bib` e il testo ("Stuart 2014" diventerebbe "James 2014").*

## Riferimento completo
James, S. (2014). Sound shapes and spatial texture: Frequency-space morphology. In A. Georgaki & G. Kouroupetroglou (a cura di), *Proceedings of the International Computer Music Conference and Sound and Music Computing Conference (ICMC|SMC 2014)*, Atene, vol. 2, pp. 1437-1443. https://doi.org/10.5281/zenodo.850885

## In una frase
James usa la sintesi per terreni d'onda (wave terrain synthesis) come sistema di controllo per la spazializzazione timbrica: una traiettoria che scorre su una superficie produce, a frequenza audio, le funzioni che decidono quali bande dello spettro vanno in quale altoparlante.

## Tesi / risultato centrale
- **Il problema.** Spazializzare lo spettro bin per bin vuol dire controllare migliaia di parametri. I lavori precedenti (Lippe e Settel, Topper e altri, Torchia e Lippe, Keyes, Barreiro, Kim-Boyle) concludono che servono modi migliori per governarli (p. 1437).
- **Il punto di partenza.** Normandeau e le sue opere con filtri passa-banda mandati ad altoparlanti diversi (p. 1437). James lega "spectral diffusion" e "timbre spatialisation" a spettromorfologia e spaziomorfologia (Smalley) e cita Xenakis (cicale, folle) per la morfologia delle "sound shapes" (p. 1437).
- **Tre strategie di mappatura** (pp. 1438-1440).
  1. Traiettoria circolare: l'angolo dà l'azimut, la distanza dal centro dà la distanza, l'altezza del terreno dà il bin di frequenza (p. 1438). Lo stesso bin può finire in molti posti, quindi i dati vanno "ripiegati" sugli altoparlanti reali (p. 1438).
  2. La curva prodotta dal terreno usata direttamente come funzione di filtro (SPF), sfasata e finestrata per ogni altoparlante. È la più efficiente e la più liscia (p. 1439). Con un terreno inclinato gli acuti vanno da una parte e i gravi dall'altra (p. 1439).
  3. Una via di mezzo: colori diversi per bin diversi, istogramma dei colori per ogni tratto di traiettoria, uno per altoparlante. Il rapporto fra immagine e spettro diventa più intuitivo, e ruotare il terreno ruota la scena (p. 1440).
- **Navigare fra traiettorie.** Per passare da una traiettoria all'altra (cerchio, quadrato, spirale, attrattore di Hénon) James adatta il DBAP di Lossius: non per diffondere una sorgente su più altoparlanti, ma per mescolare più ingressi in un'uscita a potenza costante (pp. 1440-1441). Propone di ordinare le traiettorie per periodicità e per classe di omotopia (p. 1440).
- **Limiti tecnici dichiarati.** Le matrici Jitter danno uno scalino a ogni cambio di fotogramma quando cambia il terreno; un buffer circolare e l'interpolazione lo riducono (pp. 1441-1442). La percezione segue il terreno disegnato solo in parte (p. 1439).
- **La valutazione** è la capacità di chi suona di prevedere timbro, forme, gesto spaziale e aspetti psicoacustici (p. 1438). Non c'è una prova d'ascolto. L'esempio finale è un sistema a 8 altoparlanti (p. 1442).

## Cosa citare (e dove nella mia tesi)
Citazioni copiate dal testo estratto; pagine degli atti.
- "Timbral Spatialisation is a technique that requires the control of potentially thousands of separate frequency bins, and for larger speaker arrays the number of relevant parameters increases." (p. 1438) → §2.3 e §5.1: il costo della linea "un suono, le sue parti". Il cap. 5 lavora su pochi suoni interi e pochi rapporti, non su migliaia di bin.
- Sui lavori precedenti: "conclusions from this research generally indicate a need for alternative and more effective solutions for governing the spatial distribution of spectra." (p. 1437) → §2.3: la letteratura sulla spazializzazione spettrale parla soprattutto di controllo. È un appoggio per dire che il problema aperto è come governare, non come distribuire.
- L'obiettivo: "not only with the intent on controlling the nature of the way different frequency bands are localized, but how timbre is distributed and governed across respective speaker channels." (p. 1437) → §2.3 e §5.4: lo spazio qui è un modo di distribuire il timbro di un suono. Nel cap. 5 la direzione è opposta: il timbro misurato decide lo spazio.
- "When the terrain is tilted, and curvature is applied as found in Figure 1, there is a perceived effect of high frequency moving to one side, and low frequency to the other." (p. 1439) → §5.4: l'esempio più semplice di frequenza → posizione. Va detto che è un effetto descritto dall'autore, non misurato.
- "Whilst this method is effective in creating evolving timbral shapes, the perceived change does not always correlate exactly with the wave terrain pictured in the interface window." (p. 1439) → §5.4 e §5.8: anche qui ciò che si vede nell'interfaccia e ciò che si sente non coincidono. È lo stesso tipo di scarto che il §5.8 cerca fra analisi e ascolto.
- Nota 1, sulla somma delle bande: "This is stated without taking into consideration other variable factors such as speaker frequency response, room acoustics, the Haas effect, air absorption, and the non-linearities of the Pinna, head and shoulders." (p. 1440) → §5.8: la sala e l'orecchio sono messi fuori dal modello. Il §5.8 (D3) li mette al centro.
- "Intuiting frequency-space morphology largely depends on the visualisation provided for the performer." (p. 1442) → §5.4: anche per James il pannello fa parte dello strumento.

## Metodo riusabile
Poco di diretto, perché il cap. 5 non scompone lo spettro. Due idee si possono tenere. (1) Usare DBAP per mescolare fra più stati di controllo a potenza costante, invece che fra altoparlanti (pp. 1440-1441): può servire per passare in modo continuo fra due disposizioni nello strumento *timbro e spazio*; è una lettura nostra. (2) Il colore come chiave fra immagine e spettro (p. 1440; p. 1442) per il pannello del §5.4.

## Come si collega al mio lavoro
- **§2.3.** Sta nel passo "distribuire lo spettro nello spazio", dopo [[timbre_spatialisation]] (Normandeau) e [[kimboyle_spectral]], prima di Catena. La frase della bozza del 5 dic ("usa la sintesi per terreni d'onda per muovere le bande di frequenza nello spazio e parla di morfologia frequenza-spazio") è confermata dal testo. Si può aggiungere che il centro del lavoro è il controllo di molti parametri (p. 1437; p. 1438).
- **§5.1 e §5.4.** È un esempio puro della linea "un suono, le sue parti": lo spazio decompone un suono. Il cap. 5 fa un'altra cosa: tiene i suoni interi e mette in relazione la loro distanza di timbro con la distanza nello spazio. James non misura il timbro con descrittori: la frequenza del bin basta.
- **Tema B (progettare le regole è comporre).** Il terreno e la traiettoria sono una regola che chi suona sceglie e deforma (pp. 1441-1442). È vicino all'idea di comporre il sistema di controllo, ma in James la regola si suona dal vivo, non si scrive prima.
- Insieme a [[james2013timbral]] (non ancora letta) e a [[topper2002]], citato qui come precedente (p. 1437).

## Gap / limiti (spazio che lascio io)
- Nessuna prova d'ascolto: la valutazione è il giudizio di chi suona (p. 1438).
- Un solo suono alla volta: nessun rapporto fra suoni diversi, che è il centro del cap. 5.
- Nessun descrittore di timbro: la posizione dipende dal bin di frequenza, non da qualità come brillantezza o rumorosità.
- La sala e l'impianto sono messi fuori dal modello (nota 1, p. 1440).
- Niente musica per film, niente formati a oggetti.
- Piccole incongruenze nel testo: "In 1995 the author suggests" (p. 1438) e "Twenty years earlier" detto di Lippe 1993 rispetto a Normandeau 2001-2009 (p. 1437). Non citare queste date senza controllo.

## Bibliografia utile da inseguire
- Topper, D., Burtner, M., Serafin, S. (2002). Spatio-Operational Spectral (S.O.S.) Synthesis. *DAFx-02*, Amburgo. C'è già la nota [[topper2002]].
- Torchia, R., Lippe, C. (2004). Techniques for multi-channel real-time spatial distribution using frequency-domain processing. *NIME 2004*, Hamamatsu.
- Lippe, C., Settel, Z. (1999). Low dimensional audio rate control of FFT-based processing. *7th Biennial Symposium on Arts and Technology*, Connecticut College.
- Kim-Boyle, D. (2006). Spectral and granular spatialization with Boids. *ICMC 2006*, New Orleans.
- Barreiro, D. (2010). Considerations on the handling of space in multichannel electroacoustic works. *Organised Sound* 15(3), 290-296.
- Keyes, C. (2004). Three approaches to the dynamic multichannel spatialization of stereo signals. *ICMC 2004*, pp. 325-329.
