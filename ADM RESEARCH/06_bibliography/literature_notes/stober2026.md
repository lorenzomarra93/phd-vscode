---
title: "Generative AI Training and Copyright Law"
authors: "Stober, Sebastian; Dornis, Tim W."
year: 2026
venue: "Transactions of the International Society for Music Information Retrieval (TISMIR) 9(1), pp. 606–624, doi:10.5334/tismir.258"
citekey: stober2026generative
strand: [analitico]
tags: [dataset]
status: letto
pdf: "https://transactions.ismir.net/articles/258/files/6ae31a47850ad.pdf (CC-BY 4.0). Letto per intero l'8 dic 2026"
related: ["[[lemouton2020]]", "[[boutard2020]]"]
---

# Stober e Dornis 2026, addestrare l'IA generativa non è TDM

*Nota dell'agente (8 dic 2026, giro del pomeriggio). Tag: nessun tag del glossario riguarda il diritto d'autore; `dataset` è il meno lontano (il §4 parla di documentare la provenienza dei dati). Forse serve un tag nuovo, da decidere.*

## In una frase
Un informatico (Stober) e un giurista (Dornis) riassumono per la comunità MIR il loro studio del 2024: l'addestramento dei modelli generativi non è estrazione di testo e di dati (TDM), quindi le eccezioni europee non lo coprono; la memorizzazione crea un rischio a parte; serve documentare la provenienza dei dati.

## Tesi / risultato centrale
La direttiva 2019/790 definisce il TDM in modo largo, "any automated analytical technique aimed at analyzing text and data in digital form in order to generate information which includes but is not limited to patterns, trends and correlations" (art. 2(2), p. 608). Gli autori distinguono per scopo, non per tecnica: "The distinction is therefore not between analysis and synthesis as technical operations but between analytical information extraction as a purpose and expressive reproduction as a purpose." (p. 610). L'analisi resta TDM, l'addestramento generativo no. Gli autori dicono chiaro che la loro posizione è contestata: una parte rilevante della dottrina europea e alcuni tribunali tedeschi (il caso LAION ad Amburgo) leggono l'addestramento dentro l'art. 4, e deciderà la Corte di giustizia UE (p. 612). La memorizzazione è un problema separato: una licenza o un'eccezione per copiare i dati non copre una riproduzione che resta nei pesi del modello (p. 613). Il §4 propone una documentazione dei dati a tre livelli (URL e data; identificativi ISRC/ISWC; impronte audio) (p. 618).

## Cosa citare (e dove nella mia tesi)
- La definizione di TDM dell'art. 2(2) e il commento: è "notably broad and technology-neutral" (p. 608). → §2.7: l'analisi dei descrittori del cap. 3 è il caso tipico di "automated analytical technique".
- Art. 3 (ricerca): accesso legittimo "(i.e., without circumventing restrictions)"; le copie "may be retained indefinitely, including for the verification of research results"; niente opt-out contrattuale (p. 609). → §2.7, paragrafo sulle protezioni dei Blu-ray e sulla conservazione delle copie. Attenzione: è la sintesi degli autori, non il testo della direttiva; la norma va citata dalla fonte.
- Distinzione per scopo, citazione sopra (p. 610). → §2.7, frase "l'eccezione copre l'analisi, non l'addestramento".
- L'elenco dei compiti MIR che "clearly are or involve TDM": classificazione, estrazione, separazione delle sorgenti, segmentazione, trascrizione, allineamento, impronte, indicizzazione (p. 610). Anche la separazione delle sorgenti con modelli generativi resta TDM, perché è analisi (nota 25, p. 621). → §2.7 e §3.3: il calcolo dei descrittori e il raggruppamento stanno dalla parte dell'analisi. Il clustering non è nominato nell'elenco: è una deduzione mia, va scritto come tale.
- "Our position taken here is contested" e il rinvio alla CGUE (p. 612). → §2.7: la bozza deve dirlo.
- Riuso dei dataset: un corpus nato per il TDM, riusato per addestrare modelli generativi, può uscire dall'eccezione e chiedere il permesso dei titolari (p. 613, con Morreale et al. 2023). → §2.7 e deposito dei dati (§2.6): i descrittori del cap. 3 vanno depositati con una clausola d'uso.
- Le fonti non web, fra cui "extracted audio from CDs", non hanno metadati che le leghino ai titolari (p. 618). → §3.1/§2.7: per ogni film annotare edizione del disco, traccia, data di estrazione.

## Metodo riusabile
La documentazione a livelli del §4.3 (p. 618), adattata ai film: livello base (titolo, edizione, data di estrazione, traccia audio), livello intermedio (identificativo dell'edizione, per esempio EAN o ISAN se c'è). E la raccomandazione di una dichiarazione etica sulle fonti nei paper (p. 619).

## Come si collega al mio lavoro
Dà la base per la frase del §2.7 "l'eccezione copre l'analisi, non l'addestramento". Il cap. 3 non addestra modelli generativi: calcola descrittori, li raggruppa, li confronta con l'ascolto. È esattamente la parte che gli autori lasciano dentro il TDM (pp. 610–611). Il testo serve anche al §2.6 (deposito dei dati): se i descrittori sono pubblicati, un terzo potrebbe riusarli per addestrare, e gli autori segnalano il rischio per chi crea il dataset (p. 613). Vedi [[MOC_filone_analitico]].

## Gap / limiti (spazio che lascio io)
Parla di musica e testo, non di film né di colonne sonore multicanale. Non tratta le misure tecnologiche di protezione (art. 6 della direttiva 2001/29) oltre al cenno sull'accesso legittimo (p. 609). Non dice nulla sull'Italia (art. 70-ter), salvo citare un contenzioso italiano (p. 617). È una posizione di parte, minoritaria per ammissione degli autori (p. 612). Contiene un'affermazione forte da non riprendere senza controllo: secondo gli autori l'art. 3 coprirebbe perfino contenuti pirata scaricabili liberamente (p. 609).

## Bibliografia utile da inseguire
Dornis e Stober 2024 (lo studio completo, Nomos, accesso aperto); Dornis 2025b ("The training of generative AI is not text and data mining", EIPR); Lucchi 2025 (studio per il Parlamento europeo, *Generative AI and copyright*); Geiger e Iaia 2024 e Quintais 2025 (posizione opposta); Morreale et al. 2023 (ISMIR, raccolta dei dati per l'addestramento musicale).
