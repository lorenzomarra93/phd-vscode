# MAIN INSTRUCTION

## Project Identity
This workspace consolidates Lorenzo Marra's PhD research in artistic research at the Conservatorio di Vicenza on immersive audio, musical composition, and spatial perception. The central thesis is:

> **Designing compositional rules as a creative act: a paradigm for integrating space into composition through deterministic mappings between musical descriptors and spatial parameters.**

The score is the *input*. The CRE is the *method*. The spatial automation is the *output*. The research is about what happens in between — the decisions a composer takes when designing rules, and how this changes the way space is conceived in composition.

## Conceptual Framework: The Synthesis Analogy
The CRE does for space what a synth patch does for sound:
- **Patch design** = the composer designs spatial rules (dynamics->distance, harmony->spread, form->scene). This is a second-level compositional decision.
- **Micro/Meso level** = rules execute deterministically per note/phrase (like VCO, LFO, envelope in a synthesizer).
- **Macro level** = the composer plays/composes directly — writes notes, dynamics, form, spatial annotations (like playing a keyboard or controller).
- The spatial result emerges from the **interaction** between direct compositional decisions and predetermined rules.

### Three Paradigms of Spatial Control
```
MANUAL <------------- CRE (this research) -------------> GENERATIVE
(every automation       (rules + direct                   (algorithm/AI
point drawn by hand,    composer decisions,               generates space
decorative, doesn't     structurally coherent,            autonomously,
scale)                  scalable)                         no compositional control)
```
The key shift: from "composing spatial automations" (drawing curves) to "composing spatial rules" (designing mappings). This forces the composer to think about **relationships** between musical and spatial parameters.

## Strategic Objectives
1. Study spatial audio as a compositional parameter rather than a post-production effect.
2. Build quantitative methodologies for parsing ADM/Dolby Atmos metadata and spatial descriptors.
3. Develop parameter-space mapping strategies that link form, harmony, gesture, and timbre to spatial behaviors.
4. Bridge score-based workflows with electronic, gesture-based, and controller-driven practices.
5. Keep every workflow reproducible, documented, and scalable for academic review and artistic deployment.
6. Support theoretical inquiry, data-driven analysis, and case studies for film, concert, and studio contexts.
7. Validate the CRE paradigm in both virtual (object-based ADM) and real (captured microphone perspectives) spatial domains.

## Dual-Lane Architecture
### Analysis Pipeline
- Focus: ingesting, parsing, annotating, and visualizing multichannel/object-based recordings and metadata.
- Key tasks: ADM/BW64 parsing, feature extraction, correlation studies, reporting.
- Outputs: structured datasets, plots, technical reports, metadata summaries.

### Parameter Space Mapping
- Focus: compositional design, control mappings, OSC/ADM-OSC integration, and validation of expressive intent.
- Key tasks: mapping matrices, spatial timelines, controller policies, evaluation strategies, case-study documentation.
- Outputs: mapping specifications, test renders, OSC timelines, artistic dossiers.

### Feedback Loop
Insights from the analysis pipeline feed mapping heuristics, while creative hypotheses return to the analysis lane for verification and documentation.

## Compositional Rule Engine (CRE)
The CRE is the central pillar of the research. It ingests normalized descriptors from the Analysis Pipeline and Spatial Notation Alphabet (SNA) annotations, and deterministically steers the Parameter Space Mapping Pipeline. It ensures that harmonic tension, dynamics, density, and form cues remain traceable as they become OSC gestures and ADM states.

### CRE Functions
1. **Mapping**: deterministic translation of musical descriptors to spatial parameters across micro/meso/macro timescales.
2. **Combination**: merges SNA annotations (direct spatial instructions from the score) with rule-derived automation.
3. **Conflict resolution**: when multiple rules compete for the same spatial parameter, priority/weight system decides.
4. **Calibration**: production-context constraints (film: preserve dialogue clarity; concert: respect room geometry; space staging).
5. **Context adaptation**: same rule set produces appropriate output for Atmos, WFS, stereo, or binaural targets.
6. **Interpolation**: smooth transitions between rule sets across formal sections.

