---
title: "A Real-Time Semiautonomous Audio Panning System for Music Mixing"
authors: "Perez Gonzalez, E.; Reiss, J. D."
year: 2010
venue: "EURASIP Journal on Advances in Signal Processing 2010, Article ID 436895, 10 pp., DOI 10.1155/2010/436895"
citekey: perezgonzalez2010
strand: [analitico, compositivo]
tags: [mixing-practice, spectral-descriptors, spatialization-tools, perceptual-eval, rules-as-composition]
status: letto
pdf: "accesso aperto (CC BY): https://asp-eurasipjournals.springeropen.com/counter/pdf/10.1155/2010/436895 (pagine dell'articolo 1–10). Letto per intero il 9 dic 2026."
related: ["[[verfaille2006]]", "[[timbre_spatialisation]]", "[[peeters2011]]", "[[MOC_filone_analitico]]", "[[MOC_filone_compositivo]]"]
---

# Perez Gonzalez e Reiss 2010, il panning deciso dallo spettro

*Nota dell'agente (9 dic 2026, giro del pomeriggio). Voce `citata` di `tesi.bib`, cap. 5. È il precedente più vicino alla regola 1 del plugin (posizione in base alla sovrapposizione spettrale fra le tracce).*

## In una frase
Un sistema in tempo reale analizza lo spettro di ogni traccia di un multitraccia e decide da solo la posizione stereo di ciascuna, con poche regole prese dalla pratica dei fonici. L'utente dà solo una priorità alle tracce.

## Tesi / risultato centrale
Il panning si può affidare a un sistema esperto "cieco" che segue regole tecniche e prassi comuni, senza imitare le scelte artistiche (p. 1). In una prova in doppio cieco con 20 fonici professionisti il metodo B (banco di filtri passa-basso) batte un mixer non esperto e non si distingue da un esperto (pp. 6–7, tabella 1 a p. 9).

## Come decide le posizioni (il meccanismo, con le pagine)
- **Le sette prassi di partenza** (sez. 2, pp. 1–2). Il fonico parte da tutto al centro e sposta i pan a poco a poco (1). Il panning nasce dall'interazione fra i canali, non da decisioni separate (2). Si cerca l'equilibrio fra sinistra e destra (3). Contro il mascheramento: "In order to minimize spectral masking, channels with similar spectral content are placed apart from each other" (p. 2) (4). Niente panning estremo, 8–12 dB bastano per un'immagine tutta a sinistra o a destra (5). Le basse frequenze non si spostano, perché sotto i 200 Hz la localizzazione è debole (6). "High-priority sources tend to be kept towards the centre, while lower priority sources are more likely to be panned" (p. 2) (7).
- **Effetto cross-adattivo** (sez. 3.1, p. 2). L'uscita di ogni canale dipende dall'analisi di tutti i canali; gli autori citano qui proprio [[verfaille2006]]. L'analisi gira in una catena laterale e accumula una media pesata nel tempo: converge in fretta su suoni stabili e si aggiorna piano su suoni che cambiano.
- **Gate adattivo** (sez. 3.2, pp. 2–3). Un microfono di riferimento fuori dalla zona utile fissa la soglia: la traccia entra nell'analisi solo quando supera quel rumore.
- **Banda dominante** (sez. 3.3–3.4, p. 3). Un banco di K filtri, con K uguale al numero di canali da spostare. Due versioni: tipo A, passa-banda (centri da 100 Hz a 15 kHz per K = 8); tipo B, passa-basso (tagli da 35 Hz a 6 kHz). Ogni 100 ms il sistema trova il filtro con il picco più alto e gli dà un punto; la banda con il punteggio accumulato più alto è la "banda dominante" della traccia. Servono solo confronti e somme, niente FFT.
- **Regole di mappatura** (sez. 3.5, pp. 3–4). Regola 1: se la banda dominante sta sotto i 200 Hz, la traccia resta al centro. Regola 2: le tracce con la stessa banda dominante si dividono lo spazio a passi uguali ("equidistant spacing", p. 3). L'equazione (1) a p. 4 dà le posizioni: con un numero dispari di tracce la prima va al centro, con un numero pari le prime due ai lati del centro, poi le altre sempre più fuori. Una traccia sola nella sua banda va al centro. Una larghezza PW (predefinita 0,059) stringe l'intervallo per evitare gli estremi.
- **Priorità** (sez. 3.6, p. 4). L'ordine delle tracce dentro una banda lo decide l'utente, che le etichetta per importanza: la più importante prende il primo passo (il più vicino al centro). Per questo il sistema è "semiblind" (p. 4).
- **Resa** (sez. 3.7, p. 4). Legge seno-coseno; un interpolatore di 22 ms in entrata e in uscita evita salti di livello. La figura 6 (pp. 4–5) mostra 12 sinusoidi di prova: le due a 125 Hz restano al centro, le tre a 5 kHz si aprono, la sola a 10 kHz va al centro.

