---
title: "A Speaker Agnostic Approach to Spatialisation in Electroacoustic Music"
authors: "Catena, Stefano; Frisk, Henrik"
year: 2024
venue: "Proc. 21st Sound and Music Computing Conference (SMC 2024), Porto, paper id145 — verificato 2 nov 2026; open-access CC-BY"
citekey: catena2024
strand: [compositivo, percettivo, standard]
tags: [renderer-agnostic, rules-as-composition, diffusion, spatialization-tools]
status: letto
pdf: "06.1_musicological_sources/A Speaker Agnostic Approach to Spatialisation in Electroacoustic Music..pdf"
related: ["[[MOC_filone_compositivo]]", "[[MOC_percettivo]]", "[[skov2026]]", "[[barry2026]]"]
---

# A Speaker Agnostic Approach to Spatialisation

> Paper teoricamente vicinissimo alla mia tesi: collega renderer-agnostic + composizione + approccio algoritmico/regole.

## In una frase
Propone lo "speaker agnosticism": comporre lo spazio in modo indipendente dal layout fisico, trattando la sala come strumento e usando Ambisonics + algoritmi per "tradurre" i pezzi tra sistemi diversi.

## Tesi / risultato centrale
Distingue due modi di pensare lo spazio compositivo: **Euclidean/absolutist** (coordinate geometriche precise, spesso musicalmente inefficaci perché non localizzabili) vs **organic/relativist** (categorie percettive: *movements / placements / occupancy*). L'agnosticismo sposta il focus dalla tecnologia all'esperienza d'ascolto.

## Cosa citare (e dove nella mia tesi)
- *"compose the space"* vs *"compose for the space"* → difesa CRE: progettare il processo (regole/algoritmo) è comporre. Aggancio a [[research_framework]].
- *"space is composed into the sound"* / pratica integrata (timbro, spazio, ritmo nello stesso processo) → modello a tre livelli [[research_framework_three_levels]].
- Critica all'approccio Euclideo (coordinate non percepibili, Lissajous di *Turenas* "musically ineffective") → sostiene il mio caveat percettivo: posizione dichiarata ≠ percepita. → [[MOC_percettivo]].
- Definizione di **spatialisation** come *"conscious compositional act of moving or placing sounds... with an intended musical aim"* → definizione operativa citabile.
- Esempio SuperCollider con HOA encoder senza decoder → l'analogia regola/algoritmo come atto compositivo.

## Metodo riusabile
Approccio algoritmico: generare molte "take" spazializzate e poi *comporre per ascolto critico*. Tre macro-categorie di spatiomorfologie (movements/placements/occupancy) come vocabolario analitico applicabile anche all'analisi ADM.

## Come si collega al mio lavoro
È il ponte esplicito tra renderer-agnostic (Ambisonics/Atmos come "traduttori") e composizione a regole. Differenza chiave: loro restano in ambito elettroacustico acusmatico e Ambisonics; io porto l'idea su **musica per film + metadati ADM**.

## Gap / limiti (spazio che lascio io)
Nessun contesto film, nessuna analisi di produzioni reali, niente metadati ADM, framework concettuale ma non sistema formalizzato partitura→spazio. Tutto terreno mio.

## Bibliografia utile da inseguire
Smalley (spectromorphology 1997; space-form 2007); Wishart *On Sonic Art*; Kendall (spatial imagery/cognition 2010); Peters, Marentakis & McAdams (CMJ 2011, current technologies & compositional practices); Schumacher et al. (perceptual recognition of sound trajectories, CMJ 2022); Wilson & Harrison (BEAST 2010); Holbrook (sound objects & spatial morphologies 2019); Catena (CIM 2022).
