---
title: "Variation in timbre descriptors due to outer ear filtering"
authors: "Marentakis, Georgios; Saitis, Charalampos"
year: 2020
venue: "Forum Acusticum 2020 (e-Forum Acusticum, Lione, 7-11 dic 2020), pp. 1047-1052; HAL hal-03234063"
doi: "10.48465/fa.2020.0992"
citekey: marentakis2020varation
strand: [percettivo, analitico]
tags: [spectral-descriptors, binaural, renderer-agnostic]
status: letta
pdf: "https://hal.science/hal-03234063v1/file/000992.pdf (HAL, accesso aperto; scaricato il 26 dic 2026). Letta per intero (6 pp. di testo più la copertina HAL). Le pagine citate sono quelle degli atti (1047-1052). Nel titolo della chiave e del DOI c'è il refuso 'Varation'; il PDF stampa 'Variation'."
related: ["[[marentakis2016]]", "[[siedenburg2026]]", "[[kendall2010]]", "[[kazazis2021ordinal]]", "[[mcadams2022]]", "[[lostanlen2026musical]]"]
---

# Marentakis e Saitis 2020, i descrittori del timbro cambiano con la direzione

*Nota dell'agente (26 dic 2026, giro del mattino, modulo B, capitolo 5). Testo breve, letto per intero.*

## In una frase
Una simulazione, senza ascoltatori: note isolate di 14 strumenti registrate in camera anecoica vengono filtrate con le HRTF di 30 persone (database CIPIC) in 425 direzioni, e si misura quanto cambiano il centroide spettrale e il tempo d'attacco, orecchio per orecchio, rispetto al suono di partenza.

## Tesi / risultato centrale
I due descrittori più usati per le dimensioni principali del timbro non restano gli stessi quando il suono arriva all'orecchio da una direzione. Il centroide si sposta per tutti gli strumenti, da 0,3 kHz (oboe) a 2,04 kHz (pianoforte) di escursione (p. 1050, Tab. 2); il tempo d'attacco può crescere o calare, di oltre 50 ms per sei strumenti e quasi per nulla per altri sei (p. 1049, Tab. 1). Anche sommando i due orecchi restano differenze sistematiche: il centroide sale in una zona frontale (circa ±30° di azimut) e scende nel resto dello spazio (pp. 1050-1051). Gli autori ne fanno un'ipotesi da verificare con un esperimento percettivo, che non fanno.

