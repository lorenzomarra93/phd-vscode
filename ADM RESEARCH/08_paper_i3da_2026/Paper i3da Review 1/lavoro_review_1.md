# Lavoro sulla Review 1 — I3DA 2026, submission 16

Documento di lavoro. Per ogni punto: cosa chiede il revisore, dove sta nel `.tex`, diagnosi, **testo LaTeX da inserire**, stato.
Si lavora su `paper_review_1.tex` (copia di `paper.tex` congelata il 7 agosto 2026). Il testo integrale della review è in `Review_1.md`.

**Convenzione stato:** 🔴 da fare · 🟡 decisione aperta · 🟢 chiuso (scritto nel .tex)

**Scadenza operativa:** camera-ready 4 dicembre 2026. Nessun secondo giro di review — quello che non si corregge resta pubblicato.

---

## Quadro d'insieme

Il revisore non contesta metodo né impianto: approva la separazione L1/L2/L3. Le quattro richieste principali si riducono a due problemi:

- **Riproducibilità** (main 1 e 3): la pipeline è descritta ma non rifacibile.
- **Coerenza interna** (main 2 e 4): una contraddizione vera su R3, e claim percettivi non allineati ai limiti dichiarati.

Ai sette punti del revisore se ne aggiungono **tre trovati per conto nostro** analizzando il codice (E3, E4, E2 sotto MAIN 1). Nessuno li segnalerà: vanno corretti comunque.

### Tabella degli interventi

| # | Punto | Righe .tex | Tipo | Tocca i numeri? | Stato |
|---|---|---|---|---|---|
| 1 | MAIN 1 — equazioni R1 | 536–587 | inserimento | sì, se si cambia $k_i$ | 🟡 |
| 2 | MAIN 2 — incoerenza R3 | 406–411 | riscrittura | no | 🟢 verificato |
| 3 | MAIN 3 — ADM-OSC | 654–668, 706–722 | espansione | no | 🔴 dati mancanti |
| 4 | MAIN 4 — claim percettivi | 5 punti sparsi | riformulazione | no | 🔴 |
| 5 | MINOR 1 — pesi dissonanza | 430–433 | aggiunta 2 frasi | no | 🔴 conferma |
| 6 | MINOR 2 — pause | 612–615 | espansione | no | 🟢 pronto |
| 7 | MINOR 3 — calibrazione | 617–634 | espansione | no | 🟢 pronto |
| E2 | asimmetria 11 vs 12 | dentro MAIN 1 | spiegazione | no | 🟡 |
| E3 | errore pc 6 | 554–556 | correzione | no | 🟢 pronto |
| E4 | coordinate fuori dal cubo | 663 | correzione | forse | 🟡 |

### Vincolo di spazio ⚠️

Il paper arriva già a pagina 8 (la review cita "page 8, lines 7 to 14"). Il revisore chiede di **aggiungere** in quattro punti. Da verificare il limite di pagine I3DA/IEEE: se è 8, ogni aggiunta va compensata con un taglio.

Budget stimato delle aggiunte:

| Intervento | Righe stimate |
|---|---|
| MAIN 1 (equazioni + tabella costanti) | +18 |
| MAIN 3 (ADM-OSC) | +12 |
| MINOR 1 | +3 |
| MINOR 2 | +4 |
| MINOR 3 | +5 |
| **Totale** | **≈ +42 righe (~mezza colonna abbondante)** |

Candidati al taglio, in ordine di sacrificabilità:
1. Righe 577–587 — il paragrafo qualitativo su R1 diventa ridondante una volta stampate le equazioni. **Si taglia da solo: −11 righe.**
2. Righe 516–521 — la digressione su Pärt/tintinnabuli è bella ma non porta il metodo. −6 righe.
3. Righe 460–467 — i due esempi numerici del calcolo di $t$ possono ridursi a uno. −4 righe.

Con 1 e 2 il saldo è quasi in pari.

---

## MAIN 1 — R1 senza definizione matematica 🟡

**Chiede:** equazioni, lookup table o pseudocodice per il blend angolare e lo spostamento verticale. Motivazione: riproducibilità.

**Dove:** righe 536–587.

### Le equazioni esistono già

