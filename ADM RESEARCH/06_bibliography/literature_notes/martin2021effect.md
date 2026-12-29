---
title: "Effect of Environment-Related Cues on Auditory Distance Perception in the Context of Audio-Only Augmented Reality"
authors: "Martin, V.; Viaud-Delmon, I.; Warusfel, O."
year: 2021
venue: "Applied Sciences 12(1), 348"
doi: "10.3390/app12010348"
citekey: martin2021effect
strand: [percettivo]
tags: [perceptual-eval, binaural]
status: letta
pdf: "PDF dell'editore MDPI (https://www.mdpi.com/2076-3417/12/1/348/pdf?version=1640861439), accesso aperto CC BY 4.0; copia anche su HAL (https://hal.science/hal-03579718). Scaricato e letto per intero il 29 dic 2026, 19 pp. Le pagine del PDF coincidono con quelle stampate ('N of 19')."
related: ["[[etchemendy2017auditory]]", "[[spiousas2017sound]]", "[[qiu2025audiovisual]]", "[[knighthill2020]]"]
---

# Martin, Viaud-Delmon e Warusfel 2021, la parete vista e la stanza abitata cambiano la distanza sentita

*Nota dell'agente (29 dic 2026, mattino, cap. 6). Testo letto per intero. Le pagine sono quelle stampate (1-19).*

## In una frase
Esperimento online all'IRCAM: 108 persone in cuffia giudicano la distanza di una voce resa con risposte all'impulso misurate o modellate, e la loro stanza reale (parete vicina o lontana, volume) cambia i giudizi.

## Tesi / risultato centrale
La sala di riferimento è un'aula dell'IRCAM di 8,7 × 4,7 × 3,5 m, T60 di 0,55 s a 1 kHz (p. 3). Nove SRIR misurate con Eigenmike da 1 a 7 m, decodificate in binaurale con la testa KU100 (pp. 3-4). Due modelli partono dalla risposta a 1 m. Il modello "envelope-based" abbassa il primo tratto (fino a 15 ms, il "mixing time") e la coda con due leggi diverse (pp. 4-5). Il modello "intensity-based" cambia solo il guadagno, a parità di loudness EBU R128, e lascia il riverbero uguale a ogni distanza (p. 5). Stimolo: una frase in tedesco svizzero, per chi non sa il tedesco (pp. 6-7). Due gruppi: parete di fronte a meno di 3 m (CW, 55 persone) o a più di 5 m (FW, 53 persone) (pp. 6-7). Risultati: il modello a inviluppo suona come le misure (pp. 10-11, 13-14). Il modello a solo guadagno dà più compressione e più variabilità (pp. 10-12). Con la parete lontana la compressione è minore (p. 12). Nel gruppo CW, più grande è la stanza dichiarata, più i giudizi sul modello a solo guadagno si comprimono, come se si ascoltasse solo il riverbero (pp. 8, 12, 15-16).

## Cosa citare (e dove nella mia tesi)
- La premessa: "A seamless integration of the virtual events within the environment requires processing them with artificial spatialization and reverberation effects that simulate the acoustic properties of the room." (p. 1) → §6.2: per mettere un suono in un luogo bisogna dargli l'acustica di quel luogo.
- Il risultato sulla vista: "The closer the visual boundary is, the more compressed the overall distance judgments are." (p. 17) → §6.4: il confine visto fa da vincolo alla profondità sentita. È la freccia "immagine → spazio del suono" misurata, con una parete al posto dello schermo.
- La spiegazione degli autori: "It has been long argued that the visual context in which auditory judgments occur contributes to the organization of the auditory space [13,15,16]." (p. 16) → §6.4, come cornice teorica, insieme a Calcagno et al. 2012.
- Sulla sala abitata: "The larger the room is, the more participants rely on reverberation to judge the auditory distance." (p. 17) → §6.1 e §6.2: la stanza in cui si ascolta cambia quale indizio si usa. Ma gli autori aggiungono subito: "However, the limited number of participants that led to this result casts doubt on the significance of the reported effect." (p. 17). L'effetto dipende forse da sette persone con stanze oltre 100 m³ (p. 16, parafrasi).
- Sugli ascoltatori: "It shows that the acoustic cues weighting strategies is mainly an individual characteristic." (p. 15) → per l'obiezione 23/12-2 (§4.4 R2, §4.8): alcuni ascoltatori ignorano il livello e usano solo il riverbero (coefficiente a quasi 0 col modello a solo guadagno, p. 15). Una regola che lega la distanza alla sola dinamica non funziona per tutti.
- Sul primo tratto della risposta: "It does, however, corroborate the assumption that early reflections have little to no effect on distance perception on their own, but are perceived as part of the direct sound [7]." (p. 14) → §6.2: per la distanza conta il rapporto fra energia iniziale e coda, non il DRR in senso stretto (p. 17).

