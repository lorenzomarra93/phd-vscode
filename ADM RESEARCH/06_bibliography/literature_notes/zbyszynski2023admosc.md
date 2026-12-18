---
title: "ADM-OSC: an industry initiative for communicating object-based audio data"
authors: "Zbyszyński, M.; Le Nost, G.; Déjardin, H.; Marston, D."
year: 2023
venue: "Immersive and 3D Audio: from Architecture to Automotive (I3DA 2023), Bologna; IEEE (sul preprint: 979-8-3503-1104-4/23/ ©2023 IEEE)"
citekey: zbyszynski_admosc
strand: [standard]
tags: [ADM, object-based, spatialization-tools, renderer-agnostic]
status: letto
pdf: "Preprint caricato dall'autore su ResearchGate (publication/373490883, 9 ott 2023), già nel repository: `ADM RESEARCH/08_paper_i3da_2026/bibliography PAPER I3DA/ADM_OSC_I3DA_Final.pdf`. 7 pp. di PDF: p. 1 copertina ResearchGate, l'articolo occupa le pp. 2–7 senza numeri stampati. Qui 'p. N' = pagina N dell'articolo = pagina N+1 del PDF. Letto per intero il 10 dic 2026. Confronto con la specifica pubblica su GitHub (immersive-audio-live/ADM-OSC, ramo main, commit d1bfb9c del 16 ott 2026): `docs/ADM-OSC_spec.md` (Draft v0.5) e `docs/adm-osc-quick-reference.md` (v1.0)."
related: ["[[itu_bs2076]]", "[[jot2021]]", "[[peters2012]]", "[[MOC_standard_tecnici]]"]
---

# Zbyszyński, Le Nost, Déjardin e Marston 2023, ADM-OSC

*Nota dell'agente (10 dic 2026, giro del pomeriggio). Voce `citata` di `tesi.bib` (capp. 2 e 4) senza nota di lettura. Letta per il §4.4: il capitolo dice che le coordinate "seguono ADM-OSC" con $x$ da sinistra ($-1$) a destra ($+1$) e $y$ da dietro ($-1$) a davanti ($+1$) (r. 307), e che il motore invia `/adm/obj/n/xyz` "nello spazio di nomi cartesiano di ADM-OSC (Zbyszyński et al. 2023)" (r. 343). Serviva controllare se il paper dice davvero i versi degli assi, il bordo dello spazio (cubo o sfera) e che cosa fare con i valori fuori scala. La verifica delle citazioni del 4 dic aveva già confermato la tabella dei messaggi (p. 3) e segnalato i messaggi touch; qui si aggiunge il resto e il confronto con la specifica pubblica.*

## In una frase
Gli autori (L-Acoustics, Radio France, BBC) presentano ADM-OSC v0.4, uno spazio di nomi OSC leggero per mandare in tempo reale le posizioni degli oggetti fra editor, console, DAW e renderer, parallelo ai sottoelementi audioBlockFormat dell'ADM.

