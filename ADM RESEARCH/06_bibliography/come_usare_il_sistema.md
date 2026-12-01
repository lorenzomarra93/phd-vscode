# Come usare il sistema bibliografico

Guida pratica al flusso Zotero ⇄ VS Code ⇄ note `.md`. Punto d'ingresso: [INDEX.md](INDEX.md).

## I due strumenti, divisi
- **Zotero** (app separata) = archivio: PDF, metadati, collezioni (= i filoni), tag. Esporta `library.bib`.
- **VS Code** = scrittura: cito con `@citekey`, scrivo le note `.md`, collego con `[[link]]`.

Il ponte tra i due è **un solo file**: `library.bib`, che Zotero riscrive da solo a ogni aggiunta.

## Estensioni VS Code da installare
- **Foam** — `[[wikilink]]`, backlink, graph view (Markdown Notes).
- **Pandoc Citer** (o *Citation Picker for Zotero*) — autocompletamento `@citekey` dal `.bib`.
- **Markdown All in One** — comodità di editing.

## Flusso quando trovo un paper nuovo
1. **Zotero**: salvo il PDF col connettore browser → lo metto nella collezione del filone → aggiungo tag dal [tag_glossary.md](tag_glossary.md).
2. Better BibTeX aggiorna `library.bib` con una citekey (es. `cognome2026`).
3. **VS Code**: copio [_TEMPLATE_literature_note.md](_TEMPLATE_literature_note.md) in `literature_notes/cognome2026.md` e la compilo.
4. Aggiungo la riga nella tabella di [INDEX.md](INDEX.md) e i `[[link]]` nel MOC giusto.

## Quando scrivo (paper o tesi)
- Cito con `@cognome2026` nel testo `.md`.
- Per "cosa ho su un tema": chiedo a Claude Code, oppure cerco il tag nella cartella.

## Convenzioni
- **citekey** = `cognomedelprimoautore` + anno, minuscolo (es. `bourbon2023`). Deve combaciare con Better BibTeX.
- **nome file nota** = la citekey (`bourbon2023.md`).
- **tag** = solo quelli in [tag_glossary.md](tag_glossary.md).
- **filone** = campo `strand` nel frontmatter.

## Cosa posso chiedere a Claude Code
- "Quali paper ho taggato `ADM` senza nota di lettura?"
- "Trovami la citekey giusta per il paper di Huddersfield."
- "Quali fonti sostengono il gap narrative-vs-element?"
- "Riassumi cosa ho nel filone percettivo e dove ci sono buchi."
