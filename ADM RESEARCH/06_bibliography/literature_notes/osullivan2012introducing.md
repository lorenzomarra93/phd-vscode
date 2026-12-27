---
title: "Introducing CrossMapper: Another Tool for Mapping Musical Control Parameters"
authors: "O'Sullivan, Liam; Furlong, Dermot; Boland, Frank"
year: 2012
venue: "NIME 2012 (New Interfaces for Musical Expression), University of Michigan, Ann Arbor, 21-23 maggio 2012; Trinity College Dublin. DOI 10.5281/zenodo.1180554 (Zenodo, accesso aperto)"
citekey: osullivan2012introducing
strand: [compositivo]
tags: [spatialization-tools, rules-as-composition]
status: letto
pdf: "https://zenodo.org/records/1180555/files/nime2012_189.pdf (Zenodo, accesso aperto; scaricato il 27 dic 2026; 4 pp.). Letto per intero, bibliografia compresa. Il PDF non stampa i numeri di pagina degli atti: le pagine citate sono quelle del PDF (1-4)."
related: ["[[einbond2010]]", "[[einbond2017]]", "[[carpentier2015spat]]", "[[schwarz2007]]"]
---

# O'Sullivan, Furlong e Boland 2012, mappare i parametri muovendo dei nodi

*Nota dell'agente (27 dic 2026, pomeriggio). Serve al §5.4 (lo strumento *timbro e spazio*) e alla decisione aperta del log ICST §152.7: quali opzioni diventano cursori e come si presentano al compositore.*

## In una frase
Un articolo breve di NIME presenta CrossMapper, un prototipo per collegare ingressi di controllo (OSC, porta seriale) a parametri del suono: si trascinano nodi su uno schermo, anche multi-touch su Android, e la distanza fra i nodi decide il peso di ogni collegamento.

## Tesi / risultato centrale
Gli autori partono da un'idea nota: "It has been said that the character of an interactive music system is largely defined by the mapping of inputs to outputs" (p. 1). Poi fanno un passo in più. Se il mapping decide il carattere del sistema, cambiarlo può essere un atto musicale: "the question arose as to why the modification of mappings was not itself considered a creative task." (p. 2). Lo paragonano all'orchestrazione: "An analogy could be made to the process of instrumentation, but with more flexibility as to the mixing and scaling of parts to particular voices." (p. 2). Il prototipo somma gli ingressi con pesi che dipendono dalla posizione: "the relative weighting is inversely proportional to distance between nodes and is represented using the color of the connected inputs" (p. 3). La valutazione è appena iniziata: "The prototype version has just recently been completed and so evaluation is minimal at this stage." (p. 3).

## Cosa citare (e dove nella mia tesi)
- **Il mapping come scelta musicale.** "the question arose as to why the modification of mappings was not itself considered a creative task." (p. 2) e l'analogia con l'orchestrazione (p. 2). → §5.4 e §5.1: è un precedente, dal lato degli strumenti, dell'idea che progettare la regola sia comporre (`rules-as-composition`). Nel §5.4 serve a dire che anche la scelta di che cosa diventa cursore è una scelta di scrittura.
- **Poca pratica dietro l'idea.** "While mappings are seemingly used as musical elements, there has not been widespread examination of the idea in practice." (p. 2). → §5.4: nel 2012 il "mapping come musica" resta una proposta. Il registro delle decisioni del §5.5 è un modo di osservarlo nella pratica.
- **Il peso dato dalla distanza.** "the relative weighting is inversely proportional to distance between nodes" (p. 3). → §5.4: qui lo spazio dello schermo serve a regolare un mapping. Nel mio strumento è il contrario: il mapping regola lo spazio del suono. La somiglianza è nell'interfaccia: un gesto spaziale al posto di molti cursori.
- **La semplicità come vincolo dichiarato.** Le funzioni nuove (filtri di lisciatura, combinazioni) "These will be considered only if the simplicity of the interface presentation can be maintained" (p. 4). → §152.7: è lo stesso dubbio di Lorenzo davanti alle quattro opzioni v3g. Ogni cursore in più ha un costo per chi compone.
- **Il limite dei tool esistenti.** Quasi tutti "used mouse-based control for the specification and administration of mappings" (p. 2); in libmapper, se due ingressi vanno allo stesso parametro, "input streams are simply interleaved when connected to the same output." (p. 2). → §5.4: un esempio concreto di come la regola di combinazione (somma pesata, alternanza) cambia il risultato. Nel mio strumento la combinazione fra descrittori e assi è scritta nella regola, non lasciata al tool.
- **La valutazione quasi assente.** "Subjective comments on the system have been positive, particularly on the ability to manipulate mappings spatially." (p. 3). Non ci sono numeri, né utenti descritti. → §5.5 e §5.9: un caso tipico della letteratura NIME, dove lo strumento si presenta prima di essere messo alla prova. Il protocollo del §5.5 cerca di non ripetere questo limite.

