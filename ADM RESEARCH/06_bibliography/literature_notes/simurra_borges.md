---
title: "Analysis of Ligeti's Atmosphères by Means of Computational and Symbolic Resources"
authors: "Simurra, Ivan; Borges, Rodrigo"
year: 
venue: "rivista 'psalles' n. 15, pp. 369–394 (anno da verificare)"
citekey: simurra
strand: [analitico, compositivo]
tags: [spectral-descriptors, dataset, python-tool]
status: letto
pdf: "06.1_musicological_sources/psalles,+15+-+Ivan+Simurra+Rodrigo+Borges+p.+369-394.pdf"
related: ["[[MOC_filone_analitico]]", "[[MOC_filone_compositivo]]", "[[bauer_ligeti]]", "[[librosa]]"]
---

# Analysis of Ligeti's Atmosphères by Means of Computational and Symbolic Resources

> ⚠️ Metadati stub: anno **da verificare** (rivista *psalles* n.15). Rilevanza soprattutto **metodologica** per il filone analitico: combina descrittori audio + analisi simbolica della partitura, come la mia pipeline I3DA.

## In una frase
Analisi musicale di *Atmosphères* (1961) di Ligeti che combina informazione simbolica estratta dalla partitura e descrittori audio estratti dalla registrazione, usando clustering e la **novelty curve** spettrale per segmentare la struttura.

## Tesi / risultato centrale
Metodo empirico-computazionale: la novelty curve calcolata dal contenuto spettrale si associa a **cinque cluster**; dal lato simbolico emergono tre feature guida: **(a) cambi di strumentazione, (b) diverse collocazioni cromatiche dell'insieme di altezze, (c) fluttuazioni dinamiche di intensità**. Lega il timbro globale all'intreccio delle caratteristiche dei singoli strumenti.

## Cosa citare (e dove nella mia tesi)
- La **combinazione partitura simbolica + descrittori audio** come metodo di analisi → precedente metodologico diretto della mia pipeline I3DA (chroma + dinamica + registro). [[project_paper_i3da_architecture]].
- La **novelty curve + clustering** per segmentare un brano → tecnica riusabile per segmentare scene/sezioni prima del mapping spazio.
- Le tre feature (instrumentation / pitch-class set location / dynamics) → conferma che pochi descrittori ben scelti bastano a strutturare l'analisi; allineato alla mia scelta di chroma+dyn+register.
- Caso **Ligeti** (timbro globale, micropolifonia) → ponte con [[bauer_ligeti]]; doppio sguardo (analitico-computazionale qui, teorico-cognitivo lì) sullo stesso autore.

## Metodo riusabile
Pipeline: estrai descrittori spettrali (cfr. librosa [[librosa]]) → novelty curve → clustering per segmentazione → allinea con feature simboliche della partitura. Quasi identico nello spirito al mio workflow; da citare come metodo affine ma applicato all'analisi timbrica, non spaziale.

## Come si collega al mio lavoro
È il gemello metodologico sul versante **timbro** di ciò che io faccio sul versante **spazio**: stessa logica score↔audio descriptors↔clustering. Mi serve per giustificare la mia metodologia e per dichiarare la differenza (io aggiungo la dimensione spaziale/ADM e il contesto film).

## Gap / limiti (spazio che lascio io)
Analizza il timbro, non lo spazio; nessun object-based/ADM, nessuna dimensione spaziale né film; una sola opera orchestrale. Lo spazio resta fuori.

## Bibliografia utile da inseguire
Librosa / MIR per descrittori audio [[librosa]]; letteratura su novelty curve e structural segmentation (Foote); studi su *Atmosphères* e timbro globale; descrittori timbrici (centroid, ecc.).
