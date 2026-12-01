# TODO Paper — 2026-05-27

Lista prioritizzata per la sessione di scrittura del paper I3DA 2026 (deadline: **2026-06-01**).

Tier 1 = *must-have* (senza questi il paper non passa review).
Tier 2 = *substance* (rinforzano la difendibilità).
Tier 3 = *polish* (rifinitura finale).

---

## Tier 1 — Figure e Tabella (~4 ore)

### 1. Inserire Fig. 3 reale
- Sostituire il placeholder `\fbox{...}` (righe ~640–648 di `paper.tex`) con `\includegraphics`
- Source: `../03_parameter_space_mapping_pipeline/outputs/fig3_per_chord_snapshots.png`
- Eventualmente rifinire in matplotlib se i font sono piccoli per la stampa IEEE single-column
- Verificare che caption + figura siano coerenti

### 2. Creare Fig. 1 (tre paradigmi)
- Diagramma in TikZ stile Fig. 2
- Tre colonne: **Manual / Rule-based / Generative**
- Per ciascuna riportare: *input*, *output*, *agency del compositore*, *scalabilità*
- Inserire in §I (placeholder già presente)

### 3. Aggiornare Fig. 2 (pipeline diagram)
I box del CRE descrivono il vecchio modello. Modifiche:
- R1: `(pc_i, t) → 3D voicing` → **`(pc_i, p_i, t, p̄) → 3D voicing`**
- R2: `v̄ → radial scale` → **`v̄ → proximity modulation`**
- R3: ok com'è

### 4. Aggiornare Tabella 1 (`tab:rules`)
- R1 **Inputs**: aggiungere `p_i`, `p̄`
- R1 **Geometric action**: da `3D voicing geometry` a `3D voicing + octave rank`
- R2 **Geometric action**: da `radial scaling` a `proximity modulation`

---

## Tier 2 — Sostanza (~3 ore, +1h se include case study 2)

### 5. Reproducibility paragraph
- Aggiungere alla fine di §III (o come §III.F)
- Bozza: *"All code, the MusicXML score, the descriptor CSV, and an audio render are available at [URL]."*
- Se non hai un URL pubblico: *"available upon request"* o GitHub privato

### 6. Esempio numerico concreto in §V
- Una frase con coordinate reali da `outputs/quartetto_i3da_timeline.csv`
- Bozza:
  > "For instance, at bar 19 the cello (A2, pc=9) lands at (-0.65, -0.18, -0.28): behind the listener (y<0), below the chord's mean elevation (octave-rank), contracted radially by R1 from its consonant position on the unit circle."

### 7. Ammorbidire "perceptual dissonance coefficients"
- **Abstract**: cambiare in `exemplary dissonance coefficients` o `conventional dissonance weights`
- **§III.C**: stesso cambio, e aggiungere:
  > "Alternative weightings — e.g., derived from Sethares' roughness model [sethares_consonance] — would yield different but qualitatively compatible tension values."

### 8. (Opzionale ma raccomandato) Secondo case study
- Corale di Bach "Es ist genug" (BWV 60/5)
- 14 battute, dominio pubblico, MusicXML disponibile su IMSLP/MuseScore
- Run del pipeline + 2–3 snapshot in una piccola figura
- Indebolisce molto la critica N=1
- **Tempo extra**: ~1 ora

---

## Tier 3 — Polish (~1.5 ore)

### 9. Voce attiva nelle frasi residue
- `"Resting voices ... are flagged as inactive"` → **"Resting voices stay inactive; chord-level aggregates exclude them."**
- `"Each voice of the score is bound to one ADM object"` → **"The CRE binds each voice to one ADM object."**
- Scan veloce del file per altre passive (`is bound`, `are placed`, `is assigned`, etc.)

### 10. Citare 1 sistema generativo in §I
- Una frase: *"Generative methods (e.g., [cite learned panner / probabilistic spatializer]) hide the rule layer entirely."*
- Reference da scegliere — possibili: differentiable spatializers, neural panners, probabilistic motion engines

### 11. Verificare "Ircam Spat ... are tested targets"
- Se non hai effettivamente testato Spat / SPAT Revolution: ammorbidire in **"intended targets"** o **"compatible renderers"**

### 12. Allungare di una frase la Conclusion
- Chiudere con invito concreto:
  > "We invite the community to write L1 patches, share them, and contribute to a public patch library."

---

## Pass finale (~30 min)

Rilettura completa con i principi del supervisor in mente:
- Soggetto in testa a ogni frase
- Voce attiva
- No sostantivizzazioni
- No advance organizers
- Climax a fine frase
- Abstract = central result, non teaser

Riferimento: [feedback_writing_principles](/Users/lorenzomarra/.claude/projects/-Users-lorenzomarra-Desktop-PHD---VScode/memory/feedback_writing_principles.md)

---

## Stato attuale del paper (chiusura sessione 2026-05-26)

✅ Abstract aggiornato (nuovo R1/R2/R3, central result esplicito)
✅ §I Contributions bullet 4-5 aggiornati
✅ §III.D.2 R1: nuove equazioni + frontal-semicircle prose + octave-rank
✅ §III.D.2 R2: centered scaling (s = 1 + 0.3(0.5 − v̄))
✅ §V Case Study: numeri reali, climax narrativo, b. 19 cluster nominato
✅ §VI Discussion limitation #3: precisato "first term of eq:r1z"
✅ §VII Conclusion: "R2 modulates proximity"
✅ Caption Fig. 3 aggiornata
✅ Pipeline code (`paper_rules.py`) allineato al testo
✅ Fig. 3 PNG rigenerata coerente

❌ Fig. 1 placeholder
❌ Fig. 3 placeholder (PNG esiste ma non è ancora `\includegraphics`-ata)
❌ Fig. 2 pipeline diagram non sincronizzata con nuovo modello
❌ Tab. 1 (`tab:rules`) non sincronizzata
❌ Esempio numerico concreto da inserire
❌ Reproducibility paragraph da inserire
❌ Caso studio Bach (opzionale)

---

## Deadline check

- Oggi: 2026-05-26
- Deadline I3DA: 2026-06-01
- Giorni rimanenti: **6** (incluso oggi)
- Buffer: 4–5 giorni dopo domani per eventuali iterazioni, listening test, audio render
