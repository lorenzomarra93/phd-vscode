---
title: "A Computational Model of Tonal Tension Profile of Chord Progressions in the Tonal Interval Space"
authors: "Navarro-Cáceres, María; Caetano, Marcelo; Bernardes, Gilberto; Sánchez-Barba, Mercedes; Merchán Sánchez-Jara, Javier"
year: 2020
venue: "Entropy 22(11), art. 1291, pp. 1-30, doi:10.3390/e22111291"
citekey: navarrocaceres2020computational
strand: [analitico, percettivo]
tags: [perceptual-eval]
status: letta
pdf: "https://www.mdpi.com/1099-4300/22/11/1291/pdf (PDF dell'editore ad accesso aperto, CC BY; scaricato il 24 dic 2026; la copia HAL hal-03022217 ha dato errore del server). Letta per intero il 24 dic 2026, appendice e bibliografia comprese. Pagine: quelle stampate ('N of 30'). Le figure e le tabelle 6 e 7 (fatte di icone di curve) non sono leggibili nel testo estratto."
related: ["[[herremans2016tension]]", "[[bernardes_tivlib]]", "[[barchet2024tensemusic]]", "[[cuthbert2010]]", "[[MOC_filone_analitico]]", "[[MOC_percettivo]]"]
---

# Navarro-Cáceres, Caetano, Bernardes, Sánchez-Barba e Merchán 2020, la tensione tonale come curva su dodici progressioni

*Nota dell'agente (24 dic 2026). Voce `da-leggere` del cap. 4 dal 9 dic, per dare alla $t$ del §4.3 un appoggio percettivo. Serve al §4.3 e al §4.4 (che cosa misura $t$), al §4.5 (lo sguardo su tutto il brano), al §4.6 (un altro banco di dodici casi) e al §4.8.*

## Riferimento completo
Navarro-Cáceres, M., Caetano, M., Bernardes, G., Sánchez-Barba, M. e Merchán Sánchez-Jara, J. (2020). A Computational Model of Tonal Tension Profile of Chord Progressions in the Tonal Interval Space. *Entropy*, 22(11), 1291. https://doi.org/10.3390/e22111291. Università di Salamanca, McGill, CNRS PRISM Marsiglia, Università di Porto (p. 1). Codice e file MIDI: https://github.com/merismeris/tonal-tension-TIS (p. 6).

**Discrepanze con i metadati.** In `tesi.bib` il cognome "Sánchez-Barba" aveva un trattino Unicode (U+2010) al posto del trattino normale: corretto. `tesi.bib` dà all'ultimo autore il nome "Javier Félix", il PDF solo "Javier" (p. 1); lasciato com'è. `pages = {1291}` è il numero d'articolo; l'articolo ha 30 pagine. **Discrepanza interna importante:** l'abstract dà i pesi "dissonance (0.402), hierarchical tension (0.246), tonal distance (0.202), and voice leading (0.193)" (p. 1), ma la Tabella 1 dà 0,158 (distanza dalla tonalità), 0,303 (dissonanza), 0,271 (condotta delle voci), 0,318 (tensione gerarchica) (p. 17). L'ordine non è lo stesso: nella tabella pesa di più la tensione gerarchica. Non citare i pesi senza dire quale fonte si usa. Altre sviste: a p. 13 l'opzione "(f) None" è attribuita all'Esperimento 1, ma appartiene all'Esperimento 2; l'elenco dei compositori a p. 13 omette Debussy, che pure c'è ("Claire de lune").

## In una frase
Un modello calcola per ogni accordo di una progressione sei indicatori di tensione tonale nel Tonal Interval Space (distanze, dissonanza, condotta delle voci, tensione gerarchica da un albero ricavato con la grammatica di Rohrmeier) e li confronta con le curve di tensione disegnate da 15 musicisti e con le curve globali scelte da 73 ascoltatori su dodici progressioni di 5-10 accordi.

