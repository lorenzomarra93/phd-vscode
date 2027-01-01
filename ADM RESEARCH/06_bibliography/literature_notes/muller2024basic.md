---
title: "A Basic Tutorial on Novelty and Activation Functions for Music Signal Processing"
authors: "Müller, Meinard; Chiu, Ching-Yu"
year: 2024
venue: "Transactions of the International Society for Music Information Retrieval 7(1): 179-194, 'Educational article'; doi:10.5334/tismir.202. International Audio Laboratories Erlangen. CC BY 4.0."
citekey: muller2024basic
strand: [analitico]
tags: [python-tool, spectral-descriptors, ADM, dataset]
status: letta
pdf: "https://transactions.ismir.net/articles/202/files/66ec2062992e8.pdf ; scaricato il 1 gen 2027 (16 pagine PDF, pp. 179-194 stampate: testo pp. 179-192, bibliografia pp. 192-194). Testo estratto con pdftotext. Letto per intero, bibliografia compresa. Le figure 1-7 sono grafici: ho letto le didascalie e il testo che le spiega. Pagina stampata = pagina del PDF + 178."
related: ["[[hartmann2017musical]]", "[[hartmann2016multi]]", "[[olsen2016]]", "[[mcadams2022]]", "[[danieli2021space]]", "[[MOC_filone_analitico]]"]
---

# Müller e Chiu 2024: che cos'è una curva di novità e come si tratta

*Nota dell'agente (1 gen 2027, giro del mattino). Per §7.1 (la misura sui metadati ADM contro i confini formali). Voce `da-leggere` del cap. 7 dal 25 dic. È il testo di metodo che manca accanto a [[hartmann2017musical]]: Hartmann dice che cosa predice i confini, Müller e Chiu dicono come si costruisce, si pulisce e si valuta la curva.*

**Metadati.** Corrispondono a `tesi.bib` (rivista, volume 7, numero 1, pp. 179-194, DOI, anno 2024). Due dettagli. In `tesi.bib` il nome del secondo autore è scritto "Ching‐Yu Chiu" con un trattino non standard (U+2010): conviene un trattino normale. Il PDF definisce il testo "Educational article", cioè un tutorial, non uno studio con risultati nuovi. A margine: la bozza del §7.1 (20 dic) mette Foote 2000 fra le fonti che mancano in `tesi.bib`, ma c'è già come `foote2002automatic` (anno 2000 nella voce, la chiave dice 2002).

## In una frase
Un tutorial per studenti di laurea e di inizio magistrale: definisce la funzione di novità (una curva nel tempo con picchi dove qualcosa cambia), mostra come si calcola per gli attacchi (flusso spettrale) e per i confini di sezione (matrice di autosimilarità e kernel a scacchiera, alla Foote 2000), come si migliora (smussare, soglia locale, normalizzare, combinare più curve), come si scelgono i picchi e come si valuta il risultato con precisione, richiamo e F-measure con una tolleranza.

## Tesi / risultato centrale
Non c'è un esperimento. Il punto è di metodo: la segmentazione dipende soprattutto da com'è fatta la curva. Una buona curva ha picchi netti dove serve e resta vicina a zero altrove (p. 181). Per i confini di forma si parte da una rappresentazione (per esempio il cromagramma), si confronta ogni istante con ogni altro (matrice di autosimilarità, similarità del coseno) e si fa scorrere un kernel a scacchiera lungo la diagonale: il picco cade dove finisce un blocco omogeneo e ne comincia un altro (pp. 183-184). L'esempio è la Danza ungherese n. 5 di Brahms: il picco più alto cade al passaggio da sol minore a sol maggiore (p. 184).

