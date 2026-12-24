---
title: "Champs vectoriels pour le contrôle de la spatialisation"
authors: "Carpentier, Thibaut; Gerzso, Andrew"
year: 2019
venue: "Actes des Journées d'Informatique Musicale (JIM 2019), LaBRI, Bayonne, maggio 2019 (secondo la copertina HAL del PDF). 5 pp. senza numeri stampati. Senza DOI, non in tesi.bib. HAL Id hal-03111478, depositato il 15 gen 2021."
citekey: carpentier2019champs   # provvisoria: senza DOI, non in tesi.bib
strand: [compositivo]
tags: [spatialization-tools, rules-as-composition]
status: letta
pdf: "https://hal.science/hal-03111478/document (HAL, licenza 'HAL Authorization'; scaricato il 24 dic 2026). Letto per intero il 24 dic 2026, bibliografia compresa. Il PDF ha 6 pagine: PDF p. 1 è la copertina HAL, l'articolo occupa le PDF pp. 2-6 senza numeri stampati. Le pagine citate sono quindi 'PDF p. N'. Le figure non sono state viste, solo le didascalie."
related: ["[[carpentier2019steering]]", "[[garcia2015]]", "[[mathew2017]]", "[[carpentier2015spat]]", "[[schwarz2007]]", "[[ellberger2014ssmn]]", "[[gottfried2015]]", "[[MOC_filone_compositivo]]"]
---

# Carpentier e Gerzso 2019, la versione francese di *simone*

*Nota dell'agente (24 dic 2026, giro del pomeriggio). È la versione francese, per le JIM 2019, dello stesso strumento descritto in inglese per l'ICMC 2019 (nota [[carpentier2019steering]]). Qui annoto soprattutto quello che il testo francese dice in più o dice in modo diverso. Serve al §4.1 (le tre vie), al §4.4 (regole locali e stato) e al §4.5 (la regola globale).*

## Riferimento completo
Carpentier, T. e Gerzso, A. (2019). Champs vectoriels pour le contrôle de la spatialisation. In *Actes des Journées d'Informatique Musicale (JIM 2019)*, LaBRI, Bayonne, maggio 2019. HAL: hal-03111478. Senza DOI (nessun DOI nel PDF né in OpenAlex con `cerca`), non in `tesi.bib`. Affiliazioni: CNRS, IRCAM, Sorbonne Université, UMR STMS (Carpentier); IRCAM (Gerzso) (PDF p. 2).

**Discrepanze.** Il PDF non dà le pagine negli atti. Due piccole sviste nel testo: "Reynold" invece di Reynolds (PDF p. 5) e "Juy 2018" nella voce [4] della bibliografia (PDF p. 6).

## In una frase
*simone* è un oggetto per Max, distribuito con Spat~, che disegna un campo vettoriale 2D su una griglia di celle: i punti "lanciati" nel campo si muovono da soli secondo la cella in cui si trovano, e le loro posizioni diventano traiettorie di sorgenti sonore.