## Tesi / risultato centrale
- **Che cosa è.** "ADM-OSC proposes a standard for transmitting position data for object-based audio by implementing a namespace in parallel with the Audio Definition Model (ADM), a metadata standard developed in the broadcast industry." (abstract, p. 1). "It is not a complete re-implementation of ADM in OSC, but a subset of position and control messages that can be used on their own or translated into ADM messages for streaming or storage" (p. 1). Solo oggetti: "ADM-OSC implements exclusively object-based [7] metadata." (p. 1).
- **Perché.** Il S-ADM (BS.2125) è "still a relatively complex format" per la produzione dal vivo (p. 1). OSC è già nelle console e nei renderer, ha implementazioni aperte e viaggia separato dall'audio (p. 2).
- **Agnosticismo.** "Positional data is speaker-agnostic, allowing object-based mixes to be highly portable." (p. 2). Gli strumenti "need to follow a standard representation of position, even if diffusion to loudspeakers is realized differently depending on the technology." (p. 2).
- **Casi d'uso.** Radio France, FIP 360: Irène Drésel al Petit Palais (dic. 2022), L-ISA per gli altoparlanti e un renderer binaurale Flux:: per il podcast, guidati dagli stessi dati (pp. 2–3). BBC, Eurovision 2023: L-ISA manda ADM-OSC a un convertitore OSC → S-ADM e poi a un encoder AC-4 (p. 3).
- **La tabella dei messaggi v0.4** (Tabella I, p. 3). Polare: `/adm/obj/k/azim` (−180…180°), `/elev` (−90…90°), `/dist` (norm, 0–1), `/aed`. Cartesiano: `/adm/obj/k/x`, `/y`, `/z` (norm, −1…1), `/xyz`. Sistema di coordinate: `/adm/config/ obj/k/cartesian i` (booleano 0/1). Guadagno: `/adm/obj/k/gain` (lineare 0–1). Nota 1: "-90.0 degrees is on the right, 0.0 is in front." "Messages can be translated directly into sub-elements of an ADM audioBlockFormat tag." (p. 3). Esempio nel testo: "/adm/obj/4/azm 34.5 would specify that object number four should be panned to 34.5 degrees to the left of center" (p. 3; nel testo `azm`, nella tabella `azim`).
- **Implementazioni** (p. 3): fra le altre SPAT Revolution, L-ISA Controller, **Nuendo (Steinberg)**, SpaceMap Go, QLab 5, Space Controller.
- **Il volume di riferimento ADM** (p. 4): "The 3D paradigm chosen by the ADM standard is a normalised (dimensionless) reference volume, defined in Cartesian or spherical coordinates:", con "dimensionless ADM cube: −1 ≤ x ≤ 1; −1 ≤ y ≤ 1; −1 ≤ z ≤ 1" e "dimensionless ADM sphere: 0 ≤ d ≤ 1". "This paradigm is used by studio/broadcast mixing tools such as Dolby Atmos or MPEG-H." (p. 4). Contro i renderer "physics-based" (L-ISA, Spat, Soundscape, motori di gioco), la proposta di due messaggi `dRef` e `dMax` (Tabella III, p. 4).
- **Proposte per la versione successiva** (pp. 3–5): estensione (con il dubbio che "it is not clear whether they are a good candidate for standardized messages", p. 4), messaggi touch, conversione verso S-ADM, configurazione del programma (proposta Dolby), raggruppamento.
- **Touch** (p. 4): implementati da Flux::, Merging e Steinberg, "proposed for the next version of ADM-OSC". "These messages are notable because they do not directly translate to an existing ADM value." Sintassi (Tabella IV): `/adm/obj/k/xyz "touch"`, poi `float float float`, poi `/adm/obj/k/xyz "release"`.
- **Ritmo dei messaggi** (p. 5): "Position messages are typically sent at a high frequency over UDP." "The density of the stream means that packet loss is not a concern; it is assumed that late (or dropped) packets have been superseded and can be ignored."
- **Statuto** (p. 5): "ADM-OSC is currently a set of recommendations; there is no certification body." "existing implementations define the standard".

