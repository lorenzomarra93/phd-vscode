---
title: "Towards Interactive Authoring Tools for Composing Spatialization"
authors: "Garcia, Jérémie; Bresson, Jean; Carpentier, Thibaut"
year: 2015
venue: "IEEE 10th Symposium on 3D User Interfaces (3DUI), Arles: 151–152"
citekey: garcia2015towards
strand: [compositivo, notazione]
tags: [spatialization-tools]
status: letto
pdf: "accesso aperto: https://hal.science/hal-01108709/document. Letto per intero il 6 dic 2026 (2 pp. di testo; la versione HAL non riporta i numeri di pagina degli atti, quindi p. 151 = prima pagina, p. 152 = seconda)."
related: ["[[carpentier2016]]", "[[ellberger2016]]", "[[cross2023]]", "[[garcia2026]]"]
---

# Garcia, Bresson e Carpentier 2015, strumenti per comporre la spazializzazione

*Nota dell'agente (6 dic 2026, giro del pomeriggio, modulo B). Serve a §2.1 e §2.6: dà la voce dei compositori sul problema che il cap. 4 affronta, cioè legare lo spazio al tempo della partitura.*

## In una frase
Dopo interviste a quattro compositori esperti di spazializzazione, il gruppo IRCAM propone in OpenMusic due oggetti (3DC per le traiettorie, SPATSCENE per le scene con più sorgenti) e un ingresso gestuale per disegnare le traiettorie ascoltandole.

## Tesi / risultato centrale
Il controllo della spazializzazione resta difficile per chi compone, anche con renderer avanzati: "the control of sound spatialization remains a challenging task for composers" (p. 151). Dalle interviste: "All four composers mentioned the temporal specification of spatial processes as a major problem" (p. 151).

## Cosa citare (e dove nella mia tesi)
- **Il tempo come problema principale** (p. 151, citato sopra). → §4.1 e §2.1: il motore del cap. 4 risponde proprio a questo, perché ricava lo spazio dalla partitura e quindi lo lega da sé al tempo musicale.
- **Lo spazio legato alla partitura.** "the compositional focus implies this time determination to be carefully related with the score parts" (p. 151). → §2.1 (linea dell'iscrizione): la richiesta viene dai compositori stessi.
- **Le rappresentazioni personali.** "Each composer follows a unique process, combining personal graphical representations with various musical concepts" (p. 151); i compositori "need such representations to explore ideas and articulate them with other musical elements usually described in the score" (p. 151). → §2.1 e §7.4: nessuna notazione condivisa dello spazio; si lega a SSMN ([[ellberger2016]]) e a [[cross2023]].
- **Ascoltare subito.** Due compositori chiedono di "quickly input and hear trajectories to explore their ideas before developing more complex processes" (p. 151). → §2.5: il ciclo scrivere-ascoltare che il metodo della tesi prevede (versioni regola/mano).

## Metodo riusabile
Interviste brevi a pochi compositori esperti per ricavare i bisogni prima di progettare lo strumento (p. 151); poi l'editor SPATSCENE, con una scena in alto e una linea del tempo in basso con i fotogrammi chiave e l'interpolazione fra posizioni (p. 152). Per §2.5 è un modello di come raccogliere il punto di vista dei compositori; per §2.6 un termine di confronto: qui la traiettoria la disegna il compositore, nella tesi la ricava una regola.

## Come si collega al mio lavoro
Garcia et al. stanno nella linea dello spazio scritto per iscrizione (§4.1): il compositore decide e disegna ogni traiettoria, lo strumento lo aiuta. La tesi parte dallo stesso problema (il tempo dello spazio legato alla partitura) e lo risolve per derivazione: lo spazio nasce dai descrittori della partitura. Il testo serve a mostrare che il problema è sentito dai compositori, non inventato dalla tesi. Si lega a [[carpentier2016]] (lo Spat e la composizione) e a [[garcia2026]].

## Gap / limiti (spazio che lascio io)
È un abstract esteso di due pagine: quattro interviste, senza metodo di analisi né citazioni dei compositori; nessuna valutazione dei prototipi. Non dice nulla del rapporto fra spazio e timbro o armonia: la traiettoria resta un dato separato dal materiale.

## Bibliografia utile da inseguire
Il riferimento [3] dell'articolo (formati e strumenti per i parametri spaziali in OpenMusic) e il [6] (il controllo della spazializzazione per i compositori): titoli da leggere nella bibliografia del PDF. Già in `tesi.bib`: Schumacher e Bresson 2010, *Spatial sound synthesis in computer-aided composition* (`schumacher_bresson_cac`).
