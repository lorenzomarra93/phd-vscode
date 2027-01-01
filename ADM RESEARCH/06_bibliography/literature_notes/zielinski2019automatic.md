---
title: "Automatic Spatial Audio Scene Classification in Binaural Recordings of Music"
authors: "Zieliński, Sławomir K.; Lee, Hyunkook"
year: 2019
venue: "Applied Sciences 9(9), 1724 (22 pp.); doi:10.3390/app9091724. Ricevuto 4 apr, accettato 19 apr, pubblicato 26 apr 2019. Białystok University of Technology; Applied Psychoacoustics Laboratory, University of Huddersfield. CC BY 4.0."
citekey: zielinski2019automatic
strand: [analitico, percettivo]
tags: [binaural, spectral-descriptors, dataset]
status: letta
pdf: "https://www.mdpi.com/2076-3417/9/9/1724/pdf?version=1556251915 ; scaricato il 1 gen 2027. PDF di 22 pagine, numerate 'N of 22' (pagina stampata = pagina del PDF): testo pp. 1-19, bibliografia pp. 20-22. Testo estratto con pdftotext e letto per intero. Attenzione: nelle pp. 4, 8, 13 e 15-17 il PDF contiene anche il testo della versione di revisione sovrapposto, e l'estrazione lì esce mescolata; da quelle pagine non cito frasi testuali. Figure 1-6 e tabelle 1-8: lette didascalie, valori e testo che le spiega."
related: ["[[zielinski2022spatial]]", "[[francombe2017evaluation]]", "[[conetta2015spatial]]", "[[mroz2022pursuing]]", "[[stefanowska2024spatial]]", "[[MOC_filone_analitico]]", "[[MOC_percettivo]]"]
---

# Zieliński e Lee 2019: riconoscere a macchina dove stanno primo piano e sfondo in una registrazione binaurale

*Nota dell'agente (1 gen 2027, giro del pomeriggio). Per §7.2 e §7.3; di lato cap. 6. Voce `da-leggere` del cap. 7, aggiunta il 1° gen. Letta come riserva: Larrieu 2020 e Stitt et al. 2014 non si sono aperti (vedi in fondo).*

**Metadati.** Coincidono con `tesi.bib`: autori, titolo, rivista, volume 9, numero 9, articolo 1724, DOI. "1724" è il numero dell'articolo, non una pagina: l'articolo ha 22 pagine. Il corpus binaurale, le feature e il codice sono su Zenodo (10.5281/zenodo.2639058, p. 1).

## In una frase
Gli autori sintetizzano 5.928 brevi estratti binaurali di musica (7 s) con 13 insiemi di risposte all'impulso binaurali di stanze (BRIR), in tre scene spaziali (primo piano davanti e sfondo dietro, il contrario, primo piano tutto intorno), e addestrano un classificatore LASSO su 1.376 feature per riconoscere la scena.

## Tesi / risultato centrale
Le tre scene (tab. 1, p. 4) sono: FB, primo piano davanti e sfondo dietro, come in sala da concerto; BF, il contrario, che si trova per esempio nei giochi e nella realtà virtuale; FF, ascoltatore circondato dal primo piano, frequente nel pop binaurale (p. 4, parafrasi). La categoria viene dal paradigma delle scene di Rumsey 2002 (p. 4). Il metodo non separa le sorgenti e non sa quante sono: da 5 a 42 nel test (p. 3). Obiettivo dichiarato: "the objective of the proposed method is to classify spatial audio scenes with regards to a distribution pattern of a foreground and background audio content." (p. 5). "Head movements were not considered in the study." (p. 1).