Fonte autorevole: `03_parameter_space_mapping_pipeline/src/cre/paper_rules.py`. È il percorso di produzione reale — `scripts/run_paper_pipeline.py:41` importa `apply_pipeline` da lì, ed è lo script che genera le figure. Il docstring (righe 17–23) le elenca **già etichettate come equazioni del paper** (`eq:r1theta`, `eq:r1x`, `eq:r1y`, `eq:r1z`). Erano state scritte per il paper e non ci sono mai finite.

Il lavoro non è ricerca, è trascrizione. Ma la trascrizione rende visibili quattro cose che la prosa nascondeva.

### E1 — il termine $0.7\,i$ dipende dall'ordine delle parti ⚠️ DECISIONE

$i$ è l'indice di enumerazione nella lista delle voci **attive** (`paper_rules.py:192`, `for i, voice in enumerate(voices)`). L'ordine viene da `run_paper_pipeline.py:171`, `sorted(part_intervals.keys())` — **ordine alfabetico degli object id**: `cello`(0), `viola`(1), `violin_1`(2), `violin_2`(3).

Il paper (righe 560–565) dice che lo spostamento dipende da "its pitch class and on its **position within the chord**". Si legge come posizione registrale. È invece l'indice alfabetico: una proprietà del file, non della musica.

Verificato numericamente:

