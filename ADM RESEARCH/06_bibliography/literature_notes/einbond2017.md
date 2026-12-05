---
title: "Mapping the Klangdom Live: Cartographies for Piano with Two Performers and Electronics"
authors: "Einbond, A."
year: 2017
venue: "Computer Music Journal 41(1), 61-75, doi:10.1162/comj_a_00397"
citekey: einbond2017mapping
strand: [compositivo]
tags: [spatialization-tools, spectral-descriptors, rules-as-composition]
status: letto
pdf: "accesso aperto, City Research Online: https://openaccess.city.ac.uk/id/eprint/17394/ (versione pubblicata); letto per intero il 5 dic 2026."
related: ["[[schwarz2007]]", "[[ghisi2017]]", "[[wessel1979]]", "[[topper2002]]"]
---

# Einbond 2017, *Cartographies* e la spazializzazione per corpus

*Nota dell'agente (5 dic 2026, giro del pomeriggio). Voce nuova di `tesi.bib`; segnalata da Lorenzo il 5 dic in `letteratura_compositiva_2026-12-05.md`.*

## In una frase
Un compositore racconta come ha spazializzato l'elettronica di *Cartographies* (2014, pianoforte a due esecutori ed elettronica) sulla cupola di 43 altoparlanti dello ZKM con tre modelli: proiettare l'interno del pianoforte, spazializzare grani di pianoforte secondo i loro descrittori, far muovere tracce indipendenti.

## Tesi / risultato centrale
Il secondo modello, la spazializzazione per corpus (CataRT), mette ogni grano nel punto della sala che corrisponde alla sua posizione nello spazio dei descrittori: altezza (MIDI, Yin) sull'asse $x$ e brillantezza (centroide) sull'asse $y$, con i valori bassi davanti a destra e quelli alti dietro a sinistra (p. 69). La cupola diventa una proiezione dello spazio del timbro. Il compositore osserva alla prima che i due assi spargono bene il corpus, che la scelta della mappa è soggettiva e pesa molto, e che timbro e spazio si rinforzano quando cambiano insieme.

## Cosa citare (e dove nella mia tesi)
- "The richness and irreproducibility of acoustic instrumental sound comes from complex interdependencies between timbre and space" (p. 61, con Otondo et al. 2002); l'obiettivo è "an écriture of space and timbre" (p. 61, da Warusfel e Misdariis 2001). → §2.3, §5.1.
- Due modi di muovere i grani: un solo canale che salta al luogo dell'ultimo grano dà un moto chiaro ma "a jerky effect"; ogni grano come voce polifonica ferma per la sua durata "fills the space more vividly, yet still allows for the perception of virtual motion between grains", come un percussionista circondato da piccoli strumenti (p. 66). → §5.6: è esattamente la scelta fra *percorso* (luoghi fissi, il moto nasce dalla successione) e oggetto che si sposta; appoggia i "pochi luoghi fissi per categoria di timbro" (ICST §109).
- Assi scelti "taking into account the distribution of the grains in the corpus, the perceptual salience of the timbral axes, and the fusion of this timbral distribution with the amplified piano sound" (p. 69). → §5.4: la geometria del timbro è una scelta compositiva (§5.1).
- "The importance of the subjective choice of this mapping should, therefore, not be underestimated" (p. 72); un'analisi delle componenti principali potrebbe scegliere gli assi, ma "must still be evaluated subjectively through listening" (p. 73). → §5.1, §5.4, §7.5.
- Quando un gesto da destra a sinistra coincide con un aumento di brillantezza "the trajectories reinforce each other, making the effect more robust perceptually", anche fuori dal punto d'ascolto ideale (p. 73). → §5.3 (accordo fra timbro e spazio), §7.3 (tema D: ascolto che dipende dall'impianto): la ridondanza rende la scena più robusta fra un posto e l'altro della sala.
- Grani spostati mentre suonano non si sentono, per la breve coda e per l'effetto di precedenza (p. 73). → §4.4 (le code che viaggiano fra un accordo e l'altro: obiezione del valutatore del 4 dic).
- Prospettiva: usare la direttività degli strumenti come modello invece di "a simple timbral-spatial mapping, as in *Cartographies*" (p. 74). → §6.2.

## Metodo riusabile
Scalare ogni descrittore sull'intervallo media ± deviazione standard del corpus, così il baricentro della distribuzione cade al centro della sala (p. 69 e p. 72). È una calibrazione globale come quella del §4.5, ma statistica. Lo stesso vale per la proiezione del piano dei descrittori sulla semisfera ($z = \sqrt{1 - x^2 - y^2}$ dentro il cerchio): due gradi di libertà perché Zirkonium non gestisce la distanza (p. 69).

## Come si collega al mio lavoro
È il caso più chiaro di "descrittore → posizione" in un brano da concerto, con il compositore che ne scrive la poetica. Conferma il livello 1 dei quattro livelli di Lorenzo (suono singolo, descrittore → asse; ICST §110): ogni grano ha un posto per i suoi valori, non per il rapporto con gli altri grani. Il rinforzo fra timbro e spazio di p. 73 è un'osservazione d'ascolto del solo compositore, ma dice la stessa cosa del "rapporto riconosciuto" della P1 (8 su 9 con la brillantezza). Con [[topper2002]]: lì le parti di un suono, qui i grani di un corpus; in entrambi la posizione viene da un ordine fisso, non dalla somiglianza.

## Gap / limiti (spazio che lascio io)
Nessuna regola sui rapporti: la distanza fra due grani nella sala segue la loro distanza nello spazio dei descrittori solo perché tutti e due seguono la stessa mappa assoluta; non c'è contraddizione, non ci sono gruppi. Osservazioni d'ascolto di una sola esecuzione, dichiarate "certainly subjective" (p. 71). La tesi può leggere il rapporto direttamente (regola 1) e misurare se regge il cambio di sala (D3), dove Einbond ha visto solo che la ridondanza aiuta.

## Bibliografia utile da inseguire
Einbond e Schwarz 2010 (spazializzazione per corpus, in `tesi.bib` come `einbond2010`); Einbond, Bresson e Schwarz 2021, *Instrumental Radiation Patterns as Models for Corpus-Based Spatial Sound Synthesis: Cosmologies* (ICMC 2021, HAL, senza DOI); Otondo et al. 2002 (timbro e direttività); Warusfel e Misdariis 2001 (*écriture* di spazio e timbro); Grey 1977 e Wessel 1979 (spazio del timbro).
