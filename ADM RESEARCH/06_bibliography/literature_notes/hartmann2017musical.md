---
title: "Musical Feature and Novelty Curve Characterizations as Predictors of Segmentation Accuracy"
authors: "Hartmann, M.; Lartillot, O.; Toiviainen, P."
year: 2017
venue: "SMC 2017, Proceedings of the 14th Sound and Music Computing Conference, Aalto, pp. 365–372, doi:10.5281/zenodo.1401964"
citekey: hartmann2017musical
strand: [analitico, percettivo]
tags: [spectral-descriptors, perceptual-eval]
status: letto
pdf: "https://jyx.jyu.fi/bitstreams/0737a2ae-020a-4d18-ba43-f45fe1cd250e/download (versione accettata, CC BY 3.0; 9 pagine PDF, copertina più 8 di testo). Letto per intero l'11 dic 2026"
related: ["[[olsen2016]]", "[[mcadams2022]]", "[[organised_space]]"]
---

# Hartmann, Lartillot e Toiviainen 2017, quando una curva di novità predice i confini

*Nota dell'agente (11 dic 2026, giro del mattino, modulo B).*

Nota sulle pagine: ho letto la versione accettata dell'archivio di Jyväskylä, che "may differ from the original in pagination" (copertina). Non ha numeri di pagina. Cito per sezione e, tra parentesi, la pagina del PDF. Per i numeri di pagina degli atti (pp. 365–372) serve la versione pubblicata.

## In una frase
Gli autori confrontano curve di novità (Foote 2000), calcolate su cinque descrittori audio, con la densità dei confini segnati da 18 musicisti su sei brani, e cercano quali proprietà del descrittore e della curva predicono quando il confronto riesce.

## Tesi / risultato centrale
L'accuratezza cambia molto da brano a brano e da descrittore a descrittore: "Interestingly, no single novelty feature successfully predicted perceptual boundary density for all stimuli." (sez. 3.1, PDF p. 5). Per altezza e ritmo la curva funziona meglio quando il descrittore cambia poco da un istante all'altro (Feature Flux basso) e quando i picchi di novità sono lontani fra loro (MDSP alto). In sintesi: "According to the results, segmentation accuracy increases for stimuli with milder local changes and fewer novelty peaks." (abstract, PDF p. 2). Il timbro va al contrario: più variabilità locale, più accuratezza (sez. 3.2, PDF p. 6). Le correlazioni non sono significative a p < .05 (sez. 3.2, PDF p. 6); gli autori le leggono come tendenze. La spiegazione è gestaltica: chi ascolta segue le dimensioni che cambiano di rado, e un cambio raro chiude un gruppo (sez. 4.3–4.4).

## Cosa citare (e dove nella mia tesi)
- "Interestingly, no single novelty feature successfully predicted perceptual boundary density for all stimuli." (sez. 3.1, PDF p. 5). → §7.1: nessun descrittore porta da solo la forma. È lo spazio per chiedersi se la posizione possa essere uno dei descrittori, in alcuni brani e non in altri.
- "listeners may tend to focus on musical dimensions that do not change often." (sez. 4.4, PDF p. 9). → §7.1: ipotesi diretta per lo spazio. Una scena che si muove sempre (traiettorie continue) non dovrebbe segnare confini; un cambio di disposizione raro e netto sì. Si lega al contrasto segmentale di McAdams ([[mcadams2022]]).
- La performance dell'analisi di struttura "heavily may depend more on musical stimuli than on the algorithm used or the choice of parameters" (sez. 4.1, PDF p. 7, ripresa da Peiszer et al. 2008). → §7.1 e §7.2: il confronto va fatto brano per brano e film per film, non come media su tutto il corpus.
- Il limite dichiarato: "the number of segmented stimuli does not suffice to draw solid conclusions about the correlates of segmentation accuracy; this should be considered a major methodological caveat." (sez. 4.4, PDF p. 8). → §7.1, limiti: con pochi brani (lo studio ICST, gli schizzi, il pilota *Sicario*) la misura spaziale dà indizi, non prove.
- Il rischio di circolarità: "it is not surprising that music exhibiting clear discontinuity between large sequences of homogeneity for a given feature will yield higher segmentation accuracy for that feature." (sez. 4.4, PDF p. 8). → §7.1: se le regole del cap. 4 producono blocchi spaziali omogenei sui confini della partitura, la curva spaziale coinciderà con la forma per costruzione. Va detto prima di leggere il risultato come "lo spazio porta forma".
- Raccolta dei confini con molti ascoltatori e curva di densità (KDE) invece dei confini di un solo annotatore (sez. 1 e 4, PDF pp. 2–3, 7). → §3.3 e §3.5 (D4, confini): un modello per il metodo misto, con l'annotazione degli ascoltatori come termine di confronto.

