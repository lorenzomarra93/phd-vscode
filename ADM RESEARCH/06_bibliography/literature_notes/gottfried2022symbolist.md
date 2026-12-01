---
title: "Symbolist Re-imagined: Bidirectional Graphic-Semantic Mapping for Media Notation Authoring and Performance"
authors: "Gottfried, Rama"
year: 2022
source: "Probabilmente Proceedings of TENOR 2022 (anno e sede da verificare); HfMT Hamburg"
zotero: gottfriedSYMBOLISTREIMAGINEDBIDIRECTIONAL
status: letto
tags: [notazione, Symbolist, OSC, Drawsocket, SSMN, ICST, Gottfried, rappresentazione-simbolica]
---

# Gottfried 2022, Symbolist Re-imagined

*Letto il 3 ottobre 2026.*

## Tesi
Symbolist è un ambiente di notazione "senza opinioni": ogni simbolo ha una rappresentazione semantica (cosa significa, primaria) e una grafica (come appare), legate da una mappatura bidirezionale definita dall'utente.

## Punti
- **Storia:** Illustrator + Scriptographer (2011); nel 2013, componendo per un impianto spaziale ad alta risoluzione, nessun modo di scrivere i movimenti collegato alla notazione strumentale (prova Blender, ripiega sulle automazioni Ableton, che separano x, y, z); SVG → OSC (TENOR 2015); Symbolist JUCE con Jean Bresson (IRCAM-ZKM, 2018); Drawsocket con Hajdu (2019); riprogettazione in Electron/node.js (questa).
- **Dati semantici primari, grafica come vista.** Mappatura dati → grafica (per dati generativi o di composizione assistita), grafica → dati (interfaccia), dati → esecuzione (lookup via OSC verso Max, Pd, SuperCollider).
- **Contenitori come contesto** (come la chiave musicale): il contenitore dà significato ai simboli contenuti; palette di simboli per contesto.
- **Definizioni in JavaScript:** ui-definitions (interazione, mappatura bidirezionale, "view parameters" come stadio intermedio minimo) e io-definitions (OSC, lookup, database della partitura). Metodi personalizzati richiamabili via OSC (es. trasporre uno strumento).
- **Ingresso OSC:** messaggio "data" crea simboli da processi esterni.
- Gira in Electron o dentro Max (node.script).
- **Futuro:** grafica e traiettorie 3D, collegamento con l'**SSMN dell'ICST**, esportazione verso DAW e Antescofo; definizioni dei simboli via interfaccia grafica.
- **Limiti:** in sviluppo; definizioni in codice; riproduzione nel tempo poco precisa (JavaScript).

## Per la ricerca
- La scena generata dalle regole (dati semantici) può diventare notazione automaticamente via OSC: risposta concreta alla domanda di Gottfried sulla rappresentazione simbolica della relazione suono–spazio.
- Mappatura bidirezionale = rifinitura su simboli invece che su curve della DAW; versione generata e rifinita restano dati confrontabili (da provare).
- Contenitori = modi macro come contesto delle regole.
- Stessa filosofia del modello di scena: semantica primaria, uscite come viste; view parameters ≈ profili d'uscita.
- Il collegamento con SSMN e le traiettorie sono già nei suoi piani: il progetto porta un caso d'uso.
- Proposta per Rama: libreria di definizioni Symbolist per la scena spaziale (oggetti, larghezza, contenitori-modo, ingresso dal motore di regole). Chiedere lo stato attuale del software.
