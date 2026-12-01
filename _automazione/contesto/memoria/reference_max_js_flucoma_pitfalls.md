---
name: reference-max-js-flucoma-pitfalls
description: "Max [js] = SpiderMonkey 1.8.5 (lento, thread principale): niente calcoli pesanti; FluCoMa buf* di serie @blocking 1; CLI FluCoMa: numpeaks a 2 valori, loudness −0,691 dB"
metadata:
  type: reference
---

Scoperto il 30 nov 2026 con [[project-otto-armonici]] (campioni che non si caricavano).

- Max usato da Lorenzo: quello dentro Ableton Live 12 (9.0.10); c'è anche /Applications/Max.app 9.0.0. Il [js] è `libmozjs185` (SpiderMonkey 1.8.5): un'analisi che in JavaScriptCore dura secondi in Max blocca tutto. Calcolo pesante → oggetti FluCoMa o gen~, non [js]; provare gli script su file lunghi (70 s), non solo su campioni di 4–8 s.
- Gli oggetti FluCoMa `fluid.buf*` di serie hanno `@blocking 1` (thread principale di Max): per file lunghi `@blocking 0` (thread a parte, bang alla fine). Concatenarli col bang d'uscita.
- `fluid.bufsinefeature~`: con `@order 0` (di serie) tiene i picchi più gravi, non i più forti → `@order 1`; buffer d'uscita = finestre × picchi (canali). `buffer~` accetta qualunque numero di canali.
- `fluid.bufloudness~ @kweighting 0 @truepeak 0` = RMS in dB − 0,691.
- CLI FluCoMa 1.0.10 (`~/Documents/FluCoMa-CLI/bin`): `-numpeaks` vuole 2 valori, `-fftsettings` 4, `-windowsize` 1; con un'opzione sbagliata esce con codice 0 senza scrivere niente.
- Il Max Console non è leggibile da fuori: per diagnosi chiedere a Lorenzo il testo rosso.

**GenExpr, ambito delle variabili (1 dic 2026):** una variabile che nasce solo dentro i rami di un if/else non esiste fuori dal ramo: il gen~ non compila e tace (Otto nastri). Dichiararla sempre prima dell'if (`x = 0;`). Il prototipo Python non se ne accorge.
