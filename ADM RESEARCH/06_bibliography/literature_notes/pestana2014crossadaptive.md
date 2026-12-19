---
title: "A Cross-Adaptive Dynamic Spectral Panning Technique"
authors: "Pestana, P. D.; Reiss, J. D."
year: 2014
venue: "Proc. of the 17th Int. Conference on Digital Audio Effects (DAFx-14), Erlangen, 1-5 settembre 2014, 5 pp. (DAFX-1-DAFX-5), senza DOI"
citekey: pestanaCROSSADAPTIVEDYNAMICSPECTRAL2014
strand: [analitico, compositivo]
tags: [mixing-practice, spatialization-tools, perceptual-eval, spectral-descriptors]
status: letto
pdf: "accesso aperto: https://dafx14.uni-erlangen.de/papers/dafx14_pedro_d._pestana_a_cross_adaptive_dynamic_.pdf (copia anche nel repositorio UCP, CC BY 4.0). Letto per intero il 19 dic 2026, bibliografia compresa. Le pagine citate sono quelle stampate negli atti (DAFX-1 ... DAFX-5 = p. 1-5); i numeri di pagina del volume degli atti non sono verificati. Senza DOI."
related: ["[[perezgonzalez2010]]", "[[verfaille2006]]", "[[kimboyle_spectral]]", "[[james2013timbral]]", "[[MOC_filone_analitico]]", "[[MOC_filone_compositivo]]"]
---

# Pestana e Reiss 2014, il panning cross-adattivo per bin

*Nota dell'agente (19 dic 2026). Serve al cap. 5, §5.3-5.4 (e al §2.3). È il secondo precedente relazionale dopo [[perezgonzalez2010]], dallo stesso laboratorio (C4DM, Queen Mary): anche qui la posizione di ciascuna traccia dipende da tutte le altre, ma serve solo a separare, in stereo, e per singoli bin tempo-frequenza, non per suoni interi.*

## Riferimento completo
Pestana, P. D. e Reiss, J. D. (2014). A cross-adaptive dynamic spectral panning technique. In *Proc. of the 17th Int. Conference on Digital Audio Effects (DAFx-14)*, Erlangen, 1-5 settembre 2014, 5 pp. Senza DOI. Pestana: CITAR, Universidade Católica Portuguesa, Porto; Reiss: C4DM, Queen Mary University of London (p. 1).