## Che cosa dice la specifica pubblica (GitHub)
*Fonte: repository immersive-audio-live/ADM-OSC, ramo main, commit d1bfb9c (16 ott 2026). Non è il paper.*
- `docs/ADM-OSC_spec.md` (intestazione "ADM-OSC Draft v0.5"), tabella cartesiana: `/x` "left/right dimension. -1 is left"; `/y` "front/back dimension"; `/z` "top/bottom dimension"; min −1.0, max 1.0, default 0.0, stato "stable v0.4". `/adm/config/obj/n/cartesian`: "If the flag is set to 1, Cartesian coordinates are used. Otherwise spherical coordinates are used." Polare: `/azim` "-90 is on the Right, 0 is in front."; `/dist` 0.0–1.0, default 1.0. Nessun messaggio touch in questo file.
- `docs/adm-osc-quick-reference.md` (intestazione "ADM-OSC Quick Reference (v1.0)"), §4.2: `/x` "Left/right: −1.0 = full left, +1.0 = full right"; `/y` "Back/front: −1.0 = full back, +1.0 = full front"; `/z` "Bottom/top: −1.0 = bottom, +1.0 = top"; `/xyz` "recommended for atomicity". §4.1: `/dist` "1.0 = on reference sphere". §9, ricevitore minimo: "Clamp out-of-range values to valid range (do not error)". §8 dà una conversione polare → cartesiano ($x = -d \sin(\ldots)\sin a$, $y = d \sin(\ldots)\cos a$, $z = d\cos(\ldots)$) con "Reference: ITU-R BS.2127 §6.8". Porte UDP predefinite 4001 (invio) e 4002 (risposte) (§1). Il testo completo della v1.0 è in un paper AES ("Implementation of ADM-OSC v1.0", aes2.org, elibrary id 22722), non letto.

## Il bordo: cubo o sfera, e il punto (0.71, 0.71)
Il paper dice che in coordinate cartesiane lo spazio ADM è un **cubo** con le facce a ±1, e in polari una **sfera** di raggio 1 (p. 4). Secondo questa definizione (0.71, 0.71, 0) sta dentro il cubo: nessuna coordinata arriva a ±1. Il paper non dice altro su quel punto. Un'osservazione sulla quick reference (deduzione mia dalle formule del §8, non scritta nel file): con $d = 1$, $e = 0$, $a = -45°$ le formule danno circa (0.71, 0.71, 0). Quel punto è quindi sulla sfera di riferimento in polare, ma dentro il cubo in cartesiano. Le due descrizioni non coincidono, e quale delle due usi il renderer dipende dal renderer. La norma ([[itu_bs2076]], p. 57) conferma il cubo per il cartesiano.

## Cosa citare (e dove nella mia tesi)
- Tabella I (p. 3): `/adm/obj/k/xyz`, "norm", −1…1, e il flag `/adm/config/ obj/k/cartesian`. → §4.4, r. 343 (già confermata il 4 dic).
- "Positional data is speaker-agnostic, allowing object-based mixes to be highly portable." (p. 2). → §4.1, §2.6: la portabilità come proprietà dichiarata dal protocollo, non provata.
- "dimensionless ADM cube: −1 ≤ x ≤ 1; −1 ≤ y ≤ 1; −1 ≤ z ≤ 1" (p. 4). → §4.4: il dominio delle posizioni del motore, e la ragione del taglio di $x$ e $y$.
- "it is assumed that late (or dropped) packets have been superseded and can be ignored." (p. 5). → §4.4: la posizione ripetuta dieci volte al secondo è coerente con il modello di flusso del protocollo.
- Touch "proposed for the next version of ADM-OSC" (p. 4), Tabella IV. → §4.4, la ripetizione per Nuendo in *touch*: un'alternativa, ma nel 2023 era solo proposta, e nei due file della specifica pubblica letti oggi non c'è.
- "ADM-OSC is currently a set of recommendations; there is no certification body." (p. 5). → §2.6: ADM-OSC è uno standard di fatto, non una norma; la BS.2076 è la norma.

## Metodo riusabile
- **Messaggi impacchettati** (`/xyz`): una posizione per messaggio, tre coordinate insieme. La quick reference la raccomanda "for atomicity" (§4.2). Il motore lo fa già.
- **Il flag `cartesian` in `/adm/config`**, da mandare una volta all'avvio: il paper scrive che i messaggi `/adm/config` sono "low frequency" rispetto a `/adm/obj` (p. 3), e la Draft v0.5 su GitHub che "the message can be handled at a lower priority".
- **Taglio dalla parte del ricevitore.** La quick reference chiede al ricevitore di tagliare i valori fuori scala (§9). Il motore può tagliare prima, per sapere che cosa arriva davvero, e dirlo nel testo.

