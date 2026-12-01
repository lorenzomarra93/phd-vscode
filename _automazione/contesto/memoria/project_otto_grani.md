---
name: project-otto-grani
description: "30 nov 2026: strumento Max granulare 'Otto grani' (8 voci, 4 campioni con altezza, Morph fra campioni, Slop verso scala, nota YIN e normalizzazione); prototipo verificato, mai aperto in Max"
metadata:
  type: project
---

30 nov 2026, dopo [[project-otto-archi-synth]]: Lorenzo vuole campioni audio come sorgente; scelte sue: granulare, fino a 4 campioni con Morph fra loro, materiali con altezza, schizzo di oggi rimandato allo strumento a campioni. Cartella `PHD - VScode/Max/otto_grani/` (LEGGIMI.md); log `ICST_Zurich.md` §91; protocollo blocco 10 riga (2).

Motore: gen~ incorporato, 8 voci × 6 grani Hann, miscela dei due campioni vicini lungo il Morph, lettura a velocità f_voce/nota_campione × sr_file/sr; buffer~ og_A…D (canale 1). js: carica (replace), nota con YIN (9 finestre 20–80 %, mediana), normalizzazione a −12 dBFS efficaci, Fondamentale = nota di A, correzione a mano della nota; scala/registro/registrazione come Otto archi.

Verifiche: nota cello 110,0 / flauto 523,1 Hz (pYIN 110,3 / 524,8); trasposizione esatta dentro il grano (−0,35 cent); gradi entro 10 cent. Trappola di misura: con grani brevi il picco dello spettro cade a caso nella banda (~1/grano); misurare dentro un grano lungo. Senza normalizzazione il flauto (+29 dB) copriva il violoncello.

**How to apply:** alla ripresa chiedere se il gen~ compila, se nome e nota compaiono dopo il caricamento (il buffer~ potrebbe non avvisare: c'è un ripiego a 1,5 s) e com'è il suono; correzioni nel .genexpr/.js e `python3 make_patch.py`. Prossimo per il confronto: script della versione *caso* ([[project-icst-plan-dec-jan]]).

**30 nov sera:** corretto il ripiego a 1,5 s che poteva rilanciare l'analisi (solo otto_grani.js).
