# Presentazione ICST — struttura slide (colloquio Toro Pérez / Bennett)

*Creato: 2026-07-14. Base: `ICST_Zurich.md` §3–§10, `mail_risposte_ToroPerez_EN.md`. Doppio uso: eventuale incontro informale con Bennett (Zurigo, questa settimana) e videocall di agosto.*

> **28 set 2026: superata.** Questa scaletta serviva alla trattativa. La presentazione per l'arrivo a ICST è il deck Miro *One rule set, three rooms* (board ICST Presentation, https://miro.com/app/board/uXjVHhC34uA=/), descritto in `ICST_Zurich.md` §27.

**Principio architettonico**: dopo le slide di contesto, l'agenda della presentazione È la sua mail — una slide per ciascuna delle 5 domande, nello stesso ordine. Segnala che hai letto, ascoltato, e che la call può seguire il suo schema. Zero slide decorative.

**Regole di scrittura slide (EN)**: frasi corte, voce attiva, niente em-dash, niente triplette bilanciate, "compositional" NON "compositive" (calco dall'italiano — è l'errore segnato in rosso nella slide attuale).

---

## Parte I — La ricerca (3 slide)

### Slide 1 — Titolo
> **Space and sound as compositional process**
> Methodologies and technologies for analysis and creative practice
>
> Lorenzo Marra — PhD candidate, Conservatorio di Vicenza
> Visiting proposal: ICST, October 2026 – March 2027

- Fix della slide attuale: "compositive" → "compositional" (2 occorrenze). Sottotitolo attuale ridondante ("structural and compositive element, an active compositional parameter" dice due volte la stessa cosa): tenere solo *active compositional parameter*.
- Frase sotto il titolo (una sola):
  > *The research investigates space as an active compositional parameter, capable of determining form, tension and musical meaning.*

### Slide 2 — La ricerca in uno schema
Tenere il diagramma già fatto (tre input → due output), con etichette riviste:

```
Literature and existing immersive works ──→  ANALYSIS (quantitative)
                                              how existing works use space
Technical research (ADM metadata)      ──→  (entrambi)
                                              
Artistic research (practice-led)       ──→  DEVELOPMENT OF TECHNIQUES
                                              for immersive composition
```

- Punto da dire a voce (non scrivere): metadati object-based in due direzioni — analisi (pipeline Python su opere esistenti) e composizione (lo spazio entra in partitura, non in post-produzione). Orizzonte applicativo: musica per film. Una frase sola, poi avanti.
- Il visiting sta tutto nel ramo basso (practice-led): dichiararlo qui prepara la Parte II.

### Slide 3 — Stato dell'arte del progetto: la pipeline I3DA
Un solo visual: il diagramma pipeline del paper (Fig. 2, già in TikZ — esportare PNG).

```
Score (MusicXML) → Score Analyser → Compositional Rule Engine → ADM-OSC → Renderer
                   (tension, dynamics,   (rules designed by
                    register)             the composer)
```

Tre righe di testo, non di più:
> *Rules derive object-based spatial metadata from the notated music.*
> *Designing the rules is itself a compositional act (patch design).*
> *Paper submitted to I3DA 2026 [aggiornare se accepted].*

- A voce: modello a tre livelli (L1 design delle regole / L2 partitura / L3 esecuzione automatica) e analogia col patch di sintesi. NON farne una slide: è il gancio da conversazione.
- Se c'è tempo/spazio: mini-render audio in cuffia pronto come backup, non in scaletta.

---

## Parte II — Le sue 5 domande (6 slide)

### Slide 4 — Ponte
> **Your five questions**
> 1. Goals · 2. Connection to ICST · 3. Needs · 4. Duration · 5. Responsibility

Solo l'elenco. Dice: "questa presentazione risponde alla tua mail, punto per punto".

### Slide 5 — Q1: Goals of the stay
L'étude è la spina dorsale; i tre output di ricerca crescono da essa:

> **One compositional case study: a new étude**, composed with the rule-based pipeline and realised at the ICST.
> Growing out of it:
> 1. **SSMN → SNA mapping** — systematic comparison of the SSMN taxonomy with my notation descriptors
> 2. **Portability test** — the same rule set rendered object-based (ADM) and in HOA with the ICST Ambisonics tools
> 3. **Comparative listening** — studio sessions on the two renderings
> Plus: a presentation at an institute colloquium.

