---
title: "Representation and Interchange of Sound Spatialization Data for Compositional Applications"
authors: "Bresson, Jean; Schumacher, Marlon"
year: 2011
venue: "International Computer Music Conference (ICMC), 2011, Huddersfield, Regno Unito (secondo la pagina HAL e la copertina HAL del PDF). Senza DOI: la pagina HAL non ne riporta. HAL Id hal-01169015, depositato il 26 giu 2015."
citekey: bresson2011representation   # provvisoria: la voce non è ancora in tesi.bib
strand: [standard, compositivo]
tags: [spatialization-tools, object-based, renderer-agnostic]
status: letto
pdf: "https://hal.science/hal-01169015 (PDF: https://hal.science/hal-01169015v1/file/122_BRESSON_JEAN_PAPER_CR.pdf, licenza 'HAL Authorization'). PDF di 6 pp.: p. 1 è la copertina HAL, l'articolo occupa le pp. 2–6 senza numeri stampati. Qui 'p. N' = pagina N dell'articolo = pagina N+1 del PDF. Letto per intero l'11 dic 2026, testo estratto con pdftotext."
related: ["[[peters2012]]", "[[peters2011current]]", "[[garcia2015]]", "[[carpentier2019steering]]", "[[itu_bs2076]]", "[[mason2016requirements]]", "[[MOC_standard_tecnici]]", "[[MOC_filone_compositivo]]"]
---

# Bresson e Schumacher 2011, scene spaziali come matrici e file SDIF

*Nota dell'agente (11 dic 2026, giro del pomeriggio, modulo B).*

*Sulle pagine: l'articolo non ha numeri di pagina stampati. Conto le pagine dell'articolo da 1 a 5 (PDF pp. 2–6). Le citazioni sono copiate dal testo estratto.*

*Sui tag: `object-based` perché la scena è descritta per sorgenti con i loro parametri, separati dall'impianto; `renderer-agnostic` per la stessa ragione (p. 1). Il testo però non usa le parole "object-based" né parla di ADM.*

## In una frase
Articolo breve (4 pagine di testo più bibliografia) che presenta la nuova libreria OM-Spat di OpenMusic: la scena spaziale è una matrice (sorgenti per parametri), le traiettorie 3D si campionano a una frequenza scelta dal compositore, e i dati finali si salvano in file SDIF, letti poi dallo Spat renderer (offline) o da un player Max che li manda in OSC secondo SpatDIF (tempo reale).

## Tesi / risultato centrale
La rappresentazione dello spazio nella composizione deve soddisfare "at least two complementary constraints": essere abbastanza astratta per il contesto musicale, "close to cognitive and symbolic models", e insieme definire "potentially large amounts of high-resolution control data" per il rendering (p. 1). Serve anche uno scambio di dati "independent from particular authoring or rendering environments" (p. 1). La proposta: non descrivere la scena con specifiche di alto livello (come ASDF o VRML/X3D), ma in modo "denotativo", cioè con i dati di controllo già campionati alla risoluzione finale, che il renderer esegue "without further interpretation or processing" (p. 2). SDIF va bene perché è a matrici, ha frame con etichetta temporale e "is not bound to a fixed sample rate" (p. 2). Nelle conclusioni il formato "seems to be a suitable format" (p. 4); resta aperto il trattamento dei valori costanti rispetto ai parametri che cambiano di continuo (p. 5).

