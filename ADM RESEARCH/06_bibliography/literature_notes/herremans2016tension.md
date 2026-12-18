---
title: "Tension Ribbons: Quantifying and Visualising Tonal Tension"
authors: "Herremans, D.; Chew, E."
year: 2016
venue: "TENOR 2016, International Conference on Technologies for Music Notation and Representation, Cambridge (UK); DOI 10.5281/zenodo.1289583"
citekey: herremans2016tension
strand: [analitico, notazione]
tags: [python-tool]
status: letto
pdf: "copia aperta su HAL (CC BY 3.0): https://hal.science/hal-03165896 (12 pp. di PDF: p. 1 è la copertina HAL, l'articolo occupa le pp. 2–12 senza numeri stampati). Qui 'p. N' = pagina N dell'articolo = pagina N+1 del PDF. Letto per intero il 10 dic 2026."
related: ["[[sethares1993]]", "[[cuthbert2010]]", "[[MOC_filone_analitico]]"]
---

# Herremans e Chew 2016, tre misure della tensione tonale

*Nota dell'agente (10 dic 2026, giro del mattino). Voce `da-leggere` di `tesi.bib`, capitolo 4. Letta per il §4.3 (la tensione $t$ calcolata dalle classi d'intervallo come media sulle coppie) e per le obiezioni del valutatore 3/12-1 ("tensione" come parola percettiva) e 9/12-1 (la media cambia la scala con la densità).*

*Sul tag: il glossario non ha un tag per "analisi simbolica della partitura". `python-tool` è il più vicino (strumento riusabile), ma il codice degli autori è in Java (p. 3).*

## In una frase
Herremans e Chew calcolano dalla partitura tre misure della tensione tonale nello spiral array di Chew (diametro della nuvola, momento della nuvola, tensione fra contesto locale e tonalità) e le disegnano come nastri colorati sopra la partitura.

## Tesi / risultato centrale
La tensione è multidimensionale: "No one particular feature, however, seems to be decisive in predicting the experience of tension [14]." (p. 1). Gli autori modellano solo la dimensione tonale. Ogni nota è un punto su un'elica in tre dimensioni, ordinata per quinte (eq. 1, p. 1); note vicine per tonalità sono vicine nello spazio, e le note enarmoniche (Sol♯ e La♭) hanno posizioni diverse (p. 2). La partitura si taglia in finestre di uguale durata; le note di una finestra formano una "nuvola" (p. 2).

- **Diametro della nuvola**: la distanza più grande fra due note della finestra. "The idea of cloud diameter is to capture the largest distance between any two notes in a cloud." (p. 2). Una triade diminuita ha un diametro più grande di una maggiore (fig. 2, p. 2).
- **Momento della nuvola**: la distanza fra i "centri di effetto" di due finestre successive (p. 2). Il centro di effetto è la media delle posizioni delle note pesata con la loro durata (eq. 2, p. 2).
- **Tensione verso la tonalità** (*tensile strain*): la distanza fra il centro di effetto della finestra e quello della tonalità globale (pp. 2–3).

Il sistema legge MusicXML e scrive un file INScore con i nastri (p. 3). Esempi: dieci frammenti dello studio di Farbood 2012 (pp. 3–5), l'accordo del Tristano in Wagner e in Beethoven op. 31 n. 3 (pp. 6–7), Schubert D958 e Beethoven op. 81a (pp. 7–10).

## Cosa citare (e dove nella mia tesi)
- "No one particular feature, however, seems to be decisive in predicting the experience of tension [14]." (p. 1). → §4.3, obiezione 3/12-1: una misura dall'armonia è al massimo una dimensione della tensione.
- "This work only attempted to model aspects of tonal tension." (p. 10). E nel titolo dei metodi: "three methods that capture aspects of perceived tonal tension" (p. 1). → §4.3, 3/12-1: un precedente per tenere la parola "tensione" con una precisazione ("tonale", "un aspetto"), cioè la via B della risposta.
- "The idea of cloud diameter is to capture the largest distance between any two notes in a cloud." (p. 2). → §4.3, obiezione 9/12-1: un'altra misura armonica che lavora sulle coppie di note, ma prende il **massimo**, non la media.
- "the output of each method was normalised within a piece, or, in the case of the examples based on Farbood (Section 3.1.1), over all samples." (p. 3). Le pause (valori zero) sono escluse dalla normalizzazione (p. 3). → §4.3 e §4.5: la scala delle misure è relativa al brano, non fissa fra 0 e 1.
- "Since the spiral array uses pitch classes, our model will not capture tension which arises from chord inversions." (p. 5). → §4.3, obiezione 3/12-2: anche qui il registro sparisce, e gli autori lo dicono come limite.
- Raddoppi: l'ultimo accordo di due frammenti di Farbood è il primo con la terza raddoppiata all'ottava, quindi "they are represented by the same cloud of points in the spiral array." (p. 5). → §4.3, obiezione 3/12-3: in questo modello un raddoppio non cambia la nuvola; nella tesi abbassa $t$.
- "Therefore it is extremely difficult to simplify the cause of tension perception to just one feature." (p. 5). → §4.3, §4.8.
- Sulla grafia: "We assume that the composers choices reflect the pitch relations they intend for the listener to perceive." (p. 6). → §4.3: lo spiral array legge la grafia (Sol♯ ≠ La♭), la classe di altezza 0–11 della tesi no.
- "Future research includes conduct a more thorough empirical study of how the quantitative measures produced by the methods discussed in this paper correlate with what listeners describe as tension." (p. 10). → §4.8, 3/12-4: anche il precedente più vicino non ha una validazione percettiva vera.

