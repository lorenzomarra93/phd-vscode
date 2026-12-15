---
name: feedback-schemi-minimal
description: Stile degli schemi a blocchi preferito da Lorenzo: minimal bianco e nero, come la pipeline I3DA
metadata:
  type: feedback
---

Per gli schemi a blocchi (metodo, pipeline) Lorenzo vuole uno stile minimal: riquadri bianchi con bordo nero sottile e angoli appena arrotondati, titolo con una specificazione in corsivo, una o due righe di dettaglio più piccole, frecce verticali con etichette grigie a lato, niente numeri, niente colori.

**Why:** 15 dic 2026 ha scartato la versione a colori con i cerchi numerati (copiata dal board Miro) e ha indicato come modello lo schema della pipeline del paper I3DA.

**How to apply:** fare lo schema in TikZ (file separato da includere con `\input`, più uno standalone per il PNG) e, per Word, con forme native nello stesso stile e nel carattere del documento. Esempio: `ICST Zurich/figure/method_schema/`. Collegato a [[project-icst-space-sound-paper]].