## Come è stato valutato
- Materiale: 12 canzoni multitraccia di stili diversi; mixate da tre esperti, un non esperto, algoritmo A e algoritmo B (pp. 5–6). Gli umani ascoltavano il brano per la prima volta e avevano la durata del brano per decidere; sapevano che strumento era ogni traccia, perciò agli algoritmi si è data una priorità simile (p. 6).
- Ascoltatori: 20 fonici professionisti, in media 6 anni di lavoro, in cuffia, 32 domande a testa, durata media 82 minuti (p. 6). Due domande con cursori senza scala: quanto sono diversi A e B, e quale ha il panning migliore; la prima pesa la seconda (p. 6). Due domande di controllo: stereo contro mono, e due file identici.
- Risultati (pp. 6–7, tabella 1 p. 9): esperto preferito al metodo A (solo all'80% di confidenza); metodo B preferito al non esperto (90%) e al metodo A (95%); nessuna differenza significativa fra B ed esperto. Gli autori pensano che B vinca perché distingue meglio le sovrapposizioni vere e quindi allontana meno le sorgenti senza motivo (p. 7).
- Osservazione utile: "spatial balance seemed to be not only a significant cue used to determine panning quality but was also a distinguishing factor between expert and non-expert mixes" (p. 7). I mix non esperti pendevano da un lato, quelli esperti avevano la posizione media al centro (p. 7). Violare una prassi, come spostare la voce solista, abbassava molto il giudizio (p. 7).

## Cosa citare (e dove nella mia tesi)
- La regola del mascheramento (p. 2, prassi 4) → §5.3–5.4: è la stessa idea della regola 1 del plugin. Va citata come precedente diretto, non come scoperta mia.
- "It is not the purpose of this paper to emulate the more artistic and subjective decisions in source placement" (p. 1) → §5.4 e §2.3: qui sta la differenza. Loro mettono in codice le prassi per togliere lavoro al fonico; io progetto regole come scelta compositiva.
- La priorità messa a mano (p. 4) → §5.5: anche il loro sistema ha bisogno di una mano umana. È un appoggio per il protocollo regola/mano/caso.
- Il passo verso il 3D (sez. 5, p. 9): "low-frequency sources are often placed towards the ground, while high-frequency sources are often placed above" (rimanda a Gibson 1997). → §5.3, quota e altezza; da tenere insieme a [[lee2017]]. È una prassi riportata, non una prova percettiva.
- Il giudizio sul risultato è di gusto professionale (preferenza A/B), non di chiarezza misurata → §2.3, per dire che la valutazione del mix automatico misura conformità alla prassi.

## Metodo riusabile
Classificare ogni traccia con una "banda dominante" accumulata nel tempo è semplice e robusto, e si può usare come base di confronto per la regola 1 (che misura la sovrapposizione fra coppie, non una banda sola). Anche il formato della prova (due cursori senza scala, la prima domanda che pesa la seconda, due domande di controllo) si può riprendere per le prove d'ascolto del cap. 5.

## Come si collega al mio lavoro
È il capostipite del mix automatico "cross-adattivo" di Reiss e colleghi, costruito sul quadro di [[verfaille2006]]. Condivide con la regola 1 l'idea che il contenuto spettrale decide lo spazio. Il fine però è opposto: loro vogliono un mix "corretto" come quello di un esperto, centrato e bilanciato; io uso la stessa logica per comporre lo spazio, anche contro la prassi. Si collega anche a [[timbre_spatialisation]], dove lo spettro è distribuito nello spazio con fini artistici.

## Gap / limiti (spazio che lascio io)
Solo stereo, solo posizioni fisse per traccia (nessun movimento composto). Una sola banda per traccia: due tracce che si sovrappongono solo in parte o in bande secondarie non contano. Le priorità le dà l'utente. Valutazione in cuffia, senza indizi visivi, su musica pop/rock con regole pensate per quel genere. Nessuna misura di mascheramento vero e proprio: si assume che stessa banda dominante significhi mascheramento. Nessun discorso sulla forma nel tempo.

## Bibliografia utile da inseguire
Perez Gonzalez e Reiss 2007, "Automatic mixing: live downmixing stereo panner", DAFx-07, pp. 63–68 (versione prima); Izhaki 2007, *Mixing Audio*, capp. 6 e 13 (prassi di panning); Owsinski 2006, *The Mixing Engineer's Handbook*, cap. 4; Gibson 1997, *The Art of Mixing* (alto/basso nel mix); Dugan 1975 (mixer automatico per microfoni).

## Per la tesi
- §5.3: precedente diretto della regola 1 (sorgenti con spettro simile messe lontane, p. 2); la differenza sta nel fine.
- §5.4: meccanismo da descrivere e confrontare (banda dominante, passi uguali, priorità, pp. 3–4).
- §5.5: la priorità manuale come mano umana dentro un sistema a regole (p. 4).
- §2.3: il mix automatico come filone "descrittore → spazio" orientato alla prassi, valutato per preferenza (pp. 6–7).
