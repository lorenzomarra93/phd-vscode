---
name: project-paper-i3da-architecture
description: Architectural decisions for I3DA 2026 paper — serial R1→R2→R3 pipeline; R1 owns angle+height, R2 is sole owner of radial distance (decided 2026-05-28).
metadata: 
  node_type: memory
  type: project
  originSessionId: f9cd81c4-4ba5-4c19-b016-ff9619cf4b7c
---

## Deadline status
- Full paper submission: **2026-06-01** (extended from 2026-05-18).
- Paper workspace: `ADM RESEARCH/08_paper_i3da_2026/paper.tex` (~696 lines).

## Final pipeline architecture (confirmed by user 2026-05-23)

Three deterministic rules acting **in series** on each chord event. The chord (not the single voice) is the spatial unit: each simultaneity becomes a unique 3D entity. R1's output feeds R2; R2's output feeds R3.

Refer to `paper_rules.py` for exact current formulas (they have evolved). Current shape of each rule:

| Rule | Input (chord-level) | Geometric action |
|---|---|---|
| **R1** | harmonic tension $t \in [0,1]$ | angle (azimuth: front-semicircle↔full-circle blend by $t$) + height (tension vertical break + octave-rank). **No radial term.** Voices stay on the unit circle. |
| **R2** | mean velocity $\bar v$ | radial scaling of whole chord ($\pm15\%$ around unit circle); sole owner of distance/depth |
| **R3** | mean pitch $\bar p$ | height translation of whole chord |

Harmonic tension $t$ derived from chord's interval vector weighted by perceptual dissonance coefficients (m2/M7=1.00, M2/m7=0.70, tritone=0.85, m3/M6=0.20, M3/m6=0.15, P4/P5=0.05), normalised by active voice pairs. Key-independent.

## R1 radial term removed (decided 2026-05-28)
R1 originally also contracted the chord radially with tension ($\times(1-0.9t)$). Removed it: R1's radial contraction and R2's radial scaling are the **same operation** (uniform similarity scaling around the listener), so they fought over a single perceptual knob — distance could not disambiguate "more dissonant" from "louder". Now each rule owns a distinct operation: R1 = angle + per-voice vertical structure, R2 = global distance, R3 = global height translation.
- **Why:** clean separation of concerns + removes the percept that dissonance "approaches the head" (closer reads as more present/intimate, not more tense). Matches the paper's own line "shape belongs to R1; closeness belongs to R2".
- **Why R1+R3 sharing the z-axis is OK but R1+R2 sharing radius was not:** R1's z is a *per-voice structured* displacement, R3's z is a *uniform* translation — different operations, complementary. R1 and R2 on radius were both *uniform* scalings — redundant.
- **How to apply:** keep distance mapped to dynamics only; if asked to make tension affect distance again, flag this rationale first.

## Code modules
- **`03_parameter_space_mapping_pipeline/scripts/run_paper_pipeline.py`** — canonical orchestrator (added 2026-05-23). Single CLI entry: MusicXML → Score Analyser → CRE (R1→R2→R3) → Voice-rest latent state → CSV (+ optional `--osc-live`). Output CSV is directly consumable by `scripts/send_adm_osc.py`.
- **`03_parameter_space_mapping_pipeline/src/cre/paper_rules.py`** — paper-aligned kernel (R1 tension/voicing, R2 radial, R3 height). Pure functions, single-event, no state.
- **`03_parameter_space_mapping_pipeline/src/cre/voice_state.py`** — `VoiceStateTracker` (latent-state policy per paper §III.D: inactive voice holds last position; never-sounded defaults to centre).
- `03_parameter_space_mapping_pipeline/src/cre/rule_engine.py` — legacy mega-module; the orchestrator reuses its `extract_chord_events`, `extract_dynamic_events`, `build_tempo_spans`, `_build_part_to_object_map`, `OBJECT_INDEX`.
- `03_parameter_space_mapping_pipeline/src/cre/free_projection.py` — alternative exploratory module (chroma+dyn+register, NOT the paper architecture). Do not confuse with `paper_rules.py`.
- `03_parameter_space_mapping_pipeline/src/cre/mock_osc_server.py` — testing helper.

Smoke-tested 2026-05-23 on `data/musicxml/quartet2.musicxml`: 16 chord events × 4 parts → 64 CSV rows, all (x,y,z) within [-1,+1]. Voice-rest branch present but not exercised by that score (no rests at chord-event timestamps).

