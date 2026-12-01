---
name: feedback-cleanup-safety
description: "Cleanup di file vuoti nella cartella PHD - VScode: escludere sempre i .venv per evitare di cancellare __init__.py legittimi."
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 2fa8d7cc-343f-44a1-9a1c-89a06b31ee9f
---

Quando si fa pulizia di file vuoti/segnaposto nella cartella `PHD - VScode/` (o subtree), **escludere esplicitamente i `.venv/`**. Esempio sicuro: `find . -path './*/.venv' -prune -o -type f -empty -name '*.py' -print -delete`.

**Why:** Il 2026-05-23 ho eseguito `find -empty -delete` senza escludere `.venv/` e ho cancellato 783 `__init__.py` vuoti di pacchetti pip (torch, docling, music21, pydeck, ecc.). Per fortuna Python 3.3+ supporta namespace packages (PEP 420) quindi gli import funzionavano ancora, ma il danno potenziale era serio. Ho dovuto ripristinarli tutti dal log persistito.

**How to apply:**
- Prima di qualsiasi cleanup massivo con `find`, listare il scope con `-print` (no `-delete`) e farlo vedere all'utente.
- Esistono due `.venv/` in questo workspace: `/PHD - VScode/.venv/` (docling+torch) e `/PHD - VScode/ADM RESEARCH/.venv/` (music21+pipeline). Entrambi Python 3.13.
- Per cleanup di `.DS_Store` invece nessuna precauzione speciale serve (sono cosmetici ovunque).
