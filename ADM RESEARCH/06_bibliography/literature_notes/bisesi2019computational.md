---
title: "A Computational Model of Immanent Accent Salience in Tonal Music"
authors: "Bisesi, Erica; Friberg, Anders; Parncutt, Richard"
year: 2019
venue: "Frontiers in Psychology 10, art. 317 (2019), sezione Performance Science; doi:10.3389/fpsyg.2019.00317. Graz (Centre for Systematic Musicology), Institut Pasteur, KTH Stoccolma."
citekey: bisesi2019computational
strand: [analitico, percettivo]
tags: [rules-as-composition, perceptual-eval]
status: letta
pdf: "https://www.frontiersin.org/articles/10.3389/fpsyg.2019.00317/pdf (editore, accesso aperto; anche PMC6449458). Scaricato il 31 dic 2026 (19 pagine). Testo estratto con pdftotext (con e senza -layout, perché è a due colonne). Letto per intero, bibliografia compresa; le figure 1-6 sono partiture e grafici, ho letto solo le didascalie; le tabelle 5-8 escono in disordine nel testo estratto e le ho ricostruite a mano. Pagine: quelle stampate (1-19), uguali alla pagina del PDF."
related: ["[[herremans2016tension]]", "[[navarrocaceres2020computational]]", "[[bernardes_tivlib]]", "[[cuthbert2010]]", "[[MOC_filone_analitico]]", "[[MOC_percettivo]]"]
---

# Bisesi, Friberg e Parncutt 2019: la salienza degli accenti ricavata dalla partitura

*Nota dell'agente (31 dic 2026, giro della sera, coda di riserva §11.1). Per §4.3 e §4.4; di lato §4.8 e l'obiezione 3/12-1 sulla parola "tensione". Voce `da-leggere` del cap. 4 dal 9 dic.*

**Metadati.** Autori, titolo, rivista, volume, numero d'articolo e DOI coincidono con `tesi.bib`. Pubblicato il 29 marzo 2019.

## In una frase
Un modello che legge la partitura e segna da solo, nota per nota, dove cadono gli accenti metrici, melodici e armonici e quanto sono forti (da 1 a 5); poi lo confronta con gli accenti segnati a mano da 16 musicisti e da 5 teorici.

## Tesi / risultato centrale
Un accento è "a local event that attracts a listener’s attention" (p. 1). Gli autori separano gli accenti *immanenti*, che stanno già nella partitura, da quelli *eseguiti*, che aggiunge l'interprete (p. 1). Il modello tratta solo i primi, in tre famiglie (pp. 6-11):
- **metrici**: quanti livelli di pulsazione toccano la nota, pesati con una gaussiana sul periodo (picco a circa 2 s);
- **melodici**: il prodotto fra la distanza dall'altezza media recente e l'ampiezza del salto che precede la nota;
- **armonici**: due componenti. Quella *verticale* misura la dissonanza dell'accordo come *poca familiarità*: conta quanto spesso il tipo Tn dell'accordo compare in un corpus di 346 brani per pianoforte (Bach, Scarlatti, Beethoven, Chopin, Schumann, Brahms; p. 8). Quella *orizzontale* misura la sorpresa: correla il profilo delle classi di altezza dell'accordo (modello di Parncutt 1988) con quelli degli accordi della battuta precedente, con pesi che calano con la distanza (p. 10).

I dati: due esperimenti, 239 e 638 sonorità, dieci brani da Mozart a Wagner (tabella 1, p. 6). L'accordo fra i valutatori è debole (correlazione media 0,27-0,50, tabella 5, p. 14). L'accordo fra modello e valutatori è dello stesso ordine, quindi il modello vale quanto un valutatore esperto (p. 15). Se si tengono solo le note su cui più valutatori concordano, la correlazione sale a 0,43-0,62 (tabella 7) e, con le categorie unite, a 0,61-0,66 (tabella 8, p. 15). I valutatori non amano separare le tre famiglie, e le categorie unite funzionano meglio (p. 17).

## Cosa citare (e dove nella mia tesi)
Citazioni copiate dal testo estratto e ricontrollate con una ricerca esatta; pagine stampate.
- "currently, we know of no model that plausibly predicts the perceived dissonance of any sonority in the chromatic scale." (p. 2) → §4.3, accanto alla tabella 4.1: anche chi fa modelli percettivi ammette che non c'è una misura condivisa della dissonanza di ogni accordo. Rafforza la scelta di dire che i pesi sono una scelta compositiva (L1).
- "We assumed that consonance depends primarily on familiarity" (p. 2) → §4.3 e obiezione 3/12-1: un'altra strada per pesare gli intervalli. Qui la dissonanza viene dalla frequenza degli accordi in un repertorio, non da una tabella di intervalli. È una terza via accanto a Herremans e Chew 2016 e a TIV.lib.
- "Like all pc-set analyses, our analysis has a weakness, namely the neglect of octave register and hence of the inversion, spacing, and doubling in each sonority." (p. 8) → §4.3 e §4.8: lo stesso limite della $t$, che lavora su classi di altezza e d'intervallo. Gli autori lo dichiarano come limite pratico, perché con il registro i possibili accordi diventano troppi.
- La sorpresa armonica: "That is essentially the same as evaluating the degree to which an event is “harmonically surprising.”" (p. 2) → §4.4: la $t$ guarda un accordo alla volta. Bisesi e colleghi aggiungono una componente che confronta l'accordo con quelli appena prima (finestra di una battuta, p. 10). È la differenza fra regole locali senza memoria e una regola con memoria; vedi anche la tesi del cap. 7 sullo "stato".
- Sui parametri: "These values were determined by trial and error in order to obtain an intuitive and plausible salience hierarchy for different meters and tempi" (p. 7); i coefficienti melodici e il fattore N "by trial and error approach" (p. 8, parafrasi) → §4.2 e §4.4: anche un modello percettivo fissa a mano molte costanti. Utile per dire che le costanti di R1-R3 ($\kappa$, $\lambda$, $k$) non sono un'anomalia.
- "Our model is sometimes too generous in modeling harmonic accents" (p. 14), perché "the model is strictly applied according to principles, while the raters often chose not to mark all the accents that would have been predicted" (p. 14) → §4.8: una regola applicata sempre produce più eventi di quanti un musicista ne segnerebbe. Vale anche per la R1, che dà forma a ogni accordo.
- "indicating that the model is on par with a typical expert rater" (p. 15) → solo come esempio di come si valida un modello di questo tipo (correlazione con valutatori). Non va usato per la tesi come prova.
- "Finally, for the first time in the context of accent theory, the model is totally automatic." (p. 4) → §4.3 di lato: la lettura automatica della partitura come requisito, come nel motore con music21.