## Metodo riusabile
È il metodo da provare sui metadati ADM per il §7.1. Passi del paper (sez. 2, PDF pp. 4–5):
1. Confini: 18 musicisti segnano i confini in Sonic Visualiser, in modo non in tempo reale; densità con KDE, banda di 1,5 s.
2. Descrittori: cinque (Subband Flux, Fluctuation Patterns, Chromagram, Key Strength, Tonal Centroid) con MIRtoolbox 1.6.1.
3. Novità: matrice di autosimilarità con distanza del coseno, convoluzione con un kernel a scacchiera gaussiano di mezza larghezza 11 s; si tagliano 6,4 s ai due estremi.
4. Accuratezza: correlazione fra curva di novità e densità dei confini, trasformazione z di Fisher, gradi di libertà effettivi per l'autocorrelazione (Pyper e Peterman 1998).
5. Predittori: Feature Flux (distanza euclidea media fra frame successivi del descrittore) e MDSP (distanza media fra picchi di novità, in secondi).

Adattamento (mia proposta, non nel paper): al posto del descrittore audio uso una matrice ricavata dai metadati ADM, un vettore per frame con azimut, elevazione, distanza ed estensione di ogni oggetto (o misure di rapporto fra oggetti, cfr. §4.7). Poi stessa matrice di autosimilarità, stessa curva di novità, confronto con due riferimenti: i confini formali della partitura e la densità dei confini segnati dagli ascoltatori. Il Feature Flux dei metadati dice in anticipo se la curva spaziale ha senso: con traiettorie sempre in moto la curva sarà rumorosa. La correzione per l'autocorrelazione serve anche qui, perché posizioni interpolate sono molto autocorrelate. Lo strumento del §5.4 e la pipeline del §2.6 hanno già i dati per farlo.

## Come si collega al mio lavoro
È la voce di metodo della prima lacuna del cap. 7 (mappa dell'8 dic sera): la ricerca sulla segmentazione ha gli strumenti ma non prova mai lo spazio. Qui tutti i descrittori sono di timbro, ritmo e altezza; l'ascolto è in cuffia (sez. 2.1.3, PDF p. 4). La domanda del §7.1 ("lo spazio porta forma o la segue?") diventa una misura: una curva di novità spaziale che si correla ai confini meglio o peggio delle curve di timbro e altezza dello stesso brano. Con [[olsen2016]] condivide il metodo misto (ascoltatori più descrittori); con [[organised_space]] la domanda sullo spazio come portatore di forma.

## Gap / limiti (spazio che lascio io)
- Nessun descrittore spaziale; ascolto in cuffia; solo musicisti (sez. 4.4).
- Sei brani di due minuti, tutti strumentali; nessuna correlazione significativa a p < .05.
- I risultati valgono per un kernel lungo (11 s), cioè per confini di sezione, non di frase.
- Il metodo premia per costruzione i blocchi omogenei (sez. 4.4): per lo spazio a regole il problema è più forte, perché le regole stesse possono creare i blocchi.

## Bibliografia utile da inseguire
Foote 2000 (curva di novità); Hartmann, Lartillot e Toiviainen 2016a (stessi brani, molte curve, *Journal of New Music Research*) e 2016b (`hartmann2016multi`, *Music Perception* 34(2)); Mendoza Garay 2014, tesi di master su segmentazione e mimesi nella musica elettroacustica acusmatica (unico caso vicino al mio repertorio); Pauwels, Kaiser e Peeters 2013 e Pearce e Wiggins 2006 (metodi probabilistici come alternativa); Müller, Chew e Bello 2016 (Dagstuhl, analisi computazionale della struttura).
