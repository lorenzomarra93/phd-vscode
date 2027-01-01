---
title: "Spatial Audio Scene Characterization (SASC): Automatic Localization of Front-, Back-, Up-, and Down-Positioned Music Ensembles in Binaural Recordings"
authors: "Zieliński, Sławomir K.; Antoniuk, Paweł; Lee, Hyunkook"
year: 2022
venue: "Applied Sciences 12(3): 1569, pubblicato il 1 febbraio 2022; doi:10.3390/app12031569. Białystok University of Technology e University of Huddersfield (CAPE, Applied Psychoacoustics Laboratory)."
citekey: zielinski2022spatial
strand: [analitico, percettivo]
tags: [binaural, forward-bias]
status: letta
pdf: "https://www.mdpi.com/2076-3417/12/3/1569/pdf?version=1644375775 (MDPI, versione editoriale, CC BY 4.0); scaricato il 1 gen 2027. 23 pagine PDF. L'articolo ha solo il numero 1569: le pagine citate sono quelle del PDF, stampate in alto come \"n of 23\". Testo estratto con pdftotext. Letto per intero; figure e matrici di confusione solo nelle didascalie e nel testo che le commenta. Codice e modello su GitHub (pawel-antoniuk/appendix4scenes-localization-mdpi-2021, p. 21); gli estratti binaurali non sono pubblici per diritti (p. 21)."
related: ["[[zielinski2019automatic]]", "[[murtezaoglu2026]]", "[[rada2026immersive]]", "[[hoier2014]]", "[[beyond_dolby]]", "[[MOC_filone_analitico]]"]
---

# Zieliński, Antoniuk e Lee 2022: dire da dove arriva un ensemble, da un file binaurale

*Nota dell'agente (1 gen 2027, giro del pomeriggio). Per §7.2 (la stessa analisi sulle opere e sui film). Voce `da-leggere` del cap. 7, aggiunta il 1° gen dal solo abstract.*

**Metadati.** Autori, titolo, rivista, volume, numero, numero d'articolo, anno e DOI corrispondono a `tesi.bib`. Una precisazione sul campo `perche`, che parla di uno "strumento per descrivere la disposizione spaziale su un corpus di mix immersivi senza avere i metadati". Il metodo è provato solo su estratti sintetici e anecoici; gli autori dicono che non sanno come si comporta su registrazioni binaurali reali (p. 20). Oggi è un prototipo, non uno strumento per un corpus.

## In una frase
Una rete convoluzionale (AlexNet ridotta) riceve gli spettrogrammi dei due canali di un estratto binaurale di 7 secondi e dice se l'ensemble musicale sta davanti, dietro, sopra o sotto chi ascolta.

## Tesi / risultato centrale
Gli autori costruiscono 43.776 estratti: 152 registrazioni multitraccia, 12 insiemi di HRTF, 4 posizioni, 6 larghezze dell'ensemble da ±15° a ±90° (p. 8). Ogni traccia è una sorgente. Le sorgenti stanno a caso dentro una calotta circolare. Dietro e sotto sono copie speculari di davanti e sopra (p. 5).

Con le stesse HRTF in addestramento e in prova la rete indovina il 90,7% degli ensemble stretti (±15°); con HRTF mai viste scende al 71,4% (p. 1, pp. 10 e 13). La precisione cala quando l'ensemble si allarga: con ±90° siamo intorno al 60-65% con le HRTF note e intorno al 47-55% con quelle nuove, ma sempre sopra il caso (25%) (pp. 11, 13). Sopra è la posizione più difficile (p. 11). Per gli ensemble stretti (±15° e ±30°), una rete addestrata con HRTF di teste umane funziona meglio su teste artificiali che il contrario, forse perché le HRTF umane sono più varie (p. 16).