## Metodo riusabile
- Il peso come funzione inversa della distanza fra nodi, con il colore che mostra il peso (p. 3). È un'idea di visualizzazione utile per il pannello: mostrare quanto ogni descrittore pesa su ogni asse.
- Più copie dello stesso ingresso, per poterlo regolare in modo indipendente su uscite diverse (p. 3).
- Ingressi calibrati con "auto-ranging" fra 0 e 1 (p. 3): è vicino alla calibrazione *fixed / auto / per sound* della v3g (log §152.8).

## Come si collega al mio lavoro
Lo strumento *timbro e spazio* collega descrittori del timbro a coordinate nello spazio. È un mapping, e il §5.4 deve dire chi decide quel mapping e con quali comandi. CrossMapper dà una formula semplice per la posizione di partenza: il mapping si può "suonare" e non solo programmare. Ma resta un'interfaccia generica, senza analisi del suono e senza spazio acustico. Si lega a [[einbond2010]] e [[einbond2017]] (mapping dai descrittori alla spazializzazione), a [[schwarz2007]] (spazi di descrittori) e a [[carpentier2015spat]] (i parametri percettivi di Spat come livello intermedio). In `tesi.bib` c'è anche `doornbusch2002composers`, che l'articolo cita (rif. [3]); `hunt2002mapping` (Hunt e Wanderley 2002) è un testo vicino, ma non è quello citato al rif. [5]. Per il §152.7 la nota offre un argomento: ridurre i cursori non è solo comodità, è una scelta su che cosa il compositore può cambiare durante il lavoro.

## Gap / limiti (spazio che lascio io)
- Nessuna valutazione con utenti: solo commenti positivi non descritti (p. 3) e prove di carico sul processore (p. 3).
- Nessun legame fra mapping e analisi del suono: gli ingressi sono sensori e controller, non descrittori del timbro.
- Nessuno spazio acustico: le uscite sono parametri OSC qualsiasi, non posizioni di sorgenti.
- L'idea del "mapping-as-music" è una speranza: "it is hoped that the interface design will lead to a broader exploration of mapping-as-music." (p. 3). Il mio lavoro la mette alla prova in un caso preciso (regola, mano, caso nel §5.5).

## Bibliografia utile da inseguire
- Hunt e Kirk 2000, *Mapping Strategies for Musical Performance* (rif. [5]); non è in `tesi.bib`, dove c'è invece Hunt e Wanderley 2002 (`hunt2002mapping`).
- Doornbusch 2002, *Composers' Views on Mapping in Algorithmic Composition* (rif. [3]), già in `tesi.bib` come `doornbusch2002composers`.
- Arfib et al. 2002, mapping con spazi percettivi come livello intermedio (rif. [1]).
- Momeni e Wessel 2003, modelli geometrici per controllare il materiale musicale (rif. [7]).
- Bencina 2005, la MetaSurface (rif. [2]).
- Verfaille, Wanderley e Depalle 2006, mapping per il controllo degli effetti audio (rif. [10]); `verfaille2006` è citato nella bozza del §5.4.

## Note dell'agente (27 dic 2026, pomeriggio)
Letto per intero dal PDF di Zenodo (testo estratto con pdftotext). Tutte le citazioni sono state controllate sul testo estratto, con la pagina del PDF. Il DOI 10.5281/zenodo.1180554 viene da `accademico.py cerca` (digest del 26 dic) e dal record Zenodo; la voce era già in `tesi.bib` (`osullivan2012introducing`, cap. 5): `stato` portato a `letta`.
