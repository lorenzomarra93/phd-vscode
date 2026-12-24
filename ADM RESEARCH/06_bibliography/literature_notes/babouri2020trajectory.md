---
title: "Trajectory Score Library: A Tool for Algorithmic Spatialisation with Antescofo"
authors: "Babouri, Nadir"
year: 2020
venue: "Journées d'Informatique Musicale (JIM 2020), Strasbourg, ottobre 2020 (secondo la copertina HAL del PDF). Intestazione delle pagine: 'Journées d’Informatique Musicale 2020 – Préactes'; piè di pagina: 'Postpublication – Version provisoire'. 8 pp. senza numeri stampati. Senza DOI, non in tesi.bib. HAL Id hal-03362961, depositato il 2 ott 2021, licenza CC BY 4.0."
citekey: babouri2020trajectory   # provvisoria: senza DOI, non in tesi.bib
strand: [compositivo, notazione]
tags: [spatialization-tools]
status: letta
pdf: "https://hal.archives-ouvertes.fr/hal-03362961/file/BABOURI_N._Trajectory_Score_Library_1.pdf (HAL, CC BY 4.0; scaricato il 24 dic 2026). Letto per intero il 24 dic 2026, bibliografia compresa. Il PDF ha 9 pagine: PDF p. 1 è la copertina HAL, l'articolo occupa le PDF pp. 2-9 senza numeri stampati. Le pagine citate sono quindi 'PDF p. N'. Versione provvisoria dei pre-atti. Le figure non sono state viste, solo le didascalie."
related: ["[[garcia2015]]", "[[bresson2011representation]]", "[[gottfried2022symbolist]]", "[[carpentier2015spat]]", "[[ellberger2014ssmn]]", "[[carpentier2019steering]]", "[[carpentier2019champs]]", "[[zbyszynski2023admosc]]", "[[MOC_filone_compositivo]]"]
---

# Babouri 2020, traiettorie scritte nella partitura elettronica di Antescofo

*Nota dell'agente (24 dic 2026, giro del pomeriggio). Testo nuovo, non ancora in `tesi.bib`. Serve al §4.1 (iscrizione dello spazio accanto alla partitura), al §4.4 e al §4.6 (il tempo dello spazio legato agli eventi musicali), di lato al §4.2.*

## Riferimento completo
Babouri, N. (2020). Trajectory Score Library: A Tool for Algorithmic Spatialisation with Antescofo. In *Journées d'Informatique Musicale (JIM 2020)*, Strasbourg, pre-atti, versione provvisoria (testo curato da Tom Mays, PDF p. 9). HAL: hal-03362961. Senza DOI (nessun DOI nel PDF né in OpenAlex con `cerca`), non in `tesi.bib`. Affiliazione: "Spectacle Vivant & Art Sonore" (PDF p. 2).

**Discrepanze e refusi.** Il titolo sulla copertina HAL ha "Library : A Tool", con lo spazio alla francese. Nel codice del cerchio la prima versione della funzione Y scrive `r*@sin($t)` senza il `$` davanti a `r`, e il processo usa sia `$iniT` sia `$initT` (PDF p. 6); la seconda versione della stessa funzione è corretta (PDF p. 6). Nell'abstract "Ascrentescofo" (PDF p. 2). Alcune note sono in francese ("Voir", PDF pp. 7-8).

## In una frase
Una libreria di script nel linguaggio di Antescofo che trasforma funzioni parametriche (cerchio, linea, Lissajous) in curve di posizione per le sorgenti di Spat5, inviate via OSC, con durate in battiti e quindi sincronizzate al tempo del musicista seguito dal vivo.

## Tesi / risultato centrale
- **Il problema.** Prima le traiettorie si disegnavano in applicazioni esterne (Holo-Edit, IanniX, OM-Spat, SPAT-SCENE, OSCar, Symbolist), e serviva programmazione in più in Max per farle partire, raccogliere i dati, scalarli e sincronizzarli con la musica (PDF p. 2). "Additionally, going back and forth between environments can be quite time consuming." (PDF p. 2).
- **Rassegna degli strumenti** (PDF pp. 3-5). Per ognuno l'autore guarda soprattutto il tempo. Spat5 da solo "does not provide a time-based interface or transport for composing spatialization." (PDF p. 3). Holo-Edit e IanniX hanno una linea del tempo in tempo assoluto (PDF pp. 3-4). OM-Spat lega le traiettorie a una lista di durate in millisecondi (PDF p. 4). OSCar invece rimanda alla linea del tempo della DAW, in tempo assoluto o relativo (PDF p. 5).
- **La libreria** (PDF pp. 5-7). Le traiettorie sono funzioni definite con `@fun_def` e percorse da una `curve` di Antescofo, con un passo (`@grain`) di 0,01 (PDF p. 6). Esempio: il cerchio, con otto parametri (sorgente, posizione iniziale e finale, raggio, centro x e y, numero di giri, durata). Con `::circle("spat1", 0, 2, 1, 0, 0, 1, 4)` "the source spat1" will make one turn counter-clockwise with a radius of 1 during 4 beats." (PDF p. 7; la virgoletta spaiata dopo spat1 è nel testo). L'uscita va a Spat come `/source/1/xy` (PDF p. 7). Apertura e orientamento (*yaw*) di tutte le sorgenti si possono comandare insieme con un `Group` (PDF p. 7).
- **Il tempo.** Tutte le durate sono in battiti, relative al BPM dichiarato o al tempo del musicista calcolato dalla macchina d'ascolto (PDF p. 7). Esempio di partitura: un quadrato fatto di quattro linee di un battito, poi una Lissajous di 16 battiti, al primo evento rilevato (PDF p. 7).
- **Conclusione.** "The aim of the library is to embed the compositional process, with the digital signal processing into a unified interactive system." (PDF p. 8). Lavoro futuro: oggetti nel linguaggio, parametri con nome, ingressi esterni come il *gesture following* (PDF p. 8).

