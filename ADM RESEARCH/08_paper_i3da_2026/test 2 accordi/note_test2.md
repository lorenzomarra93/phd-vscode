# Test 2: dodici accordi (6 novembre 2026)

Dodici accordi per quartetto, in stile Richter e Jóhannsson, per vedere meglio l'effetto delle regole. Il test 1 resta il caso di studio del paper: `main.tex` e le sue timeline non cambiano.

Do4 = Do centrale = MIDI 60. Un accordo ogni 8 s, semiminima = 60, 4/2, un accordo per battuta.

| # | Vc | Vla | Vl II | Vl I | Din. | t | Altezza media | Accordo |
|---|---|---|---|---|---|---|---|---|
| 1 | Re2 | Re3 | La3 | Re4 | pp | 0,03 | 51,8 | Re–La vuoto |
| 2 | Re2 | Fa3 | La3 | Re4 | p | 0,11 | 52,5 | Re minore |
| 3 | Re2 | Mi3 | La3 | Fa4 | mp | 0,36 | 53,0 | Re minore con nona |
| 4 | Fa2 | Do3 | Si3 | Fa♯4 | ff | 0,63 | 53,5 | due quinte a un tritono |
| 5 | Si♭2 | Fa3 | Re4 | Si♭4 | p | 0,10 | 57,8 | Si♭ maggiore aperto |
| 6 | Sol2 | Si♭3 | Fa4 | Re5 | mp | 0,23 | 60,0 | Sol minore settima |
| 7 | Sol3 | Do4 | La4 | Si♭5 | mf | 0,47 | 66,5 | Sol–La–Si♭–Do, cluster diatonico aperto |
| 8 | La3 | La4 | Mi5 | Do♯6 | ff | 0,10 | 71,8 | La maggiore |
| 9 | Si♭4 | Fa5 | Re6 | Si♭6 | p | 0,10 | 81,8 | accordo 5 due ottave sopra |
| 10 | Si♭4 | Sol♯5 | Si5 | La6 | p | 0,77 | 81,5 | cluster cromatico aperto |
| 11 | Re4 | Mi5 | La5 | Fa6 | mp | 0,36 | 77,0 | accordo 3 due ottave sopra |
| 12 | Re5 | Re6 | La6 | Re7 | pp | 0,03 | 87,8 | accordo 1 tre ottave sopra, armonici |

## Misure dai file della pipeline

| | Test 1 | Test 2 |
|---|---|---|
| Tensione t | 0,10–0,39 | 0,03–0,77 |
| Altezza media | 56,2–67,5 (11 semitoni) | 51,8–87,8 (36 semitoni) |
| Correlazione tensione–altezza | +0,30 | +0,04 |
| Azimut estremi | da −127° a +55° | da −178° a +175° |
| Media x, senza calibrazione | −0,41 | −0,07 |
| Accordi con voci dietro, senza calibrazione | 3 su 13 | 6 su 12 |
| Massima z media inviata per accordo | 0,21 | 0,68 |

0,77 è il massimo possibile con quattro voci su questa scala di pesi. Gli accordi 1–4 stanno vicino al limite grave del quartetto.

## Cosa guardare

- **Solo tensione, 1–4:** l'altezza media resta fra 51,8 e 53,5, la tensione sale. Il La del violino II non cambia e passa da −60° a −101° negli accordi 1–3.
- **Solo tensione, 9→10:** stessa dinamica, stessa altezza media (0,3 semitoni di scarto), t da 0,10 a 0,77. Le quattro voci vanno dietro.
- **Solo altezza, 1→12, 3→11, 5→9:** stesso accordo a ottave diverse e stessa dinamica. x e y coincidono esattamente, z sale di 1,2, 0,8, 0,8. Vale anche con la calibrazione.

## Limiti

