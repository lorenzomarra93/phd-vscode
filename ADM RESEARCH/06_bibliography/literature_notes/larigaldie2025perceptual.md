---
title: "Perceptual clustering in auditory streaming"
authors: "Larigaldie, Nathanael; Yates, Tim; Beierholm, Ulrik R."
year: 2025
venue: "PLoS Computational Biology 21(7), e1013189 (25 pp.), doi:10.1371/journal.pcbi.1013189"
citekey: larigaldie2025perceptual
strand: [percettivo]
tags: [perceptual-eval]
status: letta
pdf: "https://journals.plos.org/ploscompbiol/article/file?id=10.1371/journal.pcbi.1013189&type=printable (PDF dell'editore, accesso aperto CC BY, 25 pagine; scaricato il 30 dic 2026). Letta per intero il 30 dic 2026, metodi compresi; bibliografia non riportata nel testo estratto oltre i numeri. Il file S1 Text (figure supplementari, recupero dei parametri) non l'ho letto. Pagine: quelle del PDF (1/25 ... 25/25). Dati e codice: https://osf.io/ys94d/ (p. 2)."
related: ["[[bizley2009interdependent]]", "[[bey2002schema]]", "[[higgins2026spatially]]", "[[sollini2022role]]", "[[MOC_percettivo]]"]
---

# Larigaldie, Yates e Beierholm 2025, dividere in flussi come raggruppare: un modello bayesiano senza numero fisso di sorgenti

*Nota dell'agente (30 dic 2026). Voce `da-leggere` del cap. 5, entrata con la mappa del 29 dic (filone 3). Attenzione: solo toni puri, ascolto in cuffia. Il modello usa solo frequenza e tempo; timbro e spazio non ci sono. Gli autori nominano lo spazio solo come lavoro futuro (p. 18).*

## Riferimento completo
Larigaldie, N., Yates, T. e Beierholm, U. R. (2025). Perceptual clustering in auditory streaming. *PLoS Computational Biology*, 21(7), e1013189. https://doi.org/10.1371/journal.pcbi.1013189. Durham University, Aarhus University, University of Birmingham (p. 1). Ricevuto il 16 settembre 2024, accettato il 3 giugno 2025, pubblicato l'11 luglio 2025 (p. 1). Prima versione su bioRxiv nel 2021 (doi:10.1101/2021.05.27.446050, da `aperto`).

