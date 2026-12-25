---
title: "Reflected Intuition: Statistical and Musical Implications of a Listening Experiment in Post-Tonal Music"
authors: "Rebrina, Ana; Wozonig, Thomas"
year: 2026
venue: "PAM-IE Zagreb 2024 Conference Proceedings (Psychology and Music, Interdisciplinary Encounters), FF press, Zagabria, sezione Music Perception and Cognition, pp. 25-32"
citekey: rebrina2026reflected
strand: [percettivo, compositivo]
tags: [perceptual-eval, dataset]
status: letto
pdf: "https://openbooks.ffzg.unizg.hr/index.php/FFpress/catalog/download/223/366/16982?inline=1 (FF press Open Books, accesso aperto; trovato con accademico.py aperto e scaricato il 25 dic 2026). Letto per intero il 25 dic 2026, bibliografia esclusa. Le pagine citate sono quelle stampate degli atti (pp. 25-32)."
related: ["[[phillips2020what]]", "[[hartmann2016multi]]", "[[hartmann2017musical]]", "[[mcdonald2026abstraction]]", "[[MOC_percettivo]]"]
---

# Rebrina e Wozonig 2026, i confini che restano sparsi

*Nota dell'agente (25 dic 2026, modulo B, capitolo del giorno: 7). Serve al §7.1: mostra che nelle tessiture a processo gli ascoltatori non trovano un punto comune, anche dopo il riascolto. È proprio il tipo di musica in cui lo spazio cambia di continuo.*

## In una frase
Quaranta ascoltatori segnano gli eventi "importanti" in 23 brani post-tonali, prima in tempo reale e poi con riascolto libero; gli autori confrontano i due passaggi con un'analisi a cluster (DBSCAN).

## Tesi / risultato centrale
Il riascolto di solito rende i cluster più densi e più precisi. Ma non sempre: "in processual and layered textures, areas of scattered annotations without clusters persisted" (p. 25). Gli autori trovano cinque tendenze: cluster che si rafforzano, cluster nuovi, zone di rumore che diventano cluster, zone di rumore che restano tali, cluster che si sciolgono (p. 27). Nel *Lichtbogen* di Saariaho due cluster del primo ascolto scompaiono nel secondo: "This dissolution suggests that, for some textures, the ambiguity of the music in fact increases with repeated listening." (p. 31). Le zone senza cluster non sono vuote: "A high number of scattered markers within a noise area indicates that subjects collectively perceive a particular “region of significance,” even if they do not agree on its precise location." (p. 31).

## Cosa citare (e dove nella mia tesi)
- La distinzione fra eventi puntuali (cambi improvvisi, cesure, interruzioni) ed eventi ambigui (transizioni e trasformazioni, cioè processi) (p. 31) → §7.1: un cambio di metadati ADM è sempre puntuale nel file, ma può far parte di un processo nell'ascolto. Il confronto con i confini va fatto per tipo di evento.
- "A high number of scattered markers within a noise area indicates that subjects collectively perceive a particular “region of significance,” even if they do not agree on its precise location." (p. 31) → §7.1: oltre ai punti, misurare le regioni. Un movimento spaziale lungo può coincidere con una regione di significato e non con un confine.
- Il crescendo di percussioni in *Ge Xu* di Chen Yi: una zona di 73 secondi con 115 marcature sparse (p. 29), che al secondo ascolto forma almeno due cluster intorno all'entrata di timbri nuovi → §7.1 e §4.5: dove entra un timbro nuovo gli ascoltatori si accordano. Un oggetto nuovo che entra nella scena spaziale è un candidato simile.
- I descrittori più scelti su 27.948: aumento di tensione (11,85%), cambio di intensità (6,71%), cambio di timbro (5,97%) (p. 27). Lo spazio non compare fra i primi → §7.1: nella musica post-tonale ascoltata in stereo nessuno nomina lo spazio come motivo del confine. Va chiesto in modo esplicito, se lo si vuole misurare.
- Esperti e non esperti non differiscono molto, ma "the experts’ segmentations aligned more closely with the model analysis" (p. 27) → §7.1, scelta del campione, accanto a [[hartmann2016multi]].

## Metodo riusabile
Il disegno a due passi è utile per il §7.1. Primo passo: marcature in tempo reale con un voto da 1 a 3. Secondo passo: riascolto con la possibilità di spostare, togliere e aggiungere marcature, e una parola che spiega ogni scelta (p. 26). DBSCAN con minPts = 10, cioè il 25% dei soggetti, ed ε variabile fra 0,1 e 2 s secondo la durata del brano (p. 26). Un cluster che resiste a più valori di ε è robusto (nota 6, p. 26). I dati e l'applicazione web sono su Zenodo (doi:10.5281/zenodo.13981069): si possono riusare come confini di riferimento per brani che hanno anche una versione spaziale, se ce ne sono.

## Come si collega al mio lavoro
Completa [[phillips2020what]] (un solo brano per pianoforte, molti ascoltatori) e [[hartmann2016multi]] (brani tonali, densità a più scale) con un repertorio vicino al mio: musica post-tonale ed elettroacustica (Harrison, Vande Gorne, Roads, Barrett). Sostiene un'ipotesi prudente per il §7.1: nelle tessiture a strati non esiste un confine unico contro cui misurare lo spazio. In quei casi la misura deve usare regioni, non istanti. Si lega anche alla *cue abstraction* di Deliège, che [[mcdonald2026abstraction]] discute dal lato della teoria della forma.

## Gap / limiti (spazio che lascio io)
Atti brevi, otto pagine: i dettagli statistici sono rinviati ad altri lavori (Rebrina e Utz 2025, Utz e Wozonig in uscita). Il sistema d'ascolto non è descritto, e lo spazio non è mai un fattore, nemmeno per i brani elettroacustici. Il riascolto mostra la forma d'onda: in Sciarrino le marcature si spostano sui punti più forti delle frasi, cioè sui picchi della forma d'onda (p. 28). La visualizzazione può guidare la scelta. La tesi fa ciò che qui manca: mette accanto ai confini percepiti i cambi di spazio scritti nei metadati, nella stessa musica.

## Bibliografia utile da inseguire
Rebrina e Utz 2025 (risultati completi del progetto *Points of Discontinuity*, pp. 120-122); Wozonig, in uscita (*Objects, processes, and airplanes*, ascolto di Harrison, Vande Gorne, Roads, Barrett); Utz, in uscita (ascolto performativo della nuova musica); Deliège 1989 e Deliège e Mélen 1997 (*cue abstraction*); Addessi e Caterina 2005; Burunat et al. 2024 (reti cerebrali e segmentazione).
