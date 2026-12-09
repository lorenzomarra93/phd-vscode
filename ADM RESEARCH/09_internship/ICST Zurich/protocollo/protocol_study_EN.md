# Protocol for the ICST study

**Version 1.0 · 30 November 2026 · Lorenzo Marra**
Research: *Timbre Analysis as a Tool for Composing Immersive Space* (ICST, ZHdK, 2 November 2026 to 29 January 2027).

I wrote this protocol before the first sketch. It fixes what I observe and how I record it, and it states in advance what will count as an answer. Changes go at the end, with date and reason; earlier text stays.

## 1. Question

What changes in composing space when a rule proposes relations between sounds from their timbre? When should I follow the rule, adjust it, or reverse it?

- **Q1.** Can the link between timbral distance and spatial distance, in agreement or in contradiction, be heard, and does it help me compose? With which materials?
- **Q2.** What does the analysis make me hear that I had missed, and where does it fail?
- **Q3.** Do the relations survive a move to another room?

## 2. What stays fixed

- **One rule.** Timbral distance becomes spatial distance, with a sign. In agreement, similar sounds move closer; in contradiction, they move apart. Extent and distance from the listener stay outside this study.
- **One tool.** *Timbre and space* (REAPER, Python, a JSFX panel), copied on 30 November into `strumento_v1_2026-11-30/` with SHA-256 checksums. The code does not change unless a bug blocks a sketch; any fix goes into section 10 and into the log, as evidence for Q2.
- **Starting values of the panel** (labels in Italian): Rule (*Regola*) ±0.8; Strength (*Forza*) 0.6; Transition 300 ms; Sensitivity 0.75; Hold (*Tenuta*) 2000 ms; axes brightness (X), noisiness (Y), density (Z); categories (*Categorie*) on; pitch-normalised brightness; angle only: off (v1.2 values of 1 December; before, Hold 500 ms and Z attack). Changing these while composing is a compositional choice, and the automatic log records it.
- **Material:** modular synthesis (the ICST Serge and my own system), mono dry stems. For each sound I note the main patch settings.
- **Working position:** the 17-channel composition studio, listening from the centre.

## 3. What I compose

Three sketches of one to two minutes, then a study of six to eight minutes built from them. One REAPER project per sketch.

- **(a)** timbre held, space changing: isolates space;
- **(b)** timbre and space changing together, in agreement or in contradiction;
- **(c)** timbre changing, space held: isolates timbre.

## 4. Decision log

The unit is one run of *Apply* (*Applica*) on a time selection. The script records the time (`quando`), the controls, the agreement index before and after, and the displacement, in `timbro_spazio_analisi/registro/registro.csv`. I add one line to `studio_dati/registro/registro_decisioni.csv`, keyed on `quando`:

- **decision:** *kept* (the proposal stays as it is); *adjusted* (I edit the curves by hand, or change Strength or Sensitivity and run again); *reversed* (I flip the sign of the rule); *discarded* (I return to the base with *Restore*);
- **reason**, from this list:
  - M1 inaudible: the proposal makes no audible difference;
  - M2 too strong;
  - M3 the analysis is wrong: the measure says one thing, my ear another;
  - M4 formal choice: here I want something else, for the form;
  - M5 limit of the room or of the rendering;
  - M6 other, described;
- **note:** one free line. For *kept* the reason is optional; the note says what I hear.

## 5. Diary

After each session, ten minutes, with three fixed questions:

1. What did I hear that I did not expect?
2. Where did the analysis show me something I had not heard, and where did it fail?
3. What will I change next time?

One file per day in `studio_dati/diario/`.

## 6. Control

Two passages, one in agreement and one in contradiction. Each exists in three versions built on one base:

- **hand:** the base, written without looking at the analysis (panel closed, no *Show*);
- **rule:** the base after *Apply* with the starting values and the sign of the passage, untouched;
- **random:** the base plus a random displacement of equal size (equal mean displacement per source, equal change times, random direction, seed recorded).

All versions are rendered at equal loudness under neutral codes, and the key stays in a separate file until the listening session. I will write the script for the random version by 20 December; it leaves the tool untouched.

## 7. Listening with colleagues (January)

