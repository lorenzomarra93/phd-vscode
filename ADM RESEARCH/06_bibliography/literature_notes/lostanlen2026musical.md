---
title: "Musical Metamerism with Time–Frequency Scattering"
authors: "Lostanlen, Vincent; Han, Han"
year: 2026
venue: "Rapporto tecnico, arXiv:2602.11896v1 [cs.SD] (12 feb 2026; il PDF è datato novembre 2024); anche HAL hal-05499572. LS2N, Nantes"
doi: "10.48550/arxiv.2602.11896"
citekey: lostanlen2026musical
strand: [analitico, percettivo]
tags: [spectral-descriptors, python-tool]
status: letta
pdf: "https://arxiv.org/pdf/2602.11896 (arXiv, accesso aperto; scaricato il 26 dic 2026). Letto per intero (15 pp., di cui circa 5 di codice e 4 di bibliografia). Le pagine citate sono quelle stampate in testa al PDF, che coincidono con quelle del file."
related: ["[[morrison2026reductivism]]", "[[marentakis2020varation]]", "[[siedenburg2026]]", "[[mcadams2022]]"]
---

# Lostanlen e Han 2026, la metameria musicale

*Nota dell'agente (26 dic 2026, giro del mattino, modulo B, capitolo 5). Letto per intero. Attenzione: è un rapporto tecnico di metodo, senza esperimenti né ascoltatori.*

## In una frase
Propone di chiamare "metameria musicale" la somiglianza sentita fra due frammenti con forme d'onda diverse, e descrive come produrre questi "metameri" da una registrazione qualsiasi: si ricostruisce per discesa del gradiente, partendo da rumore, un segnale che ha gli stessi coefficienti di scattering tempo-frequenza congiunto (JTFS, in Kymatio) dell'originale, mediati su una durata T e un intervallo di frequenza F.

## Tesi / risultato centrale
L'idea centrale è che una rappresentazione del segnale, resa più grossolana con una media gaussiana nel tempo e nella frequenza, diventa insensibile a piccoli spostamenti e trasposizioni, e quindi due segnali con la stessa rappresentazione sono "metameri" per quella rappresentazione (pp. 3, 5). Il rapporto offre il metodo come strumento per costruire coppie minime di stimoli nella cognizione musicale (p. 2). Non c'è alcuna prova d'ascolto: che i metameri suonino davvero indistinguibili è affermato per definizione (p. 2) e lasciato al lavoro futuro (p. 12).

## Cosa citare (e dove nella mia tesi)
- Definizione: il metamero è "a signal that is perceptually indistinguishable from the reference even so the underlying waveforms may significantly differ." (p. 2) → §5.8 (D2): la parola giusta per il caso in cui una misura dice "uguale" e i segnali sono diversi. Ma va usata con il suo rovescio: qui l'uguaglianza è nella rappresentazione, l'indistinguibilità all'ascolto è un'ipotesi.
- "After this coarsening, Euclidean distances in JTFS feature space are invariant to small shifts up to some time scale T and to small transposition up to some frequency interval F." (p. 3) → §5.2 e §5.8: ogni misura di somiglianza sceglie che cosa ignorare. Il colore in comune sui profili per banda critica ignora la struttura temporale fine, e questa scelta va dichiarata come scelta compositiva, non come neutralità.
- Il metamero assomiglia all'originale "in terms of summary statistics over spectrotemporal regions of duration of the order of T and pitch register of the order of F." (p. 3) → §5.8: la somiglianza vale solo alla scala della misura. A un'altra scala di tempo due suoni "uguali" si separano.
- "music familiarity is not reducible to the recognition of rigid patterns in the time–frequency domain." (p. 2) → §5.1: un appoggio, dal lato del segnale, all'idea che il timbro non abbia una geometria data.
- Sul lavoro precedente: "Euclidean distances in JTFS feature space predict auditory judgments of timbre similarity within a large vocabulary of instrumental playing techniques, as collected from a group of 31 professional composers and non-expert music listeners [22]." (p. 10) → §5.2: la JTFS come seconda misura possibile della somiglianza (il paper ICST nomina già le "modulazioni spettrotemporali" fra le strade del 26 novembre). La prova sta in Lostanlen et al. 2021, non in questo testo.
- Il metodo "does not require any manual preprocessing, such as transcription, beat tracking, or source separation" ed è adatto "to any kind of audio signal, without need to postulate the presence of “Western classical” cues such as tonality, counterpoint, meter, or theme." (p. 11) → §5.4: vale per i suoni di sintesi modulare dello studio, che non hanno note da trascrivere.

