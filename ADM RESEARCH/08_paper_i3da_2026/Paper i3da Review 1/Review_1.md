# I3DA 2026 — Submission 16: Review 1

**Fonte:** mail EasyChair, `i3da2026@easychair.org` → `lorenzo.marra@consvi.it`
**Data:** 5 agosto 2026, 20:02
**Esito:** full paper accettato (notifica 17 luglio 2026); segue revisione per la versione finale.

**Scadenze I3DA 2026 rilevanti:**
- Presentation files due — 16 novembre 2026
- Conferenza — 19–22 novembre 2026
- **Final camera-ready (IEEE) — 4 dicembre 2026** ← la scadenza operativa per questa revisione

Nel calendario ufficiale non esiste una scadenza separata per il paper revisionato: la revisione confluisce nella camera-ready.

**Non ci sarà un secondo giro di review.** Si passa da Author Notification (20 lug) direttamente alla camera-ready, che per di più cade *dopo* la conferenza; il controllo su quel file è di conformità (formato IEEE, PDF eXpress, copyright), non di contenuto. Conseguenza operativa: nessuno verificherà le correzioni, e quello che non si corregge resta pubblicato su IEEE Xplore. Vale anche per gli errori che il revisore *non* ha visto (pc 6 alle righe 554–556, coordinate fuori dal cubo $[-1,+1]$).

---

## Strengths

1. The motivation is clear. The paper identifies a relevant gap between musical score information and spatial decisions that are usually made later during mixing.
2. The proposed workflow is coherent.
3. The separation between score writing, rule design and rule execution is a useful conceptual contribution.
4. The case study is limited but appropriate for a conference paper.

## Main comments

1. **The mathematical definition of R1 should be made more explicit.** On page 5, lines 5 to 31, the mapping from pitch class and harmonic tension to azimuth and height is described mainly in qualitative terms. The final version should provide the actual equations, lookup table or pseudo code used for the angle blend and vertical displacement. This is needed for reproducibility.

2. **The description of the pitch to height mapping should be clarified.** On page 4, lines 7 to 14, the absolute MIDI pitch of each voice is said to be used by R3 to map each voice to height. However, on page 5, lines 70 to 79, R3 is described as a rigid translation based on the chord mean pitch. These two statements are not fully equivalent. The authors should clarify whether R3 uses individual voice pitch, chord mean pitch or both.

3. **The implementation details of the ADM OSC output should be expanded.** Page 6, lines 22 to 42, states that the timeline is streamed to Nuendo and synchronised using MIDI Time Code. The final version should report the message rate, the interpolation or holding strategy between chord events, the Nuendo and renderer configuration, and the loudspeaker or monitoring layout. These details are necessary for technical replication.

4. **The limitations should be reflected more consistently in the claims.** The authors correctly state on page 8, lines 7 to 14, that the study is based on a single excerpt and includes no formal listening test. Therefore, perceptual claims should remain cautious throughout the manuscript.

## Minor comments

1. On page 4, lines 32 to 35, the dissonance weights in Table I are described as a compositional choice rather than a perceptual measurement. This is acceptable, but one sentence should be added to explain why these particular values were selected.

2. On page 5, lines 94 to 95, the treatment of rests should be clarified. The authors state that a resting voice is held at its last computed spatial position. It should also be stated whether the corresponding audio object is silent, muted or still active during rests.

3. On page 6, lines 75 to 84, the global calibration procedure shifts and rescales the horizontal axis. The authors should briefly state whether this operation changes inter object distances or azimuthal relations in a musically relevant way.

---

## Note operative (da fare sulla versione finale)

- [ ] R1: scrivere le equazioni esplicite (blend angolare + spostamento verticale), o pseudocodice/lookup table.
- [ ] R3: risolvere l'incoerenza pitch della singola voce vs pitch medio dell'accordo — decidere e riscrivere in modo coerente in entrambi i punti (p. 4 e p. 5).
- [ ] ADM OSC: aggiungere message rate, strategia di interpolazione/hold fra eventi accordali, configurazione Nuendo + renderer, layout di monitoraggio.
- [ ] Attenuare le affermazioni percettive in tutto il manoscritto (coerenza con i limiti dichiarati: singolo estratto, nessun listening test).
- [ ] Table I: una frase sul perché di quei pesi di dissonanza.
- [ ] Pause: dire se l'oggetto audio resta attivo, muto o silente mentre la posizione è tenuta.
- [ ] Calibrazione globale: dire se shift e rescale alterano distanze fra oggetti o relazioni azimutali in modo musicalmente rilevante.
