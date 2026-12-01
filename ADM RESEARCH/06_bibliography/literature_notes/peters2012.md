---
title: "SpatDIF: Principles, Specification, and Examples (+ SpatDIF specification V0.3, draft 2012)"
authors: "Peters, N.; Lossius, T.; Schacher, J. C."
year: 2012
venue: "SMC 2012 (Copenhagen); specifica V0.3 draft rev. 271, 12 lug 2012"
citekey: peters2012
strand: [standard, compositivo]
tags: [object-based, renderer-agnostic, spatialization-tools, rules-as-composition]
status: letto
pdf: "PDF non ancora in cartella (allegati in chat il 2026-09-27): smc2012-241.pdf, SpatDIF-specs-V0.3.pdf"
related: ["[[MOC_standard_tecnici]]", "[[peters_thesis]]", "[[ellberger2016]]"]
---

# SpatDIF (Peters, Lossius, Schacher 2012)

## In una frase
Una sintassi aperta e leggibile per salvare (XML/YAML/SDIF) e trasmettere (OSC) scene spaziali, pensata perché authoring e rendering avvengano in tempi e luoghi diversi, con strumenti di cui non si conoscono le capacità.

## Tesi / risultato centrale
- **Core + estensioni.** Il core (obbligatorio per ogni renderer): sorgente puntiforme con `type`, `present`, `position` (xyz/aed/openGL), `orientation`; media, interpolazione, loop. Le estensioni sono facoltative e dichiarate nella meta section: distance-cues (attenuazione + assorbimento dell'aria, con formule), sink, direct-to-one, hardware-out, private; in lavorazione width, directivity, reverb, Doppler, Ambisonics, binaural, trajectory-generator.
- **Graceful fail:** il renderer che non conosce un'estensione la ignora o la interpreta con quello che ha; il private extension è sconsigliato perché rompe l'interscambio.
- **Modello a sei strati** (Peters et al. SMC 2009): 6 authoring, 5 scene description, 4 encoding, 3 decoding, 2 hardware abstraction, 1 physical. Il core sta al 5; **lo strato 6 (authoring) nel 2012 è vuoto**: solo "considerati" trajectory generator, geometry transform, gruppi.
- Casi: *Turenas* (Chowning 1972) — dalle gain di 4 canali ricostruiscono la traiettoria, e propongono di salvare la **curva di Lissajous come equazione** invece che come campioni; *Flowspace II* (Schacher, Bisig, Neukom) — stream OSC in tempo reale da una simulazione di sciame al renderer.

## Cosa citare (e dove nella mia tesi)
- *"authoring and rendering of spatial audio might occur at completely separate times and places, and be executed with tools whose capabilities cannot be known in advance"* → premessa renderer-agnostic.
- Meta section per *"higher-level process and compositional information"* → dove salvare le regole accanto alla scena.
- Turenas: scrittura a canali che perde l'intento, recuperabile solo per reverse engineering → stesso argomento di *Gesang* (ICST_Zurich.md).
- *"maintaining precise information about all layers... is important for studying spatial audio performance practice"* → aggancio alla performance practice ICST.

## Metodo riusabile
Architettura modello di scena + profili d'uscita = core + estensioni + graceful fail. Formule distance-cues (App. F) riutilizzabili per lo strato esteso invece di inventarne. Tabelle di conversione coordinate (App. C): attenzione, aed SpatDIF ha azimut crescente in senso orario, l'ADM polare antiorario (verificare su BS.2076).

## Come si collega al mio lavoro
Precedente diretto dell'architettura a due strati ([[MOC_standard_tecnici]]). Il rule layer riempie lo **strato 6** che SpatDIF lascia vuoto: le regole generano lo strato 5 (la scena), L3 del modello a tre livelli. Il trajectory generator di Turenas è "la regola come artefatto" in piccolo: una funzione del tempo; la mia regola è una funzione della musica. L'SSMN ([[ellberger2016]]) cita la compatibilità SpatDIF come further research: continuità ICST (Schacher era ICST).

## Gap / limiti (spazio che lascio io)
Specifica draft (V0.3, 2012), adozione limitata; l'industria è andata sull'ADM (EBU 2014, ITU 2017). Nessuna estensione di authoring definita, nessun legame con partitura o descrittori musicali. Da verificare lo stato attuale (versioni successive, implementazioni).

## Bibliografia utile da inseguire
Peters et al. 2009 SMC (*A stratified approach for sound spatialization*); Bresson & Schumacher 2011 ICMC (interchange di dati di spazializzazione per composizione algoritmica); Wozniewski et al. 2012 (SpatOSC); Geier, Ahrens, Spors 2010 *Organised Sound* (ASDF); Chowning 2011 (*Turenas: the realization of a dream*); Harley 1994 (tesi).
