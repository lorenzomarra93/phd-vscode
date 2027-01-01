---
title: "Thoughts on Interactive Generative Music Composition"
authors: "Hunt, Samuel J.; Mitchell, Tom; Nash, Chris"
year: 2017
venue: "Articolo breve, dichiarato 'work in progress'. Depositato su Zenodo (record 4285604; DOI 10.5281/zenodo.4285603). Il PDF non indica la sede; il nome del file (csmc_2017_Hunt_Thoughts.pdf) rimanda alla Conference on Computer Simulation of Musical Creativity 2017, non verificato. Department of Computer Science and Creative Technologies, University of the West of England."
citekey: hunt2017thoughts
strand: [compositivo]
tags: [rules-as-composition]
status: letta
pdf: "https://zenodo.org/records/4285604/files/csmc_2017_Hunt_Thoughts.pdf ; scaricato il 1 gen 2027. PDF di 13 pagine, numerate (pagina stampata = pagina del PDF): testo pp. 1-11, bibliografia pp. 11-13. Testo estratto con pdftotext e letto per intero. Figure 1-6 (Smart Drummer di Logic, modello, prototipo, griglia delle iterazioni): lette didascalie e testo che le spiega."
related: ["[[larrieu2019consideration]]", "[[larrieu2019partitions]]", "[[skains2018]]", "[[frisk2018archive]]", "[[scipio2026later]]", "[[MOC_filone_compositivo]]"]
---

# Hunt, Mitchell e Nash 2017: tecniche generative dentro l'editor di partitura

*Nota dell'agente (1 gen 2027, giro del pomeriggio). Per §7.5; di lato §7.4, §4.2 e §2.5. Voce `da-leggere` del cap. 7, aggiunta il 1° gen (in `tesi.bib` "dall'abstract"). Letta come riserva: Larrieu 2020 e Stitt et al. 2014 non si sono aperti.*

**Metadati.** Titolo, autori, anno e DOI coincidono con `tesi.bib`. Nella voce il secondo autore è scritto in forma diversa dagli altri ("Mitchell, Tom" fra "Samuel J. Hunt" e "Chris Nash"): conviene uniformare. La voce è `@misc` senza sede; il PDF non la dichiara (vedi venue). Il testo ha qualche svista: la mappa delle sezioni nell'introduzione (p. 2) non corrisponde alla numerazione reale (le conclusioni sono la sezione 8, p. 11). Da non confondere con `hunt2003importance` (Andy Hunt et al., sul mapping), citato nella bozza del §7.5.

## In una frase
Una proposta, senza risultati: portare le tecniche generative dentro il lavoro con l'editor di partitura, con un modello a "frame", una categoria di interattività e un prototipo che salva ogni iterazione come in un sistema di controllo delle versioni.

## Tesi / risultato centrale
Gli autori lo dicono subito: "The paper is constructed as a work in progress, detailing the work so far and how future research will be conducted." (p. 1). Il sistema serve a comporre opere fisse, non esecuzioni sempre diverse (p. 1).

Tre mosse. La prima: aggiungere al quadro di Wooller et al. 2005 (tecniche analitiche, trasformative, generative) una dimensione d'interazione, con due tipi: "One Shot Interaction" (un pulsante, un risultato) e "Continuous Feedback Interaction" (parametri aggiornati di continuo) (p. 3). La seconda: mettere il compositore dentro il sistema, perché il difetto principale dei sistemi generativi è "the lack of high-level structure" (p. 4). "The aim is not to replace the human composer, but rather to aid them." (p. 4). Riprendendo Myhill, il compositore governa lo stile e la parte deterministica, la macchina la parte stocastica (p. 4). La terza: un modello di lavoro. Come nello Smart Drummer di Logic, "The core idea being that the notes themselves are not specified but rather the parameters and techniques used to create them (Figure 1)." (p. 4). Ogni frame ha un materiale di partenza, un processo con parametri, un ascolto e una valutazione; il ciclo si ripete finché il compositore è soddisfatto, poi si "cattura" il risultato e si passa al frame seguente, che eredita vincoli dal precedente (p. 6).

Ogni iterazione si conserva: "To address this, the system must make use of source/version control techniques." (p. 5). Il prototipo elenca in una tabella seme, parametri e risultato di ogni iterazione (p. 8). La valutazione non riguarda la qualità musicale: "Evaluating the musical quality of work produced by this system is not currently a focus of this research." (p. 9). Si misurano invece le interazioni: cambi di seme, cambi di parametri, numero di iterazioni, in una griglia a tre assi (pp. 9-10), con registri delle interazioni e questionari (p. 10).