- **Re è una scelta di favore.** Re e La sono simmetrici sul fronte, e il cluster Sol♯–La–Si♭–Si sta nella zona che R1 porta dietro. Con gli stessi accordi nelle 12 tonalità la media x va da −0,37 a +0,16 e il picco ha da 0 a 4 voci dietro. In Sol, la tonalità del test 1, nessuna. Il test mostra R1 nel caso migliore, non dimostra che R1 regge in generale.
- **Atmos taglia sotto il piano.** 24 posizioni su 48 sono sotto z = 0. Gli accordi 1–4 finiscono tutti sul piano, e l'altezza si vede davvero dall'accordo 9.
- **Accordi tenuti 8 s.** Nel test 1 ogni accordo dura 4 s e la rampa di 250 ms cade nel silenzio. Qui la rampa cade sul suono dell'accordo precedente, quindi si sente.
- **Non ascoltati.** Gli accordi sono misurati, non sentiti. I più lontani da Richter sono 4, 7 e 10: stanno nel lato scuro di Jóhannsson.
- **Librerie:** Re7, La6 e Re6 sono al limite di molte librerie Kontakt. Se non suonano, vanno controllate le estensioni.

## Calibrazione

La media x è già vicina a zero, quindi per vedere le regole conviene `test2_raw.csv`. Con `test2_calibrated.csv` (attrazione verso il fronte, k = 1,5) gli accordi con voci dietro scendono da 6 a 3 e le voci entro ±30° salgono dal 19 al 38 %. Il picco resta con quattro voci dietro. Figure: `confronto_test1_test2.png` senza calibrazione, `confronto_test1_test2_calibrato.png` con la calibrazione, il settore di ±30° e la posizione di partenza di ogni voce.

## In Nuendo

Stessa impostazione del test 1 in `sessione_nuendo_R1R3.md`, su una copia della sessione. Importare `test2_12_accordi.mid` all'inizio del progetto, tempo 60. Poi:

```
cd "/Users/lorenzomarra/Desktop/PHD - VScode/ADM RESEARCH/03_parameter_space_mapping_pipeline"
../.venv/bin/python src/cre/mtc_sync.py --timeline "../08_paper_i3da_2026/test 2 accordi/test2_raw.csv"
```

Questo passaggio non sostituisce quello del test 1, che serve per la fase (c) del paper.

## Rigenerare

```
cd "/Users/lorenzomarra/Desktop/PHD - VScode/ADM RESEARCH/08_paper_i3da_2026/test 2 accordi"
../../.venv/bin/python genera_test2.py
cd ../../03_parameter_space_mapping_pipeline
../.venv/bin/python scripts/run_paper_pipeline.py "../08_paper_i3da_2026/test 2 accordi/test2_12_accordi.musicxml" --output "../08_paper_i3da_2026/test 2 accordi/test2_raw.csv" --descriptors "../08_paper_i3da_2026/test 2 accordi/test2_descriptors.csv"
../.venv/bin/python scripts/run_paper_pipeline.py "../08_paper_i3da_2026/test 2 accordi/test2_12_accordi.musicxml" --output "../08_paper_i3da_2026/test 2 accordi/test2_calibrated.csv" --descriptors "../08_paper_i3da_2026/test 2 accordi/test2_descriptors.csv" --calibrate-front 1.5
cd "../08_paper_i3da_2026/test 2 accordi"
../../.venv/bin/python figura_test2.py
../../.venv/bin/python figura_test2.py --calibrated
```

Se si riesporta da Dorico, tenere 4/2 con una nota per battuta: `chordify` crea un evento a ogni battuta, quindi una nota legata su due battute dà due eventi.

## Errore trovato nella pipeline

La dinamica dell'ultima battuta veniva letta come se stesse all'inizio del brano: l'accordo 12 usciva mp invece di pp.

**Causa.** `chordify` lascia in memoria strutture temporanee finché il garbage collector non passa. Attraverso di esse `getOffsetInHierarchy` può restituire 0, e la pipeline leggeva le dinamiche subito dopo `chordify`. Con `gc.collect()` dopo `chordify` il valore torna giusto.