## Metodo riusabile
- **Il massimo sulle coppie** (diametro) come alternativa alla media. Applicato alla tabella 4.1: $t_{\max} = \max_{i<j} w_{k(i,j)}$. Aggiungere note non lo fa mai scendere; il cluster di quattro note varrebbe 1 come il bicordo di semitono. Perde però la differenza fra un solo semitono e molti semitoni.
- **La media pesata con la durata** (centro di effetto, eq. 2, p. 2), utile se la tesi passa dai "momenti" di `chordify` a finestre di durata (obiezione 9/12-3).
- **La normalizzazione sul brano, pause escluse** (p. 3), come fa già la R3 con $p_{\mathrm{mid}}$ e $p_{\mathrm{range}}$.
- **I nastri sulla partitura** come forma di figura: la figura dei descrittori del §4.3 (fig_descriptors_timeseries) potrebbe stare sotto i dodici accordi in notazione.

## Come si collega al mio lavoro
È il precedente più vicino alla pipeline del capitolo 4: partitura simbolica → descrittore di tensione → rappresentazione nel tempo. Le differenze sono tre. Herremans e Chew usano una geometria tonale (spiral array) e un centro tonale; la $t$ della tesi usa pesi per classe d'intervallo e "non serve nessun centro tonale" (§4.3). La loro misura principale sulle coppie è un massimo; la $t$ è una media. Le loro scale sono normalizzate sul brano; la $t$ ha una scala fissa 0–1 che dipende dal numero di note. Con [[sethares1993]]: Sethares somma le coppie di parziali, Herremans e Chew prendono il massimo fra le coppie di note, la tesi fa la media. Sono tre scelte diverse, e la tesi deve dire la sua.

## Gap / limiti (spazio che lascio io)
Solo tensione tonale: niente contorno melodico, ritmo, timbro, dinamica (p. 10). Niente attese cadenzali: "They fail, however, to consider tension that is caused by other kinds of expectation, such as that due to delay of cadential closure" (p. 10). Confronto con l'ascolto solo qualitativo: le curve sono ridotte ai sei profili di Farbood e accostate alle risposte più frequenti, con una finestra per battuta e al massimo tre punti (pp. 4–5). In alcuni frammenti il profilo calcolato coincide con il 17–18% delle risposte (p. 5). Nessuna parola sullo spazio: i nastri sono una rappresentazione visiva, non una regola che muove il suono. Usare un descrittore di tensione per comporre la scena spaziale è il terreno mio.

## Bibliografia utile da inseguire
Farbood 2012 (*Music Perception* 29(4), modello parametrico della tensione, già in `tesi.bib` come `farbood2012parametric`); Chew 2013 (*Mathematical and Computational Modeling of Tonality*, Springer, lo spiral array); Lerdahl e Krumhansl 2007 (`lerdahl2007modeling`); Bigand, Parncutt e Lerdahl 1996 (tensione in brevi sequenze di accordi, dissonanza sensoriale e funzione armonica); Granot ed Eitan 2011 (tensione e parametri uditivi dinamici); Nielsen 1987.

## Per l'obiezione 9/12-1 (media sulle coppie)
- **Esito: Herremans e Chew non fanno la media delle coppie.** La loro misura sulle coppie di note è il massimo (diametro, p. 2). Usano una media solo per il centro di effetto, pesata con la durata (eq. 2, p. 2), e poi misurano distanze fra centri.
- **Il massimo non scende con la densità.** Aggiungere una nota a una finestra può solo lasciare uguale o allargare il diametro. È quello che il valutatore chiede alla $t$: un cluster denso non deve essere "meno teso" di un bicordo. Gli autori non lo scrivono come regola; segue dalla definizione.
- **La scala la fissa il brano.** Ogni misura è normalizzata sul brano o sull'insieme degli esempi (p. 3). Corrisponde alla prima via proposta dal valutatore ("normalizzare sul massimo"), ma sul brano e non sul numero di note.
- **Per le vie della risposta.** Ora ci sono tre precedenti per tre scelte: somma (Sethares 1993, eq. 5, p. 1220), massimo (Herremans e Chew 2016, p. 2), media (nessun precedente trovato finora). Se la tesi tiene la media, va detta come scelta di L1 e non come uso comune.

## Per la tesi
- **§4.3, 3/12-1: conferma** che "tensione" si usa in letteratura per una misura dalla partitura, purché si dica "tonale" o "un aspetto" e si citi la multidimensionalità (pp. 1, 5, 10).
- **§4.3, 9/12-1: mette in dubbio** la media come scelta naturale: il precedente più vicino usa il massimo (p. 2) e normalizza sul brano (p. 3).
- **§4.3, 3/12-2 e 3/12-3: conferma** che anche un modello pubblicato perde il registro e i rivolti (p. 5), ma mostra che lì un raddoppio non cambia la misura (p. 5), mentre nella tesi la abbassa.
- **§4.8: aggiunge** un limite condiviso: nessuna validazione percettiva solida, neanche nel precedente (p. 10).