**Discrepanze con i metadati.** Autori, titolo e anno coincidono con `tesi.bib`. La voce è un `@article` senza sede né pagine: andrebbe `@inproceedings` con `booktitle = {Proc. of the 17th Int. Conference on Digital Audio Effects (DAFx-14)}`, `address = {Erlangen}`. Il titolo in `tesi.bib` è tutto in maiuscolo (copiato dall'intestazione). Il campo `perche` dice "le bande di ogni traccia": in realtà sono i singoli bin dell'STFT, non bande.

## In una frase
Un algoritmo a phase vocoder (fuori tempo reale) prende tutte le tracce di un multitraccia, fa l'STFT di ciascuna e sposta ogni bin tempo-frequenza di ogni traccia su una posizione stereo diversa da quella degli altri bin alla stessa frequenza e allo stesso istante, per ridurre il mascheramento; il risultato è proposto come effetto "strano", non come mix normale.

## Tesi / risultato centrale
- **L'idea.** Non imitare il fonico (come [[perezgonzalez2010]] e Mansbridge et al. 2012), ma cercare ciò che un fonico non può fare a mano: "We propose that an interesting area of exploration for intelligent systems is to strive for processing techniques that are prohibitively difficult to achieve with traditional means and by human practitioners." (p. 1). Estende Verfaille e Zölzer 2006 ([[verfaille2006]]), dove il panning dei bin di un segnale può essere deciso dall'analisi di un altro segnale (p. 1).
- **Che cosa misura.** Solo la magnitudine di ogni bin di ogni traccia, frame per frame (eq. 2, p. 2). Non c'è una misura di sovrapposizione o di somiglianza fra coppie di tracce: per ogni bin si ordinano le tracce per magnitudine.
- **Come decide la posizione** (pp. 2-3). Le posizioni possibili sono J, tante quante le tracce, distribuite sulle radici di Chebyshev spostate in modo da addensarsi al centro (eq. 7, Fig. 1, p. 3); gli estremi non si usano mai. In ogni bin le J tracce occupano le J posizioni, una ciascuna: "This gives us fixed position to which we shall map our J tracks differently for each t-f bin." (p. 2). Il primo frame segue un ordinamento di tipo Siegel-Tukey per magnitudine, che manda i bin più forti verso i lati: "This ordering would place heavier track-bins towards the extremes, yet would tend to enforce constraint 1." (p. 3). Dal secondo frame in poi un algoritmo greedy rispetta quattro vincoli "laschi" (p. 3): (1) equilibrio sinistra/destra delle magnitudini in ogni bin; (2) somma uguale delle magnitudini su ogni posizione in ogni frame; (3) un bin non può saltare più di due posizioni fra frame successivi; (4) sotto circa 150 Hz tutto al centro. Guadagni con la legge seno-coseno (eq. 5-6, p. 2).
- **Tempi.** Finestra molto lunga (2^15 o 2^16 campioni a 44,1 kHz) con hop di 1/16: l'effetto è lento, e produce una sbavatura "as if they had been put through a nonlinear reverb" (p. 2).
- **Analisi oggettiva** (pp. 3-4, Tab. 1). Su quattro brani (circa 20 s) i vincoli 1 e 2 sono rispettati molto meglio che con un panning casuale dei bin; la finestra lunga funziona meglio della corta.
- **Valutazione** (pp. 4-5). 20 persone "of moderate experience with audio engineering" (p. 4), cuffie a 83 dB, doppio cieco, 4 brani da 20 s, 4 versioni da ordinare (mono M, stereo statico di un fonico professionista S, algoritmo con finestra lunga Lg, ancora con finestra corta Sh) secondo chiarezza, "production value" ed eccitazione. Lo stereo del professionista vince in production value, l'algoritmo regge in chiarezza e vince in eccitazione (p. 4, Fig. 3 p. 5).

## Cosa citare (e dove nella mia tesi)
- Lo scopo dichiarato, separare: la tecnica "dynamically maps the azimuth positions of each track’s time-frequency bins with the goal of reducing masking between source signals by dynamically separating them across space" (p. 1, Abstract) → §5.3-5.4: secondo precedente relazionale, dopo [[perezgonzalez2010]], con lo stesso solo verso (separare).
- La regola operativa: "Pan each resulting time-frequency (t-f) bin on each track independently, placing the heaviest (magnitude-wise) bins of each track to non-colliding locations." (p. 2) → §5.4: la relazione fra tracce esiste solo dentro lo stesso bin e lo stesso frame, ed è sempre di esclusione.
- Il cambio di prospettiva rispetto al mixaggio automatico: "Previous approaches have relied on grounded theory, trying to mimic the decisions that a human sound engineer would undertake." (p. 1) e "following a radically different approach that focuses in the creation of a novel type of tool" (p. 1) → §2.3 e §5.3: un primo passo dal mixaggio verso l'effetto, ma ancora dentro il problema del mascheramento.
- Lo statuto dichiarato dagli autori: "It is to be understood as an experimental effect and not a method that can be used in traditional mixing." (p. 5) → §5.3: anche gli autori sentono il limite del "solo separare" e indicano un uso creativo, senza però dare al compositore il controllo della regola.
- L'oggetto percepito resta intero: "It is safe to assume that a listener will not understand that there is an explosion of panned events, and is still very much able to identify each sound source as being one." (p. 5) → §5.4 e §5.8: spostare bande o bin di un suono non sposta il suono come oggetto; argomento per la scelta dello strumento di muovere suoni interi. Attenzione: è un'assunzione degli autori, non un risultato misurato.
- Il risultato d'ascolto: "The professional version is superior in terms of production value perception, yet our algorithm competes in terms of clarity." (p. 4); "Our algorithm also yields the best score for excitement, beyond the error bounds, which validates the hypothesis of using it on a mix for its ’special effect’ character." (p. 4) → §5.3, come dato di contesto.
- Le scelte di posizione sono euristiche per ammissione degli autori: "the azimuthal positional choices on this work were mainly heuristic" (p. 5) → §5.4.
- Gli usi proposti, fra cui uno espressivo: "In song sections, where the producer wishes to add a subtle other-worldly feeling to a part." (p. 5) → §5.3, come unico accenno a un uso non correttivo, sempre nel quadro della produzione.

## Metodo riusabile
- **Confronto con una versione fatta a mano da un esperto e con un'ancora** (p. 4): ordinamento di quattro versioni dello stesso materiale su più scale (chiarezza, qualità, eccitazione), con test di Friedman sulla coerenza fra ascoltatori. Per lo strumento si potrebbe confrontare la regola "in accordo", la regola "in contraddizione", una spazializzazione fatta a mano dal compositore e una casuale.
- **Metriche di aderenza ai vincoli contro un caso casuale** (eq. 11-12, Tab. 1, pp. 3-4): utile per verificare che una regola relazionale produca davvero l'effetto voluto rispetto al caso.
- **Posizioni discrete addensate al centro** (radici di Chebyshev, eq. 7, p. 3), con limite di passo fra frame per stabilità: una soluzione semplice al tremolio delle posizioni.

## Come si collega al mio lavoro
- **È un secondo precedente relazionale?** Sì, nello stesso senso di [[perezgonzalez2010]]: la posizione di ogni traccia è decisa insieme a quella delle altre (architettura cross-adattiva, p. 1). Il log ICST (`09_internship/ICST_Zurich.md`, riga 2966: "il mixaggio automatico (Perez Gonzalez & Reiss 2010) è relazionale ma serve solo a separare") va esteso: Pestana e Reiss 2014 è relazionale, serve anch'esso solo a separare (p. 1, Abstract; p. 2), ma si dichiara effetto e non metodo di mix (p. 5).
- **In che cosa differisce da Perez Gonzalez e Reiss 2010.** Là ogni traccia intera riceve una posizione fissa in base alla sua banda dominante, e le tracce con la stessa banda si allargano a passi uguali. Qui la granularità scende al singolo bin di ogni frame: una stessa traccia è sparsa in tutte le posizioni insieme, e le posizioni cambiano nel tempo. Là la relazione è "stessa banda dominante"; qui non c'è soglia: tutte le tracce sono sempre separate in ogni bin, a prescindere da quanto si sovrappongano davvero (la sovrapposizione decide solo chi va ai lati, tramite l'ordine di magnitudine, p. 3).
- **Rispetto allo strumento di Lorenzo.**
  - *Segno.* Qui c'è un solo verso, fisso: ciò che coincide si allontana. Non c'è la possibilità di avvicinare i simili, né una scelta del compositore fra accordo e contraddizione.
  - *Che cosa si misura.* Magnitudine per bin, non una sovrapposizione spettrale fra coppie di suoni; nessuna vicinanza temporale fra suoni diversi: la relazione vale solo fra ciò che suona nello stesso frame.
  - *Oggetto.* Bin di tracce, non suoni interi; e gli autori stessi assumono che l'ascoltatore continui a sentire la sorgente come una (p. 5). Lo strumento sposta il suono intero perché è il suono che deve cambiare posto.
  - *Spazio.* Solo azimut stereo con panning d'ampiezza (eq. 5-6, p. 2), niente distanza né elevazione, niente Ambisonics; valutazione in cuffia per compromesso (p. 4).
  - *Uso.* Mix e live sound (p. 5); l'eccitazione è misurata, ma la forma musicale non entra.
