---
title: "Multi-Scale Modelling of Segmentation: Effect of Music Training and Experimental Task"
authors: "Hartmann, Martín; Lartillot, Olivier; Toiviainen, Petri"
year: 2016
venue: "Music Perception 34(2), pp. 192-217"
citekey: hartmann2016multi
strand: [percettivo, analitico]
tags: [perceptual-eval]
status: letto
pdf: "https://jyx.jyu.fi/bitstreams/6d70ae7f-4113-4b8b-b0e2-e433001e9120/download (JYX, archivio dell'Università di Jyväskylä, versione pubblicata con il permesso dell'editore; trovato con accademico.py aperto e scaricato il 25 dic 2026). Letto per intero il 25 dic 2026, bibliografia e appendice escluse. Il PDF ha una copertina in più: le pagine citate sotto sono quelle stampate della rivista (PDF p. 2 = p. 192). Il titolo completo ha il sottotitolo, che in tesi.bib manca."
related: ["[[hartmann2017musical]]", "[[phillips2020what]]", "[[rebrina2026reflected]]", "[[olsen2016]]", "[[mcdonald2026abstraction]]", "[[MOC_percettivo]]"]
---

# Hartmann, Lartillot e Toiviainen 2016, come si costruisce una curva dei confini

*Nota dell'agente (25 dic 2026, modulo B, capitolo del giorno: 7). Serve soprattutto al §7.1: dà il metodo per trasformare i tasti premuti dagli ascoltatori in una curva dei confini da mettere accanto ai cambi dei metadati ADM.*

## In una frase
Gli autori raccolgono i confini segnati da 18 musicisti e 18 non musicisti su nove brani, in tempo reale e poi in annotazione con riascolto, e li trasformano in curve di densità a 16 scale di tempo.

## Tesi / risultato centrale
La formazione musicale non cambia quasi nulla: "In line with other studies, no musicianship effects were found" (p. 192). Il compito invece conta. In annotazione i musicisti segnano quasi il doppio dei confini (media 11,33 contro 5,81, p. 201). In tempo reale i confini arrivano in ritardo: "it took participants an average of 1.05 s in the real-time task to recognize perceived boundaries and respond to these by pressing a key on the computer" (p. 210). Il ritardo dipende dal battito del brano: la retta di regressione è lag = 0,72 × durata del battito + 0,66 s (p. 204 e p. 210). Le scale migliori per unire le risposte stanno fra uno e due secondi: "time scales between one and two seconds were optimal for combining boundary indications" (p. 192). Quando il pulsare è poco chiaro o gli eventi sono radi, la scala ottimale cresce (pp. 207, 211). Infine la forza dichiarata di un confine non predice quante persone lo segnano: "boundaries perceived as strong were not more likely to be indicated by participants" (p. 202).

## Cosa citare (e dove nella mia tesi)
- Il ritardo di circa un secondo nel compito in tempo reale (p. 210), stimato con una correlazione incrociata e stabile fra i brani (da 0,9 a 1,3 s, p. 204) → §7.1: prima di confrontare i confini percepiti con i cambi dei metadati ADM bisogna spostare indietro le risposte. Senza allineamento la correlazione fra i due compiti scende da r = .81 a r = .58 (p. 206).
- "time scales between one and two seconds were optimal for combining boundary indications" (p. 192) → §7.1: una finestra di tolleranza ragionevole per dire che un cambio di spazio "cade su" un confine. Si può dichiarare prima della misura.
- "These rather low optimal time scales suggest that both participant groups focused on chord, dynamics, pulse, and other relatively frequent changes rather than key or melodic boundaries." (p. 211) → §7.1: chi segna i confini in tempo reale sente i cambi di superficie. Un cambio di disposizione nello spazio è di quel tipo, quindi può competere con loro.
- "real-world polyphonic music is not optimally suitable for rule-based approaches" (p. 205) → §7.1 e §7.5: un argomento per misurare i confini con ascoltatori, non con le regole della GTTM, quando il repertorio è audio e non partitura.
- La scala di tempo ottimale cambia con il brano: più grande se il pulsare è debole o gli eventi sono pochi (pp. 207, 211) → §7.2: nei film e nelle opere con musica lenta la finestra di tolleranza va allargata, e va detto.

## Metodo riusabile
Il metodo intero si trasporta al §7.1. (1) Raccogliere i confini in tempo reale, con l'istruzione "Your task is to mark instants of significant musical change" (p. 198). (2) Stimare la densità con un nucleo gaussiano a più scale, da 0,5 a 10 s su scala logaritmica (p. 200). (3) Scegliere la scala con la massima verosimiglianza, lasciando fuori un soggetto alla volta (p. 203). (4) Allineare le risposte in tempo reale con quelle annotate. (5) Usare un test di Monte Carlo per sapere se l'accordo supera il caso (p. 203). La stessa curva di densità, calcolata sui cambi dei metadati ADM, può essere correlata con la curva degli ascoltatori a ogni scala di tempo.

## Come si collega al mio lavoro
È lo studio di metodo dietro [[hartmann2017musical]], che usa gli stessi brani per le curve di novità. Insieme a [[phillips2020what]] e a [[rebrina2026reflected]] forma la base del §7.1: chi misura i confini percepiti e come. Il risultato sulla formazione musicale semplifica il disegno: per i confini di riferimento non servono solo esperti. Il ritardo dipendente dal battito vale anche per le marcature che io stesso farei ascoltando: va corretto anche lì.

## Gap / limiti (spazio che lascio io)
L'ascolto avviene in cuffia (pp. 197, 199). Lo spazio non varia mai e non è fra i fattori studiati: i fattori elencati sono armonia, tempo, dinamica e strumentazione (pp. 197-198). Il repertorio è tonale o vicino al tonale, senza voce. Il compito di annotazione mostra la forma d'onda, che può spingere a segnare i cambi di intensità (p. 199). Gli autori stessi temono che l'istruzione sulla forza dei confini abbia cambiato il modo di segnare (p. 208). La tesi fa ciò che qui manca: chiede se un cambio di disposizione nello spazio, scritto nei metadati, coincide con i confini che gli ascoltatori sentono.

## Bibliografia utile da inseguire
Bruderer 2008 (tesi, densità a 1,25 s e forza dei confini); Clarke e Krumhansl 1990 (segmentazione con riascolto); Deliège 1987 e Deliège et al. 1996; Burunat et al. 2014 (scala di 1 s, studio cerebrale); Kaiser e Peeters 2013 e Mauch et al. 2015 (modelli a più scale); Peebles 2011 (chiusura e teoria della segmentazione degli eventi).
