# Piano Strategico PhD — Lorenzo Marra
## Spazio come parametro compositivo: dall'analisi dei metadati alla creazione musicale immersiva

*Documento generato il 21 marzo 2026 — Anno 2 del dottorato*

---

## 1. Diagnosi: dove sei ora

### Punti di forza
- **Architettura tecnica solida**: il Compositional Rule Engine (CRE) è operativo. Hai una pipeline funzionante che va da MusicXML → analisi armonica/dinamica → generazione timeline spaziale → invio OSC → automazione oggetti in Nuendo.
- **Domande di ricerca ben formulate**: 9 research questions distribuite su analisi, creazione e trasversali.
- **Framework teorico coerente**: la tripartizione micro/meso/macro è un'ottima lente strutturale.
- **Dual-lane architecture**: il feedback loop tra analysis pipeline e parameter-space mapping è concettualmente forte.

### Gap critici
- **Produzione artistica**: una sola performance in quadrifonia. Al secondo anno, servono composizioni finite che incarnino la ricerca.
- **Bibliografia**: le cartelle tematiche esistono ma sono quasi vuote. Manca la base di letteratura scientifica.
- **Tesi scritta**: nessuna bozza, nessun indice. Il report del primo anno esiste in LaTeX, ma la tesi vera non è iniziata.
- **Periodo all'estero**: tra ~4 mesi devi partire, ma non hai ancora identificato l'istituto né avviato contatti.
- **Autonomia tecnica**: il livello di programmazione (principiante) richiede che gli strumenti siano il più possibile usabili e ben documentati, con interfacce semplici.

---

## 2. I tre assi creativi — Idee innovative

### ASSE 1: Notazione → Spazializzazione
*Creare un sistema che colleghi la scrittura in partitura alla posizione spaziale degli oggetti audio*

**Concetto centrale**: definire un vocabolario di simboli spaziali in Dorico (tramite Playing Techniques personalizzate o Expression Maps) che vengano letti da uno script Python e convertiti in automazioni ADM-OSC.

**Idee innovative:**

**1a. "Spatial Notation Alphabet" (SNA)**
Creare un set di 15-20 simboli grafici per Dorico che rappresentino operazioni spaziali fondamentali: posizione statica (punto nello spazio), traiettoria lineare (freccia), rotazione (arco), espansione/contrazione dello spread (cerchi concentrici), elevazione (freccia verticale), zoom in/out della distanza. Ogni simbolo viene esportato nel MusicXML come playing technique con un ID univoco. Lo script Python li legge e genera i messaggi OSC corrispondenti.

**1b. "Spatial Continuo" — la parte spaziale come voce nella partitura**
Aggiungere alla partitura una o più righe dedicate (come un basso continuo, ma per lo spazio). Queste righe non producono suono: contengono solo istruzioni spaziali scritte con i simboli SNA. Il compositore le scrive come qualsiasi altra parte, con ritmo, durate e dinamiche. Lo script interpreta queste righe come "partitura spaziale" e le mappa sugli oggetti audio delle altre parti.

**1c. "Spatial Counterpoint" — contrappunto tra movimento musicale e movimento spaziale**
Applicare regole contrappuntistiche (moto contrario, moto retto, imitazione, canone) non alle note ma ai movimenti spaziali degli oggetti. Esempio: se il violino I sale di registro, il suo oggetto audio scende in elevazione (moto contrario spaziale). Se il violoncello imita il tema del violino a distanza di 2 battute, il suo oggetto replica la traiettoria spaziale del violino con lo stesso ritardo.

**1d. "Dorico → Python → Nuendo" pipeline automatica**
Dorico esporta MusicXML. Python legge le playing techniques con tag spaziali, le incrocia con le regole CRE, e genera un file CSV di automazione. Questo CSV viene importato in Nuendo come automazione sugli oggetti ADM. Tutto in un unico comando da terminale.

---

### ASSE 2: Forma musicale → Spazializzazione
*La struttura musicale genera posizioni e movimenti spaziali attraverso l'analisi dei parametri*