**Discrepanze con i metadati.** Titolo, anno, rivista, volume, numero e DOI coincidono. Tre cose piccole in `tesi.bib`: (1) `pages = {e1013189--e1013189}` è un intervallo finto; basta `e1013189` (l'articolo ha 25 pagine). (2) Il primo autore è "Nathanaël" in `tesi.bib` e "Nathanael" senza dieresi nel PDF (p. 1); da tenere come nel PDF o da controllare su OpenAlex. (3) Il terzo autore nel PDF è "Ulrik R. Beierholm" (p. 1), in `tesi.bib` senza l'iniziale centrale. Il `perche` ("raggruppamento percettivo nello streaming, modello") è corretto.

## In una frase
La divisione di una sequenza di toni in flussi si spiega come un problema di raggruppamento: un modello bayesiano non parametrico (il "processo del ristorante cinese") assegna ogni tono a una sorgente senza fissare prima quante sorgenti ci sono, e preferisce sempre il minor numero di sorgenti possibile.

## Tesi / risultato centrale
- **Il problema.** Con tre suoni le possibili assegnazioni a sorgenti sono 5; con quattro, cinque e sei suoni diventano 15, 52 e 858 (p. 2). Un'inferenza causale che le elenca tutte non regge. Gli autori la riformulano come raggruppamento: mettere insieme stimoli simili, separare quelli diversi (p. 2).
- **Il modello.** Due ingredienti. (a) La verosimiglianza: una sorgente cambia frequenza solo con il tempo; la probabilità che due toni vengano dalla stessa sorgente cala con il salto di frequenza (in scala logaritmica) e cresce con l'intervallo di tempo (Eq. 1, p. 5). (b) La probabilità a priori: una sorgente che ha già molti toni ne riceve altri più facilmente ("rich-get-richer"), e aprirne una nuova costa (Eq. 2-3, p. 5). Due soli parametri (α per la tendenza a raggruppare, σ per la sensibilità alla frequenza), più uno per la variabilità della risposta (p. 8).
- **Fenomeni riprodotti.** Velocità (Bregman e Campbell 1971) e distanza in frequenza (van Noorden 1975, il "galoppo"), p. 8 e Fig 3; il formarsi della separazione nel tempo ("build-up", Bregman 1978), p. 8 e Fig 4; il contesto che cambia il raggruppamento di toni immutati, pp. 8-9; l'incrocio di due scale che "rimbalzano" (Tougas e Bregman), pp. 9-10.
- **Il principio di economia.** "By default, the model is biased towards the most parsimonious interpretation of events (Occam’s razor), which in this case means creating as few different causes as possible." (p. 8). Per questo, nel caso del contesto, aggiungere toni lontani *impedisce* nuovi flussi: "as the probability of creating a new stream decreases every time one is created" (p. 9).
- **Esperimento 1.** 15 persone, galoppo basso-alto-basso: tono basso a 1000 Hz, alto da 3 a 15 semitoni sopra, pause da 17 a 67 ms, toni di 50 ms (p. 21). Il modello con il prior non parametrico spiega i dati meglio di tre alternative che ammettono solo uno o due flussi, per ogni soggetto (p. 13). Parametri medi: α = 4,68 (cioè probabilità a priori di un solo flusso 0,184) e σ = 107,4 semitoni al secondo (p. 13).
- **Esperimento 2 (la previsione nuova).** 26 persone (24 analizzate): sequenze basso-medio-alto-medio, con i due toni medi a volte invertiti (pp. 13, 21). Se i toni medi formano un terzo flusso da soli, l'inversione non si sente. Risultato: la sensibilità cala quando i toni medi sono lontani da entrambi gli estremi (3-3 contro 9-9, 9-15, 15-15; F(5,115) = 6,659, p < .001), come prevede un modello con più di due flussi (p. 14). Ma i dati sono rumorosi: per 6 soggetti anche il modello migliore è al caso (p. 15).
- **Un effetto "all'indietro".** Quando la percezione passa da un flusso a due, il modello riassegna anche i toni già sentiti: "when a percept changes from, say 111-111 to 121-121, the source allocation of previous sounds is changed." (p. 16).

## Cosa citare (e dove nella mia tesi)
Citazioni copiate dal testo estratto e ricontrollate; pagine del PDF.
- "Moore and Gockel [16] conclude from an extensive review of the literature that any sufficiently salient factor can induce stream segregation." (p. 4) → §5.3: appoggio di seconda mano (rimanda a Moore e Gockel) all'idea che anche una distanza nello spazio o una distanza di timbro possano dividere, se sono abbastanza salienti.
- "the framework allows more complex cues from audition and other modalities to be used as long as their perceptual difference can be quantified." (p. 4) → §5.2 e §5.3: la condizione per estendere il modello al timbro è la stessa che serve allo strumento, cioè una misura di distanza fra suoni. Lo strumento la fornisce (colore in comune, differenze per qualità).
- "It is also possible to add other features in addition to time and frequency, to the existing model, such as spatial discrepancy and saliency, topics we plan to explore in the future." (p. 18) → §5.3 e §5.9: lo spazio è dichiarato lavoro futuro. Un modello che unisce distanza di timbro e distanza nello spazio in una sola verosimiglianza non c'è ancora: è una parte della lacuna.
- "By default, the model is biased towards the most parsimonious interpretation of events (Occam’s razor), which in this case means creating as few different causes as possible." (p. 8) → §5.3 ("uno o molti"): l'ascolto parte da "uno" e serve accumulare prove per arrivare a "molti". Collega con la P1: con attacchi sincroni e altezze in accordo, la scelta più economica è un solo accordo, anche con i suoni lontani nello spazio.
- "there is no concept of momentum in the model" (p. 10) → §5.6: il modello non prevede le traiettorie. Per i percorsi nello spazio degli schizzi serve un'altra fonte (o la si dichiara come limite).

## Metodo riusabile
- **Misura indiretta della separazione.** L'esperimento 2 non chiede "quanti flussi senti?": chiede se due melodie sono uguali, e usa il fatto che l'ordine fra flussi diversi si perde (p. 13). Per il §5.7 è un'alternativa alla domanda diretta, come il compito di [[bey2002schema]].
- **Confronto fra modelli con l'ELBO.** Un modello e tre alternative con prior diversi, confrontati soggetto per soggetto (pp. 12-13). Se un giorno lo strumento produce una previsione ("questi due suoni si separano"), si può confrontare la regola con alternative semplici allo stesso modo.
- **Codice e dati aperti** su OSF (p. 2), in MATLAB: utile come punto di partenza se si vuole provare una verosimiglianza con un termine di timbro e uno di spazio.

## Come si collega al mio lavoro
La regola del §5.3 dice: due suoni simili nel timbro vanno vicini, due suoni diversi lontani (accordo), o il contrario (contraddizione). Larigaldie et al. offrono una cornice in cui questa regola si può pensare come *somma di prove*: ogni differenza (di frequenza, di tempo, e in principio di timbro o di posizione) rende meno probabile che due suoni vengano dalla stessa sorgente. In accordo, timbro e spazio spingono nella stessa direzione; in contraddizione, si contrastano. Questo **conferma** l'impostazione della regola come rapporto di distanze, non di valori. Ma il testo **limita** la regola in tre modi. Primo, il modello non ha né timbro né spazio (pp. 4, 18): la cornice è un'analogia, non un risultato. Secondo, il prior premia il minor numero di sorgenti (p. 8): basta poco per tenere tutto insieme, e serve molto per dividere. È coerente con la P1 v1.1, dove con attacchi sincroni l'accordo si fonde anche con le coppie a 180°. Terzo, il modello lavora su sequenze di toni, uno alla volta; la fusione di suoni simultanei (accordi, attacchi sincroni) è fuori dal suo campo. Per i suoni simultanei restano Bregman 1990 e [[mcadams2022]]. Si lega a [[higgins2026spatially]] e [[sollini2022role]] (il raggruppamento dipende da ciò che è venuto prima) e a [[bizley2009interdependent]] (seguire una sorgente vuol dire seguire una combinazione di qualità).

## Gap / limiti (spazio che lascio io)
- **Solo toni puri, solo frequenza e tempo.** Niente timbro, niente spazio (p. 4, p. 18). Il solo cenno vicino al timbro è un rimando a Cusack e Roberts 2000, citato per la larghezza di banda, fra le estensioni possibili (p. 17). Ascolto in cuffia Sennheiser, nessuna posizione (p. 21).
- **Nessuna attenzione.** Il modello assume che l'attenzione scelga i flussi senza cambiarli (p. 18).
- **Nessuna bistabilità e nessun rumore percettivo.** I toni sono percepiti senza errore (p. 5) e il modello non spiega i passaggi spontanei fra due letture (p. 17).
- **Nessuna simultaneità.** Solo sequenze; la fusione di suoni insieme non è trattata.
- **Esperimento 2 debole.** Rumore alto, 6 soggetti su 24 al caso (p. 15).
- **Niente segno.** Il modello non prevede che si possa usare lo spazio contro il timbro.

## Bibliografia utile da inseguire
Dalla lista dei riferimenti del PDF (pp. 23-25), numeri come nel testo.
- [16] Moore, B. e Gockel, H. 2002, "Factors influencing sequential stream segregation", *Acta Acustica* 88(3): 320-333 (p. 4: "any sufficiently salient factor"). Anche [9] Moore, B. C. J. e Gockel, H. E. 2012, "Properties of auditory stream formation", *Phil. Trans. R. Soc. B* 367(1591): 919-931, doi:10.1098/rstb.2011.0355.
- [44] Cusack, R. e Roberts, B. 2000, "Effects of differences in timbre on sequential grouping", *Perception & Psychophysics* 62(5): 1112-1120 (già nota: [[cusack2000effects]]). Il solo testo sul timbro nella lista. Gli autori lo citano, in modo curioso, per "segregation based on bandwidth" (p. 17), fra le estensioni possibili del modello.
- [32] Elhilali, M. e Shamma, S. A. 2008, "A cocktail party with a cortical twist", *JASA* 124(6): 3751-3771, doi:10.1121/1.3001672 (modello meccanico che tratta anche toni complessi, pp. 10-11). E [33] Krishnan, Elhilali e Shamma 2014, "Segregating complex sound sources through temporal coherence", *PLoS Comput Biol* 10(12): e1003985.
- [37] Barsz, K. 1988, "Auditory pattern perception: the effect of tonal frequency range on the perception of temporal order", *Perception & Psychophysics* 43(3): 293-303 (paradigma dell'esperimento 2).
- [28] Tougas, Y. e Bregman, A. S. 1985, "Crossing of auditory streams", *JEP: HPP* 11(6): 788-798.
- [42] Barniv, D. e Nelken, I. 2015, "Auditory streaming as an online classification process with evidence accumulation", *PLoS One* 10(12): e0144788.
- [29] Nguyen, Q.-A., Rinzel, J. e Curtu, R. 2020, "Buildup and bistability in auditory streaming as an evidence accumulation process with saturation", *PLoS Comput Biol* 16(8): e1008152.
- DOI qui riportati solo dalla lista del PDF: prima di metterli in `tesi.bib` vanno verificati con `aggiungi`.
