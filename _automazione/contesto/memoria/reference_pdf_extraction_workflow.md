---
name: reference_pdf_extraction_workflow
description: "Come estrarre testo dai PDF della bibliografia (pymupdf + tesseract OCR), incl. trappola sandbox /tmp"
metadata: 
  node_type: memory
  type: reference
  originSessionId: 56c84bcc-0b78-4820-881a-9210e485fc5f
---

Per leggere i PDF della bibliografia (il tool Read fallisce: manca poppler/pdftoppm):

- **Testo nativo**: `python3` con **pymupdf** (`import fitz`) è installato. Estrazione per pagine: `doc[i].get_text()`. Controllo veloce se un PDF ha testo: `sum(len(p.get_text()) for p in d)` → se ~0 è una **scansione** e serve OCR.
- **OCR (PDF scansionati)**: il binario `tesseract` c'è, ma il modulo Python `pytesseract` NO. Quindi: rendere la pagina in PNG con pymupdf (`d[i].get_pixmap(dpi=200).save(path)`) e poi `tesseract file.png stdout`. Lingue installate: solo **eng/osd** (niente `ita` → l'OCR di testi italiani è approssimativo, ok per indici).
- ⚠️ **Trappola sandbox**: i file scritti in `/tmp` (o in una cartella) **non persistono tra comandi Bash separati**. Render PNG e `tesseract` vanno eseguiti **nello stesso comando Bash**, oppure scrivere in una cartella locale del progetto e fare tutto in un'unica invocazione.

PDF scansionati noti in `06.1`: Truax, Xenakis(Santana), Wishart On Sonic Art, Sciarrino. Collegato a [[project_bibliography_compilation]].

**Aggiornamento 3 dic 2026:** tesseract NON è installato; pymupdf (fitz) e pypdf ci sono solo in `/usr/local/bin/python3` (non nel python3 di sistema né nei .venv); pdftotext in `/opt/homebrew/bin`. Per le pagine in immagine funziona l'OCR di macOS Vision via JXA (`VNRecognizeTextRequest`, recognitionLevel 0, lanciato con `osascript -l JavaScript ocr.js png/*.png`), provato sulle 72 pagine in immagine della tesi di Ghisi.