## Metodo riusabile
- Il confronto a tre vie (risposte misurate, modello a inviluppo, solo guadagno; pp. 3-5) si può trasportare al Klavierautomat del §6.2: registrazione a distanza (A), near allontanata dal renderer (B, simile al solo guadagno), near convoluta con la sala (C, simile al modello a inviluppo).
- La funzione di potenza D = k·d^a, adattata per ogni persona, dà due numeri di compressione (p. 10). È un modo semplice per confrontare rese diverse della distanza in un ascolto.
- Il gruppo diviso secondo la stanza reale, con le misure della stanza chieste a chi ascolta e ricontrollate due settimane dopo (p. 7), è un controllo economico per ascolti online.

## Come si collega al mio lavoro
È la voce che la mappa del cap. 6 (23 dic sera) aveva messo per l'obiezione 23/12-2: la distanza passa dall'acustica, non solo dalla geometria. Il testo lo conferma con una precisazione. Il riverbero della sala riprodotta fa la distanza per molti, ma non per tutti, e la stanza dove si ascolta sposta i giudizi. Con [[etchemendy2017auditory]] forma una coppia: lì la sala sentita sposta la distanza vista, qui la parete vista sposta la distanza sentita. Entrambi vengono dalla linea di Calcagno et al. 2012 (rif. 13 qui). Con [[spiousas2017sound]] condivide l'idea che la distanza si legge nel riverbero. Con [[qiu2025audiovisual]] condivide la domanda sull'accordo fra stanza vista e stanza sentita, ma in VR invece che in AR. Per [[knighthill2020]] (prossimità con spettro e dinamica) è un avvertimento: con il solo guadagno la profondità si schiaccia.

La descrizione in `tesi.bib` ("gli indizi dell'ambiente (riverbero della stanza) cambiano la distanza percepita") va precisata: gli indizi d'ambiente studiati sono la parete vista e il volume della stanza reale di chi ascolta; il riverbero è nello stimolo, non nella stanza.

## Gap / limiti (spazio che lascio io)
- Nessuna immagine e nessuno schermo: il confine visivo è la parete di casa, guardata durante l'ascolto (p. 7). Il fuori campo e il quadro non ci sono.
- Una sola voce parlata, ferma, sempre di fronte (pp. 5-6). Niente musica, niente movimento, niente più sorgenti.
- Una sola sala riprodotta; gli autori dicono che non basta per una conclusione generale sul limite fra energia iniziale e coda (p. 14).
- Esperimento online: cuffie diverse, rumore diverso, HRTF generica (pp. 16-17). Non si chiede se il suono è fuori dalla testa (p. 16).
- Nessuna riproduzione con altoparlanti, nessun formato a oggetti, nessun mix.
- Piccole incoerenze nel testo. A p. 2 si annunciano "Three alternative cues" e se ne elencano quattro. A p. 10 la costante k indica "compression (k > 1) or expansion (k > 1)": un segno sbagliato. Il rif. 26 (Barron, Rissanen e Yu 1998) è un articolo sulla teoria dell'informazione, non la teoria rivista di Barron sull'energia nelle sale citata a p. 5: riferimento sbagliato. Nel paragrafo sull'allenamento (p. 7) si dice che sono presentati 108 stimoli, come nella prova vera: non è chiaro se l'allenamento fosse così lungo.

## Bibliografia utile da inseguire
- Calcagno, Abregú, Eguía e Vergara 2012, *The role of vision in auditory distance perception*, Perception 41 (rif. 13). Già segnalata nella nota di Etchemendy.
- Anderson e Zahorik 2014, *Auditory/visual distance estimation: accuracy and variability* (rif. 29).
- Werner et al. 2016, l'effetto di divergenza della stanza sull'esternalizzazione (rif. 2).
- Zahorik 2002, *Assessing auditory distance perception using virtual acoustics* (rif. 12). Già in `tesi.bib` (`zahorik2002assessing`).
- Valente e Braasch 2010 (rif. 30). Già in `tesi.bib` (`valente2010subjective`).
- Kolarik et al. 2013, grandezza della stanza percepita a orecchio (rif. 39). Segnalata anche nella nota di Etchemendy, non in `tesi.bib`.
- Bronkhorst e Houtgast 1999, *Auditory distance perception in rooms*, Nature (rif. 6).

## Note dell'agente (29 dic 2026)
Letto per intero il PDF dell'editore (19 pp.), testo estratto con pdftotext. Le citazioni sono copiate dal testo estratto e verificate con una ricerca nel testo, pagina per pagina; la frase sulle stanze oltre 100 m³ cade fra p. 15 e p. 16 ed è parafrasata. Metadati: il PDF stampa "Appl. Sci. 2021, 12, 348" e la data di pubblicazione 30 dicembre 2021, come `tesi.bib` (anno 2021, volume 12, numero 1). Il volume 12 è quello del 2022: se lo stile chiede l'anno del fascicolo, l'anno potrebbe diventare 2022, da controllare sul sito della rivista. In `tesi.bib` il trattino di "Viaud‐Delmon" è un carattere Unicode (U+2010), non il trattino normale. I collegamenti con il cap. 6 e con l'obiezione 23/12-2 sono miei.
