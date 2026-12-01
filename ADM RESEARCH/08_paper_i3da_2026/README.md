# I3DA 2026 — Paper Workspace

**Submission #16** — *"Score-Driven Spatial Automation: A Rule-Based Pipeline for Object-Based Audio Composition"*
**Conference:** I3DA 2026, Venezia, 19–22 nov · **Indexing:** IEEE / Scopus / WoS
**Status:** abstract accepted (strong accept, score 3) — full paper required.

## Key dates

| Step | Date |
|---|---|
| Full paper submission | **2026-05-18** |
| Author notification | 2026-06-18 |
| Early bird (author cut-off) | 2026-07-10 |
| Conference | 2026-11-19 / 22 |
| Camera-ready (IEEE) | 2026-12-04 |

## Files

```
08_paper_i3da_2026/
├── paper.tex          IEEE conference template, structured with TODOs
├── references.bib     ~30 curated entries (standards, related work, tools)
├── figures/           output figures (PDF/PNG)
└── README.md          this file
```

## Paper structure (target ~8 pages)

1. **Introduction** — problem, three paradigms, contribution
2. **Related Work** — addresses reviewer feedback #1 (literature comparison)
3. **Conceptual Framework** — synthesis-patch analogy, micro/meso/macro
4. **System Architecture** — pipeline, score analyser, CRE, ADM/OSC output
5. **Proof-of-Concept** — 1-min string quartet demonstration
6. **Discussion & Future Work**
7. **Conclusion**

Reviewer feedback #2 (highlight personal contribution) is addressed in the gap statement at the end of §II.

## Workflow (12-day plan)

| Day | Task | Output |
|---|---|---|
| 1 (06/05) | Skeleton + bib (DONE) | this scaffold |
| 2–3 | Related Work draft | §II ~1 pg |
| 4–5 | Framework + System Architecture | §III–IV ~2.5 pg |
| 6–8 | MVP: implement 1 rule end-to-end on the quartet, generate figures | code + Figs 3–4 |
| 9 | Demo §V + Discussion §VI | ~1.5 pg |
| 10 | Intro + Abstract + Conclusion | §I, abstract, §VII |
| 11 | Revision pass: page limit, IEEE formatting, refs check | clean draft |
| 12 (17/05) | Buffer + submit | submitted (do **not** wait until 18/05) |

## Build (Overleaf or local)

```bash
# local TeX Live / MacTeX
pdflatex paper
bibtex   paper
pdflatex paper
pdflatex paper
```

## Source material in the repo

- Conceptual framework: [`MAIN_INSTRUCTION.md`](../MAIN_INSTRUCTION.md), [`research_framework/`](../research_framework/)
- Bibliography (markdown source): [`06_bibliography/bibliography.md`](../06_bibliography/bibliography.md)
- Score analysis pipeline (in design): [`03_parameter_space_mapping_pipeline/`](../03_parameter_space_mapping_pipeline/)
- CC11 reshaper (working code): [`04_score_automation/`](../04_score_automation/)
- Quartet test material: [`quartet2_cc11.mid`](../quartet2_cc11.mid)
