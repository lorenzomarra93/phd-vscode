---
title: "TIV.lib: An Open-Source Library for the Tonal Description of Musical Audio"
authors: "Ramires, António; Bernardes, Gilberto; Davies, Matthew E. P.; Serra, Xavier"
year: 2020
venue: "Proc. 23rd International Conference on Digital Audio Effects (DAFx-20), Vienna, 6 pp.; arXiv:2008.11529"
citekey: tiv_lib
strand: [analitico]
tags: [python-tool]
status: letto
pdf: "accesso aperto (CC BY 3.0): https://arxiv.org/pdf/2008.11529 (v1, 26 ago 2020, impaginazione degli atti DAFx-20). Copia uguale nel repository UPF: http://hdl.handle.net/10230/45383. Letto per intero il 7 dic 2026. Le pagine citate sono quelle stampate negli atti (DAFx.1–DAFx.6), che coincidono con le pagine 1–6 del PDF."
related: ["[[cuthbert2010]]", "[[librosa]]", "[[peeters2011]]"]
---

# Ramires, Bernardes, Davies e Serra 2020, TIV.lib

*Nota dell'agente (7 dic 2026, giro del pomeriggio, modulo B). Serve a §4.3 (la tensione armonica) e a §2.6 (gli strumenti). Attenzione agli autori: la voce `tiv_lib` di `tesi.bib` riporta Bernardes, Cocharro, Caetano, Guedes e Davies, che sono gli autori di un altro articolo, quello del 2016 sul Tonal Interval Space (rif. [12] di questo testo). Gli autori di TIV.lib sono Ramires, Bernardes, Davies e Serra, e la sede è DAFx-20, non solo arXiv. La voce va corretta.*

## In una frase
Gli autori presentano TIV.lib, una libreria per Python e Pure Data che ricava descrittori tonali dall'audio polifonico, senza trascrizione, passando per il Tonal Interval Vector (TIV), una trasformata di Fourier pesata del vettore di croma.

## Tesi / risultato centrale
I descrittori tonali sono meno presenti dei descrittori ritmici e timbrici nelle librerie di analisi audio, e la loro base percettiva è limitata (p. 1). TIV.lib calcola dal croma un vettore complesso di sei coefficienti, ciascuno pesato con valutazioni empiriche della consonanza delle diadi (p. 2). Dal TIV derivano descrittori istantanei e globali: cambiamento armonico, dissonanza, diatonicità, cromaticità, tonalità (pp. 1, 3–4). La libreria nasce per portare la teoria della DFT dei profili di altezza (Quinn, Amiot, Yust) nell'analisi dell'audio (pp. 1–2).

## Cosa citare (e dove nella mia tesi)
- "Its main novelty relies on the perceptually-inspired Tonal Interval Vector space based on the Discrete Fourier transform" (p. 1, abstract). → §2.6, §4.3.
- La base percettiva sta nei pesi: "the perceptual basis of the space is guaranteed by weighting each coefficients by empirical ratings of dyad consonance" (p. 2). I pesi sono w_a(k) = {3, 8, 11.5, 15, 14.5, 7.5} e vengono dalle valutazioni riassunte da Huron 1994 (p. 2). → §4.3: è il contrario della tabella 4.1, dove i pesi sono "una scelta compositiva (L1), non una misura percettiva".
- L'ingresso è il croma, non la partitura: "As an input, the library takes 12-element chroma vectors" (p. 2). Gli autori consigliano il croma "closest to a symbolic representation" (p. 2). → §2.6: per una partitura il croma si può costruire direttamente dalle classi di altezza.
- Implementazione: Python "using only Numpy and Scipy as dependencies", più Pure Data; Python per l'analisi in differita, Pure Data per il tempo reale (p. 2). → §2.6.
- Il modulo dei coefficienti contiene la stessa informazione del vettore degli intervalli di Forte (p. 3, rif. a Forte 1964 e 1973), e "One distinct property of the TIV.mag vector is its invariance under transposition or inversion" (p. 3). → §4.3: la tensione $t$ della tesi ha la stessa invarianza per trasposizione, ma non è calcolata con il TIV.
- La dissonanza: "TIV.diss provides an indicator of (interval content) dissonance, as the normalized TIV magnitude subtracted from unity" (p. 4); i pesi ordinano gli intervalli "to match empirical ratings of dissonance within the Western tonal music context" (p. 4). → §4.3, come possibile controllo percettivo della tensione $t$.
- Distanze: la distanza del coseno fra TIV dice quanto due profili "fit" insieme; la distanza euclidea riguarda soprattutto il movimento melodico, con distanze piccole per i movimenti parsimoniosi del Tonnetz (p. 3). → §4.4, se servisse una misura di vicinanza fra accordi successivi.
- Esempio musicale: *Spacelab* dei Kraftwerk passa dalla scala esatonale a un insieme diatonico a 33 s, e la libreria lo segue con diatonicità e whole-toneness (p. 4, figg. 4–5).

