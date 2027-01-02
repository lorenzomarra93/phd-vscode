---
title: "Analysis and Modeling of Timbre Perception Features in Musical Sounds"
authors: "Jiang, Wei; Liu, Jingyu; Zhang, Xiaoyi; Wang, Shuang; Jiang, Yujian"
year: 2020
venue: "Applied Sciences 10(3): 789, pubblicato il 22 gennaio 2020 (ricevuto il 25 dic 2019, accettato il 20 gen 2020); doi:10.3390/app10030789. Communication University of China, Pechino."
citekey: jiang2020analysis
strand: [percettivo]
tags: [spectral-descriptors, perceptual-eval]
status: letto
pdf: "https://www.mdpi.com/2076-3417/10/3/789/pdf?version=1581424972 (MDPI, versione editoriale, CC BY); scaricato il 2 gen 2027. 23 pagine PDF (testo pp. 1-19, appendice pp. 19-20, bibliografia pp. 20-23). L'articolo ha solo il numero 789: le pagine citate sono quelle del PDF, che coincidono con i numeri stampati in alto ('N of 23'). Testo estratto con pdftotext. Letto per intero, appendice e bibliografia comprese; formule, figure e tabelle solo nel testo che le commenta. In alcune pagine (4, 7, 12, 15, 17) il PDF ha uno strato di testo doppio e l'estrazione mescola le righe: lì ho letto la versione pulita che segue nella stessa pagina."
related: ["[[liu2022comparison]]", "[[elliott2013acoustic]]", "[[peeters2011]]", "[[kazazis2022interval]]", "[[MOC_percettivo]]"]
---

# Jiang et al. 2020: uno spazio timbrico costruito con gli aggettivi

*Nota dell'agente (2 gen 2027, giro del pomeriggio). Per §5.1 e §5.2. Voce `da-leggere` del cap. 5, aggiunta il 2 gen 2027 (il `perche` di `tesi.bib` era scritto "solo dal titolo"). Stesso gruppo di Liu et al. 2022 ([[liu2022comparison]]): Jingyu Liu, Shuang Wang e Yujian Jiang firmano tutti e due.*

**Metadati.** Titolo, rivista, volume, numero, anno e DOI corrispondono a `tesi.bib`. Il campo `pages` (`789`) è il numero d'articolo; l'articolo ha 23 pagine. Due precisazioni. Il terzo autore in `tesi.bib` è "Xiao–Yi Zhang", con un trattino; l'articolo stampa "Xiaoyi Zhang" (p. 1). Conviene correggere. Il `perche` va riscritto dopo la lettura (proposta in fondo).

**Incoerenze interne.** (1) Il numero degli strumenti cinesi cambia. La p. 5 scrive "including 36 Chinese orchestral instruments, 12 Chinese minority instruments, and 24 Western orchestral instruments". L'abstract (p. 1) e l'appendice (p. 19) scrivono "including 37 Chinese orchestral instruments, 11 Chinese minority instruments, and 24 Western orchestral instruments". La tabella A1 conta 37 e 11 (p. 19). Il totale resta 72. (2) I 54 parametri con "Twelve time-varying statistics" danno, secondo il testo, 166 dimensioni (p. 10). Il conto non torna (54 × 12 = 648); il totale 166 viene dalla tabella 6 (p. 11), dove ogni parametro ha un numero diverso di valori. Il testo nomina solo otto statistiche. (3) Per lo spazio timbrico gli autori fanno la media dei punteggi fra i soggetti (p. 17) e poi usano un MDS che "considers individual differences between subjects" (p. 17). Mia lettura: se i dati sono già mediati, i pesi dei singoli soggetti non entrano.

## In una frase
Gli autori costruiscono un lessico cinese del timbro (32 termini, poi 16, poi cinque coppie opposte), fanno giudicare 72 strumenti su queste coppie, predicono i giudizi da 166 valori di descrittori e costruiscono uno spazio timbrico 3D di 37 strumenti cinesi a partire dai giudizi verbali, non da confronti a coppie.

## Tesi / risultato centrale
Il lavoro ha tre parti. Prima il lessico: 329 termini dalla letteratura e da un'inchiesta, poi 174, poi i 32 più scelti (p. 5). Nell'esperimento A, 41 musicisti dicono se un termine va bene per un suono (p. 6). Con MDS e analisi dei gruppi i 32 termini diventano 16 (tabella 3, p. 6). Togliendo i termini troppo correlati restano cinque coppie opposte: chiaro/scuro, secco/morbido (raspy/mellow), acuto/pieno (sharp/vigorous), ruvido/puro, rauco/consonante (tabella 5, p. 8).

