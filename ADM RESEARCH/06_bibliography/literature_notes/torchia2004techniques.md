---
title: "Techniques for Multi-Channel Real-Time Spatial Distribution Using Frequency-Domain Processing"
authors: "Torchia, R. H.; Lippe, C."
year: 2004
venue: "Proceedings of the 2004 Conference on New Interfaces for Musical Expression (NIME04), Hamamatsu, pp. 116-119"
citekey: torchia2004techniques
strand: [compositivo]
tags: [spatialization-tools, spectral-descriptors, rules-as-composition]
status: letta
pdf: "https://zenodo.org/api/records/1176679/files/nime2004_116.pdf/content (Zenodo, accesso aperto; scaricato e letto per intero il 27 dic 2026, 4 pp.). Le pagine citate sono quelle stampate (NIME04 116-119). Il link `oa` di tesi.bib (quod.lib.umich.edu, versione ICMC 2003) risponde con una verifica anti-robot: non aperto."
related: ["[[kimboyle_spectral]]", "[[rossetti2020]]", "[[kendall2008]]", "[[salvestrini2024musical]]"]
---

# Torchia e Lippe 2004, spazializzazione spettrale in tempo reale

*Nota dell'agente (27 dic 2026, coda di riserva §11.1: il cap. 1 ha meno voci `letta` di tutti). Testo letto per intero. Le figure (patch Max/MSP) sono descritte nel testo; non ci sono esempi sonori nel PDF.*

## In una frase
Gli autori dividono un suono in bande di frequenza con la FFT e mandano ogni banda in un punto diverso dello spazio, in stereo e in quadrifonia, in Max/MSP e in tempo reale; il problema principale che affrontano è il controllo di tante bande insieme (p. 116).

## Tesi / risultato centrale
La spazializzazione spettrale è facile da costruire e difficile da controllare: 64 bande o più vogliono interfacce, visualizzazioni e automazioni nuove (pp. 116-117). Le posizioni si danno a mano con cursori (multiSlider), con una figura circolare che si può far ruotare, oppure con l'analisi di un segnale (pp. 116-118). Nel caso dell'analisi, il suono che guida le posizioni può essere lo stesso suono ("self-spatialization") o un altro ("spatial cross-synthesis") (p. 118). Gli autori ammettono che anche così la regola resta una scelta arbitraria (p. 118) e che un suono sparso nello spazio può smettere di sembrare un solo suono (p. 119). Nessuna prova d'ascolto, nessun brano analizzato.

## Cosa citare (e dove nella mia tesi)
- **La posizione ricavata dal suono, già nel 2004.** Il testo descrive tecniche che "allow selected spectral characteristics (e.g. the amount of energy or phase position per bin) of a sound to create a spectral spatialization pattern" (p. 118). Una regola d'esempio: "in one mapping, high-energy bins are grouped towards the center of the spatial field, while low energy bins are distributed farther from the center; the inverse of this also provides significant results." (p. 118). → §1.3 (tabella filone → lacuna → contributo): il precedente tecnico del filone "spazio ricavato dal suono". La tesi non è la prima a far nascere la posizione da un tratto del suono.
- **L'ammissione chiave.** "Ultimately, approaches based on signal analysis still require an arbitrary decision on how the selected property of the sound is to be transmogrified to spatial coordinates." (p. 118). → §1.3, di lato §5.1 e §4.5: è la lacuna detta dagli autori stessi. La regola che lega il tratto del suono alla coordinata non ha una ragione; si sceglie perché suona bene. La tesi prova a dare una ragione alla regola (rapporti fra suoni, memoria, calibrazione sul brano) e a renderla esplicita e discutibile.
- **Anche il panning è arbitrario.** Per la legge di panning: "This is an arbitrary choice of mapping algorithm; others produce effective results as well." (p. 116). → nota a margine per §5.1.
- **Il rischio percettivo.** "a sound that has been spectrally dissected and scattered across a spatial field may lose its perceptual coherency as a single sonic event, and may instead appear to the listener as several unrelated sounds." (p. 119). → §5.1, di lato §1.3: lo stesso problema di raggruppamento che [[kendall2008]] chiama gioco fra "una sorgente larga" e "molte sorgenti". Gli autori lo lasciano "outside the scope of this paper" (p. 119) e propongono solo rimedi pratici (voci parlate, linee chiare, introdurre la spazializzazione a poco a poco, p. 119).
- **Il materiale conta.** "Certainly, the choice of sounds that lend themselves to being effectively spatialized, and the choice of sounds whose spectral characteristics offer interest as spatial controllers is of the utmost importance." (p. 118). → §5.2: anche qui la scelta del materiale precede la regola; ma è detta come consiglio, non come metodo.

## Metodo riusabile
L'idea della "spatial cross-synthesis" (p. 118): il disegno spaziale di un segnale (l'energia per banda a sinistra e a destra) si applica a un altro segnale. È vicina alla traccia *carrier* di *Timbro e spazio 3* (cap. 5), dove un suono porta lo spazio e un altro lo riceve. Da citare come precedente se il §5.4 parla del carrier.

## Come si collega al mio lavoro
- Con [[kimboyle_spectral]]: Kim-Boyle 2008 cita di questo filone quasi solo Torchia e Lippe 2003 (ICMC). Questa è la versione NIME 2004 dello stesso lavoro.
- Con [[rossetti2020]]: Rossetti divide un suono in otto bande e sceglie le posizioni a mano (p. 580 della sua nota). Torchia e Lippe hanno già una via automatica, ma la dichiarano arbitraria.
- Con [[salvestrini2024musical]]: qui un tratto interno del suono (energia per banda) diventa un senso esterno (posizione). È la forma tecnica più semplice del passaggio che la voce di lessico lascia come domanda.

## Gap / limiti (spazio che lascio io)
- Il testo non parla di musica applicata: niente film, niente mix, niente formati a oggetti. Pensa a brani elettroacustici e a concerti (p. 119).
- La regola lavora sul singolo suono e sul singolo istante (bin per bin, frame per frame). Non legge i rapporti fra suoni diversi, non ha memoria e non si calibra sul brano intero: le condizioni della frase-tesi per una forma propria mancano.
- La regola è un effetto da regolare, non una scrittura: il compositore non la segue o la contraddice in partitura; la regola agisce sul segnale.
- Nessuna valutazione d'ascolto. Il problema della coerenza percettiva è nominato e lasciato fuori (p. 119).
- In `tesi.bib` la voce è `@misc` con `volume = {2003}` e un link `oa` alla versione ICMC 2003 (bloccato da verifica anti-robot). Il testo letto è la versione NIME 2004, pp. 116-119. Da precisare: sede NIME04, e forse una voce separata per ICMC 2003 (Kim-Boyle la cita come ICMC Singapore, pp. 41-44).

## Bibliografia utile da inseguire
- Settel, Z. e Lippe, C. 1994, "Real-time Timbral Transformation: FFT-based Resynthesis", *Contemporary Music Review* 10: 171-179.
- Settel, Z. e Lippe, C. 1998, "Real-time Frequency Domain Signal Processing on the Desktop", ICMC 1998, pp. 142-149 (segnali a bassa frequenza per guidare lo spazio, citato a p. 119).
