---
title: "L'espace comme paramètre d'écriture à travers les dispositifs de spatialisation sonore"
authors: "Mercier, Maxence"
year: 2025
venue: "Tesi di dottorato (recherche-création), Université Côte d'Azur, 2025; HAL tel-05569518, 577 pp. nel PDF"
citekey: mercier2025espace
strand: [compositivo, notazione]
tags: [spatialization-tools, rules-as-composition, spectral-descriptors, diffusion]
status: letta
pdf: "https://theses.hal.science/tel-05569518v1/file/2025COAZ2045.pdf (HAL, accesso aperto; scaricato il 25 dic 2026). Lettura parziale e mirata il 25 dic 2026: résumé e abstract (pp. 9-10), indice, cap. 3 per le parti iniziali e finali (§3.1-3.2, pp. 109-110; §3.7.3-3.8, pp. 125-127), cap. 10 (§10.1, pp. 292-293; §10.2, pp. 312-315; fine §10.2 e §10.3, pp. 333-334). Non letti la storia (cap. 2), i capitoli su Romitelli e Risset, il portfolio. Le pagine sono quelle stampate (PDF = stampata + 1)."
related: ["[[carpentier2024orchestrating]]", "[[smalley2007]]", "[[ellberger2014ssmn]]", "[[merlier2018]]", "[[bosma2005documentation]]", "[[tedesco2026sustainability]]"]
---

# Mercier 2025, lo spazio come parametro di scrittura

*Nota dell'agente (25 dic 2026, giro della sera, coda di riserva §11.1, capitolo 1). Il titolo è quasi la frase-tesi di Lorenzo: per questo va conosciuta prima di un valutatore. Letta in parte: è una tesi in recherche-création di 577 pagine con molto portfolio.*

## In una frase
Una tesi in ricerca-creazione che tratta lo spazio come parametro di scrittura "perceptif et opératoire": rilegge la storia della musica spaziale, fa archeologia del software (Romitelli, Risset), presenta due programmi propri (Sound Trajectory per comporre lo spazio, inPlace per analizzare le scene immersive) e un portfolio di opere.

## Tesi / risultato centrale
Tre risultati dichiarati: "l'espace comme paramètre d'écriture perceptif et opératoire ; la temporalité non linéaire comme principe dramaturgique ; et les archives, institutionnelles ou logicielles, comme ressources actives de création" (résumé, p. 9). Sulla notazione: lo spazio, "cinquième paramètre du son" per Boulez, resta sulla carta solo "sous la forme d'un proxy" (p. 109); il digitale lo rende "explicite, littérale et programmable", e la curva d'automazione o il patch "ne décrivent pas seulement l'espace, mais le modélisent et le génèrent" (p. 126). L'opera spaziale diventa "un écosystème de documents et de processus" (p. 125).

## Cosa citare (e dove nella mia tesi)
- "La littéralité de l'espace, sous forme de description exhaustive et reproductible des positions et des trajectoires sonores, demeure une dimension cachée, implicite, qui ne peut qu'effleurer la surface de la partition traditionnelle." (p. 109) → §4.1: la scrittura dello spazio sulla carta è indiretta. Le regole del cap. 4 sono un altro modo di renderla esplicita.
- "La courbe d'automation dans une DAW et, plus encore, le patch dans un environnement de programmation visuelle, constituent de nouvelles formes d'écriture qui ne décrivent pas seulement l'espace, mais le modélisent et le génèrent" (p. 126) → §4.1 e §7.4: la regola come scrittura. Vicino a "progettare le regole è comporre".
- "L'œuvre spatiale contemporaine ne repose pas sur un « texte » unique et monolithique contenu dans une partition. Elle est devenue un écosystème de documents et de processus" (p. 125) → §7.4: conservare l'opera vuol dire conservare anche i processi. Si lega a [[bosma2005documentation]] e [[tedesco2026sustainability]].
- Sound Trajectory: la posizione sulla traiettoria è un solo valore in percentuale, automatizzato dalla DAW; "Ce type de contrôle très simple permet une écriture intuitive, « à l'oreille »" (p. 293). Il motore ambisonico usa la libreria dell'ICST di Schacher e Kocher (p. 292); il programma è usato "musique, cinéma, installation, jeu vidéo" (p. 292). → §4.1 e §2.4: uno strumento vicino, con l'ICST di mezzo, ma la posizione la decide sempre la mano del compositore.
- inPlace: il "corrélateur cinétique" calcola per ogni banda di frequenza il baricentro energetico della scena, pesando le FFT delle tracce con le posizioni fisse delle sorgenti (p. 314). Il baricentro è "une métaphore perceptive" (p. 314) e rappresenta "la cinétique des masses spectrales perçue, et non [...] la cinématique réelle des sources physiques" (p. 315). → §5.1 e §5.5: è il percorso inverso di quello del cap. 5. inPlace legge lo spettro nello spazio; il sistema di Lorenzo ricava lo spazio dallo spettro. Va citato come il confronto più vicino.
- inPlace "a vocation à devenir un générateur de matériaux pour la création musicale", con dati reiniettati "pour alimenter une spatialisation adaptative" (p. 315); l'uso generativo resta potenziale (p. 333). → §5.5: l'idea di chiudere il cerchio dall'analisi allo spazio c'è, ma non è sviluppata.

## Metodo riusabile
La "méta-partition spatiale" (p. 333): trascrizioni con inPlace di brani propri e altrui (Brant, Risset, Romitelli, Xenakis *Persephassa*) negli allegati digitali. Un modello per documentare le uscite del sistema nel cap. 5 o per confrontare un brano con la sua disposizione nello spazio.

## Come si collega al mio lavoro
È la tesi recente più vicina per titolo e per strumenti: Ambisonics con la libreria ICST, ToscA di Carpentier per collegare la DAW (p. 293), uno strumento di composizione e uno di analisi spettro-spaziale. Ma va nella direzione opposta: la posizione si disegna a mano (traiettorie, zone di Voronoi, p. 334) e lo spettro serve per *leggere* la scena, non per *decidere* lo spazio. Il film compare solo fra gli usi di Sound Trajectory (p. 292). Conferma la lacuna della mappa del cap. 1: lo spazio come scrittura è ben studiato nella musica da concerto e nelle installazioni, non nella musica per l'immagine. Vicina a [[carpentier2024orchestrating]] (stessa rete IRCAM e strumenti), [[smalley2007]], [[merlier2018]].

## Gap / limiti (spazio che lascio io)
- Nessuna regola che ricavi la posizione dal materiale o dal rapporto fra due suoni: il legame suono-spazio va dallo spazio allo spettro (analisi), non dallo spettro allo spazio (scrittura).
- Nessuna prova d'ascolto del baricentro, presentato come metafora percettiva (p. 314).
- Nessun lavoro su ADM o sui formati a oggetti per la consegna.
- Lettura parziale: i capitoli storici e il portfolio non sono stati letti.

## Bibliografia utile da inseguire
- Mercier e Trubert 2025, "Les invariants variables de l'espace sonore", in Chatelet (dir.), *Pour d'autres espèces d'espaces* (Hermann, 2025) (p. 312).
- Schacher e Kocher 2006, *Ambisonics Spatialization Tools for Max/MSP* (ICMC), citato a p. 292: la libreria ICST.
- Fariji 2023, "La spatialisation musicale", in *Fragments accordés* (Diacritiques), DOI 10.4000/books.diacritiques.7453 (nota 179, p. 109; entrata il 25 dic sera come `fariji2023spatialisation`).
- Klatzky 1998 sulle rappresentazioni egocentriche e allocentriche (p. 313).