**Concetto centrale**: lo script analizza la partitura (o l'audio) estraendo parametri musicali, e li mappa deterministicamente su parametri spaziali tramite regole configurabili.

**Idee innovative:**

**2a. "Harmonic Field" — campo armonico come campo spaziale**
La tensione armonica (calcolata come dissonanza media degli intervalli) diventa la "temperatura" dello spazio: alta tensione = oggetti che si allontanano dal centro e si disperdono (spread alto, distanza grande); bassa tensione = convergenza verso il centro (spread basso, distanza minima). L'armonia letteralmente "dilata" o "contrae" lo spazio.

**2b. "Entropic Space" — entropia musicale come complessità spaziale**
Calcolare l'entropia di Shannon sulla distribuzione delle altezze, dei ritmi, o delle classi intervallari in finestre temporali. Alta entropia (musica imprevedibile, complessa) → movimenti spaziali irregolari, traiettorie caotiche, velocità variabile. Bassa entropia (musica prevedibile, ripetitiva) → posizioni statiche o movimenti lenti e regolari. L'imprevedibilità musicale si traduce in imprevedibilità spaziale.

**2c. "Formal Architecture" — la forma come planimetria**
Ogni sezione formale (esposizione, sviluppo, ripresa, coda) ha una "planimetria spaziale" predefinita: l'esposizione presenta gli oggetti in posizioni fisse (come personaggi che entrano in scena); lo sviluppo li mette in movimento; la ripresa li riporta alle posizioni iniziali con variazioni; la coda li fa convergere o divergere. La forma di sonata diventa una coreografia spaziale.

**2d. "Timbral Gravity" — il timbro come forza gravitazionale**
Il centroide spettrale di ogni strumento determina la sua "massa gravitazionale" nello spazio: suoni brillanti (centroide alto) vengono posizionati in alto e tendono a salire; suoni scuri (centroide basso) stanno in basso e attirano gli altri verso di sé. Creare una simulazione fisica semplificata dove gli oggetti audio hanno una massa timbrale e interagiscono gravitazionalmente.

**2e. "Dynamic Breathing" — la dinamica come respirazione spaziale**
I crescendo espandono lo spazio (gli oggetti si allontanano, lo spread aumenta); i diminuendo lo contraggono. Ma con un livello di sofisticazione: crescendo improvvisi (sforzandi) creano "esplosioni" spaziali brevi; crescendo graduali creano espansioni lente. Il dinamismo è parametrizzato non solo nel livello ma nella velocità di cambiamento (la derivata della dinamica).

**2f. "Voice Leading in Space" — condotta delle voci come condotta spaziale**
Il voice leading armonico (il modo in cui le voci si muovono da un accordo all'altro) diventa il principio che governa il movimento degli oggetti. Se il soprano sale di semitono, il suo oggetto si muove di un incremento azimutale proporzionale. Se il basso rimane fisso (pedale), il suo oggetto resta ancorato. Le risoluzioni armoniche (dominante→tonica) corrispondono a movimenti spaziali di "arrivo" verso il centro.

**2g. "Micro-tonal Space" — microtonalità come micro-spazialità**
Per composizioni che usano microintervalli: le deviazioni microtonali (quarti di tono, sesti di tono) vengono mappate su micro-movimenti spaziali, creando una corrispondenza tra la granularità dell'intonazione e la granularità del posizionamento. Un quarto di tono sopra = leggero shift azimutale. Un cluster microtonale = nube di oggetti vicinissimi ma non sovrapposti.

---

### ASSE 3: Musica elettronica/elettroacustica → Spazializzazione
*Sintesi ed elaborazione del suono in relazione con lo spazio*

**Idee innovative (semplici ma potenti):**

**3a. "Spectral Spatializer" — decomposizione spettrale nello spazio**
Prendere un suono e separarlo nelle sue componenti spettrali (tramite FFT o analisi additiva). Ogni parziale o banda di frequenza diventa un oggetto audio separato, posizionato in un punto diverso dello spazio. Il suono si "apre" spazialmente rivelando la sua struttura interna. Un singolo pad di sintetizzatore diventa un'orchestra di parziali distribuiti nel dome.

**3b. "Granular Space" — sintesi granulare spazializzata**
Nella sintesi granulare, ogni grano (frammento di 10-50ms) viene emesso da una posizione spaziale diversa. La densità dei grani corrisponde alla densità spaziale: pochi grani = pochi punti nello spazio; molti grani = una nube diffusa. La dimensione della finestra del grano influenza lo spread dell'oggetto. Parametri come scatter, pitch deviation, e density diventano contemporaneamente parametri di sintesi e parametri spaziali.

**3c. "Feedback Space" — il feedback come eco spaziale**
Creare catene di feedback (delay, riverbero) dove ogni ripetizione si muove nello spazio: il suono originale è davanti, il primo eco si sposta a destra, il secondo dietro, il terzo a sinistra, creando una spirale spaziale del feedback. Il tempo di decay del feedback corrisponde alla distanza dal centro: più il suono decade, più si allontana.

**3d. "LFO → Trajectory" — oscillatori a bassa frequenza come generatori di traiettorie**
Usare gli stessi LFO che modulano parametri di sintesi (filtro, ampiezza, pitch) per modulare contemporaneamente i parametri spaziali. Un LFO sinusoidale sul filtro cutoff genera anche una rotazione circolare dell'oggetto. Un LFO random sulla granularità genera anche movimenti browniani nello spazio. Il suono e il suo movimento sono generati dalla stessa sorgente di modulazione.

**3e. "Live Coding Space" — spazializzazione via live coding**
Usare ambienti di live coding (come SuperCollider, Sonic Pi, o TidalCycles) per scrivere simultaneamente pattern sonori e pattern spaziali. Il codice diventa la partitura, e include istruzioni sia per la sintesi che per la posizione. Ideale per performance immersive dal vivo.

---

## 3. Portfolio compositivo proposto

Sulla base dei tre assi, propongo un portfolio di **5 composizioni** che coprano sistematicamente la ricerca:

| # | Titolo di lavoro | Asse | Organico | Durata | Obiettivo di ricerca |
|---|---|---|---|---|---|
| 1 | *Spatial Counterpoint Study* | Asse 1 | Quartetto d'archi + Atmos | 8-12 min | Validare il sistema SNA (Spatial Notation Alphabet) in Dorico. Il contrappunto musicale genera contrappunto spaziale. |
| 2 | *Harmonic Field* | Asse 2 | Ensemble da camera (6-8 strumenti) + Atmos | 10-15 min | Dimostrare il mapping tensione armonica → distribuzione spaziale a scala macro (forma). |
| 3 | *Entropic Variations* | Asse 2 | Orchestra da camera + Atmos oppure acusmatico | 12-18 min | Usare l'entropia come generatore di complessità spaziale. Analisi informazionale della musica. |
| 4 | *Spectral Dissolution* | Asse 3 | Elettroacustica (fixed media) in Atmos | 8-12 min | Decomposizione spettrale nello spazio + sintesi granulare spazializzata. |
| 5 | *Film Cue Suite* | Trasversale | Musica per film immersiva (case study) | 15-20 min | Applicare tutti gli assi a cue cinematografiche. Mapping narrativo-spaziale. |

**Composizione 0 (già realizzata)**: la performance in quadrifonia del primo anno diventa il "proof of concept" iniziale, da documentare e analizzare retroattivamente.

---

## 4. Struttura della tesi — Indice ragionato

### Parte I — Fondamenti
**Capitolo 1: Introduzione**
- Contesto: l'audio spaziale nella musica contemporanea e nel cinema
- Problema: lo spazio come parametro compositivo vs. effetto di post-produzione
- Obiettivi della ricerca e domande di ricerca (RQ1-RQ9)
- Struttura della tesi

**Capitolo 2: Stato dell'arte**
- 2.1 Audio spaziale: dall'acustica architettonica all'object-based audio
- 2.2 Metadati ADM e Dolby Atmos: architettura tecnica
- 2.3 La spazializzazione nella composizione musicale: da Stockhausen a oggi
- 2.4 Musica per film immersiva: pratiche correnti e limiti
- 2.5 Notazione musicale e spazio: tentativi esistenti
- 2.6 Approcci computazionali alla composizione spaziale

**Capitolo 3: Metodologia**
- 3.1 Ricerca artistica: epistemologia e validazione
- 3.2 Il framework micro/meso/macro
- 3.3 Dual-lane architecture: analisi ⇄ creazione
- 3.4 Strumenti: Python, OSC, ADM-OSC, MusicXML
- 3.5 Criteri di valutazione delle composizioni

### Parte II — Il sistema
**Capitolo 4: Analysis Pipeline — Parsing e analisi dei metadati spaziali**
- 4.1 Parsing ADM/BW64: estrazione dei metadati degli oggetti
- 4.2 Feature extraction: descrittori spaziali e musicali
- 4.3 Visualizzazione e reporting
- 4.4 Case study analitici (analisi di mix Atmos esistenti)
- *(Risponde a RQ1, RQ2, RQ3)*

**Capitolo 5: Parameter Space Mapping — Il Compositional Rule Engine**
- 5.1 Architettura del CRE: trigger, target, funzioni di mapping
- 5.2 Regole armoniche: tensione → spread, voice leading → traiettorie
- 5.3 Regole dinamiche: ampiezza e velocità di cambiamento → distanza e espansione
- 5.4 Regole timbriche: centroide spettrale → elevazione, densità → rotazione
- 5.5 Regole informazionali: entropia, prevedibilità, complessità → comportamento spaziale
- 5.6 Scale temporali: micro, meso, macro rules in azione
- *(Risponde a RQ4, RQ5, RQ7)*

**Capitolo 6: Score-Space Integration — La notazione spaziale**
- 6.1 Il Spatial Notation Alphabet (SNA)
- 6.2 Pipeline Dorico → MusicXML → Python → Nuendo
- 6.3 Il concetto di "Spatial Continuo"
- 6.4 Contrappunto spaziale: regole e applicazioni
- *(Risponde a RQ6)*

### Parte III — Le composizioni
**Capitolo 7: Composizione 1 — *Spatial Counterpoint Study* (quartetto d'archi)**
- Genesi, processo compositivo, analisi tecnica e artistica

**Capitolo 8: Composizione 2 — *Harmonic Field* (ensemble)**
- Focus sul mapping forma → spazio

**Capitolo 9: Composizione 3 — *Entropic Variations***
- Entropia e complessità come generatori spaziali

**Capitolo 10: Composizione 4 — *Spectral Dissolution* (elettroacustica)**
- Sintesi, elaborazione e spazializzazione integrata

**Capitolo 11: Composizione 5 — *Film Cue Suite***
- Applicazione al cinema: narrativa, dialogo, musica immersiva

### Parte IV — Sintesi
**Capitolo 12: Discussione**
- 12.1 Risposte alle research questions
- 12.2 Contributi originali
- 12.3 Limiti e lavoro futuro

**Capitolo 13: Conclusioni**

**Appendici**
- A: Documentazione tecnica completa del CRE
- B: Spatial Notation Alphabet — catalogo simboli
- C: Regole CRE in formato JSON (complete)
- D: Partiture delle composizioni
- E: Link a registrazioni e render Atmos

---

## 5. Istituti europei per il periodo all'estero

### Strategia aggiornata (aprile 2026)

Il periodo all'estero è strutturato su **due destinazioni con obiettivi distinti**:

**ZHdK — Zurigo** (focus tecnico/sistemico)
- Contatto: André Bellmont
- Visita esplorativa: settimana del 14 aprile 2026
- Obiettivo: sviluppo e test del CRE, workflow Atmos/ADM, case study tecnici

**Guildhall School — Londra** (focus compositivo/applicativo per film)
- Contatto: Dr Marios Aristopoulos (marios.aristopoulos@gsmd.ac.uk) — reindirizzato da Barbara De Biasi
- Formato: Research Residency (proposta max 2 pagine)
- Obiettivo: applicazione del CRE nel contesto film music, collaborazione LFA, dialogo su game audio adattivo ↔ CRE
- Stato: da contattare

Vedere `09_internship/internship.md` per tutti i dettagli operativi.

---

### Lista completa istituti (per riferimento)

**1. IRCAM — Parigi, Francia**
- Équipe "Acoustic and Cognitive Spaces" (Olivier Warusfel)
- Progetto Sound Delta: composizione in ambienti 6DoF — direttamente connesso al tuo lavoro
- Strumenti compositivi per la spazializzazione come parametro espressivo
- Ospitano regolarmente visiting researcher
- *Perché è il #1*: è l'unico istituto che lavora esplicitamente sulla spazializzazione come parametro compositivo, non solo tecnologico

**2. ZKM — Karlsruhe, Germania**
- Institute for Music and Acoustics (IMA)
- Klangdom: 47 altoparlanti a cupola, software Zirkonium MK2
- Integrazione diretta con Dolby Atmos per pratica compositiva
- Forte tradizione di musica elettroacustica spaziale
- *Perché*: la combinazione di pratica artistica + infrastruttura immersiva è ideale per comporre le tue opere

**3. SARC — Belfast, UK (Queen's University)**
- Sonic Laboratory: 84 altoparlanti immersivi
- Centro interdisciplinare: composizione + psychoacustica + sound art
- PhD e visiting scholars attivi (attualmente 23 dottorandi + 2 visiting)
- *Perché*: forte component artistica, infrastruttura eccezionale, cultura di ricerca artistica consolidata

**4. IEM — Graz, Austria (KUG)**
- Leader mondiale in Ambisonics (Franz Zotter)
- Progetto OSIL: altoparlanti icosaedrici per proiezione 3D
- IEM Plug-in Suite: strumenti open source
- Programma di artist residency attivo
- *Perché*: se vuoi approfondire l'aspetto tecnico degli ambisonics e avere strumenti che puoi portare a casa

**5. TU Berlin — Audio Communication Group**
- Sistema WFS (Wave Field Synthesis) tra i più grandi al mondo (~2700 altoparlanti)
- Dome di 21 altoparlanti per Ambisonics/VBAP
- Ricerca su musicologia computazionale e sistemi neurali audio
- *Perché*: l'ambiente più tecnologicamente avanzato, ideale se vuoi esplorare la frontiera tecnica

### Altri istituti rilevanti

| Istituto | Luogo | Punto di forza | Adatto per |
|---|---|---|---|
| De Montfort MTI | Leicester, UK | Diffusion lab + Atmos, tradizione elettroacustica | Composizione acusmatica immersiva |
| Univ. of Huddersfield (CAPE) | UK | HISS (loudspeaker orchestra), ASPEN™ engine | Psychoacoustica + composizione |
| Aalto University | Helsinki, FI | 3 camere anecoiche, forte ricerca acustica virtuale | Aspetto percettivo/scientifico |
| NOTAM | Oslo, NO | Studio 3: dome 24 altoparlanti, Spatial Audio Salon | Composizione artistica, comunità |
| Chalmers | Gothenburg, SE | Cattura e riproduzione 3D, array sferici | Tecnologia array e Ambisonics |
| Fraunhofer IDMT | Ilmenau, DE | SpatialSound Wave, camera anecoica enorme | R&D industriale, meno artistico |
| Univ. of Agder | Kristiansand, NO | PhD di Zack Bresler su Atmos nella pop music | Se vuoi esplorare l'asse pop/cinema |

### Strategia di candidatura
1. **Entro aprile 2026**: identifica i 3 istituti preferiti e scrivi una email di primo contatto al responsabile del lab/gruppo
2. **Entro maggio 2026**: prepara un research proposal di 2-3 pagine che descriva cosa vuoi fare durante i 6 mesi
3. **Entro giugno 2026**: formalizza l'accordo con l'istituto scelto (visiting agreement)
4. **Luglio 2026**: partenza

---

## 6. Timeline operativa — Prossimi 18 mesi

### FASE A: Consolidamento (Marzo–Giugno 2026) — *Prima della partenza*

**Marzo–Aprile 2026**
- [ ] Popolare la bibliografia (almeno 50 fonti catalogate per area)
- [ ] Scrivere la bozza del Capitolo 2 (stato dell'arte) — anche parziale, è il fondamento
- [ ] Comporre la Composizione 1 (*Spatial Counterpoint Study*) — è la più fattibile perché il CRE è già pronto per quartetto d'archi
- [ ] Contattare i 3 istituti target per il periodo all'estero
- [ ] Definire il Spatial Notation Alphabet (SNA) in Dorico — almeno i 10 simboli fondamentali
- [ ] Scrivere il research proposal per il visiting period

**Maggio–Giugno 2026**
- [ ] Completare la Composizione 1 e produrre il render Atmos
- [ ] Iniziare la Composizione 2 (*Harmonic Field*) — sketch e regole CRE
- [ ] Scrivere la bozza del Capitolo 3 (metodologia)
- [ ] Finalizzare l'accordo con l'istituto estero
- [ ] Documentare la pipeline Dorico → Python → Nuendo con tutorial passo-passo

### FASE B: Periodo all'estero (Luglio–Dicembre 2026) — *6 mesi intensivi*

**Obiettivi principali all'estero:**
- [ ] Completare le Composizioni 2 e 3, sfruttando le facilities dell'istituto ospitante
- [ ] Iniziare la Composizione 4 (elettroacustica) — ideale se sei in un istituto con dome
- [ ] Scrivere i Capitoli 4 e 5 (analysis pipeline + CRE)
- [ ] Fare listening test o sessioni di valutazione con colleghi del lab
- [ ] Presentare il lavoro in un seminario interno
- [ ] Costruire network: contatti per future collaborazioni, conferenze, pubblicazioni

### FASE C: Completamento (Gennaio–Settembre 2027) — *Ultimo anno*

**Gennaio–Aprile 2027**
- [ ] Completare le Composizioni 4 e 5
- [ ] Scrivere i Capitoli 6, 7, 8, 9 (notazione spaziale + analisi composizioni)
- [ ] Sottomettere almeno 1 paper a conferenza (ICMC, SMC, NIME, AES)

**Maggio–Settembre 2027**
- [ ] Scrivere Capitoli 10, 11, 12, 13 (ultime composizioni + discussione + conclusioni)
- [ ] Revisione completa della tesi
- [ ] Preparare la presentazione di difesa
- [ ] Difesa della tesi

---

## 7. Prossimi passi immediati (aprile 2026)

1. **Visita ZHdK — André Bellmont** (settimana 14 aprile 2026)
2. **Scrivere mail a Marios Aristopoulos** (Guildhall School) per avviare il processo di Research Residency
3. **Avviare corso di registrazione immersiva** al Conservatorio di Vicenza — sfruttare come contesto per il Perspective-Based case study
4. **Comporre brano originale ~3 min** per il Perspective-Based experiment (Disklavier, struttura tripartita)
5. **18 maggio 2026**: submit extended abstract I3DA
6. **Popolare la bibliografia** — base già in `06_bibliography/bibliography.md`
7. **Definire i simboli SNA in Dorico** — almeno 10 simboli fondamentali

---

## 8. Cosa posso fare io (Claude) per te

- **Bibliografia**: cercare, catalogare e organizzare le fonti per area tematica
- **Codice**: scrivere, documentare e semplificare gli script Python del CRE, con interfacce user-friendly
- **Scrittura tesi**: aiutarti a scrivere bozze dei capitoli, revisionare, strutturare
- **Analisi**: analizzare partiture MusicXML, estrarre features, generare visualizzazioni
- **Ricerca istituti**: approfondire qualsiasi istituto, trovare contatti, preparare email
- **Template**: creare template per le regole CRE, per i simboli SNA, per i report

---

*Questo documento è vivo: aggiornalo man mano che il progetto evolve.*
