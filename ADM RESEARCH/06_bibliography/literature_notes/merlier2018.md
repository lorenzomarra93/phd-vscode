---
title: "Space Notation in Electroacoustic Music: From Gestures to Signs"
authors: "Merlier, Bertrand"
year: 2018
venue: "Proceedings of TENOR'18 (International Conference on Technologies for Music Notation and Representation), Montréal, Concordia University, a cura di S. Bhagwati e J. Bresson, pp. 157–164"
citekey: merlier_space_notation
strand: [notazione, compositivo]
tags: [renderer-agnostic, spatialization-tools, rules-as-composition]
status: letto
pdf: "https://www.tenor-conference.org/proceedings/2018/20_Merlier_tenor18.pdf (accesso aperto, CC BY 3.0). Letto per intero l'8 dic 2026, giro della sera, per la verifica delle citazioni del cap. 4"
related: ["[[cross2023]]", "[[ellberger2016]]"]
---

# Merlier 2018, notare lo spazio con il pentagramma

## In una frase
Merlier propone di scrivere lo spazio con la notazione occidentale: ogni rigo del pentagramma è un altoparlante, ogni nota un "evento spaziale elementare" con intensità e durata, e un plug-in MIDI per Reaper (MidiSpat) lo rende suonabile.

## Tesi / risultato centrale
Gli strumenti di spazializzazione dei DAW rappresentano lo spazio come reti di curve continue, cioè come registrazioni del gesto (mouse, joystick, potenziometro). Queste curve sono "remote from any notation system" (p. 157) e somigliano a un'intavolatura. Per arrivare a "a real space discourse, to write it, to reread it, to understand it" bisogna rinunciare alle curve in favore di una rappresentazione più astratta (p. 158). La sua soluzione è discretizzare: nove principi (p. 159), poi pentagramma, accordi spaziali, trilli spaziali, crescendo come cambio di massa (pp. 160–161). La proposta poggia su "20 years of practice and research" dell'autore (p. 157), non su una prova d'ascolto.

## Cosa citare (e dove nella mia tesi)
- Le curve dei DAW sono "either imaginary trajectories, or hardware dependent technical curves, or gesture movements" (p. 157) → §4.1 (lo spazio arriva tardi, scritto come automazione), §2.1.
- Fra i suggerimenti del 2005: "liberate space from any hardware contingencies" e "replace continuous curves by abstract objects such as 'space event' or 'space phrase'" (p. 158) → §4.1: la stessa premessa di indipendenza dall'impianto della tesi, arrivata da un'altra strada.
- Principio b: la notazione "should be independent from any device (such as mouse, joystick, potentiometer, number and position of loudspeakers in space)" (p. 159). Ma nella pratica "each line (or interline) of a staff corresponds to one loudspeaker" (p. 159), e la nota 10 ammette che la scelta "may well vary depending on hardware". → §4.1, §7.3 (tema D): l'indipendenza dall'impianto è dichiarata ma la scrittura resta legata agli altoparlanti. La tesi la ottiene con coordinate e metadati ADM, non con i righi.
- Principio i: lo stesso suono su più altoparlanti "can be considered and written as a space chord" (p. 159) → §4.7 e cap. 5 ("uno o molti"): un precedente del lessico accordale per lo spazio, ma come massa sonora, non come rapporto fra suoni diversi.
- "space can be considered as a fifth parameter of sound, in the same way as height, duration, intensity and timbre" (p. 163) → §2.1 e §4.1, come esempio della posizione "spazio come parametro".
- Per il musicologo, la notazione dà accesso a "space analysis, structure extraction of compositional thought" (p. 163) → §7.4 (la notazione come archivio delle decisioni spaziali), accanto a Cross 2023 e Lemouton 2020.

## Metodo riusabile
L'"evento spaziale elementare" (intensità e durata su un altoparlante) e la traiettoria come successione di eventi (p. 159) sono una discretizzazione utile per leggere le automazioni della regola come eventi e non come curve, per esempio nel registro della v2.2 del plugin ICST.

## Come si collega al mio lavoro
Merlier condivide due premesse della tesi: lo spazio va scritto come un parametro e la scrittura non deve dipendere dall'impianto. Se ne separa in due punti. Primo, la sua unità è l'altoparlante (intensità per canale), mentre la tesi scrive posizioni e rapporti fra suoni. Secondo, Merlier scrive lo spazio a mano, nota per nota; la tesi lo ricava da regole che leggono il suono. Per il §4.1 la citazione regge meglio così: Merlier mostra che gli strumenti scrivono curve di gesto e propone una notazione; non "ricostruisce decenni di pratica elettroacustica" (verifica delle citazioni dell'8 dic, `salute_della_tesi.md`).

## Gap / limiti (spazio che lascio io)
Nessuna prova d'ascolto: la validazione è la coerenza con i suoi lavori del 1998 e del 2008 (p. 163), e l'affermazione "In no case does this change perception" (p. 163) non è misurata. Il modello è a canali (fino a 16), quindi lega la partitura all'impianto proprio mentre dichiara di non farlo. Non tratta il rapporto fra lo spazio e il contenuto del suono: lo spazio è un parametro indipendente, non letto dal timbro.

## Bibliografia utile da inseguire
- Merlier, "Space perception vocabulary in electroacoustic music composed or spatialised in pentaphony", SMC 2008 (cinque modi di percezione dello spazio, Tabella 1, p. 158).
- Bresson e Schumacher, "Representation and Interchange of Sound Spatialization Data for Compositional Applications" (citato come [4]).
- Merlier, "Reflections on electroacoustic music spatialization in digital audio software" (citato come [1]; gli atti EMS'08).