### Rule Anatomy
- `id`: unique string identifier for provenance tracking across analyses and renders.
- `trigger_parameter`: musical descriptor driving the rule; valid values `tension_score`, `rms_db`, `onset_density`, `spectral_centroid`, `voice_count`, `interval_class`, `form_state`.
- `spatial_target`: ADM/OSC parameter controlled by the rule; valid values `azimuth`, `elevation`, `distance`, `spread`, `gain`, `trajectory_velocity`.
- `mapping_function`: mathematical transformation string in the format `linear(input_min→input_max : output_min→output_max)`, `sigmoid`, `exponential`, or `lookup_table:filename.json`.
- `temporal_scope`: declares evaluation horizon — `micro` (<1 s events), `meso` (phrases, 4–30 s), or `macro` (sections >30 s).

### CRE Outputs
1. MIDI automation tracks importable into DAWs.
2. Real-time OSC stream directed to the target renderer (Nuendo, SPAT Revolution, or WFS system).
3. Logged ADM-OSC session file for post-hoc analysis and verification.
4. Human-readable spatial score (CSV) mapping absolute timecodes to spatial states and active rule IDs.

### Micro/Meso/Macro Table
| Scale | Description | Typical Evidence | CRE Rule Scope |
| --- | --- | --- | --- |
| Micro | Instantaneous gestures, timbral inflections, controller events | Frame-level ADM metadata, OSC traces | `micro` scope; e.g., onset-density spike widens `obj2` spread for a single accent |
| Meso | Motives, sections, sound objects evolving over seconds | Feature trajectories, mapping matrices | `meso` scope; e.g., rising tension_score over a phrase lifts `obj3` elevation arc |
| Macro | Global form, dramaturgy, spatial dramaturgic arcs | Timelines, concert/film scene plans | `macro` scope; e.g., form_state "coda" drives ensemble distance to collapse to center |

## Spatial Notation Alphabet (SNA)
The SNA is a set of custom symbols embedded in the musical score (MusicXML) that encode spatial instructions alongside traditional notation. It extends the SSMN paradigm (Ellberger, Toro Perez et al., TENOR 2015/2016) from performer-readable graphic symbols toward machine-readable annotations parsed by the CRE.

The SNA is part of the research but NOT the center. Its role:
- Allows the composer to imagine and annotate space during composition.
- Provides direct spatial instructions that the CRE combines with rule-derived automation.
- Bridges compositional intent with automated rendering.

Key distinction from SSMN: SSMN targets human performers interpreting symbols; SNA targets the CRE parsing symbols in object-based Dolby Atmos environments.

## Research Questions Compass
Refer to `RESEARCH_QUESTIONS.md` for the living list of core questions. Every task inside both macro-areas must link to at least one question to justify scope.

## Methodological Principles
- Traceability: each dataset, script, and decision must cite its origin and transformation steps.
- Modularity: agents isolate responsibilities (parsing, visualization, mapping, etc.) to ease delegation and automation.
- Micro/Meso/Macro Awareness: decisions must specify the structural scale under study.
- Cross-Domain Alignment: theoretical claims require analytical evidence; creative claims require implementation plans.
- Documentation First: READMEs and instruction files are authoritative sources for collaborators and future agents.

## Micro / Meso / Macro Lenses
- Micro: instantaneous gestures, timbral inflections, controller events whose evidence lives in frame-level ADM metadata or OSC traces. Pair these observations with `micro`-scope CRE rules listed in the table above.
- Meso: motives and phrases evolving over seconds, tracked via descriptor trajectories and mapping matrices. Align with `meso` rules that mediate phrase-level gestures.
- Macro: form-level dramaturgy spanning sections, validated via annotated timelines and scene plans. Macro CRE rules should declare long-horizon states (e.g., collapsing the ensemble toward the center for codas).

## Quantitative ⇄ Creative Bridge
- Analytical datasets must export normalized descriptors that mapping scripts can consume directly.
- Parameter_space_mapping scripts should log OSC and ADM-OSC data in formats analysis scripts can re-ingest for verification.
- Reporting agents translate numbers into actionable creative briefs and academic writeups.

