---
title: "Software tools for object-based audio production using the Audio Definition Model"
authors: "Geier, M.; Carpentier, T.; Noisternig, M.; Warusfel, O."
year: 2017
venue: "International Congress on Spatial Audio (ICSA 2017), Graz, settembre 2017; comunicazione con atti e revisione (HAL hal-01574183). Senza DOI."
citekey: geier2017software
strand: [standard]
tags: [ADM, object-based, spatialization-tools, binaural]
status: letto
pdf: "accesso aperto su HAL, https://hal.science/hal-01574183/document (file geier-2017.pdf, depositato il 4 dic 2023). Letto per intero il 17 dic 2026, bibliografia compresa. Il PDF ha 6 pagine: la prima è la copertina HAL, poi 5 pagine di articolo senza numeri stampati. Uso le pagine dell'articolo contate da 1 a 5 (p. 1 = p. 2 del PDF)."
related: ["[[itu_bs2076]]", "[[zbyszynski2023admosc]]", "[[pulkki1997vbap]]", "[[carpentier2015spat]]", "[[jot2021]]", "[[MOC_standard_tecnici]]"]
---

# Geier et al. 2017, gli ADM Tools dell'IRCAM

*Nota dell'agente (17 dic 2026, pomeriggio). Chiude una delle "Fonti da verificare" del digest di oggi (§3). Serve al §4.4 ("L'uscita"), al §7.4 e all'obiezione 16/12-4. Attenzione: il testo è breve (circa quattro pagine) e descrive un software. Regge un principio generale sul rendering ADM, non regge nessuna delle tre affermazioni sul renderer Dolby contestate dal valutatore.*

## Riferimento completo
Geier, M., Carpentier, T., Noisternig, M., Warusfel, O. (2017). Software tools for object-based audio production using the Audio Definition Model. *International Congress on Spatial Audio (ICSA 2017)*, Graz, Austria, settembre 2017. HAL: hal-01574183. Affiliazione: UMR 9912 STMS IRCAM–CNRS–UPMC (p. 1). Senza DOI.

**Verifica dei metadati (API di HAL e PDF, 17 dic 2026).**
- Autori: quattro, non tre. HAL e il PDF hanno anche Olivier Warusfel. OpenAlex (risultato di `accademico.py cerca`) ne dà tre: Geier, Carpentier, Noisternig. Il digest scrive "et al.": è corretto.
- HAL scrive il primo autore "Geier Matthias" (nome e cognome invertiti). Nell'intestazione dell'articolo è "Matthias Geier" (p. 1). Nel .bib va `Geier, Matthias`.
- Titolo: nel PDF ha in più il sottotitolo tra parentesi "(ITU-R Recommendation BS.2076)" (p. 1). HAL e OpenAlex non lo riportano.
- Sede: HAL dà "International Congress on Spatial Audio", Graz, Austria, data di inizio 7 settembre 2017; tipo "COMM", con atti (`proceedings_s = 1`) e revisione (`peerReviewing_s = 1`). HAL non dà pagine né editore degli atti.
- DOI: nessuno. Non c'è nella pagina HAL (campo `doiId_s` assente) e `accademico.py cerca` dà "DOI —". `accademico.py "c'e"` dà NO: la voce non è in `tesi.bib`.
- Da non confondere con `geier2010object` (Geier, Ahrens, Spors 2010, *Organised Sound*), già in `tesi.bib`.

## In una frase
Gli autori presentano tre programmi gratuiti dell'IRCAM, fatti nel progetto europeo ORPHEUS, per registrare, leggere, controllare e rendere file BWF con metadati ADM, più un plugin (ToscA) che collega la DAW via OSC.

## Tesi / risultato centrale
- **Gli strumenti.** ADM Player con renderer integrato, ADM Recorder con lo stesso renderer per il monitoraggio, ADM ExtractXML per estrarre l'XML e disegnarne la struttura (p. 2). Il Recorder registra fino a 64 canali e salva l'automazione come metadati ADM (p. 3). ToscA registra in DAW le automazioni di posizione e guadagno e le manda al Recorder via OSC (p. 4).
- **Il rendering (tutto quello che il testo dice).**
  - Altoparlanti: VBAP. Layout scelto da una lista di impianti comuni o con posizioni a mano, fino a 64 altoparlanti (p. 2).
  - Cuffia: binaurale con HRTF scelte da molti dataset, altri caricabili in formato SOFA/AES69 (p. 2).
  - Movimento: fra due posizioni successive di un oggetto c'è l'interpolazione lineare (p. 1). Il testo non dice in quali coordinate.
  - Renderer esterno: il Player può spegnere il renderer interno ("bypass") e mandare i metadati via OSC a un altro renderer (p. 3). L'OSC non fa parte della specifica ADM (p. 2).