## Cosa citare (e dove nella mia tesi)
- I due vincoli: astratta e vicina ai modelli simbolici, ma anche "potentially large amounts of high-resolution control data, as required for spatial sound rendering" (p. 1). → §2.6: formula breve del problema che anche la mia pipeline affronta (regole simboliche da una parte, metadati ADM campionati dall'altra).
- "the need for generic, standardized representations and interchange solutions, independent from particular authoring or rendering environments, arises from the growing diversity of the musical practices" (p. 1). → §2.6 e §7.3: nel 2011 la comunità della computer music chiede già una descrizione indipendente dall'impianto, prima della diffusione di ADM.
- I parametri delle sorgenti sono "abstracted from the reproduction conditions (e.g. from a given loudspeaker setup)" (p. 1). → §2.6: è la stessa separazione scena/impianto dell'audio a oggetti, nata in un ambiente di composizione.
- Le specifiche di alto livello vengono "compiled" in segnali di controllo precisi (p. 2). → §4.4 e §7.4: anche il mio motore "compila" regole in keyframe ADM. Il file finale contiene il risultato, non la regola.
- La scelta "denotativa": dati "in their final resolution", che il renderer usa "without further interpretation or processing" (p. 2). → §7.4, punto forte del contrasto: un file SDIF di OM-Spat, come un file ADM, archivia la traiettoria eseguita, non la patch o la regola che l'ha generata. Per ricostruire il *perché* serve un documento in più (registro delle decisioni, §5.5).
- La frequenza di campionamento della traiettoria diventa una variabile "compositional" (p. 2) e può cambiare tra i segmenti (p. 2). → §2.6 e §4.4: confronto con i blocchi `audioBlockFormat` di ADM, che hanno durata variabile e `interpolationLength`.
- Tipi SDIF sperimentali: frame "XSRC" per le sorgenti, matrici "XCAR" per le coordinate cartesiane, "XORI" per l'orientamento (p. 3). Gli autori avvertono che i nomi sono esempi e potrebbero cambiare (p. 3, nota 2). → §2.6: il formato è una convenzione di un gruppo, non uno standard.
- Il flusso: matrici in OpenMusic, file SDIF, Spat renderer da riga di comando per file multicanale (p. 4); in tempo reale, Spat-SDIF-Player in Max con MuBu, invio in OSC "following the SpatDIF specification" (p. 4). → §2.6: esempio concreto della catena SDIF più OSC più SpatDIF citata nelle domande.
- Problema aperto: i valori costanti, da mandare una volta sola, "probably require different processing as compared to the continuously evolving parameters" (p. 5). → §2.6: limite noto dei formati a flusso campionato.

## Metodo riusabile
Nessun metodo empirico. È riusabile la distinzione tra descrizione "di alto livello" (specifiche, gerarchie, trasformazioni) e descrizione "denotativa" (dati campionati finali) (p. 2). Nel §7.4 posso usarla come griglia: ADM è denotativo come SDIF; le regole del mio motore e il registro delle decisioni sono il livello alto che nessuno dei due formati conserva.

## Come si collega al mio lavoro
Va letto accanto a [[peters2012]] (SpatDIF) e [[garcia2015]] (stesso gruppo IRCAM, strumenti di scrittura dello spazio). Per il §2.6 mostra che lo scambio di dati di spazializzazione nella computer music è nato dentro gli ambienti di composizione (OpenMusic, Max) con formati della comunità (SDIF, OSC, SpatDIF), separato dal mondo broadcast che ha prodotto ADM ([[itu_bs2076]], [[mason2016requirements]]). I due mondi condividono l'idea della scena separata dall'impianto ma non si citano. Per il §7.4 il contrasto con ADM è utile in due sensi. Primo: SDIF è flessibile (tipi nuovi dichiarati nell'intestazione, p. 2) ma i tipi spaziali sono sperimentali e non standardizzati (p. 3); ADM è standard ITU ma con un vocabolario fisso. Secondo: entrambi salvano il risultato e non la regola, quindi l'archivio delle regole spaziali resta un vuoto in entrambi i casi.

## Gap / limiti (spazio che lascio io)
- Testo breve e descrittivo: nessuna valutazione, nessun caso d'uso in un'opera, nessun confronto misurato tra formati.
- Non dice nulla sull'archiviazione a lungo termine: il tema è lo scambio tra software, non la conservazione.
- La descrizione "denotativa" perde la relazione tra struttura musicale e spazio, che pure gli autori dicono di voler legare al processo compositivo (p. 1, p. 4). Il file salvato non porta con sé la patch.
- Formato legato a strumenti IRCAM (OpenMusic, Spat, MuBu). La compatibilità reale con altri renderer è affermata, non mostrata.
- Del 2011: niente su ADM, Atmos o audio a oggetti nel cinema.

## Bibliografia utile da inseguire
Kendall, Peters e Geier 2008, "Towards an Interchange Format for Spatial Audio Scenes", ICMC Belfast (rif. [9], panel ICMC 2008); Geier e Spors 2008, "ASDF: Audio Scene Description Format", ICMC Belfast (rif. [7]); Peters, Ferguson e McAdams 2007, "Towards a Spatial Sound Description Interchange Format (SpatDIF)", Canadian Acoustics 35(3) (rif. [12]); Schwartz e Wright 2000, estensioni di SDIF, ICMC Berlino (rif. [16]); Nouno e Agon 2002, "Contrôle de la spatialisation comme paramètre musical", JIM Marsiglia (rif. [11]); Schumacher e Bresson 2010, Organised Sound 15(3) (rif. [15], già in `tesi.bib` come `schumacher_bresson_cac`).
