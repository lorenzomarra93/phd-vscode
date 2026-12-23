---
title: "All-Round Ambisonic Panning and Decoding"
authors: "Zotter, Franz; Frank, Matthias"
year: 2012
venue: "Journal of the Audio Engineering Society 60(10), pp. 807-820 (ottobre 2012); senza DOI trovato"
citekey: zotter2012allround
strand: [standard, percettivo]
tags: [spatialization-tools, renderer-agnostic, phantom-imaging, object-based]
status: letta
pdf: "https://phaidra.kug.ac.at/detail/o:127529.pdf (copia aperta nel deposito della KUG di Graz; scaricata il 23 dic 2026). Letta per intero il 23 dic 2026, appendice e bibliografia comprese; le formule solo nel testo estratto con pdftotext, le figure solo dalle didascalie. Pagine: quelle stampate della rivista (pp. 807-820)."
related: ["[[zotter2019ambisonics]]", "[[pulkki1997vbap]]", "[[kronlachner2014]]", "[[lee2017]]", "[[kendall2010]]", "[[MOC_standard_tecnici]]", "[[MOC_percettivo]]"]
---

# Zotter e Frank 2012, il decoder per le sale irregolari (AllRAP / AllRAD)

*Nota dell'agente (23 dic 2026, pomeriggio). Fonte da verificare del digest del 23 dic. Serve al §5.8, D3: è l'articolo che definisce AllRAD, il decoder che porta una scena Ambisonics su impianti con altoparlanti messi dove si può. Dice anche che cosa il decoder misura e che cosa non sa della sala. Senza DOI, non in tesi.bib.*

## Riferimento completo
Zotter, F. e Frank, M. (2012). All-Round Ambisonic Panning and Decoding. *Journal of the Audio Engineering Society*, 60(10), 807-820. Institute of Electronic Music and Acoustics (IEM), Universität für Musik und darstellende Kunst Graz (p. 807). Senza DOI: `accademico.py cerca` restituisce la voce con il campo DOI vuoto e il PDF non stampa un DOI. Non in `tesi.bib` (`accademico.py "c'e"` risponde NO). In `tesi.bib` c'è già il libro dei due autori (`zotter_frank_ambisonics`, 2019), che riprende questo metodo nel cap. 4.

## In una frase
Gli autori propongono un modo semplice di fare panning e decodifica Ambisonics su qualsiasi disposizione di altoparlanti: si decodifica prima su molti altoparlanti virtuali disposti in modo ottimale (un t-design), poi si portano questi altoparlanti virtuali su quelli reali con VBAP.

## Tesi / risultato centrale
- **Il problema.** La decodifica Ambisonics classica funziona bene solo con disposizioni ottimali, cioè sfere regolari (t-design). Nelle sale vere non si possono mettere così: "In playback situations, it will hardly ever be possible to mount speakers exactly at the locations of a t-design." (p. 811). VBAP invece accetta qualsiasi disposizione, ma la larghezza della sorgente cambia molto con la direzione: con una sorgente su un altoparlante suona un solo altoparlante, fra due ne suonano due, in un triangolo tre (p. 808). Fuori dalla zona coperta "the source signal vanishes entirely." (p. 808).
- **Due misure.** Per confrontare i metodi gli autori usano due misure di Gerzon: l'energia totale (stima del volume) e la lunghezza del vettore r_E, tradotta in un angolo di spread (stima della larghezza della sorgente fantasma) (pp. 811-812).
- **La soluzione.** AllRAP: panning Ambisonics su J altoparlanti virtuali di un t-design, poi VBAP dai virtuali ai reali; conviene che J sia molto più grande del numero di altoparlanti reali (pp. 812-813). Nell'esempio usano un 18-design di 180 punti (p. 813). AllRAD è lo stesso metodo come decoder: il prodotto della matrice VBAP per un decoder t-design semplice (p. 815). Gli autori aggiungono un altoparlante immaginario sopra i buchi della disposizione (per esempio sotto l'ascoltatore), il cui segnale poi si butta; così i suoni fuori zona non spariscono ma vanno alla coppia più vicina (p. 809).
- **Il risultato.** Sulla disposizione di 19 altoparlanti dell'IEM (Tabella 3, p. 814) AllRAP dà un'energia quasi costante e uno spread molto più uniforme di VBAP (Fig. 10, p. 813). In conclusione: "It keeps the overall variation of the energy and the energy spread small." (p. 816).
- **L'ordine caratteristico.** Ogni disposizione ha un ordine Ambisonics "naturale", legato all'apertura media dei triangoli di altoparlanti. Per l'IEM è N = 5: "Obviously the equivalent truncation order N̂e = 5 is a characteristic value for the exemplary loudspeaker arrangement." (p. 816).
- **Nessuna prova d'ascolto.** Tutti i risultati sono simulazioni delle due misure. Gli autori stessi dicono che il legame fra spread calcolato e larghezza percepita non è ancora provato (p. 812).

