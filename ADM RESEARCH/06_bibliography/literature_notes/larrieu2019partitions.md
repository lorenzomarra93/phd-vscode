---
title: "Les partitions virtuelles de Philippe Manoury, illustration avec le module Chapo de Jupiter (1987)"
authors: "Larrieu, Maxence"
year: 2019
venue: "Testo depositato su Zenodo (record 3066824; DOI del gruppo di versioni 10.5281/zenodo.3066823) e su HAL (hal-02135597). Il PDF non indica rivista né convegno. Digital Media and Arts Research Centre, University of Limerick."
citekey: larrieu2019partitions
strand: [compositivo, notazione]
tags: [rules-as-composition]
status: letta
pdf: "https://zenodo.org/record/3066824/files/2019%20Larrieu%20partition%20virtuelle%20chapo%20jupiter.pdf ; scaricato il 1 gen 2027. PDF di 10 pagine (creato il 15 mag 2019 con LibreOffice): testo pp. 1-9, bibliografia p. 10. Il PDF non ha numeri di pagina stampati: le pagine citate qui sono quelle del PDF. Testo estratto con pdftotext e letto per intero, note e bibliografia comprese. Figure 1-11 (schema del patch, tabella chapo_spect, grafici, esempi di partitura): lette didascalie e testo che le spiega."
related: ["[[larrieu2019consideration]]", "[[lemouton2020]]", "[[fiordelmondo2026applying]]", "[[scipio2026later]]", "[[MOC_filone_compositivo]]"]
---

# Larrieu 2019: le partiture virtuali di Manoury, lette nel modulo Chapo di *Jupiter*

*Nota dell'agente (1 gen 2027, giro del pomeriggio). Per §7.4 e §4.2; di lato §7.5 e §7.3. Voce `da-leggere` dei capp. 7 e 4, aggiunta il 1° gen dalla coda di riserva (citanti di Larrieu 2019, Organised Sound). Testo in francese: le citazioni restano in francese.*

**Metadati.** Titolo e autore coincidono con `tesi.bib`. La voce è `@misc` senza sede: il PDF in effetti non dice dove il testo sia uscito (il formato, con "RÉSUMÉ" e riferimenti numerati, somiglia a quello degli atti JIM, ma non è dichiarato). Il DOI di `tesi.bib` (3066823) è quello del gruppo di versioni su Zenodo; il file letto è nel record 3066824. Pagine: solo del PDF. Piccole sviste nel testo: in bibliografia [16] è "Zattra, M." (altrove Larrieu scrive Laura Zattra, nota 6, p. 2); il riferimento [9] è "visité le 15 10 2019", dopo la data di creazione del PDF (maggio 2019). Nel testo principale lo Spat diffonde in "un système quadriphonique encadrant le public" (p. 2), nella nota 7 in "un système stéréophonique doublé d’un quadriphonique" (p. 2).

## In una frase
Larrieu descrive il modulo Chapo di *Jupiter* (Manoury e Puckette, 1987, flauto ed elettronica in tempo reale), prima come dispositivo tecnico nel patch Pure Data di Puckette, poi come strumento della composizione nella sezione VI, e lo usa per spiegare il principio delle "partitions virtuelles" che Manoury teorizza nel 1997.

## Tesi / risultato centrale
Il punto di partenza è la definizione di Manoury, citata da Larrieu: « La partition virtuelle est donc une partition dont on connaît, a priori, la nature des éléments qui vont être traités mais dont on ignore les valeurs exactes qui vont définir ces éléments. » (p. 1, da Manoury 1997).

Il patch ha tre blocchi: l'analisi del flauto in diretta, nove moduli di produzione del suono, la sincronizzazione fra flauto e "écritures électroniques" fissate nelle qlist (p. 2). Larrieu sceglie la parola "scrittura" apposta: « Nous souhaitons parler d’écriture électronique afin de tendre vers une compréhension musicologique du patch, ou réciproquement d’éviter une circonscription technologique de ce dernier. » (nota 6, p. 2).