- **Permutare le parti nel MusicXML cambia la geometria.** Accordo 48/60/64/67 a $t=0.1$, lista invertita: $z$ del Do centrale da $+0.071$ a $+0.105$.
- **Una pausa reindicizza le voci rimanenti.** Isolando il solo termine indice ($t$ e $\theta$ fissi): $\pm 0.065$ a $t=0.10$. Scala con $t$: $\approx\pm 0.25$ a $t=0.39$ (picco dell'estratto), $\pm 0.65$ a $t=1$.
- **Il termine tocca solo $z$.** $\Delta x = \Delta y = 0$ esatti su tutte le voci. Conseguenza importante per le figure (§ Figure).

**Tre strade:**

| | Opzione | Effetto | Costo |
|---|---|---|---|
| A | Dichiarare e basta | onesto, ma invita la domanda "perché una scelta non musicale?" | zero |
| B | $k_i$ = indice d'oggetto fisso per strumento | invariante a ordine e pause | rigenerare 3 figure |
| C | Riformulare senza indice | più pulito concettualmente | riprogettare il termine |

→ **Proposta: B.** Il termine serve a decorrelare voci con la stessa pitch class; un indice legato allo strumento fa quel lavoro restando invariante. Chiude anche metà di MINOR 2. Sostituzione nel codice: in `r1_voicing_geometry`, passare l'object index invece di `enumerate`.

### E2 — asimmetria 11 vs 12 🟡

$\theta_{\text{front}}$ divide per **11**, $\theta_{\text{natural}}$ per **12**. Non è un refuso: con /11 la pc 11 cade esattamente a $180°$, così le dodici pc occupano l'arco frontale da estremo a estremo. Conseguenza semantica: a $t=0$ le pc 0 e 11 — **un semitono, la dissonanza più acuta di Table I** — finiscono ai due estremi opposti del fronte; a $t=1$ sono adiacenti. Il layout frontale taglia la circolarità della pitch class.

→ Scelta: spiegarlo in una frase (costo zero, nessuna rigenerazione) oppure passare a /12 accettando che la pc 11 si fermi a $165°$. **Proposta: spiegarlo.**

### E3 — errore fattuale righe 554–556 🟢

Il paper dice che a $t=1$ le pc $\{6,\ldots,11\}$ passano dietro. Falso per la pc 6: $\theta = \pi$, quindi $y = 0$, esattamente laterale. Dietro solo le pc 7–11.

### E4 — coordinate fuori dal cubo ADM 🟡

Riga 663 dichiara coordinate in $[-1,+1]$. R1 mette le voci sul cerchio unitario, R2 scala fino a $s=1.15$, e **nessuno taglia $y$ e $z$** (la calibrazione tocca solo $x$). Sulla timeline reale $y$ arriva a $+1.067$: 6 righe su 52 fuori dal cubo.

→ Tre uscite: (a) riformulare la frase, (b) clipping, (c) normalizzazione globale come per $x$. **Proposta: (a)** — è onesta e non tocca i numeri; (b) e (c) cambierebbero il risultato.

### DA INSERIRE nel .tex

**Sostituire le righe 545–557** (paragrafo *Angle*) con:

```latex
\emph{Angle (azimuth).} R1 turns each note's pitch class into a
direction around the listener. Two canonical layouts are defined, and
the chord's tension $t$ blends between them:
\begin{equation}
\theta_i(t) = (1-t)\,\frac{\pi\,\mathrm{pc}_i}{11}
            + t\,\frac{2\pi\,\mathrm{pc}_i}{12}
\label{eq:r1theta}
\end{equation}
\begin{equation}
x_i^{(1)} = \cos\theta_i(t), \qquad y_i^{(1)} = \sin\theta_i(t)
\label{eq:r1xy}
\end{equation}
At $t = 0$ the first term spreads the twelve pitch classes over the
frontal semicircle $[0, \pi]$, so every voice sits in front
($y \geq 0$) and the chord faces the listener as one ensemble. The
divisor $11$ places $\mathrm{pc} = 11$ exactly at $\pi$, so the arc is
used end to end; the pitch-class circle is thereby cut open, and
$\mathrm{pc} = 0$ and $\mathrm{pc} = 11$---a semitone apart---sit at
opposite ends of the frontal arc. At $t = 1$ the second term restores
the full circle: $\mathrm{pc} = 6$ lies on the lateral axis
($y = 0$) and voices with $\mathrm{pc} \in \{7, \ldots, 11\}$ cross
behind the listener ($y < 0$). Between these extremes, rising tension
opens the chord---consonance stays gathered in front, dissonance wraps
around.
```

**Sostituire le righe 559–575** (paragrafo *Height*) con:

```latex
\emph{Height (elevation).} The vertical axis carries two additive
contributions:
\begin{equation}
z_i^{(1)} = t\,\sin\!\big(2\theta_i(t) + \phi\,k_i\big)
          + \lambda\,\frac{p_i - \bar{p}}{12}
\label{eq:r1z}
\end{equation}
The first term is tension-driven: at $t = 0$ all voices share the
horizontal plane, and as $t$ grows each voice acquires a vertical
displacement, so that high tension registers vertically as well as
angularly. The phase offset $\phi\,k_i$, where $k_i$ is the voice's
fixed object index, decorrelates voices that would otherwise receive
the same displacement; because $k_i$ is bound to the instrument rather
than to the order of parts in the file, the geometry is invariant to
how the score is exported and to which voices are resting.

The second term orders the voices within the chord. Azimuth depends
only on pitch class, so two voices an octave apart would share the
same angle and pile up at one point. This \emph{octave-rank} offset
shifts each voice by its distance from the chord mean: voices above
the mean lift, voices below lower. It complements R3 without
overlapping it---R3 places the \emph{whole chord} in the global
register, while the octave-rank term arranges the voices
\emph{within} it.
```

> ⚠️ Il testo sopra assume la **scelta B** di E1 ($k_i$ = indice d'oggetto fisso). Con la scelta A va riscritto dichiarando che $k_i$ è l'indice di enumerazione e che la geometria dipende dall'ordine delle parti.

**Aggiungere dopo le equazioni**, sostituendo le righe 583–587 ("The relative amplitudes … same qualitative regime"):

```latex
\begin{table}[ht]
\caption{Rule constants. These are L1 design decisions: different
  values yield different geometries within the same qualitative
  regime.}
\label{tab:constants}
\centering
\renewcommand{\arraystretch}{1.05}
\begin{tabular}{@{}clc@{}}
\toprule
Symbol & Role & Value \\
\midrule
$\phi$    & per-voice phase offset (R1, height)   & $0.7$ rad \\
$\lambda$ & octave-rank amplitude (R1, height)    & $0.3$ \\
$\kappa$  & radial scaling amplitude (R2)         & $0.3$ \\
\bottomrule
\end{tabular}
\end{table}
```

**Rendere esplicite anche R2 e R3** (righe 589–607), che il revisore non ha contestato ma che senza formule restano asimmetriche rispetto a R1:

```latex
\begin{equation}
s = 1 + \kappa\,(0.5 - \bar{v}), \qquad
(x,y,z)^{(2)} = s\,(x,y,z)^{(1)}
\label{eq:r2}
\end{equation}
\begin{equation}
\Delta z = \frac{2\,(\bar{p} - p_{\mathrm{mid}})}{p_{\mathrm{range}}},
\qquad z^{(3)} = z^{(2)} + \Delta z
\label{eq:r3}
\end{equation}
```

**Riformulare la riga 663** (E4), da *"with coordinates normalised to $[-1,+1]$"* a:

```latex
using the Cartesian namespace of the specification,
\texttt{/adm/obj/$n$/xyz}. The rules are defined on the unit circle,
so coordinates lie in $[-1, +1]$ except where R2's expansion at low
dynamics carries them marginally beyond it; renderers clamp to the
cube on reception.
```

> Da verificare che Nuendo effettivamente clampi. Se non lo fa, serve la scelta (b) o (c).

**Stato:** 🟡 — equazioni pronte; bloccato sulla decisione E1.

---

## MAIN 2 — Incoerenza su R3 🟢 VERIFICATO

**Chiede:** chiarire se R3 usa il pitch della singola voce, il pitch medio dell'accordo, o entrambi.

**Dove:** righe 406–411 (Score Analyser) vs righe 600–607 (definizione R3).

**È un errore vero nel testo.** Le righe 406–411 dicono che *"R3 later uses this to map each voice's pitch to the spatial height of its corresponding object"*. Ma R3 è una traslazione rigida su $\bar p$, e `tab:rules` (riga 647) elenca $p_i$ come input di **R1**.

**Verificato sul codice** (`paper_rules.py`): `r1_voicing_geometry` usa `voice.pitch - p_bar_chord` (termine octave-rank, riga 200); `r3_height_translation` usa solo `mean_pitch` (riga 251). La ricostruzione è confermata — è la frase dello Score Analyser a essere sbagliata, non la definizione di R3.

Le righe 572–575 lo dicono già correttamente. La contraddizione è localizzata a una frase.

### DA INSERIRE nel .tex

**Sostituire le righe 406–411** con:

```latex
diminuendo hairpins. The \textbf{absolute MIDI pitch} $p_i$ retains
the octave information: it carries the actual height of each voice in
the piece's pitch register. Two quantities derive from it, feeding two
different rules. R1 uses each voice's own $p_i$, through its deviation
from the chord mean, to order the voices vertically \emph{within} the
chord (the octave-rank term of Eq.~\ref{eq:r1z}). R3 uses only the
chord mean $\bar{p}$, and translates the whole configuration as a
rigid block. No rule maps an individual voice's pitch directly to its
absolute height. The piece-global range $(p_{\min}, p_{\max})$ is
precomputed over all active voices to anchor R3's translation.
```

**Stato:** 🟢 — pronto da incollare.

---

## MAIN 3 — Dettagli implementativi ADM-OSC 🔴

**Chiede:** message rate, strategia di interpolazione/hold, configurazione Nuendo + renderer, layout di monitoraggio.

**Dove:** righe 654–668 (Output Layer) e 706–722 (case study).

| Richiesta | Stato attuale | Serve |
|---|---|---|
| Message rate | assente | valore o "un messaggio per evento" |
| Interpolazione / hold | riga 713 dice "held until the next" — c'è, ma sepolto nel case study | portarlo nell'Output Layer, esplicito |
| Config Nuendo | solo "Nuendo", "Dolby Atmos renderer" | versione, numero di oggetti |
| Layout monitoraggio | riga 722 dice "the monitoring layout" senza dirlo | il layout effettivo |

L'interpolazione è già risolta concettualmente — funzione a gradini — ma va detta dove il revisore la cerca, cioè nella sezione tecnica. Vale la pena dire *perché*: il gradino è coerente con l'evento accordale come unità, non è un limite tecnico.

### DA INSERIRE nel .tex

**Aggiungere in coda all'Output Layer (dopo riga 668)**, con i `<<<>>>` da riempire:

```latex
The stream is event-driven rather than continuous: one message per
object is emitted at each chord onset, and the position is held
until the next onset. No interpolation is applied between events.
The resulting trajectory is therefore a step function, which follows
from treating the chord event as the spatial unit: the scene changes
when the harmony changes, not on a fixed clock. Continuous
interpolation would be a distinct L1 design decision, not a
correction of this one.

In the case study the timeline drives <<<N>>> objects in Nuendo
<<<version>>>, decoded by the Dolby Atmos Renderer <<<version>>> to a
<<<layout>>> monitoring layout. Dispatch is slaved to the DAW
transport over MIDI Time Code, so position updates stay frame-aligned
with playback and the captured object automation is reproducible
across runs.
```

**Domande aperte:**
- [ ] Message rate: un messaggio per evento, o dispatch continuo? (verificare in `send_adm_osc.py` / `mtc_sync.py`)
- [ ] Versione Nuendo e Dolby Atmos Renderer
- [ ] Layout di monitoraggio effettivo (7.1.4 alla riga 847 è solo un esempio ipotetico)

**Stato:** 🔴 — struttura pronta, mancano i dati.

---

## MAIN 4 — Claim percettivi da attenuare 🔴

**Chiede:** claim percettivi cauti in tutto il manoscritto, coerentemente con i limiti già dichiarati (righe 845–855).

La sezione Limitations è corretta. Il problema è a monte: nel corpo ci sono formulazioni che presuppongono un effetto percettivo verificato.

**Strategia:** separare due registri e tenerli distinti in tutto il paper —

- **geometrico** (sempre lecito): "the object is positioned at…", "the configuration wraps around the listener"
- **percettivo** (da condizionare): "is intended to be heard as…", "is designed so that…"

Non cancellare le intenzioni compositive: marcarle come intenzioni.

### Sostituzioni puntuali

| Riga | Ora | Diventa |
|---|---|---|
| 553 | "the chord **faces** the listener as one ensemble" | ok — è geometrico, si può tenere |
| 577–582 | "harmonic instability now **reads as** spatial instability" | "harmonic instability is **mapped onto** spatial instability" |
| 584–586 | "octave doublings **separate cleanly**" | "octave doublings **receive distinct coordinates**" |
| 631 | "the consonance-in-front and register-to-height **semantics** survive" | "…**mappings** are preserved" |
| 726–727 | verificare tutta la sezione Results con lo stesso criterio | — |

Collegato al caveat psicoacustico: il modello è renderer-agnostico, la salienza percettiva no.

**Stato:** 🔴 — passata sistematica **per ultima**, sul testo già assestato (le riscritture di MAIN 1 introducono prosa nuova da controllare con lo stesso criterio).

---

## MINOR 1 — Motivare i pesi di dissonanza 🔴

**Chiede:** una frase sul perché quei valori.

**Dove:** righe 430–433 e `tab:weights`.

Il testo dice già che sono una scelta L1 e non una misura percettiva — il revisore lo accetta. Manca il criterio.

### DA INSERIRE — aggiungere dopo la riga 433

```latex
The values follow the consonance/dissonance ordering of post-tonal
practice, with three deliberate decisions: IC1 and IC6 are placed at
the top ($1.00$ and $0.85$), since semitone and tritone are the
sonorities this music treats as points of maximum tension; the gap
between IC2 ($0.70$) and IC3 ($0.20$) separates seconds from
thirds and sixths, so that tension responds mainly to the presence of
narrow intervals; and IC5 is set near zero ($0.05$), the interval that
functions here as a stable reference.
```

> ⚠️ Da confermare che rispecchi l'intenzione reale. Se il criterio era altro, riscrivere — ma serve *un* criterio dichiarato.

**Stato:** 🔴 — in attesa di conferma.

---

## MINOR 2 — Comportamento dell'oggetto durante le pause 🟢

**Chiede:** durante una pausa l'oggetto audio è silente, mutato o ancora attivo?

**Dove:** righe 612–615 — due righe, la sezione più breve del paper.

**Merito.** La CRE lavora **solo sui metadati posizionali**. L'oggetto ADM resta attivo e la posizione continua a essere emessa (tenuta all'ultimo valore); il silenzio è nell'audio dello stem, non nel metadato. Nessun mute, nessuna disattivazione — la pipeline non tocca il segnale, quindi non ha alcun meccanismo per mutare.

### DA INSERIRE — sostituire le righe 612–615

```latex
\subsubsection{Voice Rest Handling}

When a voice rests, the engine holds its object at the last computed
$(x, y, z)$ and keeps emitting that position. The object itself is
never muted or deactivated: the CRE writes positional metadata only
and does not touch the audio signal, so silence during a rest comes
from the stem, not from the spatial layer. Holding the position rather
than resetting it prevents a silent object from drifting to an
arbitrary point and reappearing elsewhere when the voice re-enters.
Resting voices are excluded from the chord-level aggregates, so they
do not influence $t$, $\bar{v}$ or $\bar{p}$ while inactive.
```

**Stato:** 🟢 — pronto da incollare.

---

## MINOR 3 — Effetto musicale della calibrazione globale 🟢

**Chiede:** shift e rescale cambiano le distanze fra oggetti o le relazioni azimutali in modo musicalmente rilevante?

**Dove:** righe 617–634.

**Merito, in due parti distinte:**

1. **Lo shift** è rigido: preserva tutte le distanze relative su $x$ e l'ordinamento sinistra-destra. Cambia gli azimuth assoluti (una scena traslata non è ruotata).
2. **Il rescale** — applicato solo se lo shift porterebbe fuori dal cubo — **comprime le distanze su $x$**, e comprimendo solo $x$ altera anche gli angoli. Non è neutro.

**Dato numerico** (eseguendo `recenter_axis` sulla timeline del case study):

```
mean_before = -0.4099    shift = -0.4099    scale = 0.7904    mean_after ≈ 0
```

**Il rescale è scattato**, fattore $0.790$: asse orizzontale **compresso del 21%**. Non è un caso limite, è quello che è successo.

### DA INSERIRE — aggiungere dopo la riga 634

```latex
The two operations differ in what they preserve. The shift is rigid:
relative distances along $x$ and the left/right ordering of the
objects are unchanged, though absolute azimuths are not---a
translated scene is not a rotated one. The rescale, applied only when
the shift would leave the cube, does compress distances along $x$, and
since $y$ and $z$ are untouched it also alters azimuths. In the case
study the rescale was triggered, with a factor of $0.79$: the
horizontal axis was compressed by $21\%$. The compression is uniform,
so no pair of objects changes side or ordering, but the scene is
measurably narrower than the rules alone would produce. This is the
one stage at which a geometric relation established by R1--R3 is
modified after the fact, and it is the price of guaranteeing the
global constraint.
```

**Stato:** 🟢 — pronto da incollare.

---

## Figure da rigenerare

Verificato: il termine indice entra **solo in $z$** ($\Delta x = \Delta y = 0$ esatti). Quindi la scelta B di E1 non tocca $x$, e i numeri della calibrazione **sopravvivono**.

| Figura | Cosa mostra | Con la scelta B |
|---|---|---|
| diagramma pipeline (riga 380) | schema | invariata |
| `fig_descriptors_timeseries` (riga 698) | $t$, $\bar v$, $\bar p$ | **invariata** |
| `fig_calibration_balance` (riga 790) | centroide $x$, prima/dopo | **invariata** — media $-0.41$ resta valida |
| `fig_score_to_objects` (riga 747) | score→spazio ai due estremi | **rigenerare** |
| `fig3_per_chord_snapshots` | snapshot per accordo | **rigenerare** |
| `fig_3d_scatter` (riga 765) | tutte le posizioni in 3D | **rigenerare** |

Procedura: `run_paper_pipeline.py` rigenera il CSV, poi `plot_paper_figures.py` e `plot_paper_snapshots.py`. Controllo visivo dopo: cambiando le $z$, punti prima separati in verticale potrebbero sovrapporsi.

---

## Domande aperte

1. **E1** — si adotta la scelta B (indice d'oggetto fisso)? Sblocca MAIN 1 e le figure. ⬅️ *la più bloccante*
2. **MAIN 3** — message rate, versione Nuendo/renderer, layout di monitoraggio.
3. **MINOR 1** — conferma del criterio dei pesi di dissonanza.
4. **E4** — Nuendo clampa le coordinate fuori dal cubo? Determina quale delle tre uscite scegliere.
5. **Spazio** — qual è il limite di pagine I3DA/IEEE?

---

## Ordine di lavoro

1. **MAIN 2, MINOR 2, MINOR 3, E3** — tutti 🟢, testo pronto: si incollano subito, senza dipendenze.
2. **Decisione su E1** → se B, modifica al codice e rigenerazione delle tre figure.
3. **MAIN 1** — equazioni + tabella costanti + taglio delle righe 577–587.
4. **MAIN 3** — appena arrivano i dati di sessione.
5. **MINOR 1** — due frasi, appena confermato il criterio.
6. **MAIN 4** — passata sistematica finale sul testo assestato.
7. Controllo del limite di pagine e tagli compensativi.

---

## Riapertura del 1 novembre 2026: verifiche nuove

Stato: `paper_review_1.tex` è ancora identico a `paper.tex`, nessuna modifica incollata. Limite di pagine: il CFP I3DA non ne fissa uno ("no page limits, but we suggest a maximum of 8–10 pages"), quindi il vincolo di spazio di agosto cade. Obiettivo: restare entro 9 pagine.

Problemi trovati il 1 nov, che si aggiungono a E1–E4:

- **N1 — MTC (MAIN 3).** Il paper (righe 715–717) dice che il dispatch è agganciato al trasporto via MTC. Il percorso del paper (`send_adm_osc.py` → `OscScheduler` in `rule_engine.py`) parte invece su `/transport/play` da Nuendo e poi va a orologio (`perf_counter`). L'MTC esiste solo in `mtc_sync.py`, che usa le regole legacy JSON e non R1→R2→R3. Da chiarire con Lorenzo cosa è stato usato davvero in sessione.
- **N2 — z tagliata a [0,1].** `OscScheduler._dispatch_row` taglia x,y a ±1 e z a [0,1]. Sulla timeline del case study 36 posizioni su 52 hanno z<0: in Atmos sono finite sul piano orizzontale. Anche 10 valori di x (timeline non calibrata) e 6 di y oltre ±1. La metà inferiore della geometria delle figure non è mai arrivata al renderer. Va dichiarato.
- **N3 — battuta 1 non è l'evento a tensione minima.** t=0.225; 10 eventi su 13 stanno fra 0.100 e 0.125 (eccezioni: b.1 0.225, b.21 0.308, b.19 0.392). Sbagliati il testo (riga 728–729, "highest and lowest") e la didascalia di Fig. 4 ("two extreme events").
- **N4 — "rear-left semicircle" (riga 777).** A t≈0.1 le pc 7, 9, 10 cadono a sinistra ma davanti (pc 10: y≈+0.05). Correggere in "left half of the frontal arc".
- **N5 — abstract.** Dice azimuth/elevation/distance ma l'uscita è cartesiana xyz; manca il registro fra i descrittori; manca il risultato centrale.
- **N6 — "designed by the authors" (riga 505)**: autore singolo.
- **N7 — battuta 15 (righe 739–742).** "azimuthal geometry is unchanged, confirming the independent contribution" è vero per costruzione: è un controllo d'implementazione, non un risultato.
- **N8 — figure.** Fig. 2 senza blocco di calibrazione; Fig. 4 frammento di b.19 senza chiavi né nomi; Fig. 5 etichetta z tagliata; Fig. 6 legenda "-0.00".
- **N9 — riferimenti.** [2] SMPTE ST 2098-2 è l'Immersive Audio Bitstream, non "Dolby Atmos"; "ADM canonical format in broadcast and cinema" è debole per il cinema.
- **N10 — disponibilità del codice**: blocco aperto da maggio (URL o "upon request"); è la risposta più forte a MAIN 1 e 3.
- **Stile:** 50 em-dash nel sorgente.

---

## 1 novembre 2026: versione nuova creata

Tutti i punti di questo documento sono stati scritti nella nuova versione, con tre cicli di revisione: `../i3da edit 1 Novembre/i3da edit 1 Novembre.tex` (zip per Overleaf accanto).

Per la decisione E1 è stata scelta la strada B, con indice fisso per strumento; sul caso di studio coincide con l'attuale, quindi figure e numeri restano invariati. La patch del codice è pronta e non ancora applicata.

La verifica punto per punto contro il revisore e le cose ancora da fare sono in `../i3da edit 1 Novembre - materiali/verifica_revisore.md`. Il paper inviato, con i problemi come commenti, è in `../i3da v1 commentato/`.

Novità rispetto a questo documento: bug della cache di music21 (velocità degli eventi 2–6 sbagliate nei CSV canonici), b.1 non frontale, voci dietro anche a b.1 e b.21, R2 con pp/ff sbagliati nel testo, prima frase troppo vicina all'abstract di Dobos. Tutto corretto.