Poi tre famiglie di scelte, tutte con un costo. Smussare toglie rumore ma anche informazione (p. 186). La normalizzazione sul massimo è fragile: un solo valore grande schiaccia tutti gli altri, e il risultato cambia secondo il tratto scelto (pp. 185-186). La scelta dei picchi usa soglie globali o locali e una distanza minima fra picchi, che nell'analisi della forma corrisponde alla durata minima di una sezione (pp. 188-189). La valutazione confronta picchi stimati e confini di riferimento entro una tolleranza τ; per la forma si accettano più di 500 ms (p. 187). Gli autori insistono che le tecniche di miglioramento e di scelta dei picchi valgono per qualunque curva con picchi, non solo per l'audio (pp. 190-191).

## Cosa citare (e dove nella mia tesi)
Citazioni copiate dal testo estratto e ricontrollate con una ricerca esatta sulla pagina (legature "fi" normalizzate); pagine stampate.
- "In the latter scenario, these points of change or novelty often indicate structural boundaries within the music" (p. 180) → §7.1: la premessa della misura. Un picco di novità è un candidato confine, non un confine.
- "the concept of novelty-based boundary detection is designed to identify transitions between two contrasting yet homogeneous segments." (p. 183), con "Repetition is key to identifying musical form, often with each section being homogeneous in aspects such as instrumentation, tempo, or harmony." (p. 183) → §7.1: il metodo cerca passaggi fra blocchi omogenei. Una curva sui metadati ADM troverà quindi i cambi di disposizione fra tratti stabili, non i movimenti continui. Va detto quando si interpretano i risultati.
- "The concept of novelty functions extends beyond MIR and is applicable to general time series analysis and multimedia processing." (p. 190) e "Once a novelty function is constructed, the enhancement and peak-picking strategies discussed in this tutorial are generic and can be applied to any novelty or activation function with a peak-like structure." (p. 191) → §7.1: la giustificazione per applicare lo stesso trattamento a una serie che non viene dall'audio (posizioni ed estensioni degli oggetti nei metadati ADM). Gli autori non parlano di spazio: l'estensione ai metadati è della tesi.
- "In music structure analysis, a tolerance of more than 500 milliseconds (which corresponds to a beat duration at a tempo of 120 beats per minute) may still be considered acceptable." (p. 187) → §7.1: un valore di partenza per τ quando si confrontano i picchi spaziali con i confini della partitura o degli ascoltatori. Con le formule di precisione, richiamo e F-measure (eq. 11-13, p. 188) è la parte di valutazione che la misura può riprendere così com'è.
- "boundaries that are too close together might indicate that the defined segments lack substantial musical meaning or distinctiveness." (p. 187) e "in structure analysis, the expected minimum duration of musical sections defines a minimum distance between adjacent structural boundaries." (p. 189) → §7.1: la distanza minima fra picchi è una scelta musicale, non tecnica. Va dichiarata.
- "However, this procedure is sensitive to outliers, as a single large value may push most of the other values close to 0." (p. 186) → §7.1, metodo: un solo salto grande di un oggetto (un effetto isolato nel mix) può schiacciare la curva spaziale di un intero brano. Argomento per la normalizzazione locale o per tanh (p. 186), con i loro rischi.
- "Peak picking must be done with care, and the combination of heuristics and parameters will depend on the requirements and prior knowledge specific to the application." (p. 189) → §7.1 e §2 (metodo): i parametri della misura vanno fissati prima di guardare i confini formali, altrimenti la misura si adatta al risultato atteso.
- Il SALAMI (più di 2400 annotazioni su 1356 registrazioni) viene citato "highlighting issues such as structural ambiguities and cross-annotator differences" (p. 192) → §7.1: anche il riferimento (i confini "veri") è incerto. Va con McFee, Nieto, Farbood e Bello 2017 (`mcfee2017evaluating`, da leggere).

