---
title: "I am Streaming in a Room"
authors: "Chafe, C."
year: 2018
venue: "Frontiers in Digital Humanities 5:27 (Technology Report, sezione Digital Musicology)"
citekey: chafe2018streaming
strand: [compositivo]
tags: [spatialization-tools]
status: letta
pdf: "https://www.frontiersin.org/articles/10.3389/fdigh.2018.00027/pdf (accesso aperto, CC BY; scaricato e letto per intero il 26 dic 2026, 9 pp.). Le pagine citate sono quelle dell'articolo (1-9)."
related: ["[[saladin2021alvin]]", "[[knighthill2019sonic]]", "[[knighthill2020]]", "[[fraisse2022]]", "[[barrett2010]]"]
---

# Chafe 2018, la rete come stanza

*Nota dell'agente (26 dic 2026, giro del mattino, modulo B, coda dei capitoli poveri di note: cap. 6). Testo letto per intero. Circa metà dell'articolo (§3.3, pp. 5-8) è la descrizione passo per passo del funzionamento di jacktrip: letta, ma qui non riassunta perché non serve alla tesi.*

## In una frase
Chafe usa il ritardo di andata e ritorno dei pacchetti audio fra due computer collegati in rete come linea di ritardo di un riverbero (freeverb), e ottiene "stanze" acustiche sintetiche che hanno la grandezza della distanza in rete fra i musicisti (sistemi LAIR e WAIR).

## Tesi / risultato centrale
Internet è trattato come un mezzo acustico "just like air or water", con una propria "physics" di propagazione (abstract, p. 1). Due computer si comportano come due pareti parallele: "the two hosts of a streaming connection act as reflectors which transmit back what they receive" (p. 2). La grandezza della stanza dipende dalla distanza in rete: endpoint vicini, misurati in tempo di andata e ritorno (RTT), "are associated with the sound of smaller-sized rooms", mentre un riverbero da auditorium nasce "from longer distances, for example, between continents" (p. 1). Il freeverb è modificato così che i suoi 16 anelli di ritardo filtrati (FDL) siano formati dal suono che va e torna in rete; dalla lunghezza originale si tolgono 1100 campioni (circa 23 ms di andata e ritorno) e se il percorso non basta si aggiunge ritardo al client (p. 4). Più stanze si collegano con "portali", e ogni partecipante ha l'impressione "that they're in a room of their own and from that room they can hear slightly more distant sounds in all other currently running rooms" (p. 4). L'idea viene dal "plucking the internet" (2003): una corda di Karplus-Strong la cui memoria di ritardo è "the time of flight across an internet path", così che l'altezza della nota dipende dal RTT e oscilla con la qualità della rete (pp. 2-3).

## Cosa citare (e dove nella mia tesi)
- "an experiment to treat acoustical loops in the internet as sound-producing objects" (p. 2) → §6.2: un luogo (qui non fisico: un percorso di rete) che non colora un suono già fatto ma lo genera. È la formula più breve per dire "il luogo come generatore di suono".
- "Pitch frequency of a recirculating 'pluck' excitation [...] was a direct result of the path's RTT" (pp. 2-3; parole tra virgolette nell'originale) → §6.2: la distanza diventa altezza. Nel caso della corda in rete la grandezza dello spazio si sente come nota, nel caso del riverbero come grandezza della stanza: la stessa misura spaziale produce materiale diverso secondo quanto è risonante l'anello (corda "ringy", pareti "very damped", p. 3).
- Concerto dimostrativo del 2016 (Network Performing Arts Production Workshop): quattro sedi, improvvisazione di circa 20 minuti; nella sala della New World Symphony di Miami il risultato in stereo "was attractive and complemented the hall's own sound", e i musicisti dissero di aver sentito un "composite hall" (p. 8) → §6.2, di lato §6.4: una sala reale e una sala sintetica che si sommano. Unica verifica d'ascolto riportata, ed è un resoconto informale (vedi limiti).
- Nota dell'autore: il titolo è "a play on 'I am Sitting in a Room,' a wonderful work by Alvin Lucier hereby appropriated and unwittingly twisted" (p. 8) → §6.2, accanto a Lucier: il richiamo è dichiarato, ma rovesciato. In Lucier la stanza reale filtra il suono fino a lasciare solo le sue risonanze; qui la stanza è costruita dalla rete e i musicisti ci suonano dentro. Il confronto è mio, non di Chafe.
- Il controllo dell'acustica come attività antica: "Management and manipulation of room resonances is an age-old tool in creation of good sounding spaces for music and speech" (p. 1); la tecnica è "a form of echo construction", "the opposite of echo cancellation" (p. 1) → §6.1, una riga: quello che la telecomunicazione toglie (l'eco) qui diventa materiale.

## Metodo riusabile
Il principio, non il codice: una misura spaziale (distanza, tempo di volo) usata direttamente come parametro di una struttura risonante. Nella tesi è un esempio di "freccia inversa" (§6.1): la geometria decide il timbro, non il compositore che sceglie un riverbero dal menu. Il modulo WAIR di jacktrip è pubblico (p. 8) ma non mi serve come strumento.

## Come si collega al mio lavoro
Entra nel §6.2 (il luogo impresso nel suono) come caso limite: il luogo non è una sala, un'acqua o un terreno ma un percorso di rete, e la sua grandezza si sente. Allarga la serie di Lucier, Blumberg e Barrett verso uno spazio che non si vede. La mappa del cap. 6 lo mette nel filone 1, "Il luogo che risuona", accanto a Franklin, Lindell e Frisk 2025 (camera di riverbero in rete), che è il caso compositivo più vicino. Si lega a [[saladin2021alvin]] per Lucier e a [[knighthill2019sonic]] per l'uso delle risposte all'impulso come materiale.

## Gap / limiti (spazio che lascio io)
- È un rapporto tecnico: il contributo è un'architettura software. Non c'è un'analisi musicale del brano del 2016 né una prova d'ascolto; il "composite hall" è un resoconto di tecnici e musicisti (p. 8).
- Lo spazio sintetico è un riverbero da sala (freeverb, schema Schroeder-Moorer): non c'è direzione né posizione delle sorgenti, solo stereo. Nulla sul rapporto fra spazio e forma del brano.
- Nessun riferimento all'immagine o alla musica applicata: per il §6.4 non serve.

## Bibliografia utile da inseguire
- Chafe 2003, "Distributed internet reverberation for audio collaboration", AES 24th International Conference (la prima descrizione del concetto).
- Chafe e Granzow 2013, "Internet rooms from internet audio", Proceedings of Meetings on Acoustics 19 (il sistema LAIR).
- Schroeder 1962 e Moorer 1979 sul riverbero artificiale (la mappa del cap. 6 segna Schroeder 1962 fra i testi senza DOI).
- Rottondi et al. 2016, rassegna delle tecnologie di performance musicale in rete (IEEE Access, 10.1109/ACCESS.2016.2628440).
- La registrazione del concerto 2016: https://purl.stanford.edu/ty997vz5847 (p. 8, nota 7).