## Cosa citare (e dove nella mia tesi)
Citazioni copiate dal testo estratto e ricontrollate con una ricerca esatta (spazi, a capo e legature "ff" normalizzati); pagine stampate.
- "The core idea being that the notes themselves are not specified but rather the parameters and techniques used to create them (Figure 1)." (p. 4) → §4.2 e §7.5: comporre scegliendo parametri e tecniche, non i singoli eventi. È vicino a L1 (progettare la regola). Differenza: in Hunt la regola produce le note; nel cap. 4 le note sono scritte (L2) e la regola produce lo spazio.
- "The aim is not to replace the human composer, but rather to aid them." (p. 4) e "it is suggested in this project that the human composer can control the style and deterministic elements with the computer providing the stochastic elements." (p. 4) → §7.5: una divisione dei compiti fra compositore e macchina. Nelle regole R1-R3 non c'è parte stocastica: la divisione della tesi passa fra progetto della regola e rifinitura a mano (la sbozzatura e la rifinitura), non fra deterministico e casuale.
- "Finally, Jacob [30] draws concern over the authorship of music composed by algorithmic methods, attributing the music to the designer of the algorithm not the user of it." (p. 5) e "However, the focus in this project is on the arrangement, interaction, and combination of different techniques, not the design of the technique itself." (p. 5) → §7.5: la questione d'autore. Jacob 1996 (via Hunt) dà la musica a chi progetta l'algoritmo; Hunt sposta l'attenzione su chi lo usa. La tesi sta dal lato di Jacob: il compositore progetta la regola (L1). Da leggere Jacob 1996 prima di citarlo in proprio.
- "To address this, the system must make use of source/version control techniques." (p. 5), con Duignan 2010 citato da Hunt: strumenti di versione "practically non-existent in existing music software" (p. 5) → §7.4 e §2.5: conservare ogni iterazione, non solo il risultato. È lo stesso principio del registro delle decisioni e delle versioni regola/mano/caso. Va con [[frisk2018archive]] (archivi che registrano il cambiamento) e [[skains2018]].
- "the primary consideration for evaluating generative music in this situation is measuring whether the output is suitable for the composition task, as defined by the composer." (p. 9) → §7.5 e §2.5: il criterio è il giudizio del compositore, non una qualità misurata dall'esterno. Utile per dire che cosa la tesi aggiunge: l'ascolto alla cieca e la misura sui metadati oltre al giudizio dell'autore.
- "Nash [34] also notes that as interaction logging is non-invasive it enables the study of real-world creativity, without interfering with the individuals creative process or intruding in their environment." (p. 10) → §2.5: un argomento per registrare le decisioni durante il lavoro senza interromperlo. È Nash via Hunt.

## Metodo riusabile
- La griglia a tre assi (seme, parametri, iterazioni; fig. 5-6, pp. 9-10) per visualizzare il percorso delle correzioni. Adattata: partitura (L2), regola (L1), correzioni a mano; ogni modifica del registro come un punto nella griglia. Proposta mia, non del testo.
- La distinzione fra "One Shot Interaction" e "Continuous Feedback Interaction" (p. 3) per descrivere le regole del cap. 4: oggi sono a colpo singolo (L1 fissato, la pipeline gira una volta, §4.2).

## Come si collega al mio lavoro
Il testo serve al §7.5 come voce dal lato degli strumenti per la composizione generativa. Dice tre cose che la tesi condivide: il compositore resta dentro il sistema, si lavora sui parametri più che sulle note, ogni iterazione va conservata. Poi se ne distacca: Hunt non progetta le tecniche, le combina; la tesi fa del progetto della regola l'atto compositivo. Per il §7.4 l'idea del controllo delle versioni è vicina al registro delle decisioni, ma Hunt la motiva con la comodità (non perdere un'iterazione buona, p. 5) e con la ricerca sull'uso (p. 9), non con l'archivio dell'opera. Va con [[larrieu2019consideration]] e [[larrieu2019partitions]] (la regola come scrittura), [[scipio2026later]], in [[MOC_filone_compositivo]].

## Gap / limiti (spazio che lascio io)
- È una proposta: nessuno studio con utenti, nessun risultato, nessun brano. Gli studi pilota sono annunciati (pp. 10-11).
- Nessuna parola su spazio, timbro o audio: tutto avviene sulle altezze e sui ritmi in notazione (p. 8).
- La sede non è dichiarata nel PDF.
- Le fonti sulla creatività e sull'autorialità (Alty 1995, Jacob 1996) sono riassunte in poche righe (p. 5).

## Bibliografia utile da inseguire
- Wooller, R., Brown, A. R., Miranda, E., Diederich, J., Berry, R. 2005, "A framework for comparison of process in algorithmic music systems", Generative Arts Practice, Sydney (p. 11).
- Jacob, B. L. 1996, "Algorithmic composition as a model of creativity", *Organised Sound* 1(3): 157-165 (p. 12).
- Duignan, M. 2010, "Computer mediated music production: A study of abstraction and activity", *Computer Music Journal* 34(4): 22-33 (p. 12).
- Alty, J. 1995, "Navigating through compositional space: The creativity corridor", *Leonardo* 28(3): 215-219 (p. 12).
- Nash, C. 2011, *Supporting Virtuosity and Flow in Computer Music*, tesi di dottorato, Cambridge (p. 13).
- Myhill, J. 1979, "Controlled indeterminacy a first step towards a semi-stochastic music language", *Computer Music Journal* 3(3): 12-14 (p. 12).
- Brown, D., Nash, C., Mitchell, T. 2017, "A user experience review of music interaction evaluations", NIME (p. 12).

## Note dell'agente (1 gen 2027)
Letto per intero. Citazioni cercate con una ricerca esatta sul testo estratto pagina per pagina; nel PDF "different" è scritto con la legatura "ff", normalizzata. Le frasi di Jacob, Duignan e Nash sono riportate da Hunt: vanno citate come tali. I nessi con L1-L3, R1-R3, registro delle decisioni e versioni regola/mano/caso sono mia lettura.