## Metodo riusabile
- *Analysis by synthesis* (pp. 4-6): partire da principi, applicare le regole a pochi brani, correggere, poi fissare il modello e misurarlo sugli altri. È vicino al percorso di tentativi del §4.5.
- Il confronto fra regole e annotazioni umane: chiedere a musicisti di segnare sulla partitura dove "succede qualcosa" (da 1 a 5) e correlare con il modello, anche unendo le categorie (pp. 14-15). Si potrebbe fare per i dodici accordi del §4.6: chiedere dove sentono tensione e confrontare con $t$.
- La distinzione fra immanente ed eseguito (p. 1) si trasferisce allo spazio: la posizione che il motore ricava dalla partitura (immanente) contro quella che un mixer aggiunge (eseguita). È il tema A della tesi detto con parole d'altri.

## Come si collega al mio lavoro
Il testo appartiene alla tradizione delle regole di esecuzione di KTH (Director Musices, Sundberg, Friberg): un computer legge la partitura e applica regole per produrre deviazioni di tempo e dinamica (p. 3). Il motore del cap. 4 fa la stessa mossa, ma le deviazioni sono posizioni nello spazio. Questo dà al §4.2 un precedente diretto per "regole che leggono la partitura" ([[MOC_filone_analitico]]). Per il §4.3 il testo offre il confronto più utile: la $t$ e il modello verticale usano le stesse astrazioni (Forte 1973, classi di altezza), e soffrono lo stesso limite (registro, rivolti, raddoppi). Ma pesano la dissonanza in modo diverso: la $t$ con una tabella scelta dal compositore, Bisesi con la familiarità in un corpus. Insieme a [[herremans2016tension]] (massimo sulle coppie), [[navarrocaceres2020computational]] e [[bernardes_tivlib]] dà al §4.3 una piccola mappa delle alternative per l'obiezione 3/12-1.

## Gap / limiti (spazio che lascio io)
- Solo pianoforte e solo musica tonale, da Bach a Wagner (p. 4). Nessun timbro, nessuno spazio.
- La dissonanza come familiarità dipende dal corpus: un cluster è "dissonante" perché è raro nel pianoforte classico. Per un quartetto con accordi post-tonali la misura cambierebbe.
- I parametri dipendono dallo stile (tabella 3, p. 10): tre insiemi per barocco-classico, romantico, tardo romantico.
- L'accento serve all'interprete per decidere dove rallentare o suonare più forte. Nessuno lo usa per decidere dove mettere un suono nello spazio: è lo spazio che lascia il cap. 4.
- Pochi valutatori (5 esperti) e accordo debole fra loro (p. 14).

## Bibliografia utile da inseguire
- Parncutt, R. 1988, "Revision of Terhardt's psychoacoustical model of the root(s) of a musical chord", *Music Perception* 6 (il profilo delle classi di altezza usato per la sorpresa armonica).
- Huron, D. e Royal, M. 1996, "What is melodic accent?", *Music Perception* 13 (i modelli di accento melodico).
- Drake, C. e Palmer, C. 1993, "Accent structures in music performance", *Music Perception* 10.
- Friberg, A., Bresin, R. e Sundberg, J. 2006, "Overview of the KTH rule system for musical performance", *Advances in Cognitive Psychology* 2: il sistema di regole di cui questo modello fa parte, precedente utile per il §4.2.
- Friberg, Bisesi, Addessi e Baroni, inviato a *Frontiers in Psychology* (citato come "submitted"): la versione dal basso, con apprendimento automatico.

## Note dell'agente (31 dic 2026)
Letto per intero. Dieci citazioni testuali cercate con una ricerca esatta sul testo estratto (spazi e a capo normalizzati) e trovate alla pagina indicata; la frase "on par with a typical expert rater" compare due volte (pp. 15 e 17), cito la prima. Le parti sulle costanti "by trial and error" di p. 8, la lista delle tre famiglie e i numeri delle tabelle sono parafrasati. Le tabelle 6-8 escono spezzate dall'estrazione: i valori riportati (0,43-0,62 e 0,61-0,66) sono quelli scritti anche nel testo delle conclusioni (pp. 16-17).