## Tesi / risultato centrale
- **Il modello.** $M$ è una combinazione lineare di sei indicatori (Equazione 1, p. 6). Gli accordi sono vettori di croma trasformati con la DFT in vettori complessi a sei dimensioni (TIV), pesati da giudizi di consonanza delle diadi; le distanze nello spazio "capture perceptual proximity among pitch configurations" e il modulo del vettore riflette la dissonanza (p. 7). La tensione gerarchica confronta ogni accordo con i suoi "genitori" in un albero costruito in automatico (pp. 9-11).
- **Lo stimolo.** Dodici progressioni: sei ridotte da Bach, Mozart, Chopin, Schumann, Brahms, Debussy; sei costruite per lo studio (p. 13). Un accordo ogni 2 s, quattro voci, tutto in Do maggiore o Do minore, e "Timbre: All chord progressions were synthesized using Finale’s default piano synthesizer to avoid the influence of timbral changes on the perception of tonal tension." (p. 12).
- **Esperimento 1 (curve istantanee).** 15 musicisti con almeno sei anni di studio muovono un cursore durante l'ascolto (p. 14). La combinazione migliore tiene quattro indicatori (distanza dalla tonalità, dissonanza, condotta, gerarchia): "The Pearson correlation ρ for this combination is 0.750." (p. 17). "Table 1 shows that our model M can capture 56.3% of the curves depicted by the participants." (p. 17). Lerdahl: 45,8 %; MorpheuS: 48,9 % (pp. 17-18).
- **Che cosa non funziona.** La distanza fra accordi consecutivi viene scartata: "This local indicator may not capture well the notion of tonal tension, as the perceptual distance between two consecutive chords in a tonal chord progression tends to be small." (p. 17). Due dominanti di seguito sono vicine, ma entrambe tese.
- **Esperimento 2 (curve globali).** 73 persone (51 con formazione musicale) scelgono fra cinque curve tipo (sale, scende, sale e poi scende, scende e poi sale, oscilla) più "nessuna" (pp. 12-13, 20). Accordo modesto (κ intorno a 0,2, p. 22). Il modello coincide con la maggioranza in dieci progressioni su dodici (p. 25).
- **Conclusione.** "By comparing the results obtained with MorpheuS and M, we can state that the hierarchical and long-term properties are key features to capture global tonal tension in our particular excerpts." (p. 26).