## Come si collega al mio lavoro
È il protocollo di uscita della pipeline del cap. 4 e del §2.6. Il paper lega ogni messaggio a un sottoelemento di audioBlockFormat (p. 3), quindi alla norma [[itu_bs2076]]. L'idea dei renderer diversi guidati dagli stessi dati (FIP 360, p. 2) è la stessa della "sbozzatura indipendente dall'impianto" del §4.1, e la stessa di [[jot2021]] (stessa conferenza I3DA, citato nel paper come [16] per il volume di riferimento, p. 4). SpatDIF ([[peters2012]]) è il precedente accademico di uno spazio di nomi OSC per la scena. Vedi [[MOC_standard_tecnici]].

## Che cosa conferma, precisa o smentisce del cap. 4
- **§4.4, r. 343, `/adm/obj/n/xyz` nello spazio cartesiano: conferma** (Tabella I, p. 3).
- **§4.4, r. 307, versi degli assi "secondo ADM-OSC": precisa.** Il paper dà solo il verso dell'azimut ("-90.0 degrees is on the right", p. 3; positivo a sinistra, p. 3) e l'intervallo −1…1 di $x$, $y$, $z$, ma non dice in parole quale lato è −1. Lo dicono la specifica su GitHub ("-1 is left" nella Draft v0.5; "−1.0 = full left, +1.0 = full right", "−1.0 = full back, +1.0 = full front" nella quick reference v1.0) e la norma ([[itu_bs2076]], §8, p. 57). Conviene citare la BS.2076 per i versi, e Zbyszyński et al. per i messaggi.
- **§4.4, R1 sul cerchio unitario: precisa.** Il paper definisce il volume cartesiano come cubo (p. 4). Le voci di R1 a 45° stanno dentro il cubo, non sul bordo (vedi sopra e la nota [[itu_bs2076]]).
- **§4.4, taglio di $z$ per Atmos: né conferma né smentisce.** Il paper mette Atmos fra gli strumenti che usano il volume adimensionale ADM (p. 4), ma non dice nulla dell'emisfero inferiore. Il cubo ADM arriva a $z = -1$ (p. 4): il taglio a $[0, 1]$ resta un vincolo del renderer.
- **§4.4, ripetizione della posizione per Nuendo in *touch*: precisa.** I messaggi touch/release esistono solo come proposta del 2023 (p. 4), implementata anche da Steinberg. Nella specifica pubblica di oggi non li ho trovati. La soluzione della tesi (ripetere la posizione) è coerente con il modello di flusso del protocollo (p. 5).
- **§4.1, indipendenza dall'impianto: conferma come intenzione** ("speaker-agnostic", p. 2), non come prova: il paper riconosce che la diffusione "is realized differently depending on the technology" (p. 2) e che l'estensione varia molto fra renderer (p. 4).

## Gap / limiti (spazio che lascio io)
Il paper è una descrizione di protocollo e di casi d'uso: nessuna valutazione d'ascolto, nessun confronto fra renderer. Non dice come convertire polare e cartesiano né che cosa fare con i valori fuori scala (lo fa la quick reference, non il paper). Porta posizioni, non intenzioni: nessun messaggio dice da dove viene una posizione. Le posizioni le genera sempre un fonico, un controller o un editor; una partitura che le genera con regole compositive non c'è. È lo spazio della tesi.

## Bibliografia utile da inseguire
Füg, Marston e Norcross 2016 (AES 141, l'ADM per la NGA) [1]; ITU-R BS.2125 (S-ADM) [3]; Bolt et al. 2021 (EBU, implementazione degli standard NGA) [4]; Wright 2005 (*Organised Sound* 10(3), OSC) [5]; Schmeder, Freed e Wessel 2010 (buone pratiche OSC) [6]; Tsingos 2017 ("Object-based audio", in *Immersive Sound*) [7]; Jot et al. 2021 (già nota: [[jot2021]]) [16]; il paper AES "Implementation of ADM-OSC v1.0" (aes2.org, elibrary id 22722).
