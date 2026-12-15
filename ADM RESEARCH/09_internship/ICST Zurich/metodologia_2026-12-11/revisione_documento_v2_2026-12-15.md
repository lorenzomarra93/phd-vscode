# Revisione di "Documento ICST metodologia_v2_2026-12-15.docx" (15 dic 2026)

Lettura critica chiesta da Lorenzo: punti poco chiari e passaggi che suonano scritti da una IA.

**Seguito (15 dic, 17:08):** `Documento ICST metodologia_v3_2026-12-15.docx` = v2 + revisioni tracciate (autore Claude) per testo, refusi e frasi da IA + 7 commenti in italiano per le scelte di disegno (sez. 5 a/b/c, procedura e domande mancanti, versione a mano non neutra, lunghezza §3, 'colour', 4.2 senza testo, controlli del pannello, Figura 1). Generatore `revisione_v3_2026-12-15.py`. La v2 non è stata toccata. Correzione: la numerazione 4.2/4.3/5.1 in Word è giusta (l'errore veniva da pandoc), punto 4 sotto superato.

## Da sistemare prima dell'invio
1. Sezione 5: il testo parla di due versioni (A mano, B strumento), la tabella di tre (a, b, c). Scegliere.
2. Sezione 5 finisce con la tabella: mancano chi ascolta, come risponde, il controllo sulla quantità di movimento, le domande per Hanna. La mail v2 non contiene più domande: Hanna non sa cosa le si chiede.
3. Confronto con la versione a mano: "più fuso/più distinto di 1a" dipende da cosa fa 1a; la versione a mano non è un riferimento neutro (anche a orecchio si seguono i rapporti). b contro c è il confronto pulito; la domanda 2 del §1 ("or ignores it") chiede un controllo che segua altro, cioè la versione C spostata nel tempo.
4. Numerazione: dopo 4.1 i sottotitoli sono "2." e "3." (anche in 4.1 i punti 1 e 2); in 5 "1. Material". Doppio titolo in 4.3.
5. Sezione 3 vs 4.1: "the two measures are mid-level features" e subito dopo "Unlike the descriptors above, neither describes a single sound". Sezione 3 lunga e da manuale per una lettrice che i descrittori li conosce; MuBu/FluCoMa non servono (lo strumento usa Python).
6. Termini: colour / timbre / spectrum / spectral overlap; il §4.1 stesso dice che l'overlap dipende dall'altezza (ottava = 0,16), quindi "colour" e "timbre" promettono di più.
7. Temporal proximity: "typical interval" di quale suono? memoria 1,5 s e tetto 1 s solo nella figura; "entries" non chiaro.
8. 4.2 solo figura; "states, not trajectories" non spiegato. 4.3: carrier ("later or never") e Single sound non spiegati e non usati nel test; Single sound è proprio ciò da cui il §1 prende le distanze. Pannello: Strength, Sensitivity, Join, Separate, Memory e regola continua −1…+1 non citati nel testo.
9. Refusi: "In version A I write the movements by hand, In version B"; "does the spatial movements fit"; "using the groups descriptors"; "Reaper"/"REAPER"; "Figure 3. Temporal proximity" senza punto; "ICST Visiting".
10. Figura 1: lo studio non compare nel riquadro in alto a destra.

## Suona da IA
Nel complesso poco: nessun em-dash, parti 3–5 disomogenee e con refusi (scritte a mano). I segnali sono concentrati in §1, §2 e §4.1:
- "Listeners, however, do not hear coordinates. They hear relations: ..." (frase breve a effetto + due punti)
- "they cannot state, let alone test, how space should follow the sounds"
- "The rule does not replace my own spatial writing. It proposes ..." (negazione + correzione)
- "These relations are heard and described, but rarely written as rules."
- "it measures a relation between sounds, not a quality of one of them. A bright sound has a centroid of its own, but ..."
- "This is what the rule needs, since it turns how alike two sounds are into how close they sit in space."
- "not as an independent parameter ..., but as a dimension ..." (ipotesi)
- immagini letterarie: "steps in front of another", "sit in space", "inhabit it"
Lo scarto di registro fra §1–2 levigati e §5 grezzo si nota più delle singole frasi.

## v4 pulita (15 dic, sera)
`Documento ICST metodologia_v4_2026-12-15.docx` = v3 con tutte le revisioni accettate, commenti tolti e proposte applicate (script `revisione_v4_2026-12-15.py`):
- §3 ridotta a un paragrafo (tre livelli di Ghisi), tolti livelli lunghi, global/instantaneous, raggruppamento Gatti & Fiorini, MuBu/FluCoMa;
- "colour" sostituito ovunque nel testo (restano nelle figure 2 e 4 e nel pannello);
- 4.2: paragrafo sulla figura e su "states, not trajectories";
- 4.3: paragrafo sui controlli del pannello (Rule, Sensitivity ± 0,25, Join/Separate, Strength, Memory), valori fissi nel test;
- §5: confronto b contro c, a come riferimento per la coerenza; tabella "than 1c/1b/2c/2b"; nuove 5.2 Procedure (6–8 ascoltatori, controllo movimento 15 %/10°, 12 coppie, scala −3…+3 ITU-T P.800, conversazione, analisi) e 5.3 Questions for you (6 domande);
- ITU-T (1996) aggiunto ai riferimenti.
Da confermare prima dell'invio: ordine Ambisonics [3] e livello [70] dB(A). Figura 1 NON cambiata (riquadro "This project" tolto apposta, vedi related_work_map.tex).

## v5 (15 dic, sera) — DECISIONE di Lorenzo
`Documento ICST metodologia_v5_2026-12-15.docx` (script `revisione_v5_2026-12-15.py`) = v4 senza 5.2 Procedure e 5.3 Questions for you (tolto anche ITU-T, citato solo lì) e con la sezione 3 sui descrittori rimessa com'era nella v2 (sei paragrafi identici). Unica differenza nella sez. 3 rispetto alla v2: l'ultima frase ("one for the spectrum and one for the events in time. Unlike the descriptors above, they describe pairs of sounds."). Lorenzo vuole la sezione 5 senza procedura né domande e la sezione 3 completa.
