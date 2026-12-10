---
title: "Sweet [re]production: Developing sound spatialization tools for musical applications with emphasis on sweet spot and off-center perception"
authors: "Peters, N."
year: 2011
venue: "Tesi di dottorato, McGill University, Music Technology Area, Schulich School of Music (frontespizio: ottobre 2010; record del deposito: 2011). DOI 10.82308/41272"
citekey: peters2011sweet
strand: [standard, compositivo, percettivo]
tags: [spatialization-tools, renderer-agnostic, perceptual-eval]
status: letto
pdf: "06.2_technological_sources/PetersThesis-web.pdf (305 pp. del PDF, 228 pp. stampate più appendici). Letti il 10 dic 2026: indice, cap. 1, cap. 2 (conclusioni e tabelle), cap. 3 per intero, cap. 5 (§5.2, §5.3.5, §5.3.6, §5.6), conclusioni dei capp. 6 e 7, cap. 8 per intero. Le pagine sotto sono quelle stampate della tesi (pagina del PDF = stampata + 24)."
related: ["[[peters2011current]]", "[[peters2012]]", "[[otondo2008]]", "[[lossius2009]]", "[[catena2024]]", "[[garcia2015]]", "[[schacher2018]]", "[[kronlachner2014]]", "[[lee2017]]", "[[sciarrino_figure]]", "[[MOC_standard_tecnici]]", "[[MOC_filone_compositivo]]"]
---

# Peters 2010/2011, la tesi: dal compositore all'ascoltatore fuori centro

*Nota dell'agente (10 dic 2026, giro del mattino). Il cap. 2 è l'articolo del Computer Music Journal già schedato in [[peters2011current]]: qui riprendo solo quello che l'articolo non dice o dice in altro modo. La data: il frontespizio porta "October 2010", il deposito di McGill (e quindi `tesi.bib`) porta 2011.*

## In una frase
Una tesi in tre parti sulla tecnologia come mediatore fra compositore e ascoltatore: un sondaggio sui compositori, lo sviluppo di strumenti di spazializzazione (un modello a strati, SpatDIF, ViMiC in Jamoma) e quattro esperimenti sull'ascolto fuori dal punto ideale in un impianto 5.0.

## Tesi / risultato centrale
Peters parte da un modello a ecosistema: idea del compositore, tecnologia, esecuzione, risposta del pubblico (fig. 1.2, pp. 10–12). Lo scopo è "to inform and contribute to the research and development of spatial audio technology" (p. 2).

**Parte I.** Il sondaggio (52 compositori) mostra che gli strumenti nuovi si usano poco e che il pan della DAW domina (p. 217). Fra gli aspetti spaziali, quota, distanza e sorgenti dentro il pubblico sono i più importanti ma i meno soddisfatti (p. 216).

**Parte II.** Siccome nessun sistema basta a tutti, Peters propone un modello a sei strati ispirato al modello di rete OSI: dispositivi, astrazione dell'hardware, decodifica, codifica, descrizione della scena, authoring (fig. 3.1, p. 67). SpatDIF sta nello strato di descrizione della scena (pp. 69–71). ViMiC simula microfoni virtuali in una stanza virtuale; il cap. 5 ne mostra gli usi, anche in un film IMAX (pp. 108–109).

**Parte III.** Fuori dal punto ideale la resa peggiora in modo quasi radiale. Le tecniche microfoniche distanziate reggono meglio di Ambisonics (p. 218). Il peggioramento dipende soprattutto dalle differenze di livello fra gli altoparlanti (p. 220) e dal materiale musicale (pp. 218, 220).