## Metodo riusabile
La prova del metamero applicata alla mia misura. Il paper ICST registra già due casi in cui il colore in comune sbaglia (una sinusoide e un rumore stretto alla stessa frequenza danno 0,87; quinta e ottava danno 0,67 e 0,68). Si può farne un procedimento: dato un suono dello studio, costruire (anche a mano, con un filtro su rumore) un secondo suono che ha lo stesso profilo per banda critica ma un'altra struttura nel tempo, farlo passare nello strumento e sentire se la posizione che la regola gli dà ha senso. Il codice di Kymatio citato nel testo (pp. 6-9) permette di farlo in modo sistematico con la JTFS, ma serve una funzione di perdita sulla misura dello strumento, non sulla JTFS. Proposta, non decisa.

## Come si collega al mio lavoro
La regola distanza di timbro → distanza nello spazio dello strumento ICST si fida di un numero: due suoni con un colore in comune alto vengono avvicinati (o allontanati, se il segno è "contraddizione"). Questo testo dà un nome e una cornice all'errore tipico di quel numero: suoni diversi che la misura rende uguali. Per il §5.8 permette di dire con precisione dove l'analisi sbaglia (D2): non per rumore di misura, ma perché ogni rappresentazione ha le sue classi di metameri, e una regola che legge solo la rappresentazione mette nello stesso posto suoni che l'orecchio separa. È lo stesso tipo di divergenza segnalata in [[morrison2026reductivism]] (piccole stonature esagerate da una distanza spettrale, p. 94 di quel testo), ma nel verso opposto: là la misura separa ciò che l'orecchio unisce, qui unisce ciò che le forme d'onda separano. Con [[marentakis2020varation]] forma una coppia per il §5.8: là la misura sbaglia perché guarda la sorgente e non l'orecchio, qui perché guarda solo certe statistiche.

## Gap / limiti (spazio che lascio io)
- Nessun esperimento, nessun ascoltatore, nessun esempio sonoro descritto: è un rapporto di metodo. Non dimostra che i metameri suonino uguali; cita la prova di somiglianza solo per un lavoro precedente (p. 10).
- Lo spazio non compare mai: segnali mono, nessuna direzione, nessuna sala.
- Riguarda la familiarità di brani interi (l'ipotesi del "contorno" di Honing, pp. 2-3), non i rapporti fra due suoni simultanei, che sono l'oggetto della regola.
- La nozione di metamero è relativa a una rappresentazione e ai suoi parametri T e F: non esiste "il" metamero di un suono. Nel citarlo bisogna sempre dire rispetto a quale misura.
- La chiave in `tesi.bib` lo descrive come "suoni diversi che una rappresentazione del segnale rende uguali": giusto, ma l'esito percettivo resta un'ipotesi degli autori.

## Bibliografia utile da inseguire
- Lostanlen, El-Hajj, Rossignol, Lafay, Andén e Lagrange 2021, "Time–frequency scattering accurately models auditory similarities between instrumental playing techniques", *EURASIP Journal on Audio, Speech, and Music Processing* 2021:3, rif. [22]: la prova d'ascolto (31 compositori e ascoltatori) che qui manca; aperta, utile per §5.2.
- Feather, Leclerc, Mądry e McDermott 2023, "Model metamers reveal divergent invariances between biological and artificial neural networks", *Nature Neuroscience* 26(11), rif. [7]: i metameri dei modelli come prova di dove un modello e l'orecchio divergono; è la versione con ascoltatori dell'idea, per §5.8.
- Vahidi, Han, Wang, Lagrange, Fazekas e Lostanlen 2023, "Mesostructures: Beyond spectrogram loss in differentiable time-frequency analysis", *JAES* 71(9), rif. [30].
- Thoret, Depalle e McAdams 2017, regioni salienti dello spettro di potenza delle modulazioni per riconoscere gli strumenti, *Frontiers in Psychology* 8:587, rif. [44].
- Siedenburg, Fujinaga e McAdams 2016, confronto fra descrittori del timbro in MIR e in psicologia, *JNMR* 45(1), rif. [40].
