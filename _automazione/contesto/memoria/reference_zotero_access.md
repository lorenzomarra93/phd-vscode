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

**1 dic 2026: Zotero collegato a Claude Code.** Installato `zotero-mcp-server[pdf]` 0.17.4 con `uv tool` (eseguibili in ~/.local/bin: zotero-cli, zotero-mcp); config locale in ~/.config/zotero-mcp/config.json (ZOTERO_LOCAL=true); skill `zotero-cli` in ~/.claude/skills/zotero-cli (via CLI scelta perché costa ~98 token contro ~7.750 del server MCP a ogni richiesta). API locale attiva in prefs.js (`extensions.zotero.httpServer.localAPI.enabled`, backup in ~/Backup/zotero_prefs_2026-12-01.js); serve Zotero APERTO (porta 23119). Libreria al 1 dic: 40 voci, 39 con PDF, 39 annotazioni su 4 testi. Trappola: `zotero-cli export --format bibtex` fallisce ('BibTeX' object has no attribute 'blocks'): usare l'API locale `/api/users/0/items/top?format=bibtex&limit=100&start=N`. Ponte verso il cloud: `_automazione/strumenti/zotero_esporta.py`, lanciato da sincronizza.sh se Zotero è aperto, scrive `_automazione/contesto/zotero/libreria.bib` e `annotazioni.md`; l'agente importa le voci in tesi.bib e scrive per prime le note dei testi annotati da Lorenzo.

**2 dic 2026, scrittura:** zotero-cli in scrittura chiede `zotero-mcp authorize-local`. al terzo tentativo Lorenzo ha scelto "Always Allow": chiave salvata in ~/.config/zotero-mcp/config.json, ora zotero-cli scrive direttamente (serve Zotero aperto; si apre con open -a Zotero). Aggiunte in "Zurich - space-timbre" con tag aggregazione-separazione: Fischer 2021 (BVTFVBUM, PDF), Lembke e McAdams 2015 (VKYMQZ3V, PDF), Singh e Bregman 1997 (5XY5NYMF), Hartmann e Johnson 1991 (JC8BSTFD), Sandell 1995 (6BKCI8X9), questi tre senza PDF (a pagamento). Bregman e Woszczyk 2004 non aggiunto (capitolo senza DOI, sito McGill giù).
