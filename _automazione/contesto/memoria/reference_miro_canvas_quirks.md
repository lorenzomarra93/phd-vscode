---
name: reference-miro-canvas-quirks
description: "Comportamenti del connettore Miro (canvas composer SVG) scoperti il 28 set 2026: stroke none diventa nero, i <text> vanno a capo, le slide non restituiscono misure"
metadata:
  node_type: memory
  type: reference
  originSessionId: 603bfb38-4a8d-493a-8e8e-c445dffdef05
  modified: 2026-09-28T13:30:49.258Z
---

Scoperti costruendo il deck ICST ([[project-icst-presentation-miro]]):

- `stroke="none"` su forme e cerchi diventa un **bordo nero**: dare sempre come stroke lo stesso colore del fill (o il medium della famiglia).
- I `<text>` vengono convertiti in textArea con una larghezza stimata troppo stretta e **vanno a capo**: per titoli su una riga usare `<textArea>` con width esplicita (es. 1120 in una slide 1280).
- Il contenuto delle slide di un deck **non ha rendered bounds** nel risultato di create/update: per vedere le altezze reali dei testi rileggere le slide con `canvas_read_as_svg` (widget_ids = id delle slide) e confrontare y + height.
- In modalità automatica le chiamate Miro possono fallire perché il controllo dei permessi non risponde: far uscire Lorenzo dalla modalità automatica (vedi [[feedback-miro-scope]]).