Una prova di occlusione delle bande di frequenza indica le zone che la rete usa: 3,5-5 kHz per davanti, 1,5-3 kHz per dietro, 5,5-8 kHz per sopra, 0,5-1,5 e 2,5-5 kHz per sotto (p. 20). Secondo gli autori concordano in gran parte con la psicoacustica (Blauert per davanti; per dietro la sovrapposizione è piccola, p. 19).

## Cosa citare (e dove nella mia tesi)
Citazioni copiate dal testo estratto e ricontrollate con una ricerca esatta; pagine del PDF (n of 23).
- "The idea of using the recordings exhibiting unusual placements of music ensembles may initially appear questionable, considering that in traditional music recordings, ensembles are typically positioned in front of a listener." (p. 2) e subito dopo: "However, since the state-of-the-art binaural systems enable sound engineers to “pan” foreground audio content behind, above, or below a listener, modern binaural recordings often involve unusual spatial scene arrangements." (p. 2) → §7.2 e §3.7: la norma del davanti (Høier 2014) detta da chi lavora sull'analisi automatica. Notare che la seconda frase è un'affermazione degli autori, senza dati sul corpus.
- "In particular, it may facilitate the next generation of Internet search algorithms allowing their users to retrieve binaural music recordings exhibiting given spatial characteristics." (p. 2) → §7.2 e §7.4: lo scopo è il recupero di file per caratteristiche spaziali, non l'analisi della forma.
- "Such information is normally unavailable in the repositories of binaural music recordings on the Internet." (p. 3), detto del numero e del tipo delle sorgenti → §7.2: il caso delle opere d'altri e dei film, dove l'ADM d'autore non c'è e si lavora sul render.
- "(1) low level of individual audio sources, (2) mid-level of ensembles of sources, and (3) high level of acoustical environments" (p. 1), i tre livelli della scena secondo Rumsey → §7.2 e §5.3: il livello dell'ensemble è quello di "uno o molti". La tesi lavora fra il primo e il secondo livello: rapporti fra sorgenti dentro un gruppo.
- "Moreover, it can be observed that CNN struggled to identify the ensembles located above the listener for all the considered ensemble widths." (p. 11) → §7.3: anche per una macchina l'altezza è la direzione più incerta. Va con il §4.8 (immagini fantasma ambigue ai lati e dietro).
- "First, the impulse responses used to synthesize the binaural excerpts were anechoic. Therefore, it is unknown how the method would generalize to real-world binaural music recordings or to excerpts synthesized with “reverberant” binaural room impulse responses (BRIRs)." (p. 20) → §7.2: il limite da dire ogni volta che si cita il metodo.
- "machines could use their own specific way of decision making" (p. 19) → §7.2: cautela degli autori stessi nel leggere le bande "importanti" come psicoacustica.

## Metodo riusabile
- La costruzione della scena (pp. 4-5): ensemble come calotta sferica di larghezza α, sorgenti a caso dentro il bordo, rotazioni e simmetrie per ottenere le altre posizioni. È una scena "a regole", ma casuale e fissa. Potrebbe servire da versione *caso* (§2.5) in una prova d'ascolto: stesse tracce, sorgenti a caso in una calotta, contro le posizioni delle regole.
- La prova con HRTF mai viste (tabella 5, p. 13) come modello per provare che una misura regge il cambio di impianto: addestrare o tarare su un impianto, provare su un altro.
- L'occlusione di una banda per volta (pp. 16-17) per sapere quali frequenze una misura usa.
- Spettrogrammi lineari 100-16.000 Hz, finestre di 40 ms, 150 bande (p. 8). Codice pubblico (MATLAB, p. 10 e p. 21).

## Come si collega al mio lavoro
Il §7.2 vuole portare la misura del §7.1 su opere e film d'altri. La bozza del §7.2 nota che per questi l'ADM d'autore di solito manca e si misura il render. Zieliński et al. sono il tentativo più diretto di ricavare la disposizione spaziale dal solo segnale binaurale. Rispetto a [[murtezaoglu2026]], che misura per gruppi di canali su mix 7.1.4 reali, qui la misura è più vicina all'ascolto (due orecchie) ma lontana dai mix reali.