## Cosa citare (e dove nella mia tesi)
Citazioni copiate dal testo estratto; pagine del PDF (nessun numero stampato).
- "These scripts are written in the Antescofo language, a timed synchronous language which allows the use of relative time to synchronize the trajectories with musical events." (PDF p. 2) → §4.4 (l'uscita) e §4.6: anche nella tesi lo spazio cambia sugli attacchi, non su un orologio libero. Qui il legame è con il tempo dell'esecuzione dal vivo; nella tesi con la partitura e con il trasporto della DAW (MTC).
- "It is common in contemporary instrumental writing for composers to include bits of code for the electronic part in their compositional process." (PDF p. 2) → §4.1: la partitura elettronica come luogo della scrittura dello spazio. È ancora una logica di iscrizione: il compositore scrive a mano ogni traiettoria accanto alle note.
- "When the time unit is declared, through the BPM assignment, all the delays between the actions and the durations of the processes become relative to that BPM whether it is fixed or depending on the tempo of the musician and its computation by the listening machine." (PDF p. 7) → §4.4: il glissando della tesi è fissato in millisecondi (250 ms, cioè un sedicesimo a 60 battiti al minuto). Scriverlo in battiti, come qui, lo legherebbe al tempo del brano. Ipotesi mia, non provata.
- "The lack of a timeline makes it difficult to be precise in the drawing of a trajectory, besides the time format is absolute." (PDF p. 3) → §4.1: un argomento pratico contro la via manuale.
- "Nevertheless, the Trajectory Score Library is generic and produces coordinates that can control other spatialization engines." (PDF p. 3, nota 5) → §4.1 e §4.4: la stessa idea di indipendenza dalla resa che la tesi ottiene con ADM-OSC.

## Metodo riusabile
La traiettoria come processo con parametri, chiamato dalla partitura con una riga (PDF pp. 6-7). Un'idea per esporre L1 (§4.2), mia e non dell'autore: al posto dei parametri scritti a mano (raggio, centro, giri), un processo simile potrebbe ricevere i descrittori del §4.3 ($t$, $\bar v$, $\bar p$) e calcolare la posizione. Antescofo darebbe anche il seguito del tempo dal vivo, che la tesi non ha.

## Come si collega al mio lavoro
È il caso più netto, fra quelli letti, di spazio *scritto nella partitura* ma non *ricavato dalla partitura*. Il tempo dello spazio è musicale (battiti, eventi), come nella tesi. La forma dello spazio invece è geometrica (cerchi, linee, Lissajous) e i suoi parametri li sceglie il compositore a mano, evento per evento. Nella terminologia del §4.1 è una iscrizione algoritmica: il simbolo è più potente di un segno grafico, ma una volta scritto il suo comportamento non dipende dalle note che lo circondano. Nel modello del §4.2 la traiettoria sta in L2, accanto alle note; nella tesi la regola sta in L1 e L3 la applica. La rassegna (PDF pp. 3-5) è un buon riassunto degli strumenti IRCAM e vicini, letti dal punto di vista del tempo; completa [[garcia2015]] e [[bresson2011representation]] (OM-Spat, SDIF) e cita [[gottfried2022symbolist]] (qui nella versione TENOR 2018). Con [[ellberger2014ssmn]] condivide l'idea di una notazione che manda comandi a un renderer.

## Gap / limiti (spazio che lascio io)
- **Nessun legame con il contenuto musicale.** Le traiettorie non leggono armonia, dinamica o registro. Il compositore le scrive a mano, solo il tempo è condiviso con la musica.
- **Solo il piano.** Gli esempi usano `/source/n/xy`; l'altezza non compare.
- **Prototipo, nessuna opera.** Nessun brano analizzato, nessuna valutazione con compositori o ascoltatori; la versione è "provvisoria".
- **Coordinate grezze.** L'unità del raggio dipende da Spat; non si parla di impianto, di calibrazione o di sala. Il §4.5 della tesi affronta proprio questo.

## Bibliografia utile da inseguire
- Cont, A. 2008, "ANTESCOFO: Anticipatory Synchronization and Control of Interactive Parameters in Computer Music", ICMC 2008, Belfast, pp. 33-40.
- Echeveste, J., Giavitto, J.-L. e Cont, A. 2013, *A Dynamic Timed-Language for Computer-Human Musical Interaction*, rapporto di ricerca RR-8422, INRIA.
- Bascou, C. 2010, "Adaptive Spatialization and Scripting Capabilities in the Spatial Trajectory Editor Holo-Edit", SMC 2010, Barcellona.
- Bresson, J. 2012, "Spatial Structures Programming for Music", Spatial Computing Workshops (SCW), Valencia.
- Garcia, J., Carpentier, T. e Bresson, J. 2017, "Interactive-compositional authoring of sound spatialization", *Journal of New Music Research* 46(1): 74-86.