Il Chapo ha tre parti: un algoritmo, un'enveloppe spettrale (la tabella chapo_spect) e un banco di 28 oscillatori (p. 3). L'algoritmo riceve l'altezza del flauto e due variabili delle qlist, chat e porta, e produce un "facteur f" (p. 3). Il rapporto è inverso: note acute del flauto, spettro più ricco; note gravi, spettro più povero (p. 5). La variabile porta liscia il movimento dell'enveloppe con un calcolo ogni 20 ms, che suona come un portamento (pp. 4-5).

Nella sezione VI (16 frasi) Manoury usa il modulo per dare forma. Ogni frase apre con un Do3 del flauto e un impatto elettronico, poi il flauto sale e lo spettro si arricchisce (p. 6). Le frequenze degli oscillatori vengono da un calcolo ispirato alla modulazione di frequenza, con molte alterazioni (p. 6); lo schema orizzontale delle frequenze di riferimento si ripete quattro volte, ma « Cependant nous remarquons que ce schéma reste peu audible » (p. 7). La tecnica compositiva centrale: più è acuta l'ultima nota di una frase, più forte è l'impatto e il movimento dello spettro della frase seguente; porta a 0 unisce le frasi (p. 8). La relazione fra flauto e spettro resta nascosta fino alla fine: « Ce n’est qu’à la coda que l’interaction est dévoilée. » (p. 8).

La partitura virtuale, quindi, ha componenti assoluti e relativi. Nel Chapo « Les composants fixes (ou absolus) de ces partitions sont les écritures en fréquence des oscillateurs. » (p. 9); le ampiezze invece nascono in concerto dall'analisi del flauto (p. 9). Fra motore audio e scritture resta un terzo elemento, l'algoritmo: « Ainsi l’algorithme est pour nous idiosyncratique, très proche du compositeur ; nous le comprenons comme le reflet (technologique) d’une idée musicale. » (p. 9).