## Cosa citare (e dove nella mia tesi)
Citazioni copiate dal testo estratto; pagine stampate.
- "For example, a chord can be very dissonant and have a stable tonal function." (p. 2) → §4.3 e §4.8: la $t$ della tesi misura solo il contenuto intervallare dell'accordo, cioè una dissonanza. Qui la dissonanza è uno solo di quattro indicatori significativi. Chiamare $t$ "tensione" richiede questa avvertenza; "tensione armonica" o "indice di dissonanza" è più esatto.
- "This local indicator may not capture well the notion of tonal tension, as the perceptual distance between two consecutive chords in a tonal chord progression tends to be small." (p. 17) → §4.5 e §4.8 ("L'analisi è stretta"): la tensione percepita dipende dal contesto lungo. Un argomento per regole che guardano oltre l'accordo presente, come la calibrazione del §4.5.
- "By comparing the results obtained with MorpheuS and M, we can state that the hierarchical and long-term properties are key features to capture global tonal tension in our particular excerpts." (p. 26) → §4.5 e §4.9: la seconda domanda aperta del §4.9 (le parti del motore che guardano oltre l'accordo) ha qui un corrispettivo percettivo nell'armonia.
- "Despite our attempts to minimize differences in pitch height, the progression along with its highest voice unfold across two octaves." (p. 21) → §4.4 (R3): il registro cambia il giudizio di tensione anche quando l'armonia non cambia. Nella tesi registro e tensione sono regole separate; qui si confondono nell'ascolto.
- "The positive results are encouraging to apply this measure to real analysis problems and computational generative systems." (p. 27) → §4.3: gli autori propongono essi stessi la misura come ingresso di sistemi generativi. Il passo verso lo spazio non lo fanno.

## Metodo riusabile
(1) **Il banco di prova.** Dodici progressioni, metà da repertorio e metà costruite per coprire profili diversi, timbro e ritmo fissi (pp. 12-13): un modello per un *Dodici accordi* bis, scritto per attraversare la tensione (come chiede il §4.7). (2) **Il confronto con l'ascolto.** Cursore continuo a 5 Hz, ricampionato a un valore per accordo togliendo il ritardo di reazione (pp. 14-16): un protocollo semplice per chiedersi se la $t$ della tesi segue la tensione sentita. Si potrebbe fare senza spazio, con gli stessi campioni. (3) **Il codice** è pubblico; la TIS è già in [[bernardes_tivlib]]. Si può calcolare la $M$ sui dodici accordi della tesi e confrontarla con $t$.

## Come si collega al mio lavoro
La tesi dice che i pesi della Tabella 4.1 sono "una scelta compositiva (L1), non una misura percettiva". Questo articolo dà un termine di confronto percettivo: la dissonanza verticale conta, ma la tensione sentita viene anche dalla distanza dalla tonalità, dalla condotta delle voci e dalla gerarchia. La $t$ della tesi è invariante alla trasposizione e non usa un centro tonale (§4.3); il modello di Navarro-Cáceres invece ha bisogno della tonalità. Sono due scelte diverse, e il §4.8 può dirlo. Con [[herremans2016tension]] (MorpheuS, il termine di confronto qui) e [[barchet2024tensemusic]] (che usa proprio la tensione tonale di Herremans e Chew e la trova debole) si forma un piccolo filone sulla tensione come descrittore. Una mia inferenza: la R1 relazionale del §4.7, con una tensione $d_i$ per voce, è vicina all'idea della condotta delle voci di questo modello, che misura il moto di ogni voce dall'accordo prima.

## Gap / limiti (spazio che lascio io)
- **Nessuno spazio.** Il modello serve all'analisi e forse alla generazione di progressioni (p. 27); nessun passo verso la posizione dei suoni.
- **Solo tonalità maggiore e minore, quattro voci.** La condotta delle voci "depends on an equal number of notes (i.e., voices) in the chords." (p. 26). Cluster e accordi non tonali come quello della battuta 10 della tesi sono fuori dal campo.
- **Pochi ascoltatori esperti.** 15 per le curve istantanee; l'accordo fra i 73 del test online è debole (κ circa 0,2).
- **Timbro di pianoforte sintetico.** Il timbro è tenuto fermo; nella tesi gli archi e la dinamica cambiano.
- **Pesi incoerenti fra abstract e Tabella 1** (vedi sopra).
- **Progressioni corte**, al massimo 10 accordi (p. 13).

## Bibliografia utile da inseguire
- Lerdahl, F. e Krumhansl, C. L. 2007, "Modeling tonal tension", *Music Perception* 24: 329-366.
- Farbood, M. M. 2012, "A Parametric, Temporal Model of Musical Tension", *Music Perception* 29: 387-428.
- Bernardes, G., Cocharro, D., Caetano, M., Guedes, C. e Davies, M. E. P. 2016, "A multi-level tonal interval space for modelling pitch relatedness and musical consonance", *Journal of New Music Research* 45: 281-294.
- Rohrmeier, M. 2011, "Towards a generative syntax of tonal harmony", *Journal of Mathematics and Music* 5: 35-53.
- Bigand, E., Parncutt, R. e Lerdahl, F. 1996, "Perception of musical tension in short chord sequences", *Perception & Psychophysics* 58: 125-141.
- Pressnitzer, D., McAdams, S., Winsberg, S. e Fineberg, J. 2000, "Perception of musical tension for nontonal orchestral timbres and its relation to psychoacoustic roughness", *Perception & Psychophysics* 62: 66-80 (utile per la tensione non tonale).
