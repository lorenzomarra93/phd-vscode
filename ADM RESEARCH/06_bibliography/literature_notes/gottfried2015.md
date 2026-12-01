---
title: "SVG to OSC Transcoding: Towards a Platform for Notational Praxis and Electronic Performance"
authors: "Gottfried, Rama"
year: 2015
source: "Proceedings of TENOR 2015, pp. 154–161"
zotero: gottfriedSVGOSCTranscoding2015
status: letto
tags: [notazione, SVG, OSC, odot, spazio, Gottfried, ICST, rappresentazione-simbolica]
---

# Gottfried 2015, SVG to OSC Transcoding

*Letto il 3 ottobre 2026.*

## Tesi
Si può comporre con notazione grafica simbolica in un programma di grafica (Illustrator) e renderla eseguibile dal computer: il file SVG, ad albero, è un contenitore di dati di partitura; OSC (odot, CNMAT) fa da strato di interpretazione verso qualsiasi rendering. Il principio: separare la rappresentazione dal rendering.

## Punti
- Le automazioni a punti controllano un parametro alla volta; un simbolo è aggregato e contestuale (lo staccato cambia con la dinamica).
- Nello spazio la frammentazione in tre coordinate "ne oscura la semplicità percettiva"; si tende a curare l'azimut più della distanza.
- I software di notazione presuppongono un'idea di "musica"; quelli algoritmici obbligano a formalizzare in codice; quelli grafici sperimentali impongono la riproduzione.
- Implementazione: `o.svg` (Max) traduce l'albero SVG in bundle OSC; funzioni di interpretazione in odot (es. x → attacco, larghezza → durata); gerarchia pagina → sistema → pentagramma → evento.
- Esempio: pentagramma-cornice per la traiettoria 2D sopra il pentagramma delle altezze, sincronizzata a un gesto strumentale.
- Limiti: ogni significato va programmato; Illustrator lento con molti dati; proposta di un editor dedicato (probabile origine di Symbolist, da verificare).

## Per la ricerca
- Argomento per le regole: si scrivono comportamenti, non coordinate.
- Il bias verso l'azimut ↔ ipotesi che distanza e larghezza reggano meglio il cambio di stanza.
- Stessa architettura a tre strati (rappresentazione → interpretazione → rendering) del modello regole → scena → profili d'uscita.
- Simbolo contestuale ↔ modi macro come contesto delle regole.
- Collaborazione possibile con Gottfried: modi macro disegnati come simboli (SVG/OSC o Symbolist) e interpretati dal motore di regole.
- Modello per notare modi e gesti spaziali nella parte notata dell'étude (linea SSMN).
- Differenza: lui disegna la forma e la interpreta; qui si scrive la relazione e la forma si genera dal materiale.