- Four to six ICST colleagues who did not work on the piece, one or two at a time, in the centre of the studio, about thirty minutes each.
- Eight excerpts of 10 to 60 seconds: the six control versions and two passages from the study, in random order. Listeners do not know which version they hear.
- For each excerpt, three questions answered in writing before any discussion:
  1. How many distinct sounds do you hear?
  2. As the sound changes, do the positions change with it, against it, or without relation to it? (with / against / no relation / not sure)
  3. In one or two sentences, what happens in the space?
- A free discussion follows, recorded with consent. Answers carry anonymous codes (P1 to P6).

The format follows Sharma, Zotter and Frank (2014).

## 8. What I expect, and what would prove me wrong

The analysis is descriptive: counts and examples, no statistical test, and a small sample declared as such.

- **Q1.** I expect the *rule* versions to receive more "with" or "against" answers than the *random* versions. If both receive similar answers, the rule produces no audible relations with this material at these distances.
- **Q2.** I expect more adjustments and reversals in passages in contradiction than in passages in agreement, mostly for M2 and M4 (expectation A4 in the paper). A majority of M1 would prove me wrong: the rule would be too weak to be useful.
- **Q2.** Entries marked M3 show where the analysis fails, and with which materials. I have no expectation here; the result is a list.
- **Q3.** In each further room I first play the study unchanged. Then I may retune only the global controls (Sensitivity, Strength) and the room's decoding, and I note every change. I expect the relations to remain recognisable after global retuning alone. If I have to rewrite passages, the room becomes a co-author of the piece.

## 9. Where the data are

`ICST Zurich/studio_dati/`:
- `registro/`: after each session, a copy of each project's automatic log, plus `registro_decisioni.csv`;
- `diario/`: one file per day;
- `render/`: coded versions and `chiave.csv`;
- `ascolto/`: answer sheets, consent forms, notes.

Weekly backup.

## 10. Changes

