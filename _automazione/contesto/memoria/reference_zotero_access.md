---
name: reference-zotero-access
description: Come leggere le sottolineature e le note di Lorenzo in Zotero (database locale ~/Zotero/zotero.sqlite, copia e sola lettura); cosa c'era il 20 ott 2026
metadata:
  type: reference
---

Zotero locale: `~/Zotero/zotero.sqlite` (più `storage/` per i PDF, Better BibTeX installato). Le annotazioni del lettore PDF stanno nella tabella `itemAnnotations` (type 1 = evidenziazione, 2 = nota, 3 = immagine, 4 = disegno, 5 = sottolineatura, 6 = testo; campi text, comment, color, pageLabel, sortIndex); il documento si risale con `itemAttachments.parentItemID` e il titolo da `itemData`/`fields`/`itemDataValues`.

**How to apply:** copiare sempre il file nello scratchpad prima di leggerlo (Zotero lo tiene aperto) e non scrivere mai nel database: per aggiungere note servirebbe l'API di Zotero. Colori usati: giallo #ffd400, rosso #ff6666, blu #2ea8e5 (significato da chiedere a Lorenzo).

20 ott 2026: 8 evidenziazioni in 2 documenti. Carpentier et al. 2016 (p. 30): la tecnica separa suono e forma spaziale; le DAW rappresentano il movimento come traiettoria di una sorgente per parametri separati (passaggio già alla base del gap, cfr. [[project-icst-space-sound-paper]]). Catena & Frisk 2024 (pp. 1–2): lo spazio di un suono è legato al suo significato; manca una teoria della spazializzazione e mezzi semplici per controllarla (Malham e Myatt).

20 ott (sera): libreria = 17 riferimenti (+1 doppione), una sola collezione "PhD". Classificati per timbro–spazio–forma in ICST Zurich/letture_essenziali.md §D, con i metadati da correggere (Einbond e Schwarz come "McTaggart", Ricard e Herrera come "Dukes", James 2014 come "Stuart"). Il testo dei PDF si legge anche da storage/<chiave>/.zotero-ft-cache (utile perché pdftoppm e pymupdf mancano). Normandeau 2009 ora ha 5 evidenziazioni (McLuhan, spazio interno ed esterno di Chion, spazio invariabile come nel cinema).

## Dettaglio spostato dall'indice MEMORY.md (11 nov 2026)
database locale ~/Zotero/zotero.sqlite in copia, tabella itemAnnotations; 20 ott: evidenziazioni su Carpentier 2016 e Catena & Frisk 2024
