---
name: reference-flucoma-external-projects
description: Rassegna del 17 ott 2026 dei progetti FluCoMa altrui (elaborazione dal vivo e spazio); python-flucoma e ReaCoMa per allineare Python e Max; Data Knot; Einbond Cosmologies come prior art
metadata:
  type: reference
---
La rassegna completa sta in `ADM RESEARCH/09_internship/ICST Zurich/flucoma_progetti_esterni.md`. La fonte è learn.flucoma.org/explore/<nome>.

Punti chiave:
- **python-flucoma e ReaCoMa 2.0 (Bradbury):** gli stessi algoritmi FluCoMa in Python, Reaper e Max. Sono un candidato per allineare i descrittori offline con quelli dal vivo. Mancano sharpness e roughness.
- **Data Knot (Constanzo, ottobre 2025, gratuito nel Package Manager):** la base più pronta per il dal vivo.
- **Reti piccole con 4–10 esempi (Pluta, Tremblay, Eldridge e Kiefer):** confermano il progetto 3 di [[project-flucoma-projects]].
- **Tutschku, *Sparks*:** NMF che riconosce le note dal vivo e le trasforma in simboli bach. Fa da ponte con il ramo partitura→spazio.
- **Einbond, *Cosmologies* (ICMC 2021, IRCAM, non FluCoMa):** spazio come imitazione della radiazione. Citato nel paper §2.1 come einbond2021.
- **Nessun progetto FluCoMa trovato** muove lo spazio con regole fra suoni. È una conferma del vuoto del paper ([[project-icst-space-sound-paper]]).

**Installato il 17 ottobre 2026:**
- **FluCoMa CLI 1.0.10:** in ~/Documents/FluCoMa-CLI, con i collegamenti `fluid-*` in ~/.local/bin.
- **python-flucoma 2.0.0:** nel venv di ADM RESEARCH (`from flucoma import fluid`). La cache delle uscite sta in ~/.python-flucoma.
- **ReaCoMa:** l'estensione nativa nightly è in REAPER/UserPlugins/reaper_ReacomaExtension.dylib; non serve ReaImGui. Il Lua 2.0 è solo in Downloads.
- **Confronto sul flauto:** centroide FluCoMa uguale a librosa (r = 1,000).

**Valore per la pipeline Python (quaderno §33.1):**
- **Gemello dal vivo:** stessi descrittori offline e in Max.
- **Restano a MoSQITo:** sharpness, roughness e loudness in sone. FluCoMa misura la loudness in LUFS secondo BS.1770.
- **Strumenti nuovi:** nmf, transients, sines e audiotransport. Audiotransport serve per stimoli di somiglianza graduata.
- **Passaggio Python→Max:** `dataset.pack` produce il JSON che legge `fluid.dataset~`.
- **Mancano gli strumenti di dati:** la CLI non ne ha.

**19 ott 2026, elaborazione e sintesi senza spazio:** sezione aggiunta a flucoma_progetti_esterni.md (scomposizione hpss/sines/transients/nmf, ibridi audiotransport/nmfcross (Driedger 2015 'Let it Bee')/nmfmorph/nmffilter, taglio e corpus, reti come mappe) + cinque proposte per Lorenzo (anatomia di un suono, mosaico NMF con suoni del Salento, mappa 2D suonata col ContinuuMini, rete gesti → molti parametri, morph).

## Dettaglio spostato dall'indice MEMORY.md (11 nov 2026)
17 ott: Tutschku, Harker, Constanzo/Data Knot, Pluta, Moore…; python-flucoma/ReaCoMa per allineare; Einbond Cosmologies prior art; nessuno usa regole fra suoni per lo spazio; CLI, python-flucoma e ReaCoMa installati 17 ott

**2 dic 2026, letti tutti gli articoli di learn.flucoma.org/explore (ICST_Zurich §99):** per modulare dal vivo i più vicini sono Eldridge/Kiefer (MFCC→mlpregressor→parametri del modulare, retroazione), Tremblay (Max→MIDI-CV→modulare, stati analizzati per addestrare: con l'FH-2 il corpus si costruisce da solo), Tutschku Sparks (stati a pedale, 8 canali), Pluta (mlpregressor da 4–10 esempi). Nessuno porta gli stati a una disposizione spaziale. Combinazione proposta Tremblay→Harker→Tutschku→regola, NON decisa.