Per Lorenzo il metodo serve a poco così com'è. Le categorie sono quattro e statiche. L'estratto dura 7 secondi e ha una sola posizione. Il §7.1 cerca invece cambi di disposizione nel tempo, contro i confini formali. Servirebbe una classificazione a finestre scorrevoli su un brano intero, e su scene con più gruppi insieme (davanti la melodia, dietro il tappeto). Inoltre, quando i metadati ADM ci sono, come nei brani della tesi, la posizione si legge e non serve indovinarla. Il metodo ha senso solo per i film e le uscite binaurali di altri, e anche lì solo dopo una prova su registrazioni reali (p. 20).

C'è però un uso più vicino al tema D. Se la rete riconosce "dietro" da un render binaurale con certe HRTF e non con altre, lo stesso oggetto ADM diventa più o meno leggibile a seconda del render. È il tema del §7.3 visto da una macchina: la regola scrive "dietro" nei metadati, il render decide se "dietro" arriva (mia lettura). Va con [[rada2026immersive]] (renderer diversi leggono in modo diverso gli stessi metadati) e [[hoier2014]], [[beyond_dolby]] per la norma del davanti, in [[MOC_filone_analitico]].

## Gap / limiti (spazio che lascio io)
- Solo HRTF anecoiche, nessuna sala (p. 20).
- Ensemble solo circolari; un ensemble per scena; nessun movimento (pp. 5, 20).
- Scene sintetiche da multitracce di repertori vari; nessuna musica per film, nessun mix professionale binaurale.
- Quattro classi soltanto. Con ±90° l'ensemble occupa un emisfero, e la risposta "davanti" o "sopra" diventa quasi una convenzione.
- La prova di occlusione ignora le interazioni fra bande (p. 20).
- Nessun ascoltatore in questo studio: il confronto fra persone e macchine è in Zieliński et al. 2020 (p. 2).

## Bibliografia utile da inseguire
- Zieliński e Lee 2019, "Automatic Spatial Audio Scene Classification in Binaural Recordings of Music", *Applied Sciences* 9: 1724 (rif. [20]; `zielinski2019automatic`).
- Zieliński, Lee, Antoniuk e Dadan 2020, il confronto fra persone e macchine nella classificazione di scene binaurali (rif. [21]; `zielinski2020comparison`).
- Zieliński, Antoniuk, Lee e Johnson 2022, davanti contro dietro con metodi classici e reti (rif. [22]).
- Zieliński, "Spatial Audio Scene Characterization (SASC). Automatic Classification of Five-Channel Surround Sound Recordings According to the Foreground and Background Content", in *Multimedia and Network Information Systems* (rif. [25]): la stessa idea su registrazioni 5.0, più vicina ai mix per film.
- Rumsey 2002, "Spatial quality evaluation for reproduced sound: Terminology, meaning, and a scene-based paradigm", *JAES* 50 (rif. [3]).
- MedleyDB (Bittner et al.) e "Mixing Secrets for The Small Studio" (Cambridge Music Technology), fonti delle multitracce (rif. [30-34]).

## Note dell'agente (1 gen 2027)
Letto per intero, bibliografia compresa. Nove stringhe cercate con una ricerca esatta sul testo estratto, pagina per pagina, con a capo e trattini normalizzati: tutte trovate alla pagina indicata. Le otto citazioni della nota sono fra queste. I numeri (estratti, percentuali, bande) sono parafrasati dalle pp. 1, 8, 10-20. Lo scopo di "ricerca su Internet" e l'uso per l'upmix sono degli autori (p. 2). La lettura sul "dietro" che arriva o non arriva a seconda del render è mia, non del testo. Curiosità: Zieliński è l'editor dell'articolo di Moiragias e Mourjopoulos 2023 (`moiragias2023listener`).