- Con [[kimboyle_spectral]] e [[james2013timbral]] appartiene alla famiglia della spazializzazione spettrale (un suono diviso in bande o bin sparsi nello spazio); con [[perezgonzalez2010]] alla famiglia del mixaggio cross-adattivo. Sta all'incrocio delle due, ed è per questo il confronto più utile per dire che cosa fa di diverso lo strumento: relazione fra suoni interi, con segno scelto.

## Gap / limiti (spazio che lascio io)
- Un solo scopo, ridurre il mascheramento separando; nessun avvicinamento, nessun segno, nessuna contraddizione.
- Nessuna misura di somiglianza fra tracce e nessuna dimensione temporale oltre il frame corrente.
- Divide i suoni in bin invece di spostare suoni interi; l'identità della sorgente si assume conservata, non è misurata (p. 5).
- Solo stereo, solo azimut, solo panning d'ampiezza; nessuna prova su altoparlanti (cuffie, p. 4).
- Fuori tempo reale; "The research for a real-time strategy is in the works." (p. 5).
- Valutazione piccola (20 persone, 4 brani da 20 s), ordinamento relativo e non giudizi assoluti; per il production value il test di Friedman trova risposte casuali (p. 4).
- Scelte euristiche ammesse dagli autori (p. 5); i vincoli 1 e 2 non si possono rispettare insieme al 3 e diventano "lax rules" (p. 3); l'algoritmo greedy non è scritto per intero ("more prone to be described then notated", p. 3).
- Piccola incongruenza: a p. 2 la finestra scelta è 2^16 ("one update approximately every 1.49 seconds"), mentre in valutazione e in Tab. 1 la versione migliore ha finestra 2^15 (p. 4). Nella stessa frase "update" sembra riferito alla durata della finestra, non all'hop. Non tocca il senso del lavoro.

## Bibliografia utile da inseguire
Mansbridge, Finn e Reiss 2012, *An Autonomous System for Multi-track Stereo Pan Positioning* (133rd AES Convention); Perez Gonzalez e Reiss 2008, *Improved Control for Selective Minimization of Masking Using Inter-Channel Dependancy Effects* (DAFx-08); Reiss 2011, *Intelligent Systems for Mixing Multichannel Audio* (DSP 2011, rassegna); Kleczkowski e Kleczkowski 2006, *Advanced Methods for Shaping Time-Frequency Areas for the Selective Mixing of Sounds* (120th AES Convention); Pestana 2013, tesi di dottorato *Automatic Mixing Systems Using Adaptive Digital Audio Effects* (UCP); Pulkki 2007 (DirAC, JAES 55(6)); Griesinger 2002, *Stereo and Surround Panning in Practice* (112th AES). Già in `tesi.bib`: [[verfaille2006]], [[perezgonzalez2010]].