## Global calibration stage (added 2026-05-29)
A **global**, post-CRE stage distinct from the local per-chord rules R1–R3. Implements the user's research point: rule-based spatialization can *guarantee* piece-level spatial invariants that hand-drawn automation only achieves by accident. Headline = **horizontal balance**: force the time-weighted, scene-wide mean of x to 0 (no net left/right drift).
- Code: `src/cre/calibration.py` → `recenter_axis(timeline_df, axis="x", target_mean=0.0)`. Two steps: (1) rigid shift to mean 0; (2) if it leaves the [-1,1] cube, scale x **about the centre** (preserves mean=0, no clipping/bias). Touches only x; y,z untouched (frontality + R3 height preserved). Time weighting via `event_durations` (each event weighted by gap to next; last = median gap).
- Wired into `run_paper_pipeline.py` via `--calibrate-x` flag (default OFF). Declared at L1, executed at L3 over the global timeline.
- **Result on canonical score:** raw time-weighted mean(x) = **−0.41** (strong leftward bias!) → calibrated **−0.0000**; shift −0.41, scale 0.79; range [−0.52,+1.00], nothing out of cube. Deterministic. Main (uncalibrated) timeline kept intact (b.19 cello still −1.0005); calibrated written to `outputs/quartetto_i3da_timeline_calibrated.csv`.
- **Paper:** added §I contribution bullet; §III.D.4 "Global Calibration" subsubsection; §IV Results paragraph (−0.41→0.000 numbers); §V Discussion paragraph (invariant guaranteed vs manual drift). Delivers on the previously-empty §III claim "upstream calibration of all spatial gestures from a single rule layer". Honest framing: mechanism is simple (affine recenter); value is workflow/conceptual.
- Origin note: idea existed only as a *statistical hope* in exploratory `free_projection.py:21-23` ("global mean approaches zero statistically"); now an enforced guarantee in the paper pipeline.
- Possible TODO: add a calibration box to Fig.2 pipeline diagram; range-bound ("stage width") variant deferred by user.

## Paper figures (status 2026-05-29)
Six figures, all `\ref`-ed and present: Fig.1 paradigms (TikZ), Fig.2 pipeline (TikZ), `fig:descriptors` (t,v̄,p̄ vs time), `fig:results` = `fig3_per_chord_snapshots.png` (per-chord 3D grid), `fig:scatter` (whole-piece 3D scatter, shows leftward bias), `fig:calibration` (centroid x before/after, −0.41→0.00). New plotting script `scripts/plot_paper_figures.py` produces the three supplementary PNGs (descriptors timeseries, 3D scatter, calibration balance) from the paper timeline(s)+descriptor table; per-chord grid still via `plot_paper_snapshots.py`. PNGs copied into `08_paper_i3da_2026/`. Rerun 2026-05-29 confirmed numbers unchanged (deterministic), so no result-text corrections were needed.

## Voice rest handling (latent-state policy)
Inactive voices hold their last computed $(x,y,z)$. Avoids positional jumps at re-entry; maintains spatial figure coherence during partial voicing.

## Paper framing
- **Single configuration** (one well-defended patch). Alternative patches reserved for thesis.
- **Three-level compositional model** (L1 patch design / L2 score writing / L3 rule execution) introduced in §III.D. Composer owns L1 and L2; algorithm owns L3. See [[research-framework-three-levels]].
- **Tintinnabuli analogy** (Pärt) for L1→L3 derivation.
- **N=1 case study**, no listening test (deferred to thesis).

## Canonical case-study score (confirmed 2026-05-28)
`03_parameter_space_mapping_pipeline/data/musicxml/quartetto archi i3da.musicxml` is THE paper score. Produces 52 CSV rows = 13 chord events (odd bars 1,3,…,25) × 4 parts. p_mid=64.5, p_range=43. Output: `outputs/quartetto_i3da_timeline.csv`. Regenerate via `run_paper_pipeline.py`; Fig.3 via `plot_paper_snapshots.py`. (Earlier `quartet.musicxml`/`quartet2.musicxml` are NOT the paper score — 16 events each.)

