---
title: "The Perception of Band-Limited Decorrelation Between Vertically Oriented Loudspeakers"
authors: "Gribben, C.; Lee, H."
year: 2020
venue: "IEEE/ACM Transactions on Audio, Speech, and Language Processing 28: 876–888, DOI 10.1109/taslp.2020.2969845"
citekey: gribben2020perception
strand: [percettivo]
tags: [channel-correlation, perceptual-eval, phantom-imaging]
status: da-leggere
pdf: "accesso aperto (CC BY, ibrido) secondo OpenAlex e Semantic Scholar: https://ieeexplore.ieee.org/ielx7/6570655/8938144/08974616.pdf. Il 9 dic 2026 IEEE ha risposto con una verifica Cloudflare; la pagina di Huddersfield (pure.hud.ac.uk) non ha il file. Solo abstract. Letto invece il cap. 6 della tesi di dottorato di Gribben (2018), stesso esperimento in prima versione: https://eprints.hud.ac.uk/id/eprint/34689/"
related: ["[[MOC_percettivo]]", "[[lee2017]]"]
---

# Gribben e Lee 2020, decorrelare solo le bande alte fra altoparlante basso e alto (solo abstract)

*Nota dell'agente (9 dic 2026, giro del mattino). Solo abstract: il PDF dell'editore non si è aperto (verifica Cloudflare). Da leggere scaricando il PDF a mano dal browser. Per avere i contenuti ho letto il capitolo 6 della tesi di Gribben (2018), che è la prima versione dello stesso esperimento; le pagine sotto sono della tesi, non dell'articolo, e i numeri vanno controllati sull'articolo.*

*Nota dell'agente (21 dic 2026, pomeriggio, modulo B): nuovo tentativo sul PDF IEEE (https://ieeexplore.ieee.org/ielx7/6570655/8938144/08974616.pdf): 418, blocco; pagina di Huddersfield (https://pure.hud.ac.uk/en/publications/acd102e6-628b-4212-9c12-2eadba552564): 403. Blocchi non aggirati. Articolo ancora non letto; la nota resta `da-leggere`.*

## In una frase
Dall'abstract: due esperimenti sulla decorrelazione limitata in banda fra un altoparlante del piano principale e uno alto sopra di esso; gli ascoltatori giudicano la larghezza verticale dell'immagine (VIS) e la qualità del timbro (TQ).

## Tesi / risultato centrale
Dall'abstract: la decorrelazione è applicata a gruppi di bande d'ottava, con la banda più bassa fra 63 Hz e 8 kHz e quella più alta fissa a 16 kHz (otto condizioni per sorgente). Le bande sotto il limite vanno solo all'altoparlante basso. "Results reveal that vertical decorrelation of the 500 Hz octave-band and above tends to significantly increase VIS, similar to that of broadband decorrelation, with little impact on TQ." (abstract). Con bande ancora più alte si può avere lo stesso aumento con meno danno al timbro, ma "this is shown to be largely source-dependent" (abstract). Decorrelare le basse frequenze in verticale serve a poco.

## Dalla tesi di Gribben 2018, cap. 6 (versione aperta, da confermare sull'articolo)
- Impianto: Auro-3D 9.1 più un centro alto; piano principale a 2 m, altoparlanti alti sopra a +30° (1,15 m più su); coppie verticali a 0°, ±30°, ±110°; decorrelazione con filtri passa-tutto a fase casuale; sei sorgenti: rumore rosa, voce maschile, violoncello, batteria, chitarra acustica, quartetto d'archi (pp. 229, 257).
- Le condizioni "125 Hz +", "250 Hz +" e "500 Hz +" danno una larghezza verticale simile alla decorrelazione a banda intera per tutte le sorgenti e tutti gli angoli (p. 257).
- "8 kHz +" (solo le bande dagli 8 kHz in su) allarga in modo significativo solo per rumore rosa e batteria, che hanno molta energia fra 8 e 16 kHz (p. 257).
- Timbro: decorrelare le ottave basse (63–125 Hz) peggiora il timbro dei suoni con basso forte e costante (rumore rosa, batteria); per i suoni musicali che cambiano nel tempo lo migliora. Con "500 Hz +" nessuna differenza significativa di timbro dal riferimento mono, salvo il rumore rosa a 0° (pp. 257–258).
- Dal riassunto della tesi (p. 3): nell'esperimento per bande d'ottava la relazione fra correlazione e larghezza verticale vale dalla banda dei 500 Hz in su ed è più forte a 8 kHz; a 8 kHz la decorrelazione sembra "riempire" le valli spettrali che servono a sentire la quota, quindi l'estensione verticale diventa ambigua.

## Cosa citare (e dove nella mia tesi)
- Abstract (citazione sopra) → §5.4: lo strumento può decorrelare solo dai 500 Hz in su fra basso e alto, con quasi tutto l'effetto e senza colorare.
- Abstract, dipendenza dalla sorgente → §5.3: decorrelare solo le bande alte allarga in verticale solo i suoni che hanno energia in alto.
- Pagine e numeri dell'articolo: da aggiungere dopo la lettura.

## Metodo riusabile
Decorrelazione "passa-alto": bande sotto il limite solo in basso, bande sopra decorrelate fra basso e alto. Facile da provare nello strumento come opzione di larghezza verticale.

## Come si collega al mio lavoro
Va letto con [[lee2017]]: lì un poco di decorrelazione fra due altoparlanti orizzontali cancella la quota fantasma (p. 745); qui la decorrelazione fra basso e alto allarga l'immagine in verticale. Per la quota servono quindi due strumenti diversi: segnale coerente per un punto in alto, decorrelazione delle bande alte per un'immagine alta e larga.

## Gap / limiti (spazio che lascio io)
Dalla tesi: una sola sala d'ascolto, una sola coppia verticale per volta, suoni fermi, nessuna funzione di forma o movimento. Niente su D3 fra le sale.

## Bibliografia utile da inseguire
Gribben e Lee 2017, *Applied Sciences* (larghezza orizzontale e verticale con decorrelazione, https://eprints.hud.ac.uk/id/eprint/33959/); Lee 2016, *Perceptual Band Allocation* (JAES 64).

## Per la tesi
- §5.4: banda di decorrelazione verticale da 500 Hz in su come valore di partenza (abstract), da confermare sull'articolo.
- §5.3: la larghezza verticale, come la quota, dipende dalle alte frequenze del suono.
- §5.8: misure in una sola sala; fra le sale resta aperto.

## Per la domanda ICST §122 (proposta NON decisa)
- **Conferma** (dall'abstract e dalla tesi) che la dimensione verticale si gioca in alto nello spettro: con solo le bande dagli 8 kHz in su allargano solo i suoni ricchi fra 8 e 16 kHz (tesi, p. 257). Va con la cautela "scie rumorose sì, suoni scuri tenuti no".
- **Precisa** la soglia: per allargare in verticale basta decorrelare dai 500 Hz in su, non solo sopra 4–5 kHz. La soglia "4–5 kHz" vale per il punto in quota, non per la larghezza verticale.
- Per F-B (larghezza della scia ∝ rumorosità) e F-M (piano sollevato): una scia larga in verticale si può fare decorrelando dai 500 Hz in su fra anello basso e anello alto, lasciando le basse in basso, senza colorare il timbro (tesi, pp. 257–258). Da provare in cupola.
- Prima di usarlo nella tesi: leggere l'articolo intero e sostituire le pagine della tesi con quelle dell'articolo.
