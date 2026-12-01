---
name: project-i3da-test2-accordi
description: "Test 2 con dodici accordi stile Richter/Jóhannsson per vedere l'effetto delle regole; errore della pipeline trovato e corretto (offset letti dopo chordify)"
metadata:
  node_type: memory
  type: project
  originSessionId: 807bfd55-1c27-4507-b1d3-1f9e270c797f
  modified: 2026-11-06T12:48:28.130Z
---

6 nov 2026: su richiesta di Lorenzo, dodici accordi per quartetto in `ADM RESEARCH/08_paper_i3da_2026/test 2 accordi/` (MusicXML, MIDI, timeline raw e calibrata, figura, `note_test2.md`). Non sostituiscono il caso di studio: `main.tex` e le timeline del test 1 non sono toccati. Non ancora ascoltati da Lorenzo, nessuna decisione sull'uso (talk o altro).

Numeri: t 0,03–0,77 (test 1 0,10–0,39), altezza media 51,8–87,8 (test 1 56,2–67,5), correlazione t–altezza +0,04, media x −0,07, azimut −178°/+175°. 0,77 è il massimo con quattro voci. Controlli interni: 1→12, 3→11, 5→9 stesso accordo a ottave diverse (x, y identici, solo z); 1–4 e 9→10 solo tensione.

Limiti da tenere presenti: Re è una scelta di favore per R1 (stessi accordi in Sol: 0 voci dietro nel picco; 12 tonalità: media x da −0,37 a +0,16), coerente con [[research-r1-relational]]. Accordi tenuti 8 s, quindi la rampa di 250 ms si sente, nel test 1 cadeva nel silenzio.

**Trappola di formato:** `chordify` crea un evento a ogni battuta, quindi note legate su due battute raddoppiano gli eventi; si usa 4/2 con una nota per battuta, semiminima = 60 (mai minima = 30: `build_tempo_spans` legge `mark.number` come semiminime).

**Errore della pipeline, causa vera:** `chordify` lascia strutture temporanee vive fino al garbage collector, e `getOffsetInHierarchy` può restituire 0 attraverso di esse. Quindi la "cache di music21" non era la causa: sul test 2 la dinamica dell'ultima battuta finiva a 0 s anche con forceSource. Corretto in `scripts/run_paper_pipeline.py` (dinamiche e intervalli letti prima di `chordify`), NON committato. Test 1 identico byte per byte, 30 processi su 30 identici; risolve anche la cache accesa e il bug del 4 nov con esecuzioni ripetute nello stesso processo. `generate_spatial_timeline.py` e `rule_engine.main` hanno ancora il vecchio ordine, fuori dal percorso del paper.

**Da decidere con Lorenzo:** riformulare la nota in fase (b) di main.tex, che attribuisce l'errore alla cache. Testo proposto in `note_test2.md`, non applicato. Vedi [[project-i3da-review-1]], [[project-paper-i3da-architecture]].

**Figure (6 nov):** `confronto_test1_test2.png` senza calibrazione e `confronto_test1_test2_calibrato.png` con la calibrazione (`figura_test2.py --calibrated`: settore di ±30°, posizione di partenza e arco per ogni voce).

**9 nov 2026, video:** su richiesta, video partitura + viste (alto, frontale, 3D) come la slide 12 del talk, sui dodici accordi: `test 2 accordi/make_score_video_test2.py`, uscite in `test 2 accordi/video/` (raw 3D a tempo reale 98 s e ×2 49 s). Partitura da Verovio (installato con cairosvg nel venv di ADM RESEARCH; serve DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib). Dettagli in note_test2.md.
**10 nov 2026, versione 4/4:** `genera_test2_44.py` → `test2_44_*` (4/4, un accordo ogni 4 s, 6 dinamiche, forcelle < 2–3, > 4, < 6–7, > 9–10; la pipeline porta sempre i crescendo a ff e i diminuendo a p, quindi le forcelle finiscono lì). Video `video/score_video_test2_44_raw_3d_silent.mp4` (50 s) e `_x2_` (25 s); `make_score_video_test2.py --score 44|42`. Dettagli in note_test2.md.

## Dettaglio spostato dall'indice MEMORY.md (11 nov 2026)
6 nov: 12 accordi Richter/Jóhannsson in `test 2 accordi/`, t 0,03–0,77, altezza 52–88; Re favorisce R1; da ascoltare; nota della cache nel paper da riformulare; 9 nov video partitura + viste in test 2 accordi/video

**13 nov 2026, immagine per le slide:** `i3da Conference/figure/test2_score_one_line.png` (3600 px, versione 4/4, nomi Vl. I/Vl. II/Vla./Vc., numeri di battuta disegnati sopra con PIL perché quelli di Verovio urtavano il Vl. I) e lo script `make_test2_score.py` accanto. **Trappola:** i MusicXML del test 2 (`test2_12_accordi` e `test2_44_12_accordi`) hanno `<alter>` ma nessun `<accidental>`, e Verovio disegna solo `<accidental>` → nei video del test 2 (`make_score_video_test2.py`) la partitura NON mostra le 5 alterazioni (b. 4 Fa♯ e Si♮, b. 8 Do♯, b. 10 Sol♯ e Si♮). Lo script nuovo le aggiunge; i video non sono stati rigenerati.
