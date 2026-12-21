---
title: "Piano Dreamscapes Ice-Flow Isolation - A case study in binaural mixing for multi-speaker arrays"
authors: "Pocius, Kasey"
year: 2025
venue: "International Journal of Creative Media Research (IJCMR), vol. 11, aprile 2025. doi:10.24135/ijcmr.v11i1.141"
citekey: pocius2025piano
strand: [compositivo]
tags: [binaural, spatialization-tools, renderer-agnostic, mixing-practice]
status: letta
pdf: "https://ijcmr.online/2/article/download/141/156 (PDF dell'editore ad accesso aperto; scaricato il 21 dic 2026). Letta per intero il 21 dic 2026. Il PDF non ha numeri di pagina stampati: qui le pagine sono contate da 1 a 11 sul PDF."
related: ["[[normandeau2009]]", "[[stuart2014sound]]", "[[carpentier2015spat]]", "[[MOC_filone_compositivo]]"]
---

# Pocius 2025, un brano ambisonico pensato per la cuffia e per le cupole

*Nota dell'agente (21 dic 2026, pomeriggio, modulo B, coda §11.1). Voce entrata stamattina (cita Normandeau 2009). Serve al §2.6 e al §7.3; di lato al §5.1 (spazializzazione timbrica).*

## Riferimento completo
Pocius, K. (2025). Piano Dreamscapes Ice-Flow Isolation: A case study in binaural mixing for multi-speaker arrays. *International Journal of Creative Media Research*, 11. https://doi.org/10.24135/ijcmr.v11i1.141

## In una frase
Resoconto di compositrice (CIRMMT, Concordia) su un brano acusmatico composto quasi tutto in cuffia nel 2020–21, spazializzato in Ambisonics con il software libero SPARTA in Reaper, e poi portato su cupole e cubi di altoparlanti diversi.

## Tesi / risultato centrale
- **Il contesto.** Il concerto del festival MNM sulla cupola a 32 altoparlanti dell'UQAM passa online per la pandemia: prima in binaurale, ma il brano deve reggere anche in sala (pp. 1–2).
- **Le tecniche.** Spettro diviso in bande, ognuna spazializzata da sola: la banda più grave ferma come àncora, le acute in rotazione (p. 3). Un idrofono nel ghiaccio che si scioglie dà i punti di partenza dei movimenti; l'inviluppo d'ampiezza del suono convoluto governa la quota dell'oggetto (pp. 3–4). Panning a frequenza audio per bande con la patch AEP di James 2015, modulato da un controller gestuale (T-Stick) (p. 7).
- **La portabilità.** Prove su una cupola a 32 canali, su un cubo 26.1 e su un 22.2: ogni impianto rende meglio cose diverse (pp. 8–9). La versione a 8 canali senza altoparlanti alti è la più difficile: la decodifica diretta perde gli acuti, che erano tutti in alto; la soluzione è decodificare su tre anelli da 8 e sommarli a mano con l'equalizzazione (p. 9).
- **Conclusione.** Il monitoraggio binaurale non sostituisce un impianto, ma con strumenti liberi si ottiene audio spaziale di qualità (p. 9).

## Cosa citare (e dove nella mia tesi)
Citazioni copiate dal testo estratto; pagine del PDF.
- "The lowest frequency band remained stationary, acting as an anchor, while the higher frequency bands rotated throughout the space, adding dimension to the sound." (p. 3) → §5.1, §2.3: una regola di mestiere fra registro e spazio (grave fermo, acuto in moto), scelta a orecchio. Da accostare a Ratto 2019 (regole di profondità mai verificate).
- "The amplitude envelope of the resulting file controlled the object height in SPARTA, creating the illusion of notes sounding from the top of the space and descending as they decayed." (pp. 3–4) → §2.3, §4.1: un descrittore del suono (l'inviluppo) che guida una coordinata dell'oggetto. È una mappatura descrittore → posizione nella pratica, senza la partitura: il precedente più vicino al cap. 4 in questo testo.
- "Compared to the binaural render, I found the movements closer to the listener to be more clearly rendered in the cube, while the dome provided better spatial resolution above the listener." (p. 8) → §7.3: stesse scelte spaziali, ascolti diversi secondo l'impianto. Giudizio della compositrice, senza prove d'ascolto.
- La versione a 8 canali "has proven to be the most challenging mixdown to complete, as direct ambisonic decoding will contain mostly sub-bass material with much of the high-frequency content being discarded with no height speakers to route them to." (p. 9) → §7.3, §4.8: quando la regola lega registro e quota, un impianto senza quota cambia lo spettro, non solo lo spazio. È un argomento concreto per dire che l'indipendenza dall'impianto non è gratuita (obiezione 6/12-3).
- "While binaural monitoring is no replacement for working in a multi-speaker set-up" (p. 9) → §2.6: il limite del lavoro in cuffia, detto da chi l'ha fatto.

## Metodo riusabile
Nessun metodo di valutazione. Utile come lista di controllo per il §7.3: provare la stessa scena su impianti diversi e annotare che cosa cambia (vicinanza, quota, spettro).

## Come si collega al mio lavoro
Il brano lega timbro e spazio (bande che si muovono in modo diverso, eredità di [[normandeau2009]] e di [[stuart2014sound]] / James 2015), ma la lega a mano e per strati, senza regola esplicita. La tesi fa il passo che qui manca: scrivere il rapporto e ricavarlo dai descrittori in modo ripetibile. La parte sulla portabilità è un caso pratico per il §7.3.

## Gap / limiti (spazio che lascio io)
Resoconto in prima persona, senza ascoltatori né misure; i giudizi sugli impianti sono della compositrice. Nessuna immagine, nessuna musica applicata. Formato Ambisonics, non oggetti ADM. Un refuso: "Following the techniques outlined by (2009)" (p. 3) non dice l'autore; dalla bibliografia è con ogni probabilità Normandeau 2009, ma è una deduzione. Allo stesso modo "inner voices" "as discussed in (1992)" (p. 6) rimanda probabilmente a Truax 1992.

## Bibliografia utile da inseguire
- James, S. 2015, *Spectromorphology and Spatiomorphology of Sound Shapes: audio-rate AEP and DBAP panning of spectra*, ICMC 2015 (seguito di [[stuart2014sound]]).
- McCormack e Politis 2019, *SPARTA & COMPASS*, AES Convention.
- Schacher 2010, *Seven years of ICST Ambisonics tools for maxmsp*.
- Truax 1992, *Composing with Time-Shifted Environmental Sound*, Leonardo Music Journal.
