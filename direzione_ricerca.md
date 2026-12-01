# Direzione della ricerca — nota strategica per gli ultimi 18 mesi

Data: 2026-06-08 · Dottorato XL Ciclo, curriculum B (Biscarini / Pellegrin, Conservatorio di Rovigo–Vicenza)

Questo documento parte da quello che stai già facendo (framework CRE, paper I3DA, paper ISMIR) e lo confronta con due tesi di dottorato IRCAM practice-led, per decidere: che direzione dare alla ricerca, come strutturare la tesi, quali altre pubblicazioni produrre nel tempo che resta.

---

## 1. Da dove parti (asset già in mano)

Hai già tre cose che la maggior parte dei dottorandi non ha a metà percorso:

1. **Un quadro concettuale forte e originale.** Il framework CRE: progettare regole *è* comporre. Tre paradigmi, modello a tre livelli (L1 patch design / L2 partitura / L3 esecuzione). Questo è il tuo "nucleo teorico", non un contorno.
2. **Un sistema tecnico funzionante.** La pipeline score-driven per spazializzazione object-based (chroma + dinamica + registro → ADM/Atmos). È il tuo artefatto, il manufatto attorno a cui ruota tutto.
3. **Una pipeline di pubblicazione già avviata.** Paper I3DA (under review), paper ISMIR (submitted). Due colpi già partiti.

Il problema NON è "cosa fare". È **dare a questi tre asset una forma di tesi coerente** e **decidere quali 2–3 mosse aggiungere** perché il tutto regga come dottorato e non come "raccolta di cose fatte".

---

## 2. Cosa insegnano le due tesi IRCAM

Le ho lette per estrarne il modello strutturale, non i contenuti (i tuoi argomenti sono diversi). Sono due archetipi opposti e ti servono entrambi come riferimento.

### Tesi A — Devis (2025), *Creative Deep Learning on Real Time Embedded Architectures*

Tesi **monografica** a spina dorsale unica. 7 capitoli, ~225 pagine. Schema:

- Intro con research question esplicita
- Capitolo teorico-filosofico (creatività, strumentalità, distinzione *tool vs instrument*: tre criteri — espressività, interfaccia, interazione in tempo reale)
- State of the art
- Contributo tecnico 1 (FRAVE, un modello)
- Contributo tecnico 2 (Neurorack, un **artefatto fisico** come pezzo centrale)
- Capitolo filosofico di chiusura (Artificial Creativity, autorialità, agency)
- Conclusione

Metodo dichiarato: ciclo **teoria ↔ pratica ↔ feedback empirico**. Ogni capitolo tecnico corrisponde grosso modo a un paper, ma è riscritto dentro una narrazione continua. Il punto di forza: un unico artefatto-bandiera (il Neurorack) tiene insieme tutto e la riflessione filosofica fa da cornice all'inizio e alla fine.

**Cosa prendere da qui:** il modello "nucleo concettuale forte + un artefatto centrale + cornice filosofica". È molto vicino a come sei messo tu (CRE = la tua teoria della creatività/strumentalità; la pipeline = il tuo Neurorack).

### Tesi B — Golvet (2024), *Systèmes musicaux distribués: concevoir des outils web pour la recherche et la pratique artistique*

Tesi **a portfolio**. Ogni capitolo è un progetto distinto, e quasi ogni progetto è anche una pubblicazione. Schema:

