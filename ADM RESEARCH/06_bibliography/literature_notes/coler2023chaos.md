---
title: "Chaos in the Garden. Human-assisted AI Composition in Experimental Spatial Music"
authors: "von Coler, Henrik"
year: 2023
venue: "Array (ICMA), numero \"space\" (intestazione \"array2022\"), pp. 33-45, doi:10.25370/array.v20223483"
citekey: coler2023chaos
strand: [compositivo, notazione]
tags: [rules-as-composition, spatialization-tools]
status: letta
pdf: "https://journals.qucosa.de/array/article/download/3483/3321 (Qucosa, accesso aperto; trovato con `aperto`; scaricato il 24 dic 2026). Letta per intero, bibliografia compresa. Pagine: quelle stampate (pp. 33-45 = pp. 1-13 del PDF). La chat con ChatGPT (pp. 37-41) è in immagine: letta sulle pagine rese in PNG, non sul testo estratto. Alle pp. 39-41 il PDF ha una scritta sovrapposta (\"ICMA awards / By PerMagnus Lindborg and Christopher Haworth\") che copre alcune righe: è un errore di impaginazione."
related: ["[[coler2020user]]", "[[schacher2018]]", "[[schumacher2010spatial]]", "[[yang2023]]", "[[merlier2018]]", "[[dobos_spatialcomp]]"]
---

# von Coler 2023, una partitura di musica spaziale scritta con un chatbot

*Nota dell'agente (24 dic 2026, giro del pomeriggio). Serve al §4.1 (le tre vie: manuale, generativa, per regole), al §4.2 (chi decide in L1, L2, L3) e al §4.8. Breve articolo di rivista, metà del quale è la trascrizione della chat.*

## Riferimento completo
von Coler, H. (2023). Chaos in the Garden. Human-assisted AI Composition in Experimental Spatial Music. *Array*, numero "space", pp. 33-45. https://doi.org/10.25370/array.v20223483.

**Discrepanze.** L'intestazione delle pagine dice "array2022", ma la chat è del 14 aprile 2023 (p. 36) e la prima esecuzione del 22 maggio 2023 (p. 42): `tesi.bib` ha 2023, che è corretto per il contenuto. Nella cronologia finale (p. 41) la durata della Sezione 1 è coperta dalla scritta sovrapposta; per differenza (totale 15 minuti; 3, 5, 2 e 3 minuti per le altre) dovrebbero essere 2 minuti, ma è una mia deduzione.

## In una frase
von Coler chiede a ChatGPT (GPT-3.5) una partitura testuale per cinque strumenti qualsiasi con istruzioni di spazializzazione; dopo nove richieste ne esce *Chaos in the Garden*, eseguita dalla Electronic Orchestra Charlottenburg a Potsdam.

## Tesi / risultato centrale
- **Il contesto.** "In the context of electroacoustic music, spatialization refers to the dynamic distribution of sound in composition or performance." (p. 34). Gli algoritmi di spazializzazione danno "meta-parameters and semi-automated workflows, needed to control the many parameters involved in these processes." (p. 34). Esempi: OM-Spat, OM-Prisma, sciami, Boids (pp. 34-35).
- **Un precedente di regola.** In *Coffee Rings* di Stokowy (versione EOC) le posizioni dei musicisti nascono dall'analisi del segnale: "The detected pitches of the instruments determine the azimuth angle of a virtual sound source on a fixed radius." (p. 36).
- **Il metodo.** L'autore lascia al chatbot il più possibile: "the aesthetic concept was intentionally left to the chatbot as much as possible." (p. 36). Chiede di togliere tonalità, melodia e termini legati agli strumenti; poi chiede: "Can the spatialization be part of the score?" (p. 39, nella chat).
- **Lo spazio prima vago, poi in dodici formule.** La prima versione usa spesso "sounds placed throughout the space" (p. 41). Su richiesta il sistema la raffina in dodici istruzioni per il regista del suono: panning da sinistra a destra e dal davanti al dietro, percorsi circolari, casuali, caotici, vorticosi (pp. 41-42). "It took nine prompts from the human composer to reach the final score." (p. 41).
- **Giudizio dell'autore.** "The instructions listed above correspond to typical methods used in spatial music practice." (p. 42). Gli aggettivi (vorticoso, imprevedibile, dolce, energico, festoso) sono vaghi ma "interpretable and conclusive" (p. 42), e di solito coerenti con il carattere delle sezioni (p. 42).
- **Esecuzione.** Ogni frase delle istruzioni va a uno o più dei quattro musicisti; il regista del suono realizza lo spazio dal vivo con Python, SuperCollider e controller (p. 42).
- **Autorialità.** "However, ideally the machine does not assist the composer but the composer assists the machine in reaching a form that can be used as a score." (p. 43). Conclusione: "Ultimately, Chaos in the Garden is considered a human-assisted AI composition." (p. 43).

