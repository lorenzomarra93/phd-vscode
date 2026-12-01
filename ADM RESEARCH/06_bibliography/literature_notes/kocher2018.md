---
title: "The Piano Automaton as an Instrument for Algorithmic Music"
authors: "Kocher, Philippe"
year: 2018
source: "GA2018, XXI Generative Art Conference, pp. 304–313. https://www.generativeart.com/GA2018_papers/GA2018_Philippe%20Kocher.pdf"
status: letto
tags: [Klavierautomat, ICST, Kocher, Ritsch, Ablinger, études, calibrazione, OSC]
---

# Kocher 2018, The Piano Automaton as an Instrument for Algorithmic Music

*Letto il 23 ottobre 2026, pensando all'EP e al paper sul Klavierautomat.*

## Punti
- Strumento di Winfried Ritsch (versione *Rhea*), nato per le *Quadraturen* di Ablinger (fonorealismo: analisi in frequenza di una registrazione, quantizzata in note). 88 solenoidi su telaio con due morsetti, tre schede a microcontrollore; si monta su qualsiasi pianoforte. ICST ne compra uno dei dodici nel 2018.
- **Controllo:** software di Kocher in C++/JUCE (l'originale di Ritsch era in Pure Data). Riceve note on/off via **OSC** (esempio Max: `/note 55 0.5` su UDP porta 7000, velocità 0–1) e **legge file MIDI**. Mappa le note sui solenoidi e scala la velocità.
- **Dinamica poco affidabile:** la relazione velocità → intensità è irregolare da tasto a tasto e dipende anche da durata della nota, altezza a cui il tasto resta abbassato e posizione del telaio. La taratura è un compromesso, salvata in un file di testo. Conseguenza per Lorenzo: la distanza di ripresa è un parametro dinamico più affidabile della velocità.
- **Sei *Etüden*** (1,5–2 min, un'idea ciascuna, nate da prove tecniche): #1 *Moiré* (14 tempi sovrapposti, IOI 198–211 ms, Mi e Fa in tutte le ottave), #2 *Scales* (scale discendenti 20–200 note/s, pattern di 10 intervalli su 4 gruppi di 22 tasti), #3 *Shadow Harmony* (accordo forte maschera l'attacco di uno piano), #4 *Glissandi* (200 note/s fra confini mobili), #5 *Stairs* (Shepard sul pianoforte, velocità a campana sulle ottave), #6 *Repetitions* (120 ripetizioni per nota con crescendo, masse).
- **Prospettive 2018:** pezzi più lunghi con una narrazione, musica da camera con esecutori, sensori; firmware per dinamiche più fini e per **abbassare e tenere i tasti senza suono**; molle da rifare; **automa dei pedali** (costruito poi nel 2024, secondo Giannoutakis & Kocher 2026).
- L'aspetto visivo della macchina conta: circuiti e solenoidi a vista contro l'aura del pianoforte.

## Per il lavoro di Lorenzo
- La domanda MIDI/OSC della mail a Kocher trova risposta qui: funzionano tutti e due.
- Da chiedere: tasti tenuti senza suono (risonanza per simpatia), automa dei pedali, velocità massima di ripetizione sullo stesso tasto.
- Le *Etüden* sono il modello di formato (un'idea per pezzo). Nessuna usa lo spazio o la distanza di ripresa.
- Vedi [[giannoutakis2026]].