## Tesi / risultato centrale
- **La traiettoria come paradigma.** Il movimento di sorgenti puntiformi è una delle pratiche più comuni, e "La notion de trajectoire constitue ainsi un paradigme essentiel pour l’écriture et l’organisation spatio-temporelles de la musique." (PDF p. 2).
- **Tre famiglie di strumenti** (PDF p. 2): editor "de bas-niveau" che trattano lo spazio come tracce di automazione; tecniche algoritmiche (traiettorie parametriche, processi stocastici, stormi, modelli fisici, motori di vincoli); editor simbolici "de plus haut-niveau" (SSMN, IanniX, i-score). Gli strumenti di solito separano l'interfaccia di scrittura dal motore di resa (PDF p. 2). *simone* "s’inscrit à la fois dans les catégories algorithmique et symbolique." (PDF p. 3).
- **Il funzionamento.** Griglia di N × M celle (17 × 17 nell'esempio); ogni cella ha una direzione e una velocità; la velocità si vede come un cerchio, non come la lunghezza della freccia, per rendere più facile la modifica (PDF p. 3). A ogni passo la traiettoria di un punto è pesata dal vettore della cella corrente (PDF p. 4). Il passo lo dà un messaggio `/move` da un metronomo (PDF p. 4). Le coordinate escono in [−1; 1] (PDF p. 4). Un'inerzia fra 0 e 100 % usa la storia del punto (PDF p. 4).
- **Undici operatori di cella** (PDF p. 5, Figura 2): vuota, vettore, vettore con intervallo casuale, vettore radiale, riflettore, casuale, repulsore, attrattore, teletrasporto, cambio di velocità, deviazione. Con questi si possono simulare quasi tutti gli *steering behaviors* di Reynolds (PDF p. 5).
- **Lo scopo.** Non un simulatore fisico: "le logiciel est avant tout destiné à des compositeurs, et pour des usages créatifs." (PDF p. 3).
- **In più rispetto alla versione inglese** (per quanto riporta la nota [[carpentier2019steering]]): la nota 1 dà l'origine dello strumento, "Une première mouture, alors intitulée xvf, a été présentée oralement par Andrew Gerzso lors des ateliers du Forum Ircam en novembre 2010" (PDF p. 3), mai distribuita. E una frase sui compositori, che "ont coutume de jongler entre différentes perspectives" per costruirsi un proprio modo di rappresentare il movimento (PDF p. 3).

## Cosa citare (e dove nella mia tesi)
Citazioni copiate dal testo estratto; pagine del PDF (nessun numero stampato).
- "La notion de trajectoire constitue ainsi un paradigme essentiel pour l’écriture et l’organisation spatio-temporelles de la musique." (PDF p. 2) → §4.1: la scrittura dello spazio pensata come traiettoria di punti. La tesi parte da un'altra unità: l'accordo, una forma che cambia (§4.4).
- "les outils proposent une séparation claire entre l’interface d’écriture (dans laquelle les compositeurs peuvent générer et éditer des trajectoires) et le moteur de rendu (en charge de la production et du traitement des signaux audio)." (PDF p. 2) → §4.1 e §4.2: la stessa separazione che la tesi usa fra regole e renderer (metadati ADM da una parte, decodifica dall'altra).
- "l’exploration est en partie prévisible (le champ vectoriel étant facilement appréhendé à l’œil nu) et en partie « improvisée »" (PDF p. 3) → §4.1, via generativa: una parte del risultato non si riconduce a una scelta del compositore.
- "Cela ne repose pas sur une formulation globale des actions des personnages (comme leur destination ou leur objectif à long terme), mais utilise au contraire des informations locales pour mettre à jour les trajectoires des agents de façon incrémentale, étape par étape." (PDF p. 3) → §4.5: è il contrario della calibrazione, la regola che guarda tutto il brano.
- "Augmenter l’inertie rend les trajectoires plus fluides, tandis que les particules ayant une faible inertie peuvent changer subitement de direction si le champ vectoriel présente des singularités." (PDF p. 4) → §4.4 (le pause): un'altra forma di stato, la posizione che dipende dalla storia.
- "Une itération de calcul est déclenchée par l’envoi d’un message /move, typiquement asservi à un métronome." (PDF p. 4) → §4.4 e §4.6: il tempo del movimento viene da un orologio esterno; nella tesi viene dagli attacchi della partitura e dal trasporto della DAW.
- "Le champ vectoriel sous-jacent peut être généré via diverses techniques, paramétrisé par des équations mathématiques, dessiné à la main, ou issu d’un mapping de données." (PDF p. 5); prima, fra i dati esterni, "des bulletins météorologiques temps-réel" (PDF p. 4) → §4.1: la partitura non è mai indicata come sorgente del campo.

## Metodo riusabile
L'assegnazione di un tipo a un gruppo di celle con il *pattern matching* OSC, per esempio `/row/[2-5]/col/*/type repeller` (PDF p. 5). È un modo compatto di scrivere una regola su una regione dello spazio. Una mia ipotesi: una sintassi simile potrebbe servire a un file di regole per L1 (§4.2), per esempio per dire "tutte le voci di un accordo teso". Per il resto vale quanto scritto nella nota inglese.

## Come si collega al mio lavoro
Conferma, in francese e per il pubblico delle JIM, la lettura della nota [[carpentier2019steering]]. All'IRCAM lo spazio ricavato da comportamenti, invece che da curve disegnate, è una via riconosciuta. Ma nel senso del §4.1 è una via generativa: il campo viene da equazioni, dal disegno o da dati esterni, non dalla musica. La tassonomia in tre famiglie (PDF p. 2) non ha posto per la terza via della tesi, quella per regole lette dalla partitura. La separazione fra scrittura e resa (PDF p. 2) è invece la stessa premessa della tesi e di [[garcia2015]]. Con [[mathew2017]] condivide l'idea che la traiettoria sia la figura dominante. Come seconda applicazione gli autori indicano la sintesi concatenativa per corpus ([[schwarz2007]]), dove il campo naviga uno spazio di descrittori (PDF p. 5): è il punto in cui uno spazio di descrittori musicali entra nel discorso, ma solo come altro uso dello strumento.

## Gap / limiti (spazio che lascio io)
- **Nessuna musica.** Nessuna opera, nessun esempio sonoro, nessuna valutazione con compositori o ascoltatori. L'uso "intuitif" è dichiarato (PDF p. 5), non mostrato.
- **Solo 2D.** Il campo è piano (PDF p. 3); l'altezza non c'è.
- **Il movimento non dipende da ciò che i suoni suonano.** Né armonia, né dinamica, né registro. È lo spazio che il cap. 4 riempie.
- **Il punto singolo.** I comportamenti collettivi, con vincoli fra traiettorie, sono lavoro futuro (PDF p. 5). Nella tesi l'unità è l'accordo fin dall'inizio.

## Bibliografia utile da inseguire
- Garcia, J., Carpentier, T. e Bresson, J. 2017, "Interactive-compositional authoring of sound spatialization", *Journal of New Music Research* 46(1): 74-86.
- Pachet, F. e Delerue, O. 1998, "Constraint-Based Spatialization", DAFx, Barcellona: un precedente per regole.
- Celerier, J.M., Desainte-Catherine, M. e Couturier, J.M. 2016, "Outils d’écriture spatiale pour les partitions interactives", JIM 2016, Albi, pp. 82-92.
- Normandeau, R. 2015, "Octogris2 et ZirkOSC2 : outils logiciels pour une spatialisation sonore intégrée au travail de composition", JIM 2015, Montréal.
- Reynolds, C.W. 1999, "Steering Behaviors For Autonomous Characters", Game Developers Conference, pp. 763-782.