Poi il modello. Nell'esperimento B, 34 musicisti danno un voto su nove livelli a ogni strumento per ogni coppia, con il metodo delle categorie successive e la scala di Thurstone (p. 10). Reti neurali, random forest, regressione lineare e SVR predicono i voti dai descrittori (Timbre Toolbox e MIRtoolbox, p. 10). Il risultato in media: "the neural network (0.915) and random forest (0.864) outperformed multiple linear regression (0.665) and support vector regression (0.670)" (p. 15). I numeri sono coefficienti di correlazione fra predizione e voto, non varianza spiegata (p. 15). La validazione usa il 20% dei dati (p. 14), cioè circa 14 strumenti su 72 (mio calcolo).

Infine lo spazio. Invece di chiedere la distanza fra ogni coppia di suoni (n²/2 prove, p. 16), gli autori fanno votare i 37 strumenti cinesi sui 16 termini (esperimento C). "These results constituted the feature vector for the sample and the distance to each vector was calculated to obtain the dissimilarity of all samples." (p. 16). Da queste distanze l'MDS ricava tre dimensioni (p. 17). La prima si legge bene: "As such, dimension 1 could be defined as “bright/vigorous.”" (p. 18). La seconda va con rauco contro consonante (p. 18). La terza quasi non si legge: "the correlation of dimension 3 was not as obvious, as it was only slightly correlated with “full/mellow.”" (p. 18).

## Cosa citare (e dove nella mia tesi)
Citazioni copiate dal testo estratto e ricontrollate con una ricerca esatta, pagina per pagina; pagine del PDF (uguali a quelle stampate).
- "These results constituted the feature vector for the sample and the distance to each vector was calculated to obtain the dissimilarity of all samples." (p. 16) → §5.1: un esempio pubblicato di geometria del timbro costruita con una scelta. Lo spazio nasce dai 16 aggettivi scelti dagli autori, non da un giudizio diretto di somiglianza. Cambiando i termini cambia lo spazio. È l'argomento del §5.1: la geometria non è data, la costruisce chi sceglie le misure.
- "Timbre spaces are continuous perceptual spaces and a uniform distribution sample set is beneficial to the construction of continuous timbre spaces." (p. 16) → §5.1: la tesi opposta alla mia, detta come premessa e non dimostrata. Utile da citare come posizione corrente da discutere.
- "As such, dimension 1 could be defined as “bright/vigorous.”" (p. 18) e "the correlation of dimension 3 was not as obvious, as it was only slightly correlated with “full/mellow.”" (p. 18) → §5.2: anche con strumenti non occidentali e un lessico cinese la prima dimensione è la brillantezza. La terza resta senza nome. Appoggia la scelta della brillantezza come prima qualità dello strumento (§5.4).
- "previous research has shown that timbre and pitch are not independent in certain cases" (p. 5), da cui "timbre perception features presented in this paper include pitch as a factor" (p. 5) → §5.2 e §5.9: gli autori non separano altezza e timbro; le clip sono scale e brani di 6-10 s (p. 5). Quindi i loro "chiaro" e "scuro" contengono anche il registro. Va con Allen e Oxenham 2014 e Marozeau et al. 2003 nel §5.2.
- "the distribution of timbre values for Chinese instruments differed significantly from Western instruments" (p. 11) → §5.2, di lato: gli strumenti cinesi coprono un campo più largo sulle scale secco/morbido e rauco/consonante (p. 11). Un corpus fatto solo di strumenti occidentali riduce il campo dei descrittori. Vale anche per il corpus dello studio (§5.9).

## Metodo riusabile
- La via indiretta allo spazio timbrico (pp. 16-17): voti su poche scale verbali, poi distanza euclidea fra i vettori, poi MDS. Costa molto meno dei confronti a coppie. Per §5.7 potrebbe servire solo come prova rapida con i colleghi, dicendo che lo spazio che ne esce dipende dalle scale scelte.
- La tabella 4 (p. 8) come avvertimento. Chiaro e acuto correlano a 0,90, scuro e pieno a 0,93 (mia lettura della tabella). Due coppie su cinque misurano quasi la stessa cosa. Se lo strumento di §5.4 usa più qualità, conviene controllare le loro correlazioni sul corpus prima di dare loro due assi.
- L'elenco dei 166 valori (tabella 6, p. 11) come lista di controllo dei descrittori, accanto a [[peeters2011]].