## Metodo riusabile
- La catena completa, in quest'ordine: rappresentazione → matrice di autosimilarità (coseno) → kernel a scacchiera lungo la diagonale → smussatura gaussiana → soglia locale (eq. 6-7, p. 186) → normalizzazione → picchi con distanza minima → confronto con τ e F-measure (pp. 183-189).
- Il consiglio pratico di p. 189: prima di complicare la scelta dei picchi, smussare la curva con una gaussiana la cui varianza si lega alla tolleranza τ usata nella valutazione.
- Il codice: notebook Jupyter su https://github.com/groupmm/edu_novfct (pp. 179, 191); librerie librosa, libfmp, MSAF (con il kernel di Foote), mir_eval per le misure, scipy.signal per i picchi (p. 191). Tutto in Python, quindi innestabile nella pipeline che legge i metadati ADM.
- La combinazione di più curve (ensembling, p. 186): una curva per il timbro e una per lo spazio, tenute separate e poi confrontate o combinate, è un'estensione naturale (mia proposta, non nel testo).

## Come si collega al mio lavoro
Il §7.1 chiede se lo spazio porta forma o la segue. La bozza del 20 dic propone una curva di novità spaziale costruita come quella di [[hartmann2017musical]], ma su un vettore di metadati ADM. Müller e Chiu danno il quadro tecnico e le cautele per farla: che cosa fa il kernel, come si scelgono i picchi, come si misura l'accordo con i confini. Nel caso di studio del cap. 4 le regole R1-R3 agiscono accordo per accordo; una curva sui metadati prodotti dalle regole mostrerebbe dove la disposizione cambia di blocco, da confrontare con i confini della partitura. Lo stesso vale per i mix analizzati (cap. 6) e per lo strumento ICST "Timbro e spazio" (cap. 5), se esporta posizioni nel tempo. Il testo resta sul segnale audio: per la percezione dei confini servono [[olsen2016]], [[mcadams2022]] e [[hartmann2016multi]]; per il confine spaziale come cadenza [[danieli2021space]]. Va in [[MOC_filone_analitico]].

## Gap / limiti (spazio che lascio io)
- Nessuna parola su spazio, posizione o audio multicanale: tutte le rappresentazioni sono cromagrammi e spettrogrammi di un segnale.
- È un tutorial: niente confronti sistematici fra metodi, niente dati su quanto la curva di Foote concordi con gli ascoltatori.
- La valutazione presuppone un riferimento affidabile; gli autori stessi ricordano (p. 192) che le annotazioni di forma sono ambigue e diverse fra annotatori.
- Il metodo coglie passaggi fra blocchi omogenei (p. 183). Un movimento continuo (una traiettoria lenta) non dà picchi netti: per lo spazio servirà forse una rappresentazione di rapporti fra oggetti più che di posizioni assolute (cfr. §4.7).

## Bibliografia utile da inseguire
- Foote, J. 2000, "Automatic audio segmentation using a measure of audio novelty", *ICME*, pp. 452-455 (in `tesi.bib` come `foote2002automatic`).
- Müller, M. 2021, *Fundamentals of Music Processing*, 2ª ed., Springer: il riferimento esteso per SSM e novità.
- Paulus, J., Müller, M. e Klapuri, A. 2010, "Audio-based music structure analysis", *ISMIR* (rassegna).
- Raffel, C. et al. 2014, "mir_eval", *ISMIR*: le misure con tolleranza.
- Nieto, O. e Bello, J. P. 2016, "Systematic exploration of computational music structure research", *ISMIR* (MSAF).
- Smith, J. B. L. et al. 2011 (SALAMI) e Flexer, A. 2014 (accordo fra annotatori, ISMIR).
- Ullrich, Schlüter e Grill 2014, confini con reti convoluzionali (target smearing).

## Note dell'agente (1 gen 2027)
Letto per intero. Tredici frasi cercate con una ricerca esatta sul testo estratto pagina per pagina (legature "fi" e "fl" sostituite, a capo normalizzati) e trovate alla pagina indicata; ne cito nove. La frase sulla normalizzazione "sensitive to the section chosen" comincia a p. 185 e finisce a p. 186: la parafraso. Le formule e i passi della catena sono parafrasati. L'uso sui metadati ADM, la curva per il timbro e per lo spazio e il nesso con R1-R3 sono mie proposte: il testo non ne parla.