- "Étude", non "work/premiere" (precedente Gottfried/*Fluoresce*: formato riconosciuto a ICST, carico basso).
- A voce, il frame forte: *what my I3DA paper could not do alone — comparative listening, multiple renderers — is exactly what the ICST method and studios make possible*. Il soggiorno è la seconda metà del paper.

### Slide 6 — Q2: Connection to ICST research
Tre binari ICST, ogni connessione = un deliverable (non un'affinità):

> | ICST research | My project | Deliverable |
> |---|---|---|
> | **Notation** (SSMN, Symbolist) | rules derive spatial metadata from the score | SSMN→SNA mapping |
> | **Performance practice** (Toro Pérez & Bennett 2018, 2024) | does a composed spatial concept survive translation between rendering systems? | ADM↔HOA portability test |
> | **3D-Audio** (ICST Ambisonics tools) | target infrastructure of the tests | étude in double rendering |

- La frase che fa il lavoro (scriverla in fondo alla slide):
  > *Your research asks how composed spatial concepts survive translation across diffusion systems; mine asks how to notate them so that translation becomes part of the composition.*
- Citare Wolke 2024 (il più recente) segnala homework fatto. Niente film music qui.

### Slide 7 — Q4: Work plan, six months in four phases
(Q4 assorbita nel work plan: la timeline risponde a "how long" mostrando che sei mesi sono lavoro pieno.)

> **October 2026 – March 2027** (duration fixed by my doctoral programme; exact dates flexible)
>
> | Phase | When | What |
> |---|---|---|
> | 1. Setup + mapping | Oct–Nov | SSMN→SNA study; first porting to ICST Ambisonics tools |
> | 2. Portability | Dec–Jan | studio tests ADM↔HOA; TENOR 2027 draft |
> | 3. Étude | Jan–Feb | composition and spatial realisation, double rendering |
> | 4. Listening + synthesis | Feb–Mar | comparative sessions; colloquium presentation |

- Timeline orizzontale semplice (4 blocchi), non Gantt fitto.
- NON nominare IASpace (è dell'Immersive Arts professorship, non di ICST): "a larger Ambisonics space" e in call chiedere a loro quale spazio è appropriato.

### Slide 8 — Q3: What I bring / what I ask
Due colonne:

> **I bring**
> - Self-funded stay (doctoral scholarship with mobility supplement) — no costs for ZHdK
> - Laptop, CRE codebase, licences, own equipment
> - [solo se PoC fatto: *pipeline already running with the ICST Ambisonics tools*]
>
> **I ask**
> - A desk (most of the work happens there)
> - Scheduled studio sessions: ~15–20 in six months, calendar agreed in advance, off-peak ok
> - A monthly meeting with a reference person

- Il PoC (pipeline → ICST Ambisonics package → binaurale) resta il singolo segnale più forte del pacchetto: un pomeriggio di lavoro, da fare prima della call.

### Slide 9 — Q5: Supervision and responsibility
> - **Doctoral supervision stays in Italy** — Prof. Biscarini and Prof. Pellegrin, Conservatorio di Vicenza (support letter attached to my answers)
> - **At the ICST**: a reference person of your choice, for content and access — expectations and workload defined together
> - My supervisors are available for direct exchange

- Nessun nome proposto per iscritto né su slide. Se in call chiedono un'opinione: Gottfried (notazione spaziale, TENOR insider), Schütt, o Toro Pérez stesso; Bennett è già il contatto PhD cooperations.
- Carta da giocare A VOCE se serve: tutti i dottorandi ZHdK sono iscritti altrove — l'assetto proposto è il loro modello standard, non un'anomalia.

---

## Parte III — Chiusura (1 slide)

### Slide 10 — What the stay leaves at the ICST
> - A candidate **joint paper for TENOR 2027** (Ghent, 21–23 April 2027 — announced theme: *notation strategies for electronic music*; call opens October 2026, deadline within the stay)
> - A documented **use case of the ICST Ambisonics tools** in an object-based/ADM workflow
> - An **étude** with documented realisation process
> - A **colloquium presentation**
>
> *What I cannot reproduce at home is the studio and the exchange with your researchers. These are the two things I would come for.*

- L'ultima frase specchia la chiusura della sua lettera ("expected quality… space and time") — stessa mossa della mail §6.3.
- TENOR 2027 in slide, non solo a voce: è il "progetto insieme" nella forma giusta e il tema annunciato è centrato sul deliverable 1.

---

## Checklist produzione

- [ ] Fix slide titolo: "compositive" → "compositional" (×2), sottotitolo asciugato
- [ ] Esportare Fig. 2 pipeline (TikZ → PNG) dal paper I3DA
- [ ] Timeline 4 fasi (visual semplice)
- [ ] PoC ICST Ambisonics package (prima della call — sblocca la riga in slide 8)
- [ ] Aggiornare stato paper su slide 3 dopo la notifica I3DA
- [ ] Render audio binaurale di backup (cuffie) per eventuale incontro dal vivo
- [ ] Revisione anti-tell su tutto il testo EN

## Cosa resta fuori (deliberatamente)

- Film music / TSF: orizzonte della tesi, non del soggiorno — solo a voce se chiedono del quadro generale
- IASpace: mai per iscritto
- Nomi per la referenza: la scelta è di Toro Pérez
- Greenwich / SOUND/IMAGE: rumore in questo contesto
- Analogia sintesi e L1/L2/L3: ganci da conversazione, non slide