## Come si collega al mio lavoro
Il §5.1 sostiene che il timbro non ha una geometria e che costruirla è l'atto compositivo. Jiang et al. costruiscono una geometria e la chiamano scoperta. Il loro metodo mostra bene che cosa decide la forma dello spazio: i termini del lessico (ridotti da 329 a 16 per scelta di giuria e per correlazione, pp. 5-6), i 37 strumenti scelti per coprire il campo in modo "uniforme" (p. 16), il numero di dimensioni fissato sugli studi precedenti (p. 17). Nessuna di queste scelte viene dal suono. Per la tesi è un esempio utile: la stessa costruzione che io rivendico come scelta compositiva, qui è presentata come misura.

Per il §5.2 il testo conferma la brillantezza come asse forte anche fuori dal repertorio occidentale. Dice poco sui rapporti fra suoni: ogni strumento è giudicato da solo, in una sala d'ascolto con tempo di riverberazione di 0,3 s (pp. 6, 10). Il testo non dice se l'ascolto avviene in cuffia o con altoparlanti. Non c'è spazio, non c'è fusione, non ci sono suoni simultanei. Il passo successivo dello stesso gruppo è [[liu2022comparison]]: coppie di strumenti e fusione, con modelli che spiegano molto meno (46%). Il confronto fra i due testi mostra che predire un giudizio su un suono è più facile che predire un giudizio su un rapporto. Va con [[elliott2013acoustic]] (cinque dimensioni per 42 suoni orchestrali) e [[kazazis2022interval]] (le scale percettive dei descrittori) in [[MOC_percettivo]].

## Gap / limiti (spazio che lascio io)
- Una clip per strumento, registrata in camera anecoica con docenti e studenti del College of Music (pp. 4-5). Il testo non descrive dinamica né tecnica di esecuzione.
- Altezza non controllata (p. 5): i giudizi mescolano timbro e registro.
- Nessun confronto a coppie: lo spazio 3D misura distanze fra profili verbali, non somiglianze sentite (p. 16).
- Lo spazio riguarda solo i 37 strumenti cinesi (p. 16); il confronto con gli occidentali è rimandato (p. 19).
- Non sono riportati il valore di stress dell'MDS, il numero di soggetti esclusi (p. 10) né il dispositivo d'ascolto.
- Validazione su circa 14 strumenti (20% di 72, p. 14): i coefficienti vicini a 0,9 vanno presi con cautela.
- Nessun rapporto fra suoni, nessuna sala, nessuna posizione: il testo non tocca lo spazio d'ascolto.

## Bibliografia utile da inseguire
- Zacharakis, Pastiadis e Reiss 2014, *Music Perception* 31: 339-358, studio interlinguistico delle dimensioni semantiche del timbro (rif. 35, p. 21). In `tesi.bib` c'è il seguito del 2015 (`zacharakis2015interlanguage`) e `zacharakis2012interlanguage`.
- Zacharakis e Pastiadis 2016, il modello luminanza-tessitura-massa (rif. 55, p. 22).
- Melara e Marks 1990, interazione fra timbro, altezza e intensità (rif. 57, p. 22; in `tesi.bib` come `melara1990interaction`).
- Wallmark 2019, il lessico del timbro nei trattati d'orchestrazione (rif. 37, p. 21): utile per §5.5 e per il lessico dell'ascolto di §5.7.
- Alluri e Toiviainen 2010, timbro polifonico (rif. 31, p. 21): il timbro di un miscuglio, non di un suono.

## Note dell'agente (2 gen 2027)
Letto per intero. Tredici stringhe cercate con una ricerca esatta sul testo estratto, pagina per pagina, con gli a capo normalizzati: tutte trovate alla pagina indicata. Le citazioni della nota sono fra queste. Le correlazioni della tabella 4 e il numero di strumenti di validazione sono miei (lettura della tabella e calcolo); la tabella 8 (p. 18) esce dall'estrazione per colonne e l'ho letta solo per confermare il testo. Proposta di `perche` per `tesi.bib`: "Per §5.1 e §5.2: spazio timbrico 3D di 37 strumenti cinesi costruito da voti su 16 aggettivi, non da confronti a coppie; prima dimensione brillantezza; altezza non controllata."