## Cosa citare (e dove nella mia tesi)
Citazioni copiate dal testo estratto e ricontrollate con una ricerca esatta (spazi e a capo normalizzati); pagine del PDF.
- « Avec le principe de partition virtuelle la composition a maintenant en charge quelque chose de plus. » (p. 9), con la distinzione fra « moteur audio », scritture e algoritmo (p. 9) → §4.2: un precedente per il modello a tre livelli. L'algoritmo di Larrieu somiglia a L1 (la regola), le qlist a L2 (la partitura scritta), il motore audio a L3. È un accostamento mio: Larrieu non parla di livelli né di spazio.
- « Ainsi l’algorithme est pour nous idiosyncratique, très proche du compositeur ; nous le comprenons comme le reflet (technologique) d’une idée musicale. » (p. 9) → §7.5 e §4.2: la regola come atto del compositore, non come tecnica condivisa. Va con [[larrieu2019consideration]] (il codice come scrittura).
- « [Les partitions virtuelles] ne donnent pas la totalité du contenu sonore, mais une partie seulement. » (p. 9, da Manoury 1997) e la coppia assoluto/relativo (p. 9) → §7.4: che cosa si archivia quando una parte della musica è fissa nel codice e un'altra nasce solo nell'esecuzione. Nelle regole R1-R3 il rapporto è rovesciato: tutto è deterministico (L3), quindi l'archivio della regola più la partitura basta a rifare l'uscita.
- « [Jupiter] détient sans doute le record du nombre de plateforme d’informatique musicales sur lesquelles elle est passée » (p. 2, Lemouton citato da Larrieu; cinque sistemi, dalla 4X a Pure Data) → §7.4: un'opera con patch che vive in molte versioni. Larrieu analizza la versione Pure Data di Puckette degli anni 2000, non quella del 1987 (p. 2). Va con [[lemouton2020]] e [[fiordelmondo2026applying]].
- « Nous souhaitons parler d’écriture électronique afin de tendre vers une compréhension musicologique du patch, ou réciproquement d’éviter une circonscription technologique de ce dernier. » (nota 6, p. 2) → §7.4: i metadati e il codice letti come scrittura musicale, non come dati tecnici.
- « Toute la spécificité du Spat tient dans le fait qu’il ne peut se penser sans l’implantation spatiale de la diffusion » (nota 7, p. 2) → §7.3, di lato: in *Jupiter* lo spazio è il solo modulo legato all'impianto. È l'opposto della regola indipendente dall'impianto. Solo una nota, nessuna analisi dello spazio.
- « Distinguer deux niveaux, un premier plus technique, relatif au patch, et un second plus musical, relatif à la composition, nous paraît en effet essentiel. » (p. 9) → §2.5 e §7.5: il metodo in due tempi (descrivere il dispositivo isolato, poi il suo uso nell'opera) vale anche per leggere lo strumento ICST e le regole del cap. 4.
- « Cependant nous remarquons que ce schéma reste peu audible » (p. 7) → §7.1 e §7.5: una struttura scritta che non si sente. Fa eco a Bernard su Ligeti (strutture non udibili), già in `tesi.bib`.

## Metodo riusabile
- Il modulo come "scatola nera" (p. 3, da Ashby): prima entrate e uscite, poi l'interno. Utile per descrivere R1-R3 nel §4.4.
- Eseguire il patch e registrare entrata e uscita dell'algoritmo per disegnarne il comportamento (fig. 5, p. 5). Per la tesi: far girare la pipeline e tracciare la regola accanto alla partitura.
- Ricostruire la regola dalle scritture: Larrieu ritrova il calcolo delle frequenze nelle qlist dopo un'intervista con Manoury (p. 6). Intervista più lettura dei dati, come nel registro delle decisioni.

## Come si collega al mio lavoro
Il testo dà al §4.2 un precedente nel repertorio. In Manoury c'è un terzo oggetto fra partitura e suono, l'algoritmo, che Larrieu vede come idea musicale del compositore. Nel modello L1-L3 la regola ha lo stesso posto. La differenza è netta: in Manoury la parte relativa viene dall'interprete in concerto; nelle regole del cap. 4 non c'è esecuzione dal vivo, L3 è deterministico. La "partition virtuelle" è quindi un termine di confronto, non un modello da adottare. Per il §7.4 il testo mostra un caso concreto di opera che esiste in più patch e che si studia su una versione successiva. Va con [[larrieu2019consideration]], [[lemouton2020]], [[scipio2026later]], in [[MOC_filone_compositivo]].

## Gap / limiti (spazio che lascio io)
- Non tratta lo spazio. Lo Spat compare solo nell'elenco dei moduli e in una nota (p. 2). Il Chapo lega altezza e timbro, non altezza e posizione.
- L'interazione è studiata dal patch e dalla partitura, senza ascolto sistematico né misure sul suono prodotto in concerto.
- Analizza una sola versione del patch (Puckette, Pure Data) e non la confronta con le altre.
- Testo breve, con alcune sviste nei riferimenti (vedi Metadati). L'autore rimanda a un lavoro più ampio (p. 9; la tesi di dottorato del 2018, tel-01757277).

## Bibliografia utile da inseguire
- Manoury, P. 1997, "Les partitions virtuelles", testo sul sito del compositore (citato in [13], p. 10).
- Manoury, P., Battier, M., Bonardi, A., Lemouton, S. 2003, *Les musiques électroniques de Philippe Manoury*, Ircam.
- Larrieu, M. 2018, *Analyse des musiques d'informatique : vers une intégration de l'artefact*, tesi di dottorato, Université Paris-Est Marne-la-Vallée (tel-01757277).
- Larrieu, M. 2018, "Outils informatique et analyse musicale : représenter le routing de Jupiter", JIM, Amiens (hal-01791378).
- Puckette, M. 2001, "New Public-Domain Realizations of Standard Pieces for Instruments and Live Electronics", ICMC, L'Avana.
- Bonardi, A. 2017, "Analyse l'orchestre électronique interactif dans les œuvres de Manoury", in *Analyser la musique mixte*, Delatour (hal-01575296).
- Lemouton, S. 2012, *Vingt ans de pratique de la Réalisation en Informatique Musicale*, tesi di master, Université Paris-Est Marne-la-Vallée.
- May, A. 2006, "Philippe Manoury's Jupiter", in *Analytical Methods of Electroacoustic Music*, Routledge (curatrice scritta "Mary Symony" nel testo; grafia da verificare).

## Note dell'agente (1 gen 2027)
Letto per intero dal PDF di Zenodo. Le citazioni di Manoury e Lemouton sono riportate da Larrieu e vanno citate come tali. I collegamenti con L1-L3, R1-R3, lo strumento ICST e il registro delle decisioni sono mia lettura: il testo non parla di spazio né di musica applicata.