## ⚠️ CORREZIONE 1 nov 2026: la "riproducibilità verificata" del 29 maggio era falsa
I CSV canonici (`outputs/quartetto_i3da_timeline*.csv`, `Partiture/quartetto_descriptor_table.csv`) vengono da una lettura **con la cache di music21**: dopo `chordify`, il diminuendo di b. 25 ricaricato dalla cache ha offset 0.0, quindi `_add_hairpin_events` genera una rampa fantasma pp→p (target fisso del diminuendo) da 0 a 24 s che copre il mp di b. 7. Velocità sbagliate negli eventi 2–6 (0.292, 0.333, 0.375×3 invece di 0.25, 0.25, 0.5×3). Le velocità "a gradini" della prima esecuzione, che qui sotto erano chiamate difetto, sono **quelle giuste** (la partitura ha pp a b.1 e mp a b.7, nessun crescendo). Fix: `converter.parse(..., forceSource=True)`; patch pronta in `08_paper_i3da_2026/i3da edit 1 Novembre - materiali/patch_pipeline.diff` (non ancora applicata al repo), dati corretti in `.../dati_corretti/`. Valori corretti: media x −0.409, compressione 0.778 (22%). Vedi [[project-i3da-review-1]].

## (storico, superato) Reproducibility verified (2026-05-29)
- Pipeline is **deterministic**: 3 consecutive + clean-state (`__pycache__` cleared, `PYTHONHASHSEED=0`) runs byte-identical for both timeline and descriptors. **Gotcha:** a stale `.pyc` can make the *first* run after a code edit emit wrong (stepped) velocities — clear `__pycache__` before any reproduction run.
- `run_paper_pipeline.py` now **also exports the chord descriptor table** (the table annotating Fig.3): `--descriptors PATH`, default `<output_stem>_descriptors.csv`. Canonical path: `08_paper_i3da_2026/Partiture/quartetto_descriptor_table.csv`. Previously this table was generated outside the pipeline (reproducibility gap, now closed).
- ~~Confirmed velocities ramp across hairpins~~ FALSO (vedi correzione 1 nov): la rampa veniva dal bug della cache; nell'estratto non c'è nessun crescendo. Excerpt tension range is only $t\in[0.1,0.4]$ (max 0.392 at b.19); high-dissonance regime never exercised (now declared in §IV Scope).
- Case-study numbers confirmed on canonical data: b.19 cello (A2, pc9) = (-1.0005, -0.2745, -0.2830) ≈ paper's (-1.00,-0.27,-0.28).

## Tension definition aligned to code (2026-05-29)
Paper §III.C previously claimed $t$ came from music21's `Chord.intervalVector` — **false**: `intervalVector` is used nowhere. `paper_rules.compute_harmonic_tension` does its own pairwise IC computation over *sounding voices* (octave/unison pairs counted in denominator, weight 0). Differs from intervalVector when octaves double (b.19: 0.392 vs 0.40). Text rewritten to describe the real method.

## Open blockers (as of 2026-05-29)
1. **Reproducibility paragraph** in paper still pending a hosting decision (repo URL vs "upon request"). Code export done; only the paper sentence awaits the URL. Fig.1 (paradigms), Fig.2, Table I, Fig.3 all DONE.
2. ~~Fig.2 (TikZ) + Table I~~ DONE 2026-05-28 — synced to current rules (R1: $(\mathrm{pc}_i,p_i,t)\to$ angle+height; R2: distance).
3. ~~Fig.3~~ DONE 2026-05-28 — regenerated from canonical score (13 snapshots, no-radial R1) and `\includegraphics`-ed; PNG copied into paper folder as `fig3_per_chord_snapshots.png`.
4. ~~Scored excerpt~~ DONE — canonical score recorded (see above).