- **I limiti dichiarati.** Solo una parte della specifica ADM è supportata (p. 1). Il Player non legge più "audio programmes", elementi ADM annidati, audio non PCM (p. 3). Il Recorder non registra più programmi né canali di durata diversa (p. 4). L'HOA è preliminare (p. 4).
- **Che cosa il testo NON dice.** Non nomina mai l'EBU ADM Renderer (EAR), Dolby Atmos o altri renderer di riferimento. Non dice come VBAP tratta un oggetto sotto il piano orizzontale o fuori dal layout. Non parla di distanza (né parametro `distance`, né modello di distanza, né impostazioni binaurali per oggetto). Non confronta layout diversi e non misura nulla: è una presentazione di software, senza prove d'ascolto.

## Cosa citare (e dove nella mia tesi)
- "For rendering on loudspeakers, VBAP [6] is used. The loudspeaker setup can be chosen from a predefined set of common loudspeaker setups or by manually specifying custom loudspeaker positions." (p. 2) → §4.4 ("L'uscita") e §7.4: lo stesso file ADM si rende su impianti diversi scelti al momento dell'ascolto. Il metodo di panning lo sceglie chi fa il renderer, non i metadati.
- "For binaural rendering, Head-Related Transfer Functions (HRTFs) can be selected from a large set of available HRTF datasets." (p. 2) → §4.6 e obiezione 16/12-4: anche la resa in cuffia dipende da una scelta del renderer (le HRTF), non dal file. Regge l'idea che l'ascolto binaurale vada dichiarato. Non dice nulla sul downmix binaurale del renderer Dolby.
- "In its current state, only a subset of the ADM specification [2] is supported, but many common use cases are already covered." (p. 1) → §7.4: due strumenti che "leggono l'ADM" possono non leggere le stesse cose. Utile per dire che la compatibilità ADM è sempre parziale.
- Il renderer interno si può escludere: OSC per controllare "an external renderer (while switching the built-in renderer to “bypass” mode)" (p. 3) → §4.4: i metadati viaggiano separati dalla resa. Va con [[jot2021]] (scena descritta a parte dalla resa) e [[zbyszynski2023admosc]] (ADM-OSC).
- "Linear interpolation between adjacent positions is available." (p. 1) → §4.4 e obiezione 10/12-2 (rampe in linea retta in $x$, $y$, $z$): un precedente che un renderer ADM interpola in modo lineare. Attenzione: il testo non dice se in coordinate polari o cartesiane, quindi non chiude la 10/12-2.

**Per l'obiezione 16/12-4.** Le tre affermazioni contestate (il renderer Dolby non mette oggetti sotto il piano orizzontale; un renderer senza modello di distanza traduce la distanza in panning; l'ascolto passa dal downmix binaurale) restano **senza fonte**. Questo articolo non ne regge nessuna. Regge solo una frase generale, utile nella via A come contorno: "la stessa scena ADM si rende con metodi diversi (VBAP su altoparlanti, HRTF in cuffia) e su layout scelti all'ascolto; il renderer è una scelta separata dai metadati". Per le tre affermazioni servono il manuale del Dolby Atmos Renderer usato e, per la via B, `ebu_ear`.

## Metodo riusabile
—. Utile solo come strumento: l'ADM Player può fare da seconda resa aperta di un file BWF-ADM, e ExtractXML fa da controllo di conformità e da grafico della struttura (p. 3). Il testo non dice se gli strumenti siano ancora scaricabili oggi: gli indirizzi a p. 2 vanno controllati prima di proporlo.

## Come si collega al mio lavoro
- **Cap. 4.** La tesi scrive i metadati ADM e li ascolta con il renderer Dolby. Questo testo mostra un altro anello della stessa catena: un renderer ADM aperto, con un metodo di panning dichiarato (VBAP, [[pulkki1997vbap]]). È un argomento per dire nel §4.4 che la resa non è fissata dal formato ([[itu_bs2076]]).
- **§7.4 (strumenti e archiviazione).** I limiti dichiarati (sottoinsieme della specifica, niente programmi multipli) sono un esempio concreto di quanto sia fragile lo scambio di file ADM fra strumenti.
- **IRCAM.** Carpentier e Noisternig sono gli autori di Spat ([[carpentier2015spat]]): gli ADM Tools e ToscA nascono nello stesso ambiente.

## Gap / limiti (spazio che lascio io)
- Nessuna valutazione percettiva, nessun confronto fra renderer o fra layout. La tesi può dire che cosa cambia nella forma quando cambia la resa; il testo no.
- Del rendering dice tre righe. Niente su distanza, elevazione negativa, divergenza, dimensione degli oggetti, letti contro oggetti.
- Fotografia del 2017 (specifica ADM del 2015, rif. [2]). Il valutatore chiede documentazione del renderer usato oggi: questa fonte è datata per quell'uso.

## Bibliografia utile da inseguire
Silzle et al. 2016, "The EU project ORPHEUS: Object-based broadcasting", Tonmeistertagung (rif. [1]); ITU-R BS.2076 (2015, rif. [2]; in `tesi.bib` c'è `itu_bs2076`); ITU-R BS.2088 (BW64, rif. [4]); Pulkki 1997 (VBAP, rif. [6], nota [[pulkki1997vbap]]); Majdak et al. 2013, SOFA (rif. [7]); Carpentier 2015, "ToscA: An OSC communication plugin for object-oriented spatialization authoring", ICMC 2015, HAL hal-01247588 (rif. [9]).