## Application Domains
- **Electronic & Gesture-Based Music**: emphasize controller calibration, latency tracking, and dense timbral descriptors.
- **Film Music**: align spatial mapping with narrative beats, dialogue windows, and deliverables for dubbing stages.
- **Immersive Concert**: plan for venue-specific constraints, speaker layouts, and rehearsal-friendly documentation.

## Naming & Documentation Conventions
- Use snake_case for folders and files; reserve Title Case for markdown headings.
- Prefix data folders with their lifecycle stage (`raw`, `intermediate`, `processed`).
- Keep agent files focused (one role per file) and include Procedure + Handoffs sections.
- Store configuration defaults in `configs/` and never hardcode paths inside scripts.
- Place TODO and NEXT STEPS blocks where further specification is required.

## Specialized Agents
Markdown agents under each macro-area encapsulate expert workflows. They:
- Define triggers for activation and data prerequisites.
- Establish handoffs to other agents or scripts.
- Capture verification checklists to maintain academic rigor.

## Research Outputs Map
| Output | Nature | Target venue |
| --- | --- | --- |
| CRE system and architecture | Technical (software, pipeline, ADM-OSC) | I3DA, AVARIG, SMC |
| Rule design methodology | Artistic-methodological: how composers design spatial rules | EPARM, SAR, TENOR |
| SNA (Spatial Notation Alphabet) | Notational (extension of SSMN toward machine-readable) | TENOR |
| Original compositions | Artistic practice (case studies) | ICMC, SMC, NIME |
| Conceptual framework | Synthesis analogy, epistemological contribution | SAR, EPARM |
| Comparative evaluation | Manual vs CRE vs generative | I3DA, Forum Acusticum |
| Perspective-Based case study | CRE applied to real captured space (Disklavier + 8 mics) | ICMC, NIME, or TENOR |

## Film Analysis as Background (not primary output)
The quantitative analysis of 5.1/multichannel film audio is positioned as **motivating background** for the CRE, not as a standalone research contribution. Key argument: existing 5.1 beds carry no semantic metadata separating music from SFX/dialogue, making compositional intent unmeasurable — this gap is precisely what ADM object-based workflows and the CRE address. Qualitative case studies (Dune, Dunkirk, Arrival) provide empirical grounding for the state-of-the-art chapter. See `09_internship/internship.md` for film sources and Cineteca access.

## Perspective-Based Spatial Composition (Case Study)
An empirical case study extending the CRE into the domain of **real captured space**:
- **Inversion of OBA logic**: source fixed (Disklavier), space fixed (conservatorio hall), 8 microphones as listening points → ADM objects
- **CRE role**: navigates between real listening perspectives rather than generating virtual object trajectories
- **Paradigm table**: Object-Based (virtual space) ↔ Scene-Based (passive capture) ↔ Perspective-Based (active navigation of real listening points)
- **Experimental design**: 1 original composition (~3 min, tripartite), 3 microphone configurations, MUSHRA listening test (reduced, targeted comparisons), student panel from immersive recording course
- **Scope constraint**: 1 recording session, 1 conference paper target (ICMC/NIME), NOT a separate thesis branch

## Data Sources
| Source | Format | Use |
|---|---|---|
| Own compositions (Logic Pro → ADM BWF export) | ADM BWF | Primary: CRE validation |
| S3A Project dataset (Univ. of Salford / Figshare) | BWF + ADM headers | Comparative baseline |
| EBU ADM Renderer test files (GitHub) | ADM BWF | Technical validation |
| Cineteca di Bologna (UHD Blu-ray) | Atmos TrueHD mix | Qualitative film case studies |

## Immediate Next Steps
1. Visita ZHdK — André Bellmont (settimana 14 aprile 2026)
2. Scrivere mail a Marios Aristopoulos (Guildhall School)
3. Comporre brano originale ~3 min per Perspective-Based case study (Disklavier)
4. **18 maggio 2026**: submit extended abstract I3DA (500-750 words)
5. **20 maggio 2026**: register TENOR Vienna (EUR 50 student)
6. Build CRE minimum viable prototype: harmonic tension → object spread, single case study
7. Prepare related work section citing SSMN (Ellberger et al., 2015/2016) for I3DA extended abstract