## Cosa citare (e dove nella mia tesi)
- Il modello a strati. "The Encoding Layer produces encoded signals containing spatial information while remaining independent of and unaware of the speaker layout." (p. 68). Lo strato di descrizione della scena media fra authoring e resa "through an abstract and independent description about the spatial scene" (p. 69). → §2.6: è la stessa divisione che la tesi usa fra motore (authoring), ADM e ADM-OSC (descrizione della scena) e renderer. Utile come genealogia del principio "speaker agnostic" di [[catena2024]].
- Lo strato di authoring comprende "symbolic authoring tools, generative algorithms, and simulations of emergent behaviors (swarms or flock-of-birds)" (p. 69). → §4.1 e §2.6: il motore per regole del cap. 4 vive in questo strato. Peters mette nello stesso strato simbolico e generativo; la distinzione fra via per regole e via generativa la deve fare la tesi (vedi [[schacher2018]]).
- "Spatialization processes should be modularized according to the layered model when feasible." (p. 70). → §2.6.
- Il limite delle DAW: "A potential limitation might be imposed by the fact that automation in DAWs is generally represented as time-tagged streams of one-dimensional values, whereas spatial information is generally multidimensional." (p. 76). → §2.6 e §4.4: è la ragione per cui il motore scrive una terna `/adm/obj/n/xyz` per oggetto invece di tre corsie di automazione separate. Per il cap. 5 la bozza del §2.6 (7 dic) sceglie invece le automazioni nelle corsie di REAPER, perché si vedono e si correggono a mano: Peters indica il prezzo di quella scelta, e il §2.6 può nominarlo.
- In Jamoma un modulo di authoring permette "geometric transformations (e.g., scaling, skewing, rotation)" di tutta la scena (p. 74). → §4.4: R2 (scala uniforme) e R3 (traslazione verticale) sono trasformazioni di questo tipo. La differenza è che nel cap. 4 le guida la partitura (dinamica, registro), non una mano o un processo casuale.
- Nel sondaggio i compositori dispongono i suoni anche per "Spatial organization according to timbre, texture, musical function" e per "Planes, subspaces and hierarchical sound layers"; uno scrive "Strength of movements according to musical function: melody moves more than other sounds" (tab. 2.2, p. 34). Nelle conclusioni Peters riprende: i compositori organizzano le proprietà spaziali "according to timbre, texture, and musical function" (p. 227). → §2.1 e §4.1: la funzione musicale come criterio spaziale esiste già nella pratica, ma come scelta a mano, non come regola scritta.
- Quota. "Composers who work with elevation and height face the difficulty that loudspeakers are often configured in a horizontal-only arrangement" (p. 38). "The spatial aspects of “Elevated sound sources”, “Distance perception”, and “Virtual sound sources within the audience area” were found to be the most important, but the least satisfying." (p. 216). VBAP rende la quota ma non la distanza, WFS il contrario (p. 216). → §4.4 (R3 e l'altezza), §4.6 (il renderer tiene solo la metà alta): la quota è il desiderio più forte e il punto più debole degli strumenti già nel 2008.
- Notazione: solo due rispondenti su 52 hanno accettato di mandare un esempio di notazione spaziale (p. 217). → §2.1 e §4.1: la notazione dello spazio resta privata e rara.
- Timbro e spazio. Nella definizione ANSI del timbro (1973) Peters vede un'esclusione delle capacità spaziali dell'ascolto (p. 9, nota 4). Nella riflessione finale: "Can timbre perception be studied independently of spatial audio perception, and vice versa?" (p. 222). Nei modelli statistici del cap. 6 "the primary predictors are spectral and the secondary ones are based on spatial aspects" (p. 218), con il peggioramento sopra i 2,5 kHz (p. 218). → §2.3 e cap. 5.
- Materiale e posto d'ascolto. Le differenze di arrivo "have a stronger perceptual effect on percussive sound material than on sustained sound material" (p. 220). Peters cita Toole sul cinema: "Cinemas and home theatres are sometimes filled with as many seats as they can physically hold. We know that all of those seats are not equally good, but we try not to talk about it." (p. 17). → §3.7 e §7.3 (tema D): la stessa scena suona diversa nei posti di una sala, e in modo diverso per suoni diversi.
- Sul 5.1: "5.1 favors the frontal direction and has reduced capabilities for localizing virtual sources from the sides and back" (p. 65). → §3.5, D1: una ragione tecnica, oltre a quella di stile, della norma frontale di [[hoier2014]].
- Film. Per *Molecules to the MAX!* (IMAX, 2009) il fonico riceve da Maya un flusso OSC con le posizioni dei personaggi e spazializza con ViMiC; i microfoni virtuali seguono la camera. Così "the time-consuming need to create sound trajectories manually according to the picture’s perspective was eliminated." (p. 109). → §4.1 e §2.2: un precedente di posizioni ricavate da un'altra fonte (l'immagine) invece che disegnate a mano. Nel cap. 4 la fonte è la partitura.
- Proposta per il futuro: usare più tecniche di resa insieme, scelte per ogni sorgente (p. 227), e un sistema che consigli la tecnica adatta a un materiale e a una sala (p. 228). → §7.3.