| Date | What changes | Why |
|---|---|---|
| 30 Nov 2026 | First sketch: material from *Otto archi*, a Max synth (8 oscillators, one output per voice, `Max/otto_archi/`), instead of modular synthesis. | I want to compose today; the synth logs its parameters next to the audio, so the reason given in section 2 (known parameters) still holds. |
| 30 Nov 2026 (2) | The first sketch uses *Otto grani* (granular synthesis on pitched samples, `Max/otto_grani/`) instead of *Otto archi*. | I want sample-based material. Synthesis parameters are still logged (with each sample's pitch and gain), but the timbre of the files is not a known parameter: checking the analysis against known values (Q2) covers Morph, Spread and Brightness, not the samples' own timbre. |
| 30 Nov 2026 (3) | The first sketch uses *Otto nastri* (long phase-aligned grains, varispeed, a spectral passage between two samples with `fluid.audiotransport~`, `Max/otto_nastri/`) instead of *Otto grani*. | I want a stiller, tape-like sound and a passage between two timbres. The amount of passage (interpolation per voice) is a known, logged parameter: it gives the rule a composed and measurable timbral difference between voices. |
| 30 Nov 2026 (4) | Alongside *Otto nastri* there is *Otto armonici* (additive synthesis from the harmonics of the two samples, `Max/otto_armonici/`); a sketch may use either, and the parameter log records which. | With grains the cello kept ~2.3 dB level hops. The harmonics are measured and logged: for Q2 the timbre becomes a known parameter. |
| 1 Dec 2026 | *Timbre and space* v1.1: pitch (f0, in octaves between 50 and 1500 Hz) becomes a fifth quality that can be chosen as the X, Y or Z axis; a pitch change of at least one semitone opens a new state even without an attack. The four timbre qualities do not change. Files in `pipeline/` and `reaper/`; the copy in `strumento_v1_2026-11-30/` stays as it was. | The Max instruments send 8 voices at different pitches, and v1 missed pitch changes without an attack (Slop, stepped glissandi): in sketches with *Otto archi* states were missing. This is data for Q2: with referred brightness, pitch and colour are two separate axes chosen by the composer. |
| 1 Dec 2026 (2) | *Timbre and space* v1.2: the qualities are brightness, noisiness, attack (now the temporal centroid) and event density (attacks per second over 3 s); pitch and dynamics (K-weighted loudness) stay available as axes; fine shape is dropped. Three categories per quality, on by default. Panel: space in 3D, groups removed, REAPER sliders hidden. Default hold 2000 ms. Copy of v1.1 in `strumento_v1.1_2026-12-01/`. **Last change to the tool before the December sketches.** | The v1.1 qualities described the note, not the form. The criterion comes from McAdams (1989): a dimension can carry form if it splits into a few recognisable categories. The four are nearly independent and match the controls of the material (filter, noise, envelope, clock), so I can write in them knowing what the rule will do. Categories bring back the same layout when a material returns; the longer hold moves the motion to the scale of the phrase. Data for Q2. |
| 2 Dec 2026 | Pilot before the sketches: aggregation / separation, one quality at a time, 16 versions (rule ±0.8 and random ±), in `studio_dati/prova_aggregazione_2026-12-02/`. The *random* version of block 6 is written (`pipeline/caso.py`, `reaper/timbro_spazio_caso.lua`); the tool does not change. | Before the sketches I need to know which qualities produce audible groups. The simulation shows that high and low must sit in the extreme categories and that the minimum hold delays the groups by up to 2 s: data for D2. |
| 2 Dec 2026 (2) | The pilot becomes **test P1**: brightness and noisiness, positions written by hand in three layouts (C0 co-located, A agreement, X contradiction) on a ring of eight loudspeakers, 48 trials in two blocks, pre-registered decision criteria. Material and Word protocol in `studio_dati/prova_P1_2026-12-02/`; it replaces `prova_aggregazione_2026-12-02/`. The tool does not change. | With rule and random versions the layouts change over time and depend on the controls: a negative result would not tell whether the relation or the tuning failed. Fixed layouts at the extremes isolate the relation; X, a permutation of A, controls for the directions. |
| 2 Dec 2026 (3) | Test P1 **version 1.1**: the four sounds start together; the main question becomes a choice (one mass / similar sounds together / neighbours together / one pair / four voices); criteria C1 groups, C1b opening, C2 relation, C3 stability as agreement between blocks. Positions, order and key as in 1.0. Folder `studio_dati/prova_P1b_sincroni_2026-12-02/`. | In the three practice trials with independent onsets the pairs always held together and separation did not follow space: the starting point was already "many" and the pair scale was at ceiling. With synchronous onsets the test starts from "one" and asks whether space opens the sound, and along which line. Change decided before any T trial. |
| 3 Dec 2026 | *Timbre and space 2 · carrier*, a **new plugin next to** v1.2 (`reaper/timbro_spazio2*`, `pipeline/timbro_spazio2.py`, working folder `timbro_spazio2_analisi/`): descriptors are patched with cables into two rules, Distance and Follow, each with its own weights; one track acts as carrier (automatable) and the others follow it on a delayed leash (coupling and delay set by similarity); the timbre map only displays. Same analysis as v1.2. **v1.2 remains the tool for the December sketches and for P1**; v2 does not enter the study without a new row here. | I want to choose which descriptors act on which rule, and to give the group a guide: one track the others follow, or not, according to timbre. The delayed leash makes similarity audible as distance *and* as time (a canon in space, §108–109). Keeping it separate protects the data already collected. |
| 3 Dec 2026 (2) | *Timbre and space 2*, **simple version** replacing the modular one (archived in `reaper/archivio/v2_moduli_2026-12-03/`): four descriptors (spectral overlap, dynamics in LUFS, centroid or f0, noisiness) with plugs and weights, one rule (Distance), carrier on or off with a maximum delay; minimum hold and transition as in v1.2; a CALCULATE button in the panel through the script `timbro_spazio2_ascolta.lua`. **v1.2 remains the tool for the December sketches and for P1.** | The modular version was hard to read: better to start from few qualities and one rule, and add the rest only if needed. |
| 7 Dec 2026 | *Timbre and space 2* **v2.2**: the Rule control can be automated; the script reads its envelope over time (`regola.csv`) and the rule applies point by point, with and without carrier. With a constant rule the result is identical to v2.1. Copy of v2.1 in `archivio/v2.1_prima_regola_curva_2026-12-07/`. v1.2 does not change. | I wanted to move from agreement to contradiction within one passage: the script read only the value under the edit cursor, so the automation had no effect. Without this the shape of the rule over time (§4.9) cannot be composed. |
| 8 Dec 2026 | *Variable link* **v2.1** (`legame_v2_regola.lua`, same panel): One/Many window on similarity instead of the Sensitivity around the selection mean; causal link with a time to join and a time to split instead of the 1 s centred smoothing; places of the two sources with distance and height, taken from the encoder at the first run (before, radius was always 1 on the horizontal plane); warning on identical signals. `differenza_spettro.py` gets a `--liscio` option (default 1 s, so v1 and the 18 Nov panel are unchanged). Copy of v2 in `archivio/legame_v2_prima_v2.1_2026-12-08/`. | REAPER test of 8 December (video): the most different sounds never fully separated (measure floor 0.28), Sensitivity depended on the selection, space moved about 0.5 s before the timbre, and the rule always pushed the sounds to the edge instead of respecting their starting positions. Basis of the coming timbral accumulation/rarefaction. |
| 8 Dec 2026 (2) | *Variable link* **v2.1b** (`legame_v2_regola.lua`): a source at the centre of the encoder (distance < 0.05) is no longer taken as a place; if both places are at distance 0 the script offers to set them to 1; the console says on which track the encoder X/Y/Z curves are written and how many points. | First v2.1 run in REAPER: the encoder sources were at the centre (lanes deleted), the script stored distance 0 for both, the two sounds stayed in one point and the encoder curves were flat; only the hidden panel curves moved. |
| 8 Dec 2026 (3) | *Timbre and space 3* (`timbro_spazio3_pannello.jsfx`, `timbro_spazio3.lua`, `pipeline/timbro_spazio3.py`), a new tool next to the frozen v1.2 and v2: single-sound module (continuous descriptors → Left/Right, Back/Front, Elevation around the automation, fixed neutral point, one shared map, excursion per sound, Strength) and group module (rule 1 as in variable link v2.1 extended to 8 sounds, Sensitivity = centre of the Many/One window, times to join and split, carrier). Hold and Transition removed (no states). Not yet used in the sketches. | Lorenzo's sketch and answers of 8 December: keep the single-sound map apart from the group form; accumulation/rarefaction from v2.1. |
| 8 Dec 2026 (4) | *Timbre and space 3*: warning when the group is on, module 1 is off and all sounds sit at the same point of the automation (Yes = turns module 1 on). Results unchanged. | Lorenzo's first test in REAPER: flat curves with the group alone and the sounds at the centre. |
| 8 Dec 2026 (5) | *Timbre and space 3* **v3b**: with module 1 off the group starts from the curves currently on the encoder (for example the timbre result), not from the base automation; the start is saved and reused until the curves change, so the group does not stack on itself. The module-1 base stays. In the log: version 2026-12-08-v3b, mod1 = 0. | Lorenzo's request: use the group alone on top of curves already written. |
| 8 Dec 2026 (6) | *Timbre and space 3*, panel: **Preview** (left, writes nothing) and **WRITE** (right, writes) buttons replace Show/Apply + CALCOLA; from Actions = WRITE. Calculations unchanged. | Lorenzo's request: more intuitive controls. |
| 8 Dec 2026 (7) | *Timbre and space 3* **v3c**, module 1: elevation never below the listener (Z ≥ 0), Elevation calibration 0 by default; descriptor on/off with one click; brightness always relative to f0 and f0 as a separate descriptor (relative/absolute choice removed); “neutral” → calibration, map cross → Central Axis. The per-sound “excursion” slider is now called “strength”. | Lorenzo's requests; the ICST encoder does not go below the listener. |
| 8 Dec 2026 (8) | *Timbre and space 3* **v3d**: descriptor 7 **envelope** (K-weighted level over 5 ms, 200 per second; follower with instant attack and a **Release** of 5–1000 ms, default 150, in the panel; no smoothing or held values, it keeps falling in silences). With the envelope on an axis the grid step drops from 0.05 to 0.01 s (up to a 40 s selection). Log: rilascio_ms column. Shared memory relaid (fixes the overlap between pairs and carrier beyond ~1900 points). | Lorenzo, alternating percussive sounds: attack in front, tail behind; per-event descriptors do not move anything inside the hit. |
| 8 Dec 2026 (9) | *Timbre and space 3* **v3e**: module 3 **rhythm**, separate and independent of spectral overlap, after the group. Rhythmic similarity = correlation of the 200-per-second envelopes over the Window (default 0.5 s, past only), mapped to 0…1 (together 1, independent 0.5, alternating towards 0). Rule (automatable), Strength, Sensitivity 0.5, Join and Separation 0.3 s; no carrier. Panel 890 px with the Rhythm band; rhythm column in the table; log with 7 new columns. Module off by default: earlier calculations do not change. | Lorenzo: “rhythm as a separate module, independent of spectral overlap”. Not a new rule: rule 1 with another similarity measure (the synchrony of 16 Nov). |
