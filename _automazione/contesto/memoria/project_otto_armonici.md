---
name: project-otto-armonici
description: "30 nov 2026: strumento Max 'Otto armonici' (8 voci additive, 32 armonici dai campioni A/B, Morph in dB, Aria); in Max i campioni non si caricavano, analisi spostata su FluCoMa @blocking 0, da riprovare"
metadata:
  type: project
---

30 nov 2026, dopo [[project-otto-nastri]]: i grani conservavano saltelli sul violoncello (~2,3 dB); Lorenzo sceglie di provare un motore additivo: spettro che segue il file lentamente, armonici + aria, strumento a parte. Cartella `PHD - VScode/Max/otto_armonici/` (LEGGIMI); log `ICST_Zurich.md` §93; protocollo blocco 10 riga (4).

Analisi in `otto_armonici.js` (FFT radix-2 in ES5, 4096/2048, 32 armonici alla nota locale da `fluid.bufpitch~`, quota di rumore; buffer `oa_X_harm` a 33 valori per finestra); gen~ `armonici_sintesi.genexpr` (8 × 32 oscillatori a rotazione, controllo ogni 32 campioni); gen~ d'uscita riusato da Otto nastri (comp 0). Buffer con prefisso `oa_`.

Verifiche: analisi = numpy; fondamentale esatta; morph graduale; volume stabile; leggero. **How to apply:** chiedere se compila in Max, se l'analisi al caricamento è abbastanza veloce in [js] (altrimenti [v8] o meno finestre), e come suona rispetto a Otto nastri.

**30 nov sera, campioni che non si caricano in Max:** causa probabile (Console non vista) = FFT nello script in [js] SpiderMonkey 1.8.5 su file lunghi (Alva noto2 70 s: 5,7 s già in JavaScriptCore) + analisi lanciata due volte dal ripiego a 1,5 s + `fluid.bufpitch~` sul thread principale. Ora catena bufpitch → bufsinefeature~ (128 picchi, @order 1) → bufloudness~ (RMS −0,691 dB), tutta @blocking 0; script 0,17 s. Armonici uguali entro 0,5–1 dB; quota di rumore un po' più alta → più Aria. ICST_Zurich §93.1, LEGGIMI. **How to apply:** chiedere se ora carica e se compare "analisi degli armonici…" che poi sparisce; se no, farsi dare il testo rosso della Max Console. Vedi [[reference-max-js-flucoma-pitfalls]].