## Metodo riusabile
Un modo per avere una seconda misura della tensione, indipendente dalla tabella 4.1. Si costruisce per ogni momento accordale un croma a 12 valori dalle classi di altezza (anche pesato con la dinamica), si calcola il TIV e si confronta TIV.diss con $t$ battuta per battuta. Se le due curve si somigliano, la scelta compositiva della tabella 4.1 resta vicina a una misura percettiva; se divergono, la divergenza è il punto da discutere. Il codice dipende solo da NumPy e SciPy (p. 2), quindi entra nel motore senza problemi.

## Come si collega al mio lavoro
**Verifica sul §4.3 (7 dic 2026).** Il §4.3 di `TESI /Tesi_Lorenzo_Marra.md` non cita TIV.lib e non usa il TIV. La tensione $t$ è la media, su tutte le coppie di voci, dei pesi della tabella 4.1, assegnati alle sei classi d'intervallo dal compositore. Il testo di TIV.lib non conferma quindi nessun uso nel capitolo 4: descrive un'altra misura, con pesi percettivi (p. 2) e calcolata dal croma dell'audio (p. 2). Conferma solo due punti di contatto: il modulo del TIV porta la stessa informazione del vettore degli intervalli (p. 3) ed è invariante per trasposizione (p. 3), come $t$. La bozza del §2.6 (`TESI /bozze/2026-12-07_cap2_§2.6.md`) scrive invece "Per la tensione armonica uso il vettore degli intervalli tonali di TIV.lib": la frase contraddice il §4.3 e va cambiata. Formula corretta: TIV.lib è un'alternativa percettiva alla tabella 4.1, oppure un controllo, non lo strumento usato. È anche quello che dice il campo `perche` della voce in `tesi.bib`. Il paper I3DA ha la voce nel `references.bib` ma il `main.tex` non la cita. Vedi anche [[cuthbert2010]] per la lettura della partitura.

## Gap / limiti (spazio che lascio io)
TIV.lib descrive l'armonia e non dice nulla dello spazio. È pensato per l'audio e per la tonalità occidentale: i pesi vengono da valutazioni di consonanza nel contesto tonale (p. 4), e gli autori stessi vogliono ancora studiare come scegliere i pesi per sorgenti diverse (p. 5). Il testo è breve (6 pp.) e non contiene una valutazione propria: rimanda a lavori precedenti per le prove su tonalità e mixaggio armonico (p. 4). La tesi usa i pesi come scelta dichiarata del compositore, e sposta la domanda dalla misura giusta della tensione a che cosa la tensione deve fare nello spazio.

## Bibliografia utile da inseguire
Bernardes, Cocharro, Caetano, Guedes e Davies 2016, *A multi-level tonal interval space for modelling pitch relatedness and musical consonance* (Journal of New Music Research 45(4): 281–294): è l'articolo che la voce `tiv_lib` confonde con questo. Huron 1994, *Interval-class content in equally tempered pitch-class sets* (Music Perception 11(3)): la fonte dei pesi. Amiot 2016, *Music through Fourier Space* (Springer). Harte, Sandler e Gasser 2006 sul rilevamento del cambiamento armonico. Pereira, Bernardes e Penha 2018, *Musikverb* (DAFx-18): un riverbero che si adatta all'armonia, uso creativo del TIV vicino allo spazio.