**Correzione.** In `scripts/run_paper_pipeline.py` dinamiche e intervalli delle voci si leggono prima di `chordify`. Non committata. `generate_spatial_timeline.py` e il `main` di `rule_engine.py` hanno ancora il vecchio ordine, ma non stanno nel percorso del paper.

**Verifiche.**
- Test 1: `i3da_final_raw.csv`, `i3da_final_calibrated.csv` e `i3da_final_descriptors.csv` identici byte per byte.
- 30 processi su 30 identici su entrambi i test.
- Test 1 con la cache di music21 accesa: prima sbagliava gli accordi 2–6, ora dà i valori giusti.
- Esecuzioni ripetute nello stesso processo (il bug del 4 novembre): 12 su 12 uguali su entrambi i test.

**Conseguenza per il paper.** La nota in fase (b) attribuisce l'errore alla cache, ma la causa è leggere gli offset dopo `chordify`. Testo proposto, non applicato:

> The analyser reads every offset before it chordifies the score. Temporary streams left by music21's \texttt{chordify} otherwise moved the final hairpin to the start of the piece and altered the dynamics of five chords.

## Video partitura + viste (9 nov 2026)

`make_score_video_test2.py` rifà il video della slide 12 del talk (versione B con vista 3D) sui dodici accordi del test 2. Usa le funzioni di disegno di `presentazione I3DA/make_position_video.py` con dati, eventi e durata del test 2 (8 s per battuta, 98 s), e la partitura impaginata da Verovio dal MusicXML (nomi e indicazione di tempo tolti: Verovio 6.4 disegna male "semiminima = 60", riscritto a mano). Asse z allargato a −1,4 nelle viste frontale e 3D (z del test 2 da −1,29 a 1,16). Uscite in `video/`: `score_video_test2_raw_3d_silent.mp4` (98 s) e `score_video_test2_raw_3d_x2_silent.mp4` (49 s), più tre fotogrammi di controllo. Opzione `--timeline calibrated` per la versione con la calibrazione (l'anello è solo approssimato: la calibrazione verso il fronte non è lineare).
Lancio: `DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib ../../.venv/bin/python make_score_video_test2.py [--speed 2]` (verovio e cairosvg installati nel venv di ADM RESEARCH, cairo da Homebrew).

## Versione in 4/4 con forcelle (10 nov 2026)

Richiesta di Lorenzo per il video: 4/4, un accordo per battuta, meno dinamiche, qualche forcella. `genera_test2_44.py` scrive `test2_44_12_accordi.musicxml` e `.mid`: stessi accordi, semibrevi a semiminima = 60 (un attacco ogni 4 s, 48 s), dinamiche scritte solo a 1 pp, 4 ff, 5 p, 8 ff, 11 p, 12 pp; forcelle < bb. 2–3, > b. 4, < bb. 6–7, > bb. 9–10. La pipeline interpola le forcelle e le fa finire sempre su ff (crescendo) o p (diminuendo), quindi ogni forcella termina su un ff o un p scritto. Velocità medie per accordo: 0,25 0,25 0,56 0,88 0,38 0,38 0,63 0,88 0,88 0,63 0,38 0,25 (accordi 3, 7, 10 interpolati). Tensione e altezze identiche alla versione 4/2.
Timeline: `test2_44_raw.csv`, `test2_44_calibrated.csv` (`--calibrate-front 1.5`), `test2_44_descriptors.csv`, con gli stessi comandi della pipeline usati per il 4/2.
Video: `make_score_video_test2.py --score 44` (predefinito; `--score 42` rifà la versione in 4/2), uscite `video/score_video_test2_44_raw_3d_silent.mp4` (50 s) e `_x2_` (25 s). Nell'intestazione la dinamica è quella della partitura (cresc./dim. dentro le forcelle). In Verovio `spacingLinear` 0,45 allarga le battute di semibrevi.