## Cosa citare (e dove nella mia tesi)
- "Even if such modifications do not render a sound unrecognizable, they arguably affect its sound colour or timbre." (p. 1051) → §5.8 (D2): la posizione non è neutra rispetto al timbro. Una regola che misura il timbro sulla traccia e poi la mette nello spazio misura qualcosa che all'orecchio non arriva uguale.
- "The spectral centroid is displaced significantly for all instruments due to HRTF filtering. Again, however, the range varies from 2.04 kHz for the Piano to 0.3 kHz for the oboe." (p. 1050) → §5.8 (D2): l'errore non è uniforme, dipende dal suono. Due suoni con lo stesso "colore in comune" sulla traccia possono divergere in modo diverso una volta posti.
- "It is clear that HRTF filtering may not only reduce but also increase attack time." (p. 1049) → §5.2 e §5.8: anche la seconda dimensione (l'attacco, centrale per la sincronia della P1) dipende dalla direzione, per alcuni strumenti di decine di millisecondi.
- "the spectral centroid tends to increase in the area of space between ±30° azimuth and between -30° and 80° elevation, while it decreases for the rest of the space." (p. 1050) → §5.8 e §4.5: la zona frontale rende più brillanti i suoni. Si lega alla calibrazione che porta le voci verso 0° (obiezione 22/12-4) e al modulo che traduce la brillantezza in elevazione: posizione e brillantezza si influenzano a vicenda.
- "even after combining the descriptors according to a simplified binaural summation process, systematic differences to the monophonic sound remain." (p. 1051) → §5.8 (D3): la somma dei due orecchi non cancella l'effetto. Il cambio d'impianto o di sala cambia anche il timbro che la regola credeva di avere misurato.
- Nell'introduzione: meccanismi percettivi di compensazione "may help maintain constancy of timbre", ma "spectral modifications do affect timbre and eventually sound quality even if they do not render sound unrecognizable." (p. 1047) → §5.8: va detta anche l'obiezione contraria (costanza del timbro), che il testo nomina e non misura.

## Metodo riusabile
Il confronto descrittore-sulla-sorgente contro descrittore-all'orecchio, per ogni direzione, con più HRTF. Si può rifare in piccolo sui suoni dello studio ICST: calcolare il colore in comune di una coppia sulle tracce mono asciutte e poi sul render binaurale della scena (posizioni date dalla regola), e guardare di quanto e in che verso cambia. È un controllo diretto per D2 che non chiede ascoltatori.

## Come si collega al mio lavoro
Lo strumento *timbro e spazio* applica la regola distanza di timbro → distanza nello spazio misurando il rapporto fra due suoni sulle tracce mono asciutte, prima di metterli nello spazio. Questo testo mostra che il passaggio non va in una direzione sola: la posizione scelta cambia a sua volta lo spettro e l'attacco che arrivano alle orecchie, quindi cambia il rapporto di timbro da cui la posizione era stata ricavata. Per il §5.8 è un caso preciso di "dove l'analisi sbaglia" (D2): l'analisi guarda la sorgente, l'ascolto sente la sorgente filtrata dalla direzione. Per D3 suggerisce che anche i rapporti, non solo le posizioni, possono spostarsi fra impianti, perché la stessa scena resa in un'altra disposizione arriva da altre direzioni. Va accanto a [[marentakis2016]] (stesso autore, lo spostamento nello spazio di una scena musicale), [[siedenburg2026]] e [[mcadams2022]] (lo spazio pesa poco nel raggruppamento), [[kendall2010]] (la sala e la scena), [[lostanlen2026musical]] (un altro caso in cui misura e ascolto divergono).

## Gap / limiti (spazio che lascio io)
- Nessun ascoltatore: tutto è simulato, e gli autori stessi rimandano a un esperimento percettivo (p. 1051). Che la differenza si senta, e quanto, resta aperto.
- Solo cuffia simulata con HRTF anecoiche; niente altoparlanti, niente sala. Le sale dell'ICST aggiungono la sala, che qui manca.
- Una sola nota (Mi bemolle 4, forte, senza vibrato) per strumento, i primi 500 ms; solo due descrittori.
- Suoni singoli, mai coppie: il testo non dice nulla sui rapporti fra due suoni, che sono l'oggetto della mia regola.
- Incoerenze interne da segnalare se lo si cita: il §3.1 annuncia "19 common orchestral instruments" ma ne elenca e tabula 14 (pp. 1048-1050); i risultati dicono che il centroide sale all'orecchio ipsilaterale e scende al controlaterale (p. 1050), la discussione dice prima il contrario e poi spiega di nuovo come nei risultati (p. 1050); la didascalia della Fig. 3 chiama il pianoforte lo strumento con la maggiore escursione "in the log-attack values", ma dalla Tab. 1 il pianoforte ha un'escursione d'attacco di 5 ms ed è il primo per il centroide. Meglio citare i valori delle tabelle.

## Bibliografia utile da inseguire
- Pike 2016, *Timbral constancy and compensation for spectral distortion caused by loudspeaker and room acoustics* (tesi di dottorato, University of Surrey), rif. [9]: la costanza del timbro attraverso altoparlante e sala, cioè il contrappeso a questo testo per D3.
- Moore e Glasberg 2007, *Modeling binaural loudness* (JASA 121(3)), rif. [25]: il modello di somma dei due orecchi a cui gli autori si appoggiano.
- Saitis e Siedenburg 2020, *Brightness perception for musical instrument sounds* (JASA 148(4)), rif. [21].
- Olive, Schuck, Sally e Bonneville 1995, *The variability of loudspeaker sound quality among four domestic-sized rooms* (AES Conv. 99), rif. [6]: la sala e il colore dell'altoparlante.