- Intro con research question unica ("cosa fanno i sistemi musicali distribuiti alle ecologie della pratica artistica?") + sezione **"Publications"** esplicita (journal + conference) + sezione "Methods"
- Background
- Capitolo "ecosistema tecnologico" (l'infrastruttura comune)
- 5 capitoli-progetto (A3PM, Koryphaîos, Simone, Simone Solo, Quasimodots), ciascuno: motivazione → design → uso/studio → discussione → chapter summary
- Conclusione
- Sito web companion con materiale audiovisivo

Metodo dichiarato: **practice-based design research / research-through-design / research-creation**, con prospettive in terza, seconda e prima persona. I contributi sono mappati su due assi (prospettiva di design × sperimentazione vs creazione). Punto di forza: ogni capitolo è autonomo e pubblicabile, e la tesi si "assembla" da pezzi già validati esternamente.

**Cosa prendere da qui:** la **strategia di pubblicazione come strategia di scrittura della tesi** (ogni progetto → un paper → un capitolo), la sezione Publications esplicita, il sito companion con audio/video, e soprattutto il vocabolario metodologico practice-led (research-through-design, research-creation, prospettive in 1ª/2ª/3ª persona). Per un dottorato in Conservatorio questo lessico è oro: legittima la parte compositiva come *ricerca*, non come "applicazione".

### Il punto in comune (il più importante)

Tutte e due:
- ruotano attorno a **una sola research question** dichiarata in una frase;
- incastonano il lavoro tecnico dentro un **discorso umanistico** (creatività/strumentalità in Devis; appropriazione/ecologia della pratica in Golvet);
- hanno **un sistema/artefatto** come spina dorsale;
- **nominano i propri paper** come ossatura della tesi.

Tu hai già il sistema (la pipeline) e il discorso umanistico (CRE). Ti manca di scriverli come *una* tesi e di aggiungere la parte mancante: **la prova artistica**.

---

## 3. La direzione: la tesi della tesi

La tua frase-guida può essere qualcosa come:

> **Progettare regole per la spazializzazione object-based è un atto compositivo: definire un sistema di regole che mappa la struttura musicale nello spazio sostituisce la decisione gesto-per-gesto e diventa il livello in cui si compone.**

Da qui scende tutto:
- **L1 (patch/regole)** è il livello compositivo vero. Qui sta l'originalità.
- **L2 (partitura/feature)** è il materiale che entra nel sistema (chroma, dinamica, registro).
- **L3 (esecuzione/render)** è dove la regola diventa suono nello spazio (ADM/Atmos, e i caveat psicoacustici renderer-dipendenti che hai già messo a fuoco).

La tua tesi NON è "ho fatto un tool per spazializzare". È: **"sposto l'atto compositivo dal gesto alla regola, e lo dimostro con un sistema e con musica composta così"**. Questo è il livello di ambizione delle due tesi IRCAM.

Il pezzo che ancora non hai e che ti serve assolutamente: **almeno una composizione tua, portata in concerto/installazione, fatta con la pipeline, raccontata come research-creation in prima persona.** È l'equivalente del Neurorack di Devis o di *Quasimodots* di Golvet. Senza quello, in un dottorato di Conservatorio (curriculum compositivo) la tesi zoppica sul lato pratico.

---

## 4. Struttura della tesi proposta

Ti consiglio un **ibrido**: nucleo monografico alla Devis (perché hai una teoria forte e un sistema solo), con un capitolo-portfolio centrale alla Golvet (per capitalizzare i paper). Bozza di indice:

```
0. Introduzione
   - contesto, research question in una frase, contributi, elenco Publications, metodo
1. Comporre con le regole (nucleo concettuale: CRE)
   - rules-as-composition, analogia con la sintesi, i tre paradigmi
   - il modello a tre livelli (L1/L2/L3)
   - posizionamento: cosa rende "composizione" la progettazione di regole
2. Stato dell'arte
   - audio object-based / ADM / Atmos
   - spazializzazione algoritmica e score-driven, automazione spaziale
   - composizione assistita, mapping struttura→spazio
   - riferimenti SSMN (Ellberger/Toro Perez), e il filone ZHdK/ICST
3. Il sistema: pipeline score-driven per spazializzazione object-based
   - architettura (chroma + dinamica + registro → ADM)
   - questo è il capitolo-artefatto = paper I3DA esteso
4. [Estensione 1] — il secondo contributo tecnico (vedi §5)
   - = il tuo prossimo paper
5. Pratica compositiva: case study / opere
   - una o due composizioni realizzate con la pipeline
   - research-creation in prima persona: processo, scelte, esecuzione, cosa ha rivelato il sistema
6. Limiti percettivi e dipendenza dal renderer
   - il caveat psicoacustico (cono di confusione, phantom imaging, layout-dipendenza)
   - cosa significa per la pretesa "renderer-agnostic" del modello
7. Conclusione
   - cosa cambia nel concetto di composizione spaziale; lavoro futuro
Appendici + sito companion (audio/video delle opere, esempi di rendering)
```

Perché questo schema:
- **Cap. 1** trasforma il CRE in capitolo di teoria autonomo (come la "creatività/strumentalità" di Devis): è la tua firma intellettuale.
- **Cap. 3 e 4** sono i due paper tecnici riscritti (modello Golvet: progetto = paper = capitolo).
- **Cap. 5** è il pezzo nuovo e decisivo: la musica. Lo scrivi come research-creation, e ti dà materiale per il sito companion.
- **Cap. 6** è già pronto nella tua testa (il caveat psicoacustico): pochissimi lo trattano, ti distingue e ti mette al riparo da obiezioni in sede di difesa.

Il sito companion (modello Golvet) è quasi obbligatorio: in audio spaziale la tesi cartacea non può dimostrare niente. Renderings binaurali, video del setup, partiture/patch.

---

## 5. Roadmap pubblicazioni (cosa aggiungere)

Hai già I3DA (under review) e ISMIR (submitted). Ti servono **2 mosse aggiuntive** per chiudere bene. In ordine di priorità:

1. **Un paper su una composizione/opera realizzata con la pipeline** (taglio research-creation). Questo è il più importante perché è anche il Cap. 5 della tesi e copre il lato compositivo. Sedi possibili: TENOR (perfetta per notazione/score-driven e per profilo compositivo), o un journal tipo *Organised Sound* / *Computer Music Journal*, o atti di una conferenza di composizione/spazializzazione. TENOR è la candidata naturale: sei già nel suo perimetro tematico (partitura → spazio).
2. **Un secondo paper tecnico = l'estensione del sistema (Cap. 4).** Scegli UNA direzione tra le seguenti (non tutte), quella che ti diverte e che puoi chiudere in pochi mesi:
   - estendere il mapping a una feature in più (es. tessitura/articolazione, o un descrittore timbrico) e valutarne l'effetto percettivo;
   - studio percettivo/ascolto controllato sul caveat renderer-dipendente (collega Cap. 4 e Cap. 6, e ti dà un contributo "scientifico" misurabile, gradito in sede ISMIR/I3DA/AES);
   - portabilità/confronto fra renderer (Atmos vs HOA vs VBAP) della stessa partitura-regola: mostra cosa sopravvive del "compositivo" cambiando sala/sistema. Questo lega benissimo a un eventuale periodo ICST/ZHdK (Spat, HOA).

Non aprire più di queste. Con I3DA + ISMIR + 1 paper compositivo + 1 estensione tecnica hai **quattro pubblicazioni** e quattro capitoli di sostanza: più che sufficiente.

### Mappa pubblicazione → capitolo

| Pubblicazione | Stato | Capitolo tesi | Sede |
|---|---|---|---|
| Score-Driven Spatial Automation (I3DA) | under review | Cap. 3 | I3DA |
| Paper ISMIR | submitted | Cap. 3 o 4 | ISMIR |
| Opera/composizione (research-creation) | da fare | Cap. 5 | TENOR / journal |
| Estensione tecnica o studio percettivo | da fare | Cap. 4 (+ 6) | ISMIR/AES/I3DA |

---

## 6. Linee di ricerca / estensioni possibili (riserva)

Idee oltre il necessario, da pescare solo se avanza tempo o per il dopo-dottorato (non aprirle ora):
- generalizzare il CRE oltre la spazializzazione (regole per altri parametri compositivi: stesso impianto "progettare regole = comporre");
- collaborazione con un performer/ensemble su un'opera score-driven dal vivo (modello Simone Solo: appropriazione del sistema da parte di un terzo);
- valutazione formale "il pubblico percepisce la struttura?" — esperimento d'ascolto in sala su una tua opera;
- legame con il filone ICST/ZHdK su HOA e Immersive Arts Space, se il visiting si concretizza.

---

## 7. Piano temporale 18 mesi (orientativo)

Fine percorso ~ fine 2027. Tre semestri.

**Sem. 1 (giu–dic 2026)**
- Chiudere revisioni I3DA e ISMIR.
- **Comporre** l'opera con la pipeline (priorità assoluta: serve eseguita).
- Scrivere Cap. 1 (CRE) e Cap. 2 (stato dell'arte): sono indipendenti dai risultati, si possono fare subito.
- Visiting ZHdK se confermato (accesso ICST per la parte HOA/render → alimenta Cap. 4/6).

**Sem. 2 (gen–giu 2027)**
- Eseguire/installare l'opera; raccogliere materiale per il sito companion.
- Scrivere il paper research-creation (→ TENOR) e il Cap. 5.
- Sviluppare e scrivere l'estensione tecnica (→ Cap. 4) + paper.

**Sem. 3 (lug–dic 2027)**
- Cap. 6 (caveat percettivo) + Conclusione.
- Assemblaggio, revisione integrale, sito companion, depennamento (modello Devis: riscrivere i paper in narrazione continua).
- Consegna e difesa.

Regola di rischio: la **composizione e la sua esecuzione** sono il collo di bottiglia (dipendono da terzi, sale, esecutori). Vanno avviate per prime. La scrittura teorica è la parte che puoi sempre recuperare.

---

## 8. Decisioni aperte (da chiudere a breve)

1. **Quale opera componi e per quale dispositivo/sala?** (Atmos studio? sistema multicanale del Conservatorio? ICST a Zurigo?) — determina Cap. 5 e mezza tesi.
2. **Quale estensione tecnica scegli** tra le tre di §5.2? Sceglierne una sola, ora.
3. **Monografia o portfolio?** La mia proposta è l'ibrido di §4. Va confermato con Biscarini/Pellegrin, perché determina la forma del deposito.
4. **Lingua della tesi:** italiano o inglese? Entrambe le tesi IRCAM sono in inglese pur essendo francesi, per ragioni di diffusione. Per te l'inglese allarga la platea e riusa direttamente i paper; valuta col regolamento del ciclo.

---

### In una riga

Hai la teoria (CRE) e il sistema (pipeline): ti manca **la musica**. Componi e fai eseguire almeno un'opera con la pipeline, trasformala nel capitolo e nel paper centrale, aggiungi una sola estensione tecnica, incornicia tutto con il CRE e il caveat percettivo. Quattro paper, sette capitoli, un sito companion. Questo è un dottorato chiuso bene in 18 mesi.