## Paper sections already drafted
- Abstract, Intro (with 5-bullet contributions list)
- §II Related Work (4 subsections including "The Gap")
- §III Design Foundations + Pipeline diagram (TikZ, complete)
- §III Score Analyser (per-voice + chord-level descriptors)
- §III CRE with three-level model + R1/R2/R3 rule definitions + Table I + voice-rest handling
- §III Output Layer
- §IV Case Study (finalized 2026-05-29). Now 4 subsections: A Material / **B From Score to Spatial Stream** (new A→Z workflow) / C Results / D Scope. Real data, b.19 A–B♭ clash, b.15 "one of the loudest", Scope declares $t\in[0.1,0.4]$.
  - **Demo workflow (confirmed by user 2026-05-29):** quartet composed; 25-bar excerpt = **13 homorhythmic block chords**; 4 parts via **sampled playback** (not live recording) as 4 Atmos object stems in **Nuendo**; MusicXML → `run_paper_pipeline.py` (R1→R2→R3, offline, deterministic) → per-object (x,y,z) timeline (13 stepwise updates/voice, held between onsets — NOT continuous trajectories) → ADM-OSC to Nuendo **triggered by DAW transport, wall-clock aligned** (via `send_adm_osc.py`, `/transport/play`) → Dolby Atmos renderer.
  - **Two-path caveat (do NOT conflate in the paper):** the continuous **MTC-chase** script `mtc_sync.py` uses the **legacy** `build_spatial_timeline`+JSON rules, NOT `paper_rules` R1→R2→R3. So "R1→R2→R3 continuously MTC-locked" is false today. Paper describes trigger-aligned streaming; MTC mentioned only as a live-performance option. Also: z geometry is $[-1,1]$ but OSC dispatch clamps height to $[0,1]$ for Nuendo/Atmos.
  - **Case-study structure modeled on:** SSMN (Ellberger/Toro Pérez — names the piece + production chain) and ADM-OSC I3DA paper (use-case + audio/metadata flow).
- §V Discussion (finalized: "Four limitations" count fixed; future work)
- §VI Conclusion (finalized: closing invitation to write/share L1 patches / public library) + Acknowledgment

Related: [[research-framework-three-levels]], [[research-framework-conceptualization]], [[project-conferences-2026]]

## Opzioni aggiunte l'8 ottobre 2026 (per il quartetto della presentazione)
`run_paper_pipeline.py --hold-common-tones` (voce con stessa nota/doppia corda dell'evento precedente tiene la posizione: pedale ancorato, note comuni ferme) e `--double-stops` (tutte le note delle doppie corde in t, p_bar e registro; posizione dalla nota acuta). Default spente: paper identico al canonico byte per byte. `apply_pipeline` ha il parametro opzionale `analysis_voices`. Corretto in `rule_engine._build_part_to_object_map` il match "violin ii" ⊃ "violin i". Il difetto delle velocità "a gradini" al primo run (vedi Reproducibility) si è ripresentato una volta l'8 ottobre: confrontare sempre col canonico.

**6 nov 2026:** la causa del "bug della cache" non è la cache ma leggere gli offset dopo `chordify`; corretto, output identici. Vedi [[project-i3da-test2-accordi]].

## Dettaglio spostato dall'indice MEMORY.md (11 nov 2026)
pipeline R1→R2→R3; ⚠️ 1 nov: CSV canonici del 29 mag sbagliati (bug cache music21), serve forceSource=True; 6 nov: causa vera = offset letti dopo chordify, corretta

## Score Analyser, passi prima del CRE (spiegati a Lorenzo il 13 nov 2026, dal codice)
parse forceSource → tempo spans (60 bpm se manca) → dinamiche per parte prima di chordify (tabella velocity; forcelle campionate ogni 0,25 quarti, cresc. sempre verso ff, dim. sempre verso p, a prescindere dalla dinamica d'arrivo scritta) → parti → oggetti ADM per nome → intervalli per voce in secondi (bicordi: nota acuta) → chordify = eventi (ogni attacco in qualunque voce) → registro globale p_mid/p_range → per evento voci attive (pausa = posizione tenuta) → descrittori t, v̄, p̄ (nel codice calcolati dentro apply_pipeline, concettualmente sono analisi). Da verificare che il paper dichiari: forcelle verso ff/p, default 0,5 e 60 bpm, nota acuta dei bicordi.

## Origine dei pesi di dissonanza (chiesto da Lorenzo il 13 nov 2026)
Nessuna fonte esterna: scelti nel progetto, dichiarati nel paper come "compositional choice (L1), not a perceptual measurement" (tab:weights). Nelle note della review (verifica_revisore.md, MINOR 1) l'ordine coincide con la Series 2 di Hindemith, tranne il tritono (0,85, subito sotto il semitono; Hindemith lo mette a parte). Il criterio con Hindemith NON è entrato in main.tex. Nelle classifiche percettive (Malmberg 1918, Huron 1994) il tritono sta sotto seconde/settime: il nostro 0,85 è la scelta più personale, da difendere come compositiva.