## Cosa citare (e dove nella mia tesi)
Citazioni copiate dal testo estratto; pagine stampate.
- "In playback situations, it will hardly ever be possible to mount speakers exactly at the locations of a t-design." (p. 811) → §5.8, D3: la premessa tecnica della D3. Le sale reali non sono la sfera ideale, e il decoder deve compensare.
- "Basically, the Ambisonic representation is not accompanied by restrictions to any specific microphone or loudspeaker arrangements during production or playback." (p. 815) → §5.8, D3 e §3.7: la promessa del formato. La stessa scena si decodifica su impianti diversi. La D3 chiede se i rapporti fra i suoni sopravvivono a questa promessa.
- "The existence or numerical stability of AllRAD does not require uniformity of the loudspeaker arrangement or any specific relation between the maximum order N and the number of loudspeakers L. Nevertheless, the quality of the result depends on N and the geometry of the loudspeaker arrangement." (p. 815) → §5.8, D3: il decoder funziona ovunque, ma il risultato cambia con la geometria. È la frase più precisa per dire che la stessa scena non suona uguale in sale diverse.
- "This energy estimator assumes an incoherent superposition of the loudspeaker signals at arbitrary listening positions and unknown acoustic properties of the playback room." (p. 811) → §5.8, D3: il decoder non sa nulla della sala. La misura di volume vale "in media", non per una sala e un posto precisi.
- "The psychoacoustic relevance of this measure, i.e., the correlation between the computed angular spread and the perceived source width, does not seem to be fully established yet by psychoacoustical experimentation, which has just been started cf. [40]." (p. 812) → §5.8, D2: un caso pulito di misura che non è ancora percezione. Lo spread è una stima della larghezza, non la larghezza sentita.

## Metodo riusabile
(1) Per la D3 si possono usare le due misure di Gerzon (energia e spread) come controllo tecnico: calcolarle per le posizioni della scena in ogni impianto (lo studio di Zurigo, una sala 7.1.4, una cupola), prima di ascoltare. Dicono dove il decoder "allarga" o "stringe" una sorgente, non che cosa si sente. (2) L'ordine caratteristico (p. 816) dà un criterio per scegliere l'ordine Ambisonics di ogni impianto in modo dichiarato, invece di usare sempre l'ordine massimo. (3) L'altoparlante immaginario (p. 809) ricorda che negli impianti senza altoparlanti bassi le direzioni sotto l'orizzonte finiscono sulla coppia più vicina: va scritto nel registro quando una scena usa direzioni sotto l'ascoltatore.

## Come si collega al mio lavoro
Il manuale dei due autori ([[zotter2019ambisonics]], pp. 80-81 secondo quella nota) riprende AllRAD e lo giudica in pratica superiore alla decodifica che conserva l'energia; questo articolo è la fonte originale del metodo, cioè di un modo comune di portare una scena Ambisonics da una sala all'altra. Per la D3 conta la distinzione fra due livelli. Al livello delle misure il metodo rende energia e larghezza quasi costanti sulla disposizione data. Al livello della sala il metodo non sa nulla: assume una somma incoerente in posizioni qualsiasi (p. 811). Quindi i cambiamenti della scena fra sale che la D3 cerca vengono da due fonti diverse: la geometria (che AllRAD compensa in parte) e l'acustica della sala (che AllRAD ignora). Con [[pulkki1997vbap]] si vede il punto di partenza: VBAP tende a dare la sorgente più stretta possibile, non la più uniforme (p. 812). Una mia inferenza, che il testo non prova: se lo spread cambia con la direzione, due suoni che la regola 1 vuole "vicini" possono sembrare più o meno fusi a seconda di dove cadono nella disposizione. Per la quota delle immagini fantasma vedi [[lee2017]].

## Gap / limiti (spazio che lascio io)
- **Nessuna prova d'ascolto.** Solo simulazioni di due misure (Fig. 10 e 13). La larghezza percepita non è misurata (p. 812).
- **Una sola sorgente per volta.** Le misure valgono per una sorgente virtuale isolata. Non dicono nulla su due suoni insieme, cioè sul rapporto che la tesi vuole leggere.
- **Nessun timbro.** Il segnale non conta: le misure sono le stesse per qualsiasi suono. Il testo cita solo di passaggio che l'energia laterale è legata alla larghezza (p. 812).
- **Nessuna sala.** La sala è "unknown" per costruzione (p. 811). Un solo impianto d'esempio (19 altoparlanti dell'IEM, emisfero superiore).
- **Posto centrale.** Le misure presuppongono l'ascoltatore al centro; fuori centro il testo non dice nulla.

## Bibliografia utile da inseguire
- Zotter, F., Frank, M. e Sontacchi, A. 2010, "The Virtual t-Design Ambisonics-Rig Using VBAP", Proc. EAA (rif. [37]; il primo articolo sul metodo).
- Frank, M., Marentakis, G. e Sontacchi, A. 2011, "A Simple Technical Measure for the Perceived Source Width", DAGA (rif. [40]; la prova percettiva dello spread).
- Batke, J. M. e Keiler, F. 2010, "Using VBAP-Derived Panning Functions for 3D Ambisonics Decoding", 2nd Ambisonics Symposium (rif. [43]; l'approccio nell'ordine inverso).
- Zotter, F., Pomberger, H. e Noisternig, M. 2012, "Energy-Preserving Ambisonic Decoding", Acta Acustica united with Acustica 98(1): 37-47 (rif. [51]; in `tesi.bib` è già `zotter2011energy`, con anno 2011: da controllare l'anno).
- Daniel, J. 2001, tesi di dottorato, Université Paris 6 (rif. [11]; i pesi max-r_E).
- Marentakis, G., Peters, N. e McAdams, S. 2008, "Auditory Resolution in Virtual Environments: Effects of Algorithms, Off-Centre Listening and Speaker Configuration", Acoustics'08 (rif. [27]; ascolto fuori centro, utile per la D3).
