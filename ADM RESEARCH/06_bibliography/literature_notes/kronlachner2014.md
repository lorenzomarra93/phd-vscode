---
title: "Spatial Transformations for the Alteration of Ambisonic Recordings"
authors: "Kronlachner, M."
year: 2014
venue: "Tesi di master, Institut für Elektronische Musik und Akustik, Universität für Musik und darstellende Kunst Graz (relatore F. Zotter)"
citekey: kronlachner_warping
strand: [standard]
tags: [spatialization-tools, forward-bias, renderer-agnostic]
status: letto
pdf: "accesso aperto sul sito dell'autore: http://www.matthiaskronlachner.com/wp-content/uploads/2013/01/Kronlachner_Master_Spatial_Transformations_Mobile.pdf. Letti il 5 dic 2026: abstract, cap. 1 (pp. 1-2), §3.4 Warping (pp. 34-36), cap. 5 (p. 61); le derivazioni matematiche dei capp. 2-3 solo scorse."
related: ["[[kendall2010]]", "[[catena2024]]"]
---

# Kronlachner 2014, trasformazioni spaziali in Ambisonics

*Nota dell'agente (5 dic 2026, giro del pomeriggio). Testo citato nel cap. 4 (§4.5) e ancora senza nota: serve anche alla verifica delle citazioni del giro della sera.*

## In una frase
Una tesi di master dell'IEM di Graz estende agli ordini alti di Ambisonics le trasformazioni della scena nate per il primo ordine (rotazione, modifica direzionale del livello, *warping*) e le rende disponibili come plug-in (ambiX, mcfx), provati con Natasha Barrett, David Monacchi e Gerriet K. Sharma.

## Tesi / risultato centrale
Con una decodifica corretta la prospettiva di una scena Ambisonics non dipende dagli altoparlanti; quando serve cambiarla, farlo nel dominio Ambisonics è più difficile che spostare gli oggetti o gli altoparlanti, ma dà flessibilità e coerenza (abstract). La letteratura copriva quasi solo il primo ordine; una pubblicazione sosteneva che la *dominance* funziona solo lì (abstract). La tesi deriva una trasformazione generale nel dominio angolare e ne ricava le altre.

## Cosa citare (e dove nella mia tesi)
- Gli algoritmi servono "for correcting the spatial image in different playback venues without having to physically move loudspeakers" (p. 2). → §4.5: appoggia la frase "le adatta all'impianto e al tipo di sala" (obiezione del valutatore del 4 dic sulla giustificazione percettiva della calibrazione).
- "Warping describes an angular transformation for extending and narrowing the surround image. This effect is useful in order to adjust the width of a recorded sound scene or to compensate for playback situations with reduced coverage of the sphere" (p. 34). → §4.5.
- "Warping can be used to pull the surround image from the lower hemisphere towards the zenith and therefore move sound sources into the area covered by loudspeakers" (p. 34). → §4.6 e §4.8: è l'alternativa al taglio di $z$ per Atmos (24 posizioni su 48 sollevate sul piano, i tre Re della b. 1 in un solo punto). Un *warping* in elevazione conserverebbe l'ordine delle altezze invece di schiacciarle.
- La *forward dominance* di Gerzon come "azimuthal warping operation [...] for first-order Ambisonics in order to adjust the frontal-back balance", con un parametro λ (forward per 1 < λ < 2) (p. 35, formula 3.27, da Gerzon e Barton 1992). → §4.5: conferma la frase del capitolo su Gerzon e Barton.
- Zotter e Pomberger (2011) hanno descritto il *warping* per gli ordini alti; la tesi lo deriva "only for the elevation angle", e lo applica a qualunque direzione con una rotazione prima e dopo (p. 35). → §4.5: il capitolo dice che il *warping* angolare "estende agli ordini alti" la dominanza (Kronlachner 2014). Va bene, ma il primo a farlo è Zotter e Pomberger 2011, e la tesi di Kronlachner lavora in elevazione: per il fronte orizzontale serve la rotazione. Da segnalare alla verifica delle citazioni.
- Dopo il *warping* serve una correzione di livello: le regioni allargate suonano da più altoparlanti, quelle compresse "appear quieter without compensation" (p. 35). → §4.5: la calibrazione sui metadati non ha questo problema in sé, ma un renderer a oggetti con *spread* potrebbe averne uno simile.

## Metodo riusabile
L'idea di trattare ogni trasformazione come una mappa angolare invertibile e monotona (le curve di *warping* "monotonically rising", p. 35) è la stessa proprietà che il §4.5 chiede alla calibrazione: l'ordine delle direzioni su ogni lato si conserva. Si può citare come criterio formale.

## Come si collega al mio lavoro
La calibrazione del §4.5 è un *warping* azimutale fatto sui metadati invece che sul segnale. Kronlachner dà due cose al capitolo: la motivazione "impianto e sala" senza ricorrere alla percezione, e la soluzione standard al problema della semisfera, che il capitolo risolve con un taglio. Per il cap. 5 (D3) e il §7.3: le trasformazioni della scena sono già pensate come adattamento alla sala d'ascolto.

## Gap / limiti (spazio che lascio io)
Nessuna musica: le trasformazioni agiscono sulla scena intera e ignorano che cosa suona dove. Nessuna prova d'ascolto. La tesi lega la trasformazione alle regole (estremi fermi, lato conservato, eccezione per il picco di tensione).

## Bibliografia utile da inseguire
Gerzon e Barton 1992 (in `tesi.bib` come `gerzon_hdtv`); Zotter e Pomberger 2011 e Pomberger e Zotter 2011 (*warping* per gli ordini alti); Malham 2003; Chapman e Cotterell 2009 (trasformazioni Ambisoniche valide).