## Cosa citare (e dove nella mia tesi)
Citazioni copiate dal testo estratto (pp. 33-36, 41-45) o lette sull'immagine della chat (pp. 37-41); pagine stampate.
- "The instructions listed above correspond to typical methods used in spatial music practice." (p. 42) → §4.1: lasciata a un modello linguistico, la scrittura dello spazio torna ai luoghi comuni (cerchi, percorsi casuali, sinistra e destra). È la via "generativa" del §4.1, ma il risultato è una lista di gesti tipici, non un legame con il materiale.
- "Although attributes such as swirling, unpredictable, gentle, energetic and celebratory are rather vague, they are interpretable and conclusive." (p. 42) → §4.2 e §4.8: lo spazio scritto a parole lascia tutto a L3, cioè all'interprete. Nella tesi L3 è deterministico; qui è un'improvvisazione del regista del suono.
- "The detected pitches of the instruments determine the azimuth angle of a virtual sound source on a fixed radius." (p. 36) → §4.4 (R1): un precedente di altezza mappata su azimut a raggio fisso, ma dal segnale e in tempo reale, non dalla partitura.
- "However, ideally the machine does not assist the composer but the composer assists the machine in reaching a form that can be used as a score." (p. 43) → §4.2: il rovescio del modello a tre livelli. Nella tesi il compositore scrive L1 e il sistema esegue; qui il sistema propone e il compositore filtra.

## Metodo riusabile
Poco di riusabile per la pipeline. Due spunti. (1) La lista delle dodici istruzioni spaziali (pp. 41-42) è un piccolo repertorio di gesti "tipici" della musica spaziale: si può usare come termine di confronto per dire che cosa le regole del §4.4 producono di diverso da un cerchio o da un percorso casuale. (2) La trascrizione integrale della chat come documentazione del processo: un modello di trasparenza per qualunque uso di strumenti generativi nel lavoro pratico.

## Come si collega al mio lavoro
È lo stesso autore di [[coler2020user]], e anche qui lo spazio è affidato a qualcuno che non ha scritto il sistema: là a chi suona, qui al regista del suono. Il caso mostra bene il punto del §4.1 sulle vie generative: il legame fra partitura e spazio non si può ricondurre a una decisione del compositore, e infatti l'autore dice che il sistema "would lose it’s claim on authorship with every step" (p. 43) se le istruzioni diventassero più precise. Le istruzioni sono un'iscrizione verbale, come quelle di Xenakis citate nel §4.1, ma senza autore preciso. La partitura non contiene note: lo spazio non può venire da armonia o dinamica, solo dal carattere delle sezioni. Si aggancia a [[schacher2018]] (spazializzazione algoritmica, citato a p. 34), a [[schumacher2010spatial]] (OM-Prisma), a [[merlier2018]] per la notazione dello spazio e a [[dobos_spatialcomp]] per lo spazio come parametro compositivo.

## Gap / limiti (spazio che lascio io)
- **Nessun ascolto e nessuna analisi del risultato.** Non si dice come suonava la prima, né quale impianto è stato usato.
- **Un solo esperimento**, con un solo modello (GPT-3.5) e una sola chat.
- **Lo spazio non nasce dal materiale.** Le istruzioni seguono il titolo delle sezioni ("The Storm Rages On", ecc.), non le altezze o le dinamiche.
- **Realizzazione non documentata.** Il codice del regista del suono non è descritto: non si sa come "random, chaotic pattern" sia diventato una traiettoria.

## Bibliografia utile da inseguire
- Schacher, J. 2018, "Algorithmic Spatialization", in Dean e McLean (a cura di), *The Oxford Handbook of Algorithmic Music*, Oxford University Press (nota [[schacher2018]]).
- Garcia, J. et al. 2015, "Tools and applications for interactive-algorithmic control of sound spatialization in OpenMusic", inSONIC2015.
- Bown, O. 2021, "Sociocultural and design perspectives on AI-based music production", in *Handbook of Artificial Intelligence for Music*, pp. 1-20.
- Stokowy, R. e von Coler, H. 2018, *Coffee Rings* (versione EOC), pagina del repertorio EOC.
- Kim-Boyle, D. 2006, "Spectral and granular spatialization with boids", ICMC 2006.
- Wilson, S. 2008, "Spatial Swarm Granulation", ICMC 2008, Belfast.
