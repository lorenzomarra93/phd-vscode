---
name: feedback-check-before-overwrite
description: Prima di sincronizzare una copia (es. paper DEFINITIVO sul Desktop) controllare la data di modifica e FERMARSI se è cambiata dall'ultima sincronizzazione
metadata:
  type: feedback
---

Quando tengo allineate due copie di un file (es. `I3da_paper_Lorenzo_Marra_DEFINITIVO/main.tex` nel progetto e in ~/Desktop), devo confrontare la data di modifica della copia di destinazione con quella della mia ultima sincronizzazione PRIMA di copiare, e se è cambiata non sovrascrivere: chiedere a Lorenzo o fare un diff.

**Why:** il 3 nov 2026 alle 16:15 ho sovrascritto la copia sul Desktop modificata alle 16:10 da qualcun altro (probabilmente Lorenzo); il controllo stampava la data ma il cp partiva comunque nello stesso comando. Nessuna copia recuperabile (niente cronologia VS Code per quel percorso, niente snapshot locali).

**How to apply:** in un comando separato: leggere mtime → se diverso dall'atteso, diff e domanda; solo dopo cp. Meglio ancora proporre a Lorenzo di lavorare su una sola copia. Vedi [[project_i3da_review_1]].