Il corpus: 152 registrazioni multitraccia (112 per l'addestramento, 40 per il test), generi diversi, ogni traccia trattata come un oggetto in primo piano (p. 5). Posizioni casuali entro ±30° davanti, o nello specchio dietro (p. 7). Quattro famiglie di feature: RMS, indizi binaurali (ILD, ITD, IC su 42 bande), spettrali, MFCC (pp. 8-10).

I risultati. Un solo modello su tutti i dati: 76,9% al test; da soli, indizi binaurali 73,1%, MFCC 69,0%, spettrali 52,2%, RMS 39,9%, contro il 33,3% del caso (p. 11). Un modello per ogni BRIR va molto meglio, dal 74,2% al 98,3% (p. 11). Ma "These outcomes implied that the classification model learned well the cues important for the discrimination between the spatial scenes within each BRIR set, however, it struggled to identify universal features required by a single, generic model." (p. 11). Con la prova "leave-one-BRIR-out" la media al test scende: "The average accuracy level obtained upon testing was equal to 56.8%." (p. 14). Addestrato su un insieme con sintesi WFS e provato sull'altro, il modello arriva all'82,5%; gli autori concludono: "This outcome indicated that the generalizability of the method may have strongly depended on the algorithm used to synthesize binaural audio recordings." (p. 14).

Il dato più curioso: gli MFCC pesano quasi quanto gli indizi binaurali. "This study shows that they can also be used as a carrier of spatial information." (p. 18). L'ipotesi degli autori: catturano il filtro del padiglione che distingue davanti e dietro (p. 18), ipotesi non ancora verificata (p. 19).

## Cosa citare (e dove nella mia tesi)
Citazioni copiate dal testo estratto e ricontrollate con una ricerca esatta (spazi e a capo normalizzati); pagine stampate.
- "According to the results, it is possible to automatically identify the spatial scenes using a combination of binaural and spectro-temporal features." (p. 1) → §7.2: un precedente di analisi spaziale automatica su molti brani. Non misura posizioni di singoli oggetti ma una disposizione d'insieme (primo piano e sfondo, davanti e dietro). È la scala a cui il §7.2 vuole leggere opere e film.
- "These outcomes implied that the classification model learned well the cues important for the discrimination between the spatial scenes within each BRIR set, however, it struggled to identify universal features required by a single, generic model." (p. 11) e "This outcome indicated that the generalizability of the method may have strongly depended on the algorithm used to synthesize binaural audio recordings." (p. 14) → §7.3: la stessa scena, resa in stanze e con algoritmi diversi, diventa per la macchina un'altra cosa. La scena si scrive una volta; ciò che arriva dipende dalla resa. È il tema D ("regole indipendenti dall'impianto, ascolto che dipende dall'impianto") visto da un ascoltatore artificiale. Va con [[mroz2022pursuing]] (altoparlanti e cuffia danno ascolti diversi).
- "Interestingly, informal listening tests undertaken by these authors indicated that despite the restriction of the azimuth range to ±30◦ , the perceived panning angle of the synthesized complex binaural recordings was wider than the intended one" (p. 7; il simbolo del grado esce così dall'estrazione) → §7.3 e §4.8: la posizione scritta e quella sentita non coincidono, anche in laboratorio. Solo ascolto informale degli autori: citarlo come tale.
- "This study shows that they can also be used as a carrier of spatial information." (p. 18) → §7.2 e cap. 6: se i descrittori di timbro portano informazione spaziale, timbro e spazio non si separano del tutto nella misura. Utile anche al cap. 5 (spazio e morfologia del suono). Cautela: il risultato vale per la distinzione davanti/dietro in binaurale.
- "it could be hypothesized that the classifier used in the pilot experiment might have worked, to some extent, as a genre recognizer rather than as a spatial scene classifier." (p. 3) → §7.2, metodo: in un corpus di opere o film lo spazio si mescola con il genere e lo stile. Serve bilanciare il corpus, come fanno qui con un numero uguale di generi per scena (p. 3).
- "Formal listening tests, allowing the authors to compare the results obtained using the “machine listener” and human listeners, as well as to verify the definitions of the spatial scenes, were beyond the scope of the present work." (p. 19) → §7.2 e §7.3: le categorie della macchina non sono ancora tarate sull'ascolto umano. Il confronto arriva dopo, in Zieliński et al. 2020 (`zielinski2020comparison`, in `tesi.bib`).

## Metodo riusabile
- La tassonomia FB, BF, FF (p. 4) come griglia semplice per etichettare scene nei mix immersivi e nei film (cap. 6, §7.2). È già usata da Beresford et al. 2006 e da Lee e Millns 2017 (p. 4).
- Validazione "leave-one-BRIR-out" (p. 14): addestrare su alcune rese e provare su una resa esclusa. Per la tesi: una misura calcolata sui render di una scena ADM andrebbe provata su un render escluso, per vedere se dipende dall'impianto.
- Feature e codice aperti (R, pacchetto caret; corpus su Zenodo, pp. 7, 11): riusabili come confronto, ma il codice non è in Python.

## Come si collega al mio lavoro
Il §7.2 chiede di applicare la stessa analisi a opere e film. Zieliński e Lee mostrano che una lettura automatica dello spazio d'insieme è possibile, ma partono dal segnale binaurale, non dai metadati. La tesi parte dai metadati ADM, dove le posizioni sono scritte e non vanno stimate: questo evita il problema della generalizzazione fra stanze, ma non dice nulla su ciò che si sente. Per il §7.3 il testo è un caso pulito del divario fra scena scritta e scena resa: le posizioni sono note per costruzione, eppure il riconoscimento crolla quando cambia la stanza o l'algoritmo di sintesi. Va con [[francombe2017evaluation]] e [[conetta2015spatial]] (attributi percettivi, resa), [[stefanowska2024spatial]], in [[MOC_filone_analitico]] e [[MOC_percettivo]].

## Gap / limiti (spazio che lascio io)
- Corpus sintetico: posizioni casuali, brani di 7 s, nessuna intenzione compositiva. Non c'è forma, né tempo musicale.
- Solo piano orizzontale, solo ±30° davanti e lo specchio dietro; niente altezza, niente movimento, testa ferma (pp. 1, 7).
- Nessuna prova d'ascolto formale (p. 19); le osservazioni percettive sono ascolti informali degli autori (pp. 6, 7, 19).
- La "tecnica dello specchio" per creare le BRIR posteriori presuppone stanze simmetriche; gli autori ammettono che l'ipotesi è violata (pp. 6, 18-19).
- Un solo classificatore (LASSO) (p. 19).
- Nessun legame con la musica applicata o con l'audio a oggetti.

## Bibliografia utile da inseguire
- Rumsey, F. 2002, "Spatial quality evaluation for reproduced sound: Terminology, meaning, and a scene-based paradigm", *JAES* 50: 651-666 (p. 20).
- Zieliński, S. K. e Lee, H. 2018, FedCSIS (lo studio pilota su registrazioni reali, p. 20).
- Beresford, K., Zieliński, S., Rumsey, F. 2006, "Listener Opinions of Novel Spatial Audio Scenes", 120ª AES Convention (p. 21).
- Lee, H. e Millns, C. 2017, libreria MAIR, 143ª AES Convention (p. 21).
- Wightman, F. e Kistler, D. 1999, confusione davanti/dietro e movimento della testa, *JASA* 105: 2841-2853 (p. 22).
- George et al. 2010 e Conetta et al. 2014 (timbro nei modelli di qualità spaziale, p. 22).

## Note dell'agente (1 gen 2027)
Letto per intero. Citazioni cercate con una ricerca esatta sul testo estratto pagina per pagina. Le definizioni della tab. 1 (p. 4) sono parafrasate perché quella pagina esce mescolata dall'estrazione. I nessi con metadati ADM, tema D, cap. 5 e cap. 6 sono mia lettura.

**Tentativi falliti nello stesso giro.** Larrieu 2020 (`larrieu2020analysis`): HAL (hal-03309248) risponde con una verifica anti-bot, il PDF di MIT Press con una pagina di verifica del browser (403). Stitt, Bertet e van Walstijn 2014 (`stitt2014centre`): pureadmin.qub.ac.uk dà ancora 503, pure.qub.ac.uk una pagina di verifica del browser (403). Nessun aggiramento.
