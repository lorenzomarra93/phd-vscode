---
name: reference-icst-ambiplugins-v4
description: "ICST AmbiPlugins 4.0.0 e Animator (11 nov 2026) — dove sta il materiale, struttura del Multi-AmbiEncoder_64, formato XML delle scene, lettura sul legame con la pipeline"
metadata:
  node_type: memory
  type: reference
  originSessionId: a6f10723-57df-452f-8558-6d5679277315
  modified: 2026-11-11T15:55:45.790Z
---

**10 nov 2026:** incontro con Johannes Schütt. Ha mostrato i plugin ICST, ha dato la v4 e ha detto che il lavoro di Lorenzo "potrebbe esistere dentro l'Animator" (non ha precisato come: da chiedere).

**11 nov 2026:** analisi completa in `ICST Zurich/ICST AmbiPlugins v4/` alla radice del progetto (NON in `ADM RESEARCH/09_internship/ICST Zurich/`): `01_analisi_plugin_v4.md`, `02_animator_formato_XML.md`, `esempi/scena_esempio_animator.xml` (IMPORTAZIONE VERIFICATA da Lorenzo l'11 nov: scritto a mano fuori dal plugin, si carica con File → Import, clip con nomi/tempi/colori giusti, validazione ok; campi del primo MoveTo controllati nell'editor, assi confermati; ascolto in riproduzione ancora da fare; regola emersa: la scena deve fissare la posizione iniziale del gruppo, sennò il primo clip con partenza definita lo fa saltare), `sorgente_4.0.0/` (tag 4.0.0 = commit 27fd2f3, ramo animator-3; `main` è fermo alla 3.2), `documentazione_web/` (22 pagine di ambisonics.ch, guida Animator in `11_animator.md`). Sintesi in `ICST_Zurich.md` §48 e nel registro del paper ICST. Letto da codice e documentazione; in Reaper provata solo l'importazione dell'XML.

Fatti verificati sul codice:
- v4.0.0 pubblicata il 9 nov 2026; pkg in ~/Downloads identico all'installato. GPL v3, JUCE 8, autore del codice Christian Schweizer.
- Multi-AmbiEncoder_64 (`AmbiEncoder_64`, VST3/AU/LV2): fino a 64 sorgenti mono, 8 gruppi, ordini 1–7, ACN/SN3D. Assi X destra, Y davanti, Z alto; azimut orario da davanti.
- Posizione assoluta = rotazione(relativa) × stretch + punto del gruppo + jitter.
- 394 parametri host: 0 MasterGain, 1–9 distanza, sorgente s da `10 + (s−1)·5` (X, Y, Z, Gain, Mute), gruppo g da `330 + (g−1)·8` (GX, GY, GZ, Q0–Q3, Stretch).
- Posizioni aggiornate una volta per blocco audio, coefficienti interpolati.
- **Animator**: una timeline per slot di gruppo, due tracce. Movement = 10 tipi (MoveTo cartesiano/polare, Circle, Spiral, Spline, Polygon, Lissajous, Rose, Helix, Random Walk). Action = Rotation X/Y/Z, Stretch, Jitter, con timing Absolute / Relative / Constant per second. Curva di velocità Bézier, ripetizioni, palindromo. Tempi in ms assoluti, niente battute. Solo gruppi, mai la singola sorgente; niente guadagno; non è parametro host né OSC.
- Scene in XML (`<AnimatorTimelines distanceScaler>` → `<Timeline>` → `MovementLayer` / `ActionLayer`), import con Replace / Insert at Cursor e riscalatura.
- L'automazione X/Y/Z delle sorgenti resta libera: convive con gli script Motion Map.

Lettura di Claude (non detta da Johannes, da verificare): la via breve è far scrivere alle regole un file di scena XML; lo Stretch del gruppo corrisponde all'apertura di "uno o molti" ([[project_icst_space_sound_paper]], [[project_icst_aesthetic_direction]]); rampa di 250 ms = clip MoveTo con partenza definita; i waypoint non portano tempo, serve un clip per evento. Terzo caso rispetto a [[project_spat_vs_adm_layers]]: non portabile, ma l'XML è una partitura leggibile dello spazio (utile per [[project_tenor_2027]]).

Trappola: su ambisonics.ch le pagine vecchie `/page/icst-ambisonics-plugins` e `/post/icst-ambiplugins-templates` danno 404; la documentazione sta sotto `/icst-ambisonics-plugins/`.

**Aspetto e assi (26 nov 2026):** il sorgente è in `PHD - VScode/ICST Zurich/ICST AmbiPlugins v4/sorgente_4.0.0/` (GPL v3). Colori in Common/RadarColors.h (radar lightgrey, linee darkgrey, assi darkgreen, area valida lightgreen 20 %), Common/TrackColors.h (blue, darkgreen, darkred, magenta, cyan, darkblue, darkgrey, darkorange), finestra = tema scuro JUCE LookAndFeel_V4. Assi del radar (Radar2D.cpp): **X destra, Y fronte, Z alto**.

**Riverbero (26 nov 2026):** gli AmbiPlugins 4.0 NON hanno riverbero. Per la profondità: Encoding Mode (None/Standard/Advanced/Exponential/Inverse Proportional; in Standard/Advanced verso il centro calano le componenti direzionali e resta W, cioè la sorgente si diffonde), Air Absorption (Off/Low-Pass), Doppler, filtro Blauert (Standard/Height Only, intensità %). La documentazione suggerisce l'uscita OSC dell'encoder per guidare un riverbero esterno.
