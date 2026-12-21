---
title: "MPEG-H 3D Audio—The New Standard for Coding of Immersive Spatial Audio"
authors: "Herre, J.; Hilpert, J.; Kuntz, A.; Plogsties, J."
year: 2015
venue: "IEEE Journal of Selected Topics in Signal Processing 9(5): 770–779; DOI 10.1109/jstsp.2015.2411578"
citekey: herre2015mpeg
strand: [standard]
tags: [object-based, renderer-agnostic]
status: da-leggere
pdf: "non scaricato. Il PDF segnalato come aperto (ieeexplore.ieee.org/ielx7/4200690/7154386/07056445.pdf) ha risposto 418 (blocco). Abstract letto dai metadati (accademico.py aperto)."
related: ["[[zbyszynski2023admosc]]", "[[schacher2018]]"]
---

# Herre, Hilpert, Kuntz e Plogsties 2015: MPEG-H 3D Audio

*Nota del giro del pomeriggio, 12 dic 2026. Solo abstract (dai metadati OpenAlex, tramite `accademico.py aperto`). Il PDF di IEEE ha risposto con un blocco e non l'ho aggirato. Vale anche per la versione JAES 2014 degli stessi autori, `herre_mpegh` ("MPEG-H audio: the new standard for universal spatial / 3D audio coding", JAES 62(12): 821–830, dati di `tesi.bib`, non controllati): non trovata e non letta.*

*Nota dell'agente (21 dic 2026, pomeriggio, modulo B): nuovo tentativo sul PDF IEEE (https://ieeexplore.ieee.org/ielx7/4200690/7154386/07056445.pdf): 418, blocco non aggirato. Testo ancora non letto; la nota resta `da-leggere`.*

## In una frase
Panoramica dello standard ISO/MPEG-H 3D Audio: un solo formato per trasmettere audio a canali, a oggetti e in Ambisonics di ordine alto, e per riprodurlo su molti impianti (abstract).

## Tesi / risultato centrale
Dall'abstract (senza pagina):
- il formato "is designed to provide universal means for carriage of channel-based, object-based and Higher Order Ambisonics based input";
- "High quality reproduction is provided for many output formats from 22.2 and beyond down to 5.1, stereo and binaural reproduction". Il resto della frase dice che la resa non dipende dal formato di codifica di partenza, e che così si supera l'incompatibilità fra i formati 3D (parafrasi: nella copia dei metadati la punteggiatura è guasta);
- l'articolo presenta il progetto, la tecnologia e "an assessment of the system capabilities and performance".

## Cosa citare (e dove nella mia tesi)
- Per il contesto tecnico dell'audio a oggetti accanto ad ADM: MPEG-H porta insieme canali, oggetti e HOA (abstract). → §2.2, §2.6.
- Per l'idea di una scena che arriva a impianti diversi, dal 22.2 al binaurale (abstract). → §2.6; nel cap. 4 come appoggio generale al §4.9 ("la scena raggiunge qualunque renderer"), ma per un altro formato, non per ADM.

## Dove entra nella tesi
- **Cap. 4.** Il testo del capitolo non cita MPEG-H. In `tesi.bib` `herre_mpegh` ha `capitoli = {4,2}`, ma né il cap. 4 né il paper I3DA (`main.tex`, `paper.tex`) lo citano: la voce sta solo nel `references.bib` del paper. Quindi non c'è una frase del cap. 4 da verificare.
- **§2.2 e §2.6** (motivazione della voce in `tesi.bib`): MPEG-H come standard a oggetti accanto ad ADM e Atmos. La mappa del cap. 2 (Registro, 4 dic sera) mette MPEG-H nella comunità dell'audio a oggetti, che non cita la composizione spaziale.

## Verifica della citazione nel cap. 4
**Non applicabile**: nessuna citazione nel cap. 4 né nel paper. Se si aggiunge al §4.9, l'abstract sostiene solo un'affermazione generale (un formato per molti impianti di uscita); non dice nulla su ADM né sui renderer di ADM-OSC. Suggerimento: usare una sola delle due chiavi (`herre2015mpeg`, che ha DOI) e togliere o unire `herre_mpegh`.

## Metodo riusabile
—

## Come si collega al mio lavoro
MPEG-H è l'altro grande formato di nuova generazione accanto ad ADM. Conferma la premessa del cap. 4: la scena si scrive una volta e la resa spetta al renderer. Vedi anche [[schacher2018]] ("Dolby-Atmos, MPEG-H" come formati di scena modificabili) e [[zbyszynski2023admosc]].

## Gap / limiti (spazio che lascio io)
Uno standard di codifica e trasmissione: non dice come si decide dove stanno gli oggetti. Il cap. 4 lavora proprio lì.

## Bibliografia utile da inseguire
- Herre e Quackenbush 2022, *MPEG-H 3D Audio: Immersive Audio Coding*, Acoustical Science and Technology 43(2), DOI 10.1250/ast.43.143 (aperto su J-STAGE, non letto): possibile sostituto aperto per §2.2 e §2.6.
- Quackenbush e Herre 2021 (`quackenbush2021mpeg`, già in `tesi.bib`, per §7.3).