## Metodo riusabile
Il modello a sei strati (fig. 3.1, p. 67) come griglia per descrivere la catena del portfolio: che cosa fa il motore, che cosa porta ADM-OSC, che cosa fa il renderer. Dal cap. 7: simulare in laboratorio i posti fuori centro separando livello, ritardo e direzione degli altoparlanti (pp. 18, 219). Si può riusare in piccolo in cupola all'ICST per sentire che cosa resta di una regola a 1–2 m dal centro.

## Come si collega al mio lavoro
Con [[peters2011current]] la tesi dà la parte empirica; con [[peters2012]] la parte del formato. Il cap. 3 è la base teorica di [[peters2012]] e del principio di separare authoring e resa, poi ripreso da ADM e da [[catena2024]]. Per §4.1 il punto forte è che Peters mette gli algoritmi generativi e simbolici nello stesso strato, senza dire da dove partono: la tesi aggiunge che la regola parte dalla partitura. Per §4.4 il modulo di trasformazione della scena di Jamoma (p. 74) e la scena come vettore e non come corsie separate (p. 76) sono due appoggi tecnici. [[kronlachner2014]] usa le stesse trasformazioni per correggere la scena fra sale. [[lossius2009]] (DBAP) viene dallo stesso gruppo Jamoma.

## Gap / limiti (spazio che lascio io)
È una tesi di ingegneria. Il compositore entra come utente da ascoltare, non come autore di regole. Non c'è nessuna partitura: Peters voleva esempi di notazione ma ne ha avuti due (p. 217). Gli esperimenti sono tutti in 5.0, senza quota e senza immagine (pp. 17, 227). Il film compare solo come caso d'uso (pp. 108–109). Nessun rapporto fra forma musicale e spazio. Il modello a strati non dice come scrivere il contenuto dello strato di authoring: è lo spazio della tesi.

## Bibliografia utile da inseguire
- Kendall, Peters e Geier 2008, ICMC (formato di scambio delle scene).
- Peters 2008, ICMC, *Proposing SpatDIF* (citato a p. 69).
- Pottier 1998 e Holo-Edit del GMEM (p. 74): traiettorie con strumenti di simmetria, proporzione, accelerazione.
- Wiggins 2004 (p. 68): portabilità del pezzo grazie alla separazione fra codifica e decodifica.
- Marentakis et al. 2008 (pp. 19, 222): angolo minimo udibile per sorgenti virtuali, più grande che per sorgenti reali.
- Meltzer et al. 2008 (p. 76): mixer a oggetti nelle DAW.

## Per la tesi
- §2.1: la funzione musicale come criterio spaziale c'è già nella pratica ("melody moves more than other sounds", p. 34), ma a mano.
- §2.6: modello a strati (p. 67); il motore sta nello strato di authoring, ADM-OSC nella descrizione della scena.
- §4.1: posizioni ricavate da un'altra fonte, non disegnate (IMAX, p. 109); lo strato di authoring non distingue regole e generazione (p. 69).
- §4.4: trasformazioni di tutta la scena (p. 74) e scena multidimensionale contro automazioni a una dimensione (p. 76).

## Per la domanda ICST §122 (proposta NON decisa)
- **Gerarchia (chi).** Nel sondaggio i compositori parlano di "hierarchical sound layers" e di movimenti più forti per la melodia (p. 34). È un appoggio dalla pratica per dare alla funzione di forma anche una gerarchia, cioè chi si muove e chi resta.
- **Figure di gruppo.** Il modulo di scena di Jamoma (scala, inclinazione, rotazione, p. 74) e Boids (p. 74) sono figure di gruppo già pronte in un ambiente di ricerca. Possono servire come riferimento per F-M (anello regolare, rotazione) accanto alla domanda a Johannes sull'Animator.
- **Quota.** Conferma la cautela: la quota è l'aspetto più voluto e meno riuscito (p. 216), e molte sale non hanno altoparlanti alti (p. 38). F-A (zenit) e F-M (piano sollevato) dipendono dalla sala più delle funzioni orizzontali.
- **Suoni a impulsi.** Fuori centro i ritardi danneggiano di più i suoni percussivi (p. 220). Per F-B (attacco forte fermo) conviene un punto stabile davanti, come nella proposta, perché un bang mosso o diviso su molti altoparlanti si sfoca per chi non sta al centro.
