# Space–sound research at ICST (laboratorio del paper)

> [!important] Dal 12 ottobre 2026 il paper vero è `paper_spazio_timbro.md` (bozza strutturata: letteratura, domande, metodo, calendario, riferimenti). Questo file resta il **quaderno di laboratorio**: decisioni datate e ragionamenti, da cui il paper attinge.


*Paper in bozza sul lavoro a ICST, 2 novembre 2026 – 29 gennaio 2027. Si scrive in italiano e si traduce alla fine. Citazioni con chiavi Zotero `[@chiave]`; le chiavi provvisorie (articolo non ancora in Zotero) sono segnate in `bibliography.md`.*

**Convenzioni**
- `> [!link]` collegamento con un articolo o con un'altra parte della ricerca
- `> [!note]` spiegazione di un concetto
- `> [!question]` punto aperto, da decidere o da verificare

---

## 0. Quadro di riferimento (semplificato il 3 ottobre)

*Questa sezione decide. Le sezioni 1–12 sono materiale di appoggio: idee, letture, opzioni.*

> [!note] 19 ottobre: asse aggiornato
> Lorenzo ha adottato l'asse "uno o molti" (§34, §34.1): una sola relazione, la soglia fra uno e molti, scritta come curva di apertura. Delle quattro relazioni qui sotto restano distinzione (= aprire), affinità (= chiudere) e figura/sfondo; l'imitazione esce. Il paper canonico è già riscritto di conseguenza.

**Idea.** Lo spazio si compone come relazione fra suoni, non come posizione di ciascun suono, e le relazioni nascono dal timbro.

**Domanda.** Se lo spazio si compone come relazione fra suoni ricavata dal loro timbro, che forma spaziale ne nasce? E quella forma regge il passaggio da una stanza all'altra meglio delle posizioni?
*(Le tre stanze ICST non sono una seconda ricerca: sono la prova della prima. Se si compongono relazioni, ogni stanza le può riscrivere.)*

**Quattro relazioni**

| Relazione | Regola | Fondamento percettivo |
|---|---|---|
| Distinzione | timbri simili si allontanano per restare distinti; timbri diversi possono stare vicini | [@wesselTimbreSpaceMusical1979]; [@barrettSpatiomusicalCompositionStrategies2002] |
| Affinità | suoni della stessa famiglia stanno insieme come gruppo | livelli sorgente / gruppo / scena [@kendallArtisticPlaySpatial2008] |
| Imitazione | chi imita un suono ne imita anche lo spazio (eco, canone) | *spatial mimicry* [@barrettSpatiomusicalCompositionStrategies2002] |
| Figura e sfondo | il più saliente davanti e vicino, gli altri dietro e larghi | piani della scena [@kendallArtisticPlaySpatial2008] |

**Brano.** Étude di circa 10 minuti in quattro sezioni, ognuna costruita su una relazione, più una finale che le combina.

**Pipeline (aggiornata il 9 ottobre, vedi §19).** Tutto in Python, niente Max. Reaper per comporre (plugin ICST, regioni per sezioni e pesi); stem esportati → profilo morfologico → regole come forze → posizioni via OSC ai plugin ICST, oppure ADM per Atmos/Nuendo.

**Osservazione.** Per ogni relazione una misura e un ascolto, nelle tre stanze: separazione angolare (distinzione); distanza dentro il gruppo contro distanza fra gruppi (affinità); somiglianza dei percorsi (imitazione); davanti/dietro e vicinanza (figura e sfondo). Confronto chiave: regole contro mappatura semplice (posizione fissa per timbro, senza relazioni).

**Obiettivi.** (1) Artistico: brano con forma spaziale composta come relazioni. (2) Tecnico: pipeline semplice, portabile via ADM, collegata ai tool ICST. (3) Di conoscenza: quali relazioni si sentono, quali reggono il cambio di stanza, dove serve la mano del compositore.

**Messi da parte per ora:** modi macro e UST (al massimo uno o due nel brano); modulazione per frame; dal vivo, FluCoMa, Ableton SDK; strato esteso Spat5 (opzionale); Symbolist (conversazione con Rama, non lavoro del visiting).

> [!note] Spiegazione
> I piani percettivi vengono da Kendall (sorgente, gruppo, scena) e Barrett (le relazioni contano più delle posizioni). Kane serve come cautela: i descrittori sono ipotesi su ciò che si sentirà, non l'oggetto sonoro [@kane2007].

---

## 1. Domanda

**Can one rule set compose for different rooms?**
Which spatial decisions have to change when the layout changes, so that the musical form does not?

Le regole leggono una partitura e, da novembre, anche l'audio. Scrivono una scena che non appartiene ancora a nessuna stanza; un livello di calibrazione la riscrive per ogni impianto. Il renderer adatta il segnale, non la composizione.

> [!link] Collegamento
> Il paper dell'IRCAM chiude dicendo che non esiste una procedura per portare un'opera da una sala HDLA all'altra, e indica l'ADM come formato possibile [@carpentierHolophonicSoundIRCAMs2016]. La nostra domanda parte da lì.

> [!question] Punto aperto
> Formulazione del titolo: "layout-aware rules" o "room-aware"? Evitare "adaptive" da solo.

---

## 2. Contesto e letteratura

### 2.1 Spazio e timbro composti insieme
Gottfried, nella residenza IRCAM per *Fluoresce*, trova affinità fra trame timbriche e comportamenti spaziali (violoncello che oscilla fra rumore e altezza ↔ rotazione lenta in HOA a ordine basso; trame granulari ↔ stormo di sorgenti) e propone di descriverle con lo stesso spazio delle trame di Huron [@carpentierHolophonicSoundIRCAMs2016].

> [!link] Collegamento
> È il precedente diretto delle regole morfologia → spazio e della TSF. Differenza da dichiarare: lui procede per affinità scoperte a orecchio; qui le relazioni sono regole esplicite, scritte prima, salvate come metadati e quindi rileggibili e portabili.

Barrett sincronizza spazio, timbro e dinamica perché un suono veloce e vicino cambia anche filtro, volume e larghezza, come nel mondo reale [@carpentierHolophonicSoundIRCAMs2016]. Già nel 2002 sostiene che lo spazio può portare struttura se copre una gamma di stati percettivamente distinti, e che la natura del suono decide la chiarezza spaziale: alte frequenze e tessiture variabili si localizzano meglio di suoni gravi e statici [@barrettSpatiomusicalCompositionStrategies2002].

Lo "spazio timbrico" di Wessel è il precedente percettivo di tutta la linea: dai giudizi di dissomiglianza emergono due dimensioni del timbro, la brillantezza (centroide spettrale) e l'attacco, e le distanze in questo spazio predicono come si percepiscono le sequenze di timbri [@wesselTimbreSpaceMusical1979].

> [!link] Collegamento
> Le regole sono una mappa da uno spazio percettivo (il timbro) a uno fisico (la scena). Wessel mostra che nello spazio timbrico contano le relazioni: le sequenze si possono trasporre tracciando parallelogrammi. Barrett mostra che nello spazio fisico 3D contano le relazioni fra oggetti più delle posizioni [@barrettSpatiomusicalCompositionStrategies2002]. Le due cose insieme fondano l'idea che la regola debba preservare relazioni, non valori.

### 2.2 Spazializzazione spettrale
Kim-Boyle 2008 e Normandeau 2009 spazializzano il suono per bande spettrali. Qui si lavora per oggetti e relazioni fra oggetti, non per bande.

> [!link] Collegamento
> Note già esistenti: `literature_notes/normandeau2009.md`; dettagli dei quattro differenziatori nella memoria "Prior art timbro → spazio".

### 2.3 Formati e livello di scrittura

Gottfried nomina il problema da cui parte questa ricerca: timbro e forma spaziale devono andare insieme, ma gli strumenti li separano; nella DAW lo spazio è la traiettoria di una sorgente sola, scritta come curve separate per azimut, elevazione e distanza, e il compositore pensa per parametri invece che per forme. Chiede come rappresentare simbolicamente la relazione fra suono e forma spaziale, e propone strumenti di scrittura grafica [@carpentierHolophonicSoundIRCAMs2016].

> "How should a composer wishing to compose with space approach the symbolic representation of the relationship between sound and spatial form?" [@carpentierHolophonicSoundIRCAMs2016]

> [!link] Collegamento
> Le regole sono una rappresentazione simbolica di quella relazione: non si scrive la traiettoria ma il legame fra suono e spazio, e la traiettoria ne è il risultato. Una regola muove insieme più parametri e le regole relazionali e globali lavorano fra oggetti e sulla scena, non su una sorgente sola. Differenza con la notazione grafica: la grafica mostra la relazione, la regola la genera. Complementari.

Nel 2015 Gottfried aveva già formulato il problema in termini di notazione: le automazioni controllano un parametro alla volta, mentre un simbolo musicale è aggregato e contestuale; nello spazio, un punto ridotto a tre coordinate separate "ne oscura la semplicità percettiva", e il compositore tende a curare l'azimut più della distanza [@gottfriedSVGOSCTranscoding2015]. La sua soluzione separa rappresentazione e rendering: partitura grafica in SVG, interpretazione in OSC, rendering verso qualsiasi medium.

> [!link] Collegamento
> Stessa architettura a tre strati del modello di scena: rappresentazione (regole) → interpretazione (scena e calibrazione) → rendering per stanza. In entrambi il significato sta nello strato che interpreta, non nel file. Differenza: in Gottfried il compositore disegna la forma e il sistema la interpreta; qui il compositore scrive la relazione e la forma si genera dal materiale.

Con Symbolist Gottfried sviluppa la soluzione: ogni simbolo ha una rappresentazione semantica (cosa significa, primaria) e una grafica (come appare), legate da una mappatura bidirezionale definita dal compositore; i contenitori danno significato ai simboli come la chiave alle note; i dati possono arrivare via OSC da processi generativi e diventare notazione. Tra gli sviluppi previsti: traiettorie 3D e collegamento con l'SSMN dell'ICST [@gottfriedSYMBOLISTREIMAGINEDBIDIRECTIONAL].

> [!link] Collegamento
> La scena generata dalle regole è fatta di dati semantici: inviata a Symbolist via OSC, diventa notazione leggibile. È una risposta concreta alla domanda di Gottfried sulla rappresentazione simbolica della relazione suono–spazio, e una base di collaborazione: una libreria di definizioni per la scena spaziale (oggetti, larghezza, modi come contenitori, ingresso dal motore di regole).

> [!question] Punto aperto
> La rifinitura nella DAW riporta alle curve per parametro che Gottfried critica. Possibile alternativa da provare: rifinire su simboli in Symbolist, con la mappatura bidirezionale che riporta le modifiche ai dati, così versione generata e rifinita restano confrontabili. Chiedere a Rama lo stato attuale del software (il paper è del 2022). Risposta: le regole decidono la forma, la DAW ritocca, la versione generata resta accanto a quella rifinita e la differenza si misura. Domanda per Rama: come i suoi strumenti di notazione (SVG → OSC; Symbolist, da verificare) rappresentano la relazione suono–spazio, e se le regole possono esserne uno strato.
SpatDIF descrive la scena in strati e lascia vuoto quello di authoring: le regole stanno lì. L'ADM (ITU-R BS.2076) trasporta la geometria, non l'acustica della sorgente.

### 2.4 Critica dell'oggetto sonoro
Schaeffer: è l'oggetto sonoro percepito a indicare il segnale da studiare, mai il contrario [@kane2007].

> [!note] Spiegazione
> "Oggetto" ha qui due sensi: l'oggetto audio dell'ADM (uno stem con metadati) e l'oggetto sonoro di Schaeffer (un'unità percettiva). Le regole agiscono sul primo; l'ascolto decide sul secondo.

---

## 3. Modello di scena

Sorgenti (partitura, stem audio) → descrittori → **regole micro** → **modello di scena** (ogni oggetto nel tempo: posizione, larghezza, distanza, movimento) → **calibrazione layout-aware** → uscite (ADM / ADM-OSC portabile; Spat5 OSC esteso per direttività e stanza).

Due assi entrano dall'alto:
- **tempo**: i modi macro, dichiarati sulla timeline, agiscono sulle regole;
- **stanza**: il profilo d'impianto agisce sulla calibrazione.

Chi decide: il compositore scrive regole, materiale e modi; il motore li applica; la rifinitura si fa a mano nella DAW e la versione generata resta accanto a quella rifinita.

> [!note] Spiegazione
> Vocabolario degli attributi spaziali (Rumsey, ripreso da Kendall): dimensionali (larghezza, distanza, profondità, direzione) e immersivi (envelopment, presenza), su livelli annidati sorgente / ensemble / scena [@kendallArtisticPlaySpatial2008]. Il modello di scena usa già posizione, larghezza, distanza e movimento; profondità ed envelopment sono da aggiungere a livello di scena.

> [!link] Collegamento
> Deck su Miro "One rule set, three rooms", slide 4; `ICST_Zurich.md` §23–26.

---

## 4. Regole micro (per oggetto)

Descrittori per oggetto, non sul mix: loudness, centroide spettrale, flatness, flux, densità di attacchi, altezza se tonale. Prima serie, da provare e rivedere.

| Livello | Regole |
|---|---|
| Locale (un oggetto) | centroide → elevazione; attacco → dimensione (attacco netto = punto, suono tenuto = largo); flux → velocità; decadimento → distanza (Chowning) |
| Relazionale (fra oggetti) | sovrapposizione spettrale → separazione; morfologia simile → vicinanza; imitazione → canone spaziale; oggetto più saliente → davanti |
| Globale (scena) | densità → larghezza della scena; classe morfologica → posizione "casa"; nel silenzio l'oggetto resta dov'era |

Tecnica: smoothing legato al tempo musicale, isteresi sulle soglie, contro-regole ammesse se dichiarate.

> [!link] Collegamento
> I tre livelli delle regole corrispondono ai livelli della scena uditiva: locale = sorgente, relazionale = ensemble, globale = scena [@kendallArtisticPlaySpatial2008]. I due descrittori delle prime regole locali, centroide e attacco, sono le due dimensioni dello spazio timbrico di Wessel [@wesselTimbreSpaceMusical1979].

> [!link] Collegamento
> Separazione: la distanza timbrica separa già i flussi [@wesselTimbreSpaceMusical1979]; separazione spaziale e movimento aumentano i suoni distinguibili (8 suoni fermi → circa 5 percepiti, di più se si muovono) [@barrettSpatiomusicalCompositionStrategies2002]. Proposta: la separazione spaziale cresce al diminuire della distanza timbrica, e il movimento lento è uno strumento di separazione.

> [!link] Collegamento
> Imitazione → canone spaziale corrisponde alla *spatial mimicry* di Barrett: trasferire l'identità spaziale da un materiale all'altro, efficace se il suono non ha un forte legame con la fonte [@barrettSpatiomusicalCompositionStrategies2002].

> [!question] Punto aperto
> Regole che dividono un oggetto in bande o grani possono rompere l'identità della sorgente: il raggruppamento ("una sorgente larga" o "molte sorgenti") va composto, non subito [@kendallArtisticPlaySpatial2008].

> [!question] Punto aperto
> Quali descrittori reggono davvero? Non difenderli come validati: è parte della domanda.

---

## 5. Modi macro (nel tempo)

I modi riconfigurano le regole per secondi o decine di secondi (guadagni, smoothing, relazioni attive, larghezza della scena). Vengono dalle Unità Semiotiche Temporali (Delalande, MIM). Esempi: *en flottement*, *élan*, *trajectoire inexorable*, *par vagues*, *chute*. Sono dichiarati dal compositore, non riconosciuti in automatico.

> [!link] Collegamento
> Le UST vengono dalla scuola di Schaeffer: trattarle come tipologie storiche, non come essenze [@kane2007]. I modi contestuali (immagine, dialogo) sono il lavoro di Greenwich.

> [!link] Collegamento
> Come uno staccato cambia significato con la dinamica [@gottfriedSVGOSCTranscoding2015], la stessa regola cambia comportamento con il modo: il modo è il contesto che dà significato alle regole. Proposta di collaborazione con Gottfried: modi disegnati come simboli grafici e interpretati dal motore di regole; in Symbolist i modi sarebbero contenitori sulla timeline, che danno significato ai simboli che contengono [@gottfriedSYMBOLISTREIMAGINEDBIDIRECTIONAL]; utile anche per notare modi e gesti spaziali nella parte notata dell'étude (§8).

> [!question] Punto aperto
> Un modo "l'oggetto diventa ambiente": Barrett usa lo spettro come perno fra oggetto e risonanza dello spazio (una campana che diventa drone) e la granulazione per passare da un punto all'occupazione dello spazio, tenendo stabile l'altezza perché la trasformazione sia accettata [@barrettSpatiomusicalCompositionStrategies2002].

---

## 6. Calibrazione layout-aware

Il profilo d'impianto contiene: risoluzione, regioni stabili e instabili, angolo minimo per tenere separati due oggetti, budget di energia della scena. La psicoacustica entra come parametro, non come affermazione.

Ipotesi: distanza e larghezza reggono il cambio d'impianto meglio dell'azimut.

> [!link] Collegamento
> Barrett ha provato a riscalare il movimento per ogni sala e ha rinunciato per complessità [@carpentierHolophonicSoundIRCAMs2016]: la calibrazione è un modo di automatizzare quel passaggio.

> [!link] Collegamento
> La sala cambia anche il timbro: le prime riflessioni colorano il suono con filtraggi a pettine [@holbrookSoundObjectsSpatial2019]. Se le regole leggono il timbro, la sala sposta anche il loro ingresso percepito: possibile voce del profilo d'impianto.

---

## 7. Impianto tecnico a ICST

- **Composition Studio**: 17 diffusori 3D (5 + 8 + 4), 5.1, due quadrifonie, ascolto stereo.
- **Labor**: cupola Ambisonics.
- **WFS**: 8 moduli × 32 = 256 diffusori indirizzabili.
- **Software**: ICST Ambisonics Tools (OSC, non ADM), Max, Pure Data; Spat5 come strato esteso.
- **Deliverable tecnico**: ponte ADM-OSC → ICST Ambisonics Tools.

> [!note] Spiegazione
> WFS ricostruisce il fronte d'onda con file fitte di altoparlanti: permette sorgenti dietro le pareti, onde piane e sorgenti "focalizzate" dentro la sala; sopra la frequenza di aliasing la ricostruzione non è più esatta. HOA codifica la scena in armoniche sferiche indipendenti dall'impianto e la decodifica sugli altoparlanti disponibili [@carpentierHolophonicSoundIRCAMs2016].

> [!question] Punto aperto
> Synth in istituto? Online nessun elenco: chiedere a Gottfried o Johannes.

---

## 8. Il pezzo

Étude di circa 10 minuti: elettronica e una breve parte notata, registrata in Italia prima di partire. Forma in bozza: locale → relazionale → globale. Una versione per stanza; presentazione al colloquium.

> [!link] Collegamento
> Modello: *Fluoresce* di Gottfried, violoncello con WFS e HOA [@carpentierHolophonicSoundIRCAMs2016].

---

## 9. Valutazione

1. **Misura senza ascoltatori**: vettore energia rispetto alla direzione voluta, separazione angolare dopo il rendering, bilancio di energia; mapping ingenuo contro regole layout-aware.
2. **Ascolto in cieco**: render A/B con chiave tenuta da uno script; valutazione documentata, non studio percettivo.
3. **Panel** dopo il colloquium, se capita.

> [!link] Collegamento
> Barrett confronta ordini HOA con test in cieco informali fra colleghi esperti [@carpentierHolophonicSoundIRCAMs2016]: è il nostro livello 2.

> [!question] Punto aperto
> Misurare e ascoltare anche fuori dal centro: l'analisi va fatta dalla posizione reale dell'ascoltatore, non da un centro ideale [@holbrookSoundObjectsSpatial2019]. Aggiungere 2–3 posizioni fuori asse alla misura del vettore energia.

---

## 10. Calendario

- **Novembre**: front-end audio, ponte ADM-OSC, ramo Spat5; 2–3 sessioni brevi.
- **Dicembre**: composizione nello studio piccolo; 6–8 sessioni prima della pausa.
- **Gennaio**: sale grandi, misure e ascolti su tre sistemi, colloquium; finito entro il 23.

---

## 11. Punti aperti

> [!question] Punto aperto
> Coordinate polari (ADM) o cartesiane riferite alla stanza? Convenzione da fissare a novembre.

> [!question] Punto aperto
> Sede del paper: Organised Sound (non Classe A), Computer Music Journal, TENOR 2027?

---

## 12. Pipeline tecnica (proposta del 3 ottobre)

**Principio:** quattro strati collegati da file leggibili (analisi → regole → calibrazione → uscita); cuore offline e deterministico, per un ciclo modifica → ascolto di pochi secondi e versioni confrontabili e misurabili. Il tempo reale solo per le parti dal vivo, riusando lo stesso motore.

```
stem audio ─► profilo per suono (JSON) ─┐
partitura MusicXML ─► descrittori I3DA ─┼─► motore di regole ─► scena (JSON) ─► calibrazione ─┬─► ADM BWF ─► EAR / Dolby Renderer
modi sulla timeline (marker) ───────────┘    (locali, relazionali, globali)     (profilo d'impianto) ├─► ADM-OSC ─► Nuendo + Atmos
                                                                                                  ├─► OSC ─► ICST Ambisonics Tools
                                                                                                  └─► OSC esteso ─► Spat5
```

- **Tempo unico:** secondi dall'inizio della sessione. Parte notata registrata col click, per non dover allineare audio e partitura.
- **Profilo per suono** (JSON accanto al file audio): riassunto (durata, registro, centroide e flatness medi, tipo d'attacco, inviluppo); serie temporali smussate a 25–50 Hz (loudness, centroide, flatness, flux, densità di attacchi, altezza se tonale); dichiarazioni del compositore (classe morfologica, ruolo, posizione "casa", gruppo, salienza, eccezioni). Segmentazione in **eventi analizzati** (non "oggetti sonori", cfr. Kane). Perché: analisi una volta sola, correzione manuale (livello L2), regole relazionali calcolate fra profili, riuso a Greenwich.
- **Strumenti:** analisi in Python (librosa, eventualmente Essentia); regole e calibrazione in Python estendendo il motore I3DA, regole e modi in YAML, scena salvata con la versione delle regole; uscite: ADM BWF + EAR (ascolto e misura; verificare gli strumenti ADM del pacchetto `ear`), ADM-OSC verso Nuendo/Atmos (rifinitura), patch Max verso ICST Ambisonics Tools e Spat5; tempo reale con FluCoMa in Max → OSC → stesso motore Python. Max for Live solo per parti dal vivo o modulare. Niente applicazione con interfaccia grafica: pacchetto Python con comandi `analyze`, `compose`, `render`, `send`.
- **Ciclo di composizione:** stem dalla DAW → `analyze` e correzione dei profili → modi come marker → `compose` → `render` o `send` → ritocco → rifinitura finale in Nuendo ed export ADM; confronto generato/rifinito come dato di ricerca.
- **Ordine di costruzione:** (1) profili su 3–4 suoni; (2) 3–4 regole locali + ADM BWF ascoltato con EAR; (3) regole relazionali + un modo; (4) ponte OSC verso ICST e Spat5; (5) calibrazione sui tre impianti a Zurigo. Passi 1–2 già in ottobre a casa.

> [!question] Punto aperto
> Convenzione di coordinate della scena interna (polare come ADM e ICST, o cartesiana come Atmos) e conversioni per ogni uscita; da fissare prima del passo 2.

### 12.1 Scale temporali dell'analisi (3 ottobre)

L'analisi per frame (finestra 20–40 ms, passo ~10 ms) dà una serie temporale, non un profilo. La morfologia sta su scale più lunghe:

| Scala | Durata | Cosa si descrive | Cosa decide nello spazio |
|---|---|---|---|
| frame | ~10 ms | centroide, loudness, flatness, flux | modulazione dentro il gesto (velocità, tremito, respiro della larghezza) |
| evento | 0,2–qualche s | forma: andamento del centroide, tipo d'attacco, stabilità, durata, tonale/rumoroso | il gesto: punto fermo, traiettoria, apertura, allontanamento |
| sezione | decine di s | densità, varietà | modi macro: quanto spazio, inerzia, regole attive |

Scelta: **ibrido** (l'evento sceglie il comportamento, i frame lo modulano, il modo regola i parametri). Segmentazione per novità/attacchi/silenzi, correggibile a mano nel profilo. Possibili classi trovate dai dati (raggruppamento di eventi simili, es. FluCoMa) e rinominate dal compositore.

> [!note] Spiegazione
> Lo spazio non deve seguire ogni frame: l'udito spaziale integra su centinaia di millisecondi, e su materiale elaborato i descrittori per frame sono rumorosi. Su violoncello elaborato: altezza solo dove tonale; descrittori più robusti loudness, centroide, flatness, flux, densità di attacchi.

> [!question] Punto aperto
> Primo test su uno stem reale di violoncello: curve dei descrittori, segmentazione automatica, riassunto per evento, confronto con l'ascolto; da lì il formato del profilo.

### 12.2 FluCoMa: quando usarlo (3 ottobre)
- **Utile per:** taglio in eventi con soglie regolate ascoltando (Max), descrittori in tempo reale per parti dal vivo (→ OSC → motore), raggruppamento in famiglie e mappe di somiglianza. Gratuito, documentato, cultura Max di ICST.
- **Non serve per:** descrittori offline di base (librosa), regole, scena, calibrazione, ADM.
- **Rischio:** due sistemi per gli stessi descrittori (librosa offline, FluCoMa dal vivo) danno valori diversi e regole che si comportano diversamente in studio e in sala.
- **Decisione:** étude solo su supporto fisso → Python/librosa, FluCoMa come banco di prova per segmentazione e famiglie; parte dal vivo → FluCoMa ovunque per i descrittori (versione da riga di comando dentro la pipeline; interfaccia Python della comunità da verificare).

> [!question] Punto aperto
> L'étude ha una parte dal vivo (strumento in sala, modulare) o è su supporto fisso? Decide il ruolo di FluCoMa.

**Decisione (3 ottobre):** étude su supporto fisso, possibile parte dal vivo in futuro → fondamenta in Max. FluCoMa è l'unica fonte dei descrittori, offline oggi (oggetti `fluid.buf…` sui file) e dal vivo domani: stessi algoritmi, nessun rifacimento.

| Strato | Dove |
|---|---|
| Analisi (eventi, descrittori, famiglie) | Max + FluCoMa, offline |
| Profili per suono | JSON scritto da Max |
| Regole, scena, calibrazione | Python (motore I3DA esteso, regole in YAML) |
| ADM BWF e misure | Python (EAR, vettore energia) |
| Ascolto e invio ai renderer | Max (Spat5, ICST Ambisonics Tools, ADM-OSC) |
| Dal vivo (futuro) | Max + FluCoMa → OSC → motore |

Comunicazione via file (profilo, scena) e OSC. Motore in JavaScript dentro Max solo se in futuro servisse tutto in Max. Primo passo: patch Max che carica uno stem, lo taglia in eventi, calcola i descrittori per evento e scrive il profilo JSON.

**Revisione della decisione (3 ottobre, stessa sera):** il profilo morfologico si estrae in **Python**, non in FluCoMa. Ragioni: il profilo morfologico è una seconda analisi su misura sulle curve dei descrittori (pendenze, forma dell'inviluppo, tipo d'attacco, stabilità); in Python si scrive, si esegue e si verifica con grafici direttamente con Claude; è più riproducibile e documentabile per il paper. Ascolto dei tagli: Python esporta marker (Reaper/Nuendo) o file per evento da ascoltare in DAW. Max resta per ascolto, invio ai renderer e dal vivo futuro; FluCoMa per esplorazione e dal vivo, rifacendo allora i pochi descrittori necessari e allineandoli a quelli Python sullo stesso file.

### 12.3 Automazioni nella DAW e modi come regioni (idea di Lorenzo, 3 ottobre)

Idea: (1) profili morfologici dalle clip; (2) i profili generano automazioni importabili in una DAW; (3) per il meso, l'Ableton Extensions SDK modifica tutte le automazioni in una porzione di timeline.

- **Ableton Extensions SDK:** beta pubblica da giugno 2026, JavaScript, Live 12 Suite; accesso a tracce, clip, MIDI, device, tempo, import di file, render. **Non verificata** la scrittura delle automazioni dell'arrangement in un intervallo; niente integrazione con Max for Live; Ableton non ha panner a oggetti né ADM. Test di un'ora prima di decidere.
- **Correzione concettuale:** un modo non è una trasformazione delle curve generate (perderebbe il legame con le regole: regole relazionali attive, inerzia, risposte fra oggetti). Il modo è una **regione** sulla timeline che fa **rigenerare** quella porzione con i suoi parametri. Stesso gesto in DAW, logica diversa.
- **DAW:** Nuendo (import dell'ADM BWF con automazioni per oggetto nel panner Atmos, flusso I3DA) per comporre e rifinire; Reaper + EAR Production Suite (EBU) per il gesto "regione → modo → rigenera" via ReaScript, con ADM aperto; Ableton solo se è la DAW preferita e dopo il test dell'SDK.
- **Pipeline:** clip → profili (Python) → regole + modi → scena → automazioni nella DAW (ADM in Nuendo, script in Reaper, Extension in Ableton da verificare); modi segnati come regioni, rigenerazione solo della porzione.

Fonti: https://www.ableton.com/en/blog/introducing-extensions-sdk/ · https://cdm.link/ableton-extensions-beta/

> [!note] Spiegazione (5 ottobre)
> I plugin ICST (AmbiEncoder, VST3/AU) ricevono OSC: `/icst/ambi/sourceindex/euler [indice] [yaw] [pitch] [roll]` e rimandano `/icst/ambi/sourceindex/xyz`. Il ponte verso i tool ICST è quindi un traduttore Python, testabile a casa in Reaper. Unità, distanza e roll da verificare. Dettagli in `ICST_Zurich.md` §32.

---

## 13. Il paper che ne esce: gap, ipotesi, struttura (9 ottobre)

*Decisioni confermate da Lorenzo: tutto in Python (niente Max), uscite Atmos/ADM e ICST Ambisonics via OSC, analisi morfologica dell'audio → dati per le regole, brano di massimo 10 minuti.*

### Il gap
Quattro filoni, ognuno fa un pezzo:
1. **Timbro → posizione** [@wesselTimbreSpaceMusical1979; Einbond & Schwarz, ICMC 2010; @kimboyle2008; @normandeau2009]: ogni suono riceve un posto assoluto dai suoi descrittori. Nessuna relazione fra suoni, uscita legata all'impianto, nessuna verifica fra stanze.
2. **Spazializzazione automatica** (Guo et al., *SPHERE*, arXiv 2608.30559, EMNLP 2026): da stem a azimut ed elevazione con un modello linguistico-audio e sei ricompense "centrato, bilanciato, spazioso" ispirate alle convenzioni di missaggio. L'obiettivo è un mix convenzionale, le regole stanno dentro il modello.
3. **Pensiero spaziale dei compositori** [@barrettSpatiomusicalCompositionStrategies2002; @kendallArtisticPlaySpatial2008; Smalley 2007]: le relazioni contano più delle posizioni, ma sono descritte, non rese operative.
4. **Portabilità** (Peters, Marentakis, McAdams 2011; Lynch & Sazdov, CMJ 41/1 2017, tecniche confrontate su tre configurazioni di altoparlanti): trattata come problema di formato o di tecnica, non come conservazione delle relazioni.

**Il vuoto:** nessuno rende operativa la composizione di *relazioni* spaziali ricavate dalla morfologia del suono come regole esplicite, e nessuno verifica se le relazioni reggono il cambio di stanza meglio delle posizioni.

### Ipotesi verificabili
- **H1:** con le regole relazionali, i raggruppamenti spaziali percepiti coincidono con quelli timbrici più che con una mappatura assoluta (baseline: posizione fissa per descrittore).
- **H2:** fra le tre stanze ICST, le misure relazionali (ordine delle separazioni angolari, rapporto distanza dentro/fra gruppi, figura davanti) restano più stabili delle posizioni assolute, e gli ascoltatori giudicano gruppi e figura in modo più coerente.
- Avvertenza: nei metadati le posizioni sono identiche per costruzione; ciò che cambia fra stanze è il rendering e la percezione. Le misure vanno fatte sul suono reso (vettori energia/velocità, registrazioni con testa artificiale) e con l'ascolto.

### Dati in più, gratis
**Registro degli interventi della mano**: ogni correzione manuale del compositore alla scena generata viene annotata (dove, quanto, perché). Misura dove le regole non bastano: risponde all'obiettivo di conoscenza (3).

### Struttura del paper
Titolo provvisorio: *Composing Spatial Relations from Sound Morphology: Rule-Based Object Metadata Across Three Rooms*.
1. Introduzione con un esempio concreto (due suoni di violoncello quasi uguali che le regole allontanano), ripreso in conclusione.
2. Lavori correlati: i quattro filoni e il vuoto.
3. Metodo: profilo morfologico per evento; quattro regole relazionali; baseline assoluta; calibrazione per stanza; uscite ADM e OSC ICST.
4. Il brano come caso di studio (10 minuti, quattro sezioni + finale).
5. Valutazione: misure sui metadati e sul suono reso nelle tre stanze; ascolto (8–12 persone, giudizi di raggruppamento e figura, regole contro baseline).
6. Risultati. 7. Discussione: cosa reggono le relazioni, dove è servita la mano. 8. Conclusione.

### Dove pubblicarlo
- Prima una conferenza (ICMC o SMC 2027; scadenze da verificare), poi la rivista.
- **Organised Sound** se prevale il brano e la riflessione compositiva (non è Classe A).
- **Journal of New Music Research** (Classe A in tutti i settori) se la valutazione d'ascolto regge.

### Letture nuove
Einbond & Schwarz 2010 (priorità, open access City Research Online); Guo et al. 2026 *SPHERE*; Schumacher & Bresson 2010, *Spatial sound synthesis in computer-aided composition*, Organised Sound 15/3 (OMPrisma); Lynch & Sazdov 2017 (CMJ 41/1); Singh & Bregman 1997 sul timbro nella segregazione dei flussi.

---

## 14. Versione Organised Sound: su cosa puntare (9 ottobre)

*Lorenzo preferisce un paper compositivo, non tecnico-scientifico. Il §13 resta come materiale per un eventuale secondo paper (conferenza o JNMR).*

**Tesi centrale (una sola):** scrivere lo spazio come relazioni fra suoni, invece che come posizioni, cambia lo statuto dell'opera spaziale. Un brano scritto a posizioni è legato al suo impianto, come un quadro alla sua tela (*autografico*, nel senso di Goodman, *Languages of Art*, 1968). Un brano scritto a relazioni si comporta come una partitura: ogni sala lo esegue, e l'opera è ciò che resta uguale fra un'esecuzione e l'altra (*allografico*). Le tre sale ICST diventano tre esecuzioni dello stesso brano, non tre test.

**Perché è da Organised Sound:** domanda estetica e compositiva (che cos'è l'opera spaziale), prova data da un brano, ascolto riflessivo del compositore e di pochi ascoltatori esperti; i numeri sostengono, non dimostrano. Si collega a SSMN e alla notazione dello spazio (Toro Pérez, Gottfried): interlocutori naturali a ICST.

**Tre fili che reggono la tesi:**
1. Il materiale: le quattro relazioni ricavate dalla morfologia (distinzione, affinità, imitazione, figura e sfondo) come "armonia dello spazio".
2. Il lavoro: regole come sbozzatura, mano del compositore come rifinitura (metafora della scultura); il registro degli interventi manuali dice dove l'opera ha richiesto la mano e quindi cosa le regole non sanno scrivere.
3. La prova: ascolto del brano nelle tre sale, confrontato con una versione a posizioni fisse. Cosa resta riconoscibile, cosa si perde, cosa cambia carattere.

**Struttura possibile:** apertura con un momento del brano ascoltato in due sale; lo spazio come posizione nella tradizione (Chowning, Normandeau, Einbond & Schwarz) e come relazione (Barrett, Kendall, Smalley); le quattro relazioni come materiale; il brano, sezione per sezione; le tre sale come tre esecuzioni; la mano del compositore; conclusione sull'identità dell'opera spaziale. Tecnica (Python, ADM, ICST Ambisonics) in un riquadro o un'appendice breve.

**Rischi:** (a) non promettere che le relazioni "reggono" in senso percettivo forte senza ascolto; parlare di ciò che il compositore e gli ascoltatori hanno sentito. (b) Goodman va usato con cautela, come lente e non come teoria da dimostrare. (c) Organised Sound esce per numeri tematici: verificare le call aperte; accetta anche contributi non tematici.

**Collegamento:** questo è il paper Organised Sound della memoria (forma spaziale emergente, i due visiting come un esperimento); a Zurigo il fronte è il timbro, a Greenwich l'immagine.

---

## 15. Toro Pérez e Gottfried rispetto alla mia ricerca (9 ottobre)

| | Toro Pérez (con Ellberger, Schütt: SSMN) | Gottfried | Io |
|---|---|---|---|
| Chi decide lo spazio | il compositore, gesto per gesto | il compositore, a orecchio | regole esplicite + mano |
| Da dove nasce | intenzione, scritta con simboli | affinità fra trame timbriche e comportamenti spaziali (*Fluoresce*, spazio delle trame di Huron) | analisi morfologica del suono |
| Direzione | spazio come parametro notato | spazio → timbro (*spatial timbre*: WFS e HOA usati per creare timbro) | timbro → spazio |
| Strumento | notazione (tassonomia, simboli, MuseScoreSSMN), rendering separato | rappresentazione separata dal rendering (SVG → OSC, Symbolist) | regole in Python, metadati ADM |
| Opera e sala | performance practice dell'elettroacustica: le opere come repertorio vivo da interpretare (*Les Espaces Électroacoustiques*, ICST) | portabilità fra sale aperta, ADM indicato come strada (Carpentier et al. 2016) | relazioni che ogni sala esegue |

**Sintesi:** nessuno dei due ricava lo spazio dal suono con regole. Ognuno copre un lato della tesi Organised Sound: Toro Pérez il "come si scrive lo spazio perché un'altra sala lo esegua" (notazione + prassi esecutiva = opera allografica); Gottfried il legame timbro–spazio e la rappresentazione.

**Cosa farebbero probabilmente col mio étude (da verificare parlandoci):** Toro Pérez chiederebbe come si scrive: le relazioni si possono notare con i simboli SSMN? Che margine resta all'interprete nella sala? Gottfried girerebbe la freccia: usare lo spazio per fare timbro, scegliere le affinità a orecchio, rendere la scena leggibile e modificabile in Symbolist.

**Domande per il primo incontro:**
- a Toro Pérez: la tassonomia SSMN ha una categoria per le relazioni fra suoni (non solo posizione e movimento)? Come tratta l'ICST la differenza fra eseguire un'opera spaziale in sale diverse e ricrearla?
- a Gottfried: in *Fluoresce* le affinità timbro–spazio erano scelte a orecchio: cosa perderebbero diventando regole? La scena generata può diventare una partitura Symbolist?
- Johannes (probabilmente Johannes Schütt, coautore SSMN): da chiarire il ruolo.

**Letture da completare:** Gottfried 2013, *Studies on the Compositional Use of Space* (IRCAM); Gottfried 2026, *Living Intermedia* (Organised Sound, First View); Ellberger, Toro Pérez et al. 2015 (TENOR, paradigma della notazione).

---

## 16. Idea: il profilo morfologico come metadato che viaggia con l'audio (9 ottobre, da ragionare)

**L'idea di Lorenzo.** L'audio non porta posizioni ma la descrizione della propria morfologia nel tempo (*profilo morfologico*). Le posizioni si calcolano all'ascolto e si adattano.

**Cosa cambia:** la decisione spaziale si sposta dal momento della composizione a quello dell'ascolto. È la forma tecnica della tesi allografica (§14): l'opera = audio + profili + regole; la sala è l'interprete.

**Quattro strati:**
1. profilo morfologico (descrittivo: cos'è il suono), per oggetto, nel tempo, calcolato una volta offline sullo stem asciutto;
2. regole (prescrittive: cosa vuole il compositore), per brano; le relazioni richiedono tutta la scena, quindi le regole lavorano sulla scena intera al momento del rendering;
3. profilo della sala (impianto, acustica);
4. posizioni di riferimento (facoltative): per i renderer che non capiscono il profilo e come versione ascoltata e approvata.

**Precedenti:**
- MPEG-7 (2002): descrittori timbrici standardizzati come metadati, ma per cercare e indicizzare, non per rendere.
- ADM: già contiene metadati semantici che i renderer usano per adattarsi (per esempio l'importanza degli oggetti e il tipo di contenuto, da verificare in BS.2076-2), ma niente sul timbro; possibile estensione con elementi custom (da verificare) o file JSON a fianco.
- Perez Gonzalez & Reiss (EURASIP 2010, DAFx 2007): panning stereo automatico in tempo reale dal contenuto spettrale, regole incrociate fra tracce per ridurre il mascheramento. Il precedente tecnico più vicino, ma l'obiettivo è un mix, non una composizione, e nessun metadato viaggia.
- SPHERE (2026): stessa logica, appresa da un modello.
- SpatDIF: strato di authoring vuoto.
- Peeters & Deruty 2010: "descrizione morfologica" del suono.

**Rischi e domande:**
- Autorialità: il compositore non ascolta ogni realizzazione. Servono limiti (tolleranze), anteprime in sale di riferimento, posizioni di riferimento come rete di sicurezza.
- Il descrittore non è la percezione (Kane); la sala cambia anche il timbro (Holbrook).
- Le regole devono girare in tempo reale: fattibile, perché l'analisi pesante è fatta prima.

**Per Zurigo costa poco:** i profili JSON erano già previsti (§12). Basta far girare le regole per ciascuna sala invece che una volta sola: stesso audio, stessi profili, stesse regole, tre profili di sala. Il test delle tre sale diventa la prova dell'idea.

**Decisioni aperte per Lorenzo:** (1) le regole viaggiano con il brano (del compositore) o appartengono alla sala/al renderer? Proposta: viaggiano col brano. (2) Tenere le posizioni di riferimento? Proposta: sì.

**Valutazione (9 ottobre):** più forte come contributo di tesi, non come titolo del paper Organised Sound. Nel paper è il meccanismo che realizza la tesi allografica (una sezione); la proposta di formato (profilo come metadato standard) è un secondo paper, per un pubblico AES/EBU. Si vede solo confrontando più sale: in una sala sola l'ascoltatore sente una realizzazione e basta.

**MPEG-7, sì o no (9 ottobre):** non come formato di lavoro. Si può generare da un file audio (MPEG-7 Audio Encoder, Java, Crysandt, RWTH Aachen / Univ. Politecnica delle Marche, LGPL, mpeg7audioenc.sourceforge.net: AudioSpectrumCentroid/Spread, Flatness, Envelope, Harmonicity, FundamentalFrequency, LogAttackTime…), ma lo standard è del 2002, in XML pesante, con strumenti fermi da anni e nessun renderer che lo legge. Decisione proposta: MPEG-7 come **vocabolario di riferimento** (nomi e definizioni dei descrittori, citabili come standard), profilo calcolato in Python (librosa/Essentia, che implementano descrittori equivalenti) e salvato in **JSON accanto all'audio**, con un campo che dichiara a quale descrittore MPEG-7 corrisponde ciascuna colonna.

**Python in tempo reale (9 ottobre):** sì a velocità di controllo (descrittori e posizioni a 25–50 Hz), no per l'elaborazione del segnale campione per campione. Strumenti: sounddevice (ingresso audio a blocchi), Essentia in modalità streaming o aubio (attacchi, altezza) per l'analisi dal vivo, python-osc per l'uscita. librosa è pensata per l'offline. Limiti: garbage collector e GIL danno piccole irregolarità di qualche millisecondo, irrilevanti per muovere oggetti. Per l'étude il tempo reale serve solo alle regole in sala (leggere); l'analisi resta offline. Per il dal vivo futuro: o Python con Essentia/aubio, o FluCoMa in Max che manda i descrittori via OSC alle stesse regole Python.

---

## 17. Le regole come strumento compositivo, non come meccanismo (9 ottobre)

*Lorenzo: l'obiettivo resta lo spazio come parametro compositivo attivo; il processo non deve essere meccanico; le regole devono facilitare sistemi complessi.*

**Proposta: le relazioni come forze, non come mappature.** Una mappatura dice "brillante → in alto": meccanica, prevedibile. Una forza dice "due suoni simili si respingono, due suoni della stessa famiglia si attraggono, il suono più saliente è attratto verso il davanti". Ogni oggetto si muove sotto la somma delle forze di tutti gli altri, nel tempo: con poche regole locali nasce un comportamento collettivo che a mano non si disegnerebbe (stesso principio dei boids usati da Kim-Boyle e da Gottfried in *Fluoresce*, ma con forze ricavate dal timbro).

**Dove sta il compositore (tre livelli, cfr. modello L1/L2/L3):**
1. disegna il sistema: quali forze esistono e come dipendono dal profilo morfologico;
2. compone le forze nel tempo, in una "partitura delle regole": quanto pesa ogni relazione sezione per sezione, quale vince quando due sono in conflitto, quanta inerzia hanno gli oggetti;
3. rifinisce a mano (scultura).

**Cosa rende il processo vivo e non meccanico:**
- pesi che cambiano nel tempo (la distinzione cresce, l'affinità si scioglie): sono gesti formali;
- conflitti fra relazioni risolti da priorità che il compositore sposta: è lì che nasce la complessità;
- inerzia e memoria: gli oggetti non saltano, hanno una storia;
- contraddizione voluta: lo spazio può andare contro il timbro (raggruppare suoni diversi, separare suoni uguali) come evento formale. È lo spazio che porta forma propria, non che la segue (paper Organised Sound in memoria);
- rigenerazione veloce: le regole servono a esplorare molte versioni spaziali e scegliere, non a decidere al posto del compositore.

**Conseguenza per l'étude:** le quattro sezioni non dimostrano una regola ciascuna; ognuna è un processo composto (per esempio la distinzione che cresce da zero finché il gruppo esplode nella sala). Il finale mette le relazioni in conflitto e la forma nasce dalle priorità che cambiano.

---

## 18. Il processo reale di composizione: lo spazio dentro il pensiero iniziale (9 ottobre)

**Il problema (Lorenzo):** se compongo i suoni e poi li faccio analizzare, lo spazio diventa una conseguenza dei suoni, non un parametro pensato dall'inizio.

**Risposta: niente processo lineare (comporre → analizzare → spazializzare), ma un anello.**
1. **Si parte dallo spazio.** Prima dei suoni, un piano spaziale per sezione: che cosa deve succedere nello spazio (es. "uno sciame che si divide in due famiglie", "una figura che si stacca dallo sfondo e viene avanti") e con quali forze/pesi.
2. **Si scelgono e compongono i suoni per il loro comportamento spaziale**, come un orchestratore sceglie gli strumenti per come si fondono: se voglio due famiglie che si separano, compongo due famiglie timbriche con variazioni interne.
3. **Comporre il timbro = comporre lo spazio.** Una trasformazione timbrica (un suono che si schiarisce, un attacco che si ammorbidisce) è un gesto spaziale, perché cambia le forze. Come nel quartetto I3DA scegliere un accordo è scegliere un posto.
4. **Ascolto immediato.** Ogni frammento si sente subito spazializzato (7.1.4 a casa o binaurale), mentre si compone: l'analisi non è un passo successivo se il risultato arriva in pochi secondi, come un pianoforte restituisce subito quello che suoni.
5. **La partitura delle regole** (pesi, priorità, inerzia) si compone in parallelo e può contraddire i suoni.
6. **Rifinitura a mano** alla fine.

**Strumento che serve (da costruire prima di Zurigo):** l'anello deve girare senza passare da Claude ogni volta. Uno script Python che sorveglia la cartella degli stem: quando un file cambia, ricalcola il profilo e la scena; durante la riproduzione nel DAW (Reaper o Nuendo) manda le posizioni via OSC al renderer (ADM-OSC → Atmos, oppure ICST AmbiEncoder). Claude serve a costruire e rivedere le regole, non a stare nel ciclo di ogni ascolto.

**Ciclo di lavoro tipo:** idea spaziale della sezione → bozza di 2–3 suoni → ascolto spazializzato → correzione dei suoni o dei pesi → nuovo ascolto. Lo spazio decide quanto il suono.

**Editing non distruttivo nei DAW (9 ottobre):** tagli, allungamenti, dissolvenze e guadagni di clip non toccano il file nel pool: il progetto salva solo i riferimenti (punto d'inizio nel file, durata, dissolvenze). Lo script non deve quindi sorvegliare la cartella dei media (analizzerebbe gli originali, non ciò che suona). Soluzione: **esportare gli stem dal progetto** (mono, asciutti, senza panning, tutti dall'inizio del progetto così il tempo del profilo = tempo del brano) in una cartella dedicata, ed è quella che lo script sorveglia. In Reaper l'esportazione degli stem si lega a un solo comando con ReaScript (anche in Python), che può avviare l'analisi; Nuendo ha l'esportazione in batch dei canali ma è meno programmabile. Alternativa scartata per ora: leggere il file di progetto .RPP (testo) e ricostruire la timeline, fragile con stretch e effetti di take. Per la fase di composizione: Reaper.

**Reaper come ambiente di composizione (9 ottobre):**
- Plugin ICST in Reaper: AmbiEncoder per le sorgenti (OSC `/icst/ambi/sourceindex/euler`, §32 di ICST_Zurich.md), decodifica per l'impianto di casa o binaurale; la stessa sessione si porta a Zurigo cambiando solo il decoder.
- **Regioni (non marker) per i modi e le sezioni:** una regione ha inizio e fine. Convenzione di nome leggibile da Python, per esempio `S2 | distinzione 0.8 | affinita 0.2`, oppure solo un nome (`S2_sciame`) che rimanda a un blocco YAML con i pesi. Il comando di esportazione (ReaScript) scrive anche `regioni.json` accanto agli stem, in tempo di progetto come gli stem.
- Passaggi fra regioni: un tempo di transizione dichiarato (es. 4 s) in cui i pesi passano gradualmente dai valori di una regione a quelli della successiva, per evitare salti.
- Opzione successiva: la "partitura delle regole" come curve di automazione in Reaper (una traccia di controllo con un plugin JSFX vuoto, un cursore per peso); ReaScript legge i punti delle curve e Python li usa come pesi nel tempo. Le regioni danno la forma, le curve il dettaglio.
- Ricordare il quadro (§0): modi al massimo uno o due nel brano; le regioni servono soprattutto a sezioni e pesi.

---

## 19. La pipeline approvata (9 ottobre)

*Lorenzo: "mi piace questa pipeline".*

1. **Reaper**: si compone ascoltando lo spazio; plugin ICST (AmbiEncoder + decoder per casa o binaurale; a Zurigo cambia solo il decoder). Regioni per sezioni e pesi; poi curve di automazione su una traccia di controllo.
2. **Un tasto (ReaScript)**: esporta gli stem (mono, asciutti, senza panning, dall'inizio del progetto) e le regioni in `regioni.json`.
3. **Python, analisi**: per ogni stem il profilo morfologico in JSON (descrittori nel tempo con corrispondenze MPEG-7, eventi).
4. **Python, regole**: le relazioni come forze, pesate dalla partitura delle regole, con transizioni fra regioni, inerzia, priorità nei conflitti.
5. **Uscita durante la riproduzione**: posizioni via OSC all'AmbiEncoder ICST (`/icst/ambi/sourceindex/euler`), sincronizzate col trasporto di Reaper; in seguito ADM per Nuendo/Atmos.
6. **Profilo della sala**: a Zurigo le stesse regole girano per tre sale.

**Ordine di costruzione proposto:** (a) profilo morfologico su 2–3 suoni di prova; (b) una sola forza (distinzione) e invio OSC all'AmbiEncoder in Reaper; (c) comando di esportazione + regioni; (d) le altre forze; (e) sincronizzazione col trasporto; (f) ADM. Da (a) a (c) entro fine ottobre.

---

## 20. Materiale del brano: tutto elettronico o campionato (10 ottobre)

**Decisione di Lorenzo:** niente parte notata registrata da uno strumentista (difficile trovarne uno a Zurigo). Il brano si fa con suoni elettronici o strumenti campionati. Sostituisce la "breve parte notata, registrata in Italia" (§7) e la "parte notata registrata col click" (§12).

**Perché funziona meglio per la ricerca:**
- la pipeline approvata (§19) parte dall'audio, non dalla partitura: la partitura resta il fronte del paper I3DA;
- con la sintesi si controlla la morfologia: si progettano famiglie di suoni con variazioni interne lungo brillantezza, attacco, rumorosità. Comporre il timbro = comporre lo spazio (§18), qui in modo diretto;
- stem mono e asciutti per costruzione;
- l'opera su supporto fisso, eseguita da ogni sala, rafforza la tesi allografica (§14): la sala è l'unico interprete.

**Fonti di materiale:**
1. sintesi (Continuum Haken/EaganMatrix con controllo continuo del timbro; synth software; Max per suoni progettati);
2. strumenti campionati: solo librerie con microfoni vicini, asciutte, mono o quasi, con tecniche estese per avere varietà morfologica; evitare patch con stanza incorporata;
3. registrazioni sul campo a Zurigo, trattate;
4. Klavierautomat ICST (se Kocher risponde): strumento acustico vero, suonato dalla macchina, quindi senza bisogno di un esecutore.

**Prossimo passo:** definire 2–3 famiglie timbriche per le quattro relazioni (es. tessiture granulari e rumorose; suoni intonati risonanti; impulsi), ciascuna con variazioni interne, e provarle con il profilo morfologico prima di partire.

---

## 21. Tutto dentro Reaper: un pulsante invece di VS Code (10 ottobre)

**Domanda di Lorenzo:** si può fare un plugin in Reaper che faccia quello che oggi fa Python da VS Code (generare gli OSC, gestire le modulazioni dei plugin ambisonici)?

**Tre strade:**
1. **Plugin VST vero (C++/JUCE):** possibile ma sproporzionato. Scartato.
2. **JSFX** (plugin nativi di Reaper, linguaggio EEL2): girano in tempo reale, hanno la FFT per analizzare il suono, si scambiano dati fra tracce con la memoria condivisa `gmem`, e i loro cursori si possono collegare ai parametri dell'AmbiEncoder con il *parameter linking* di Reaper, senza OSC. Linguaggio limitato: buono per il dal vivo, scomodo per regole complesse.
3. **ReaScript che scrive automazioni (scelta proposta):** un'azione di Reaper (Lua) esporta gli stem e le regioni, lancia Python (analisi + regole, che restano lì) e **scrive le posizioni come curve di automazione** sui parametri di azimut ed elevazione dell'AmbiEncoder ICST (API `GetFXEnvelope`, `InsertEnvelopePoint`).

**Perché la 3:**
- un tasto in Reaper; VS Code serve solo a scrivere le regole, non nel lavoro quotidiano;
- niente OSC per comporre: Reaper suona e renderizza le curve da solo, sempre sincronizzate;
- **la mano del compositore lavora direttamente sulle curve generate**: la rifinitura (scultura) diventa modificare automazioni, e si vede cosa hanno fatto le regole;
- rigenerare = riscrivere le curve; conviene proteggere i tratti ritoccati a mano (per esempio regioni marcate "manuale" che lo script non tocca);
- l'OSC resta solo per Nuendo/Atmos e per il dal vivo; il JSFX (strada 2) resta per un eventuale dal vivo futuro.

**Da verificare:** nomi e numero dei parametri automatizzabili dell'AmbiEncoder ICST in Reaper (quante sorgenti per istanza, unità di azimut/elevazione, distanza); Lua chiama Python con `reaper.ExecProcess`.

**Controlli delle regole in Reaper (10 ottobre):** un pannello JSFX su una traccia di controllo (`ICST Zurich/reaper/regole_pannello.jsfx`, bozza) espone i parametri delle regole come cursori: distinzione, affinità, imitazione, figura e sfondo, inerzia, scala verticale, regola che vince nei conflitti, tempo di transizione. Valori fissi = cursore; valori nel tempo = curva di automazione (la partitura delle regole). L'azione ReaScript legge cursori e curve (campionate per esempio a 10 Hz), le passa a Python e riscrive le automazioni dell'AmbiEncoder. Per un ascolto quasi immediato: profili morfologici in cache, si ricalcolano solo le regole; un ciclo ReaScript può rigenerare da solo quando un cursore cambia. Interfaccia più ricca (manopole, pulsante "Rigenera") possibile con l'estensione ReaImGui, in un secondo momento.

**Come Python arriva alle automazioni (11 ottobre):** Python non tocca Reaper. Calcola la scena e scrive `posizioni.csv` (traccia, tempo, azimut, elevazione) nella cartella del progetto; uno script Lua dentro Reaper (`ICST Zurich/reaper/scrivi_automazioni.lua`, bozza non provata) legge il file, trova in ogni traccia l'AmbiEncoder e i parametri di azimut ed elevazione, converte i gradi nel valore del parametro e inserisce i punti di automazione (`GetFXEnvelope`, `InsertEnvelopePoint`, `Envelope_SortPoints`), in un solo passo annullabile. Conversione: la pipeline produce x, y, z; azimut = angolo nel piano, elevazione = angolo sopra il piano; la convenzione dell'ICST (dove sta lo zero, verso positivo a sinistra o destra) è da verificare. Forma dei punti: quadra per i salti agli eventi, lineare per i movimenti con inerzia (punti a 20–50 Hz). Python dentro Reaper (ReaScript Python) è possibile ma scomodo con le librerie di analisi: meglio Lua per scrivere, Python per pensare.

**Fattibilità della catena in Reaper (11 ottobre):** fattibile; ogni pezzo è una tecnica nota. Rischi in ordine:
1. *Musicale (il vero lavoro):* tarare le forze perché il risultato sia bello e percepibile. Iterativo, si fa ascoltando.
2. *AmbiEncoder ICST:* non verificato che esponga azimut ed elevazione come parametri automatizzabili per ogni sorgente. Ripieghi: encoder IEM (gratuiti, parametri automatizzabili) oppure OSC verso l'ICST, già documentato.
3. *Esportazione degli stem:* lo stem va preso prima dell'encoder, altrimenti contiene lo spazio. Lo script disattiva l'encoder durante l'esportazione e lo riattiva dopo; esportazione mono dall'inizio del progetto.
4. *Ascolto a casa:* ambisonico su pochi altoparlanti o binaurale rende male davanti/dietro; non tocca la catena, tocca il giudizio.
5. *Estensione del progetto:* pannello, rigenerazione automatica, regioni protette sono comodità da aggiungere dopo.
Atmos resta un ramo separato: dallo stesso `posizioni.csv` si scrive l'ADM per Nuendo.

**Prova minima prima di partire:** (a) installare i plugin ICST e leggere i parametri dell'AmbiEncoder; (b) lo script Lua disegna un cerchio finto; (c) profilo su due suoni + una forza → CSV → automazione → ascolto. Se (a) fallisce: encoder IEM o OSC.

---

## 22. L'eredità per l'ICST: uno strumento che altri possono usare (11 ottobre)

**Idea di Lorenzo:** a fine residenza lasciare all'ICST lo script di Reaper e il codice Python, perché chiunque possa replicare il lavoro.

**Cosa serve perché sia davvero replicabile:**
- un archivio pubblico con il codice (per esempio GitHub, o un archivio della ZHdK se esiste), con una licenza aperta da concordare con l'ICST;
- un README con installazione passo per passo (versioni di Reaper, Python, plugin; macOS e Windows) e un solo comando di installazione delle dipendenze (`requirements.txt` con versioni fissate);
- un progetto Reaper di esempio con due o tre suoni, pronto da aprire;
- la spiegazione delle regole e del pannello: cosa fa ogni cursore, con un esempio sonoro;
- **i profili delle tre sale ICST già inclusi**: studenti e colleghi possono usare lo strumento subito, in quelle sale;
- una versione fissata con DOI (Zenodo), citabile nel paper e nella tesi.

**Perché conviene:** risponde alla richiesta di riproducibilità della review I3DA; dà al paper Organised Sound un riferimento verificabile; è un contributo concreto all'istituto, nella tradizione dei suoi strumenti aperti (ICST Ambisonics Tools). Possibile presentazione-laboratorio di un'ora a fine gennaio.

**Attenzioni:** concordare con Toro Pérez forma, licenza e attribuzione; preparare uno strumento per altri richiede tempo (documentazione, prova su un altro computer): riservare le ultime due settimane di gennaio; il brano resta opera di Lorenzo, nell'archivio solo i suoni di esempio con i diritti in regola.

---

## 23. Gli strumenti Reaper dell'ICST: Kristall Motion Map e Ambi Motion Map (11 ottobre)

**Cosa sono** (ambisonics.ch, guida ICST Ambisonics Plugins):
- *ICST Kristall Motion Map* v2.4.0: script Lua per Reaper con interfaccia grafica in tempo reale; fino a 64 sorgenti dell'AmbiEncoder_64 come punti di un reticolo cristallino 3D mossi da un sequencer a passi; trasformazioni globali (rotazione, zoom, offset, deriva), quantizzazione di spazio e tempo, levigatura esponenziale (tempo di glide), **interazione fra istanze per vicinanza** (raggio, decadimento); preset; importazione di strutture cristalline reali (Crystallography Open Database). Pannello JSFX con 15 cursori letti a ogni fotogramma, automatizzabili. Anteprima OSC via Python. Realizzato "in collaborazione con e ispirato da **Eli Stine**, ospite della ICST Studio Residency 2026". Autore del codice: "JS / Codex" (JS probabilmente Johannes Schütt; da verificare).
- *ICST Ambi Motion Map*: interfaccia + **writer** `JS_Write_AmbiEncoder64_Spat_Motion_Automation.lua` che scrive automazioni X/Y/Z per fino a 64 sorgenti sulla selezione temporale (12 punti/s di default, 17 forme di traiettoria, quantizzazione, cancellazione delle curve esistenti, regione di render).

**Cosa risolve per noi (verificato nel codice):**
- l'AmbiEncoder_64 è automatizzabile per sorgente: parametri X, Y, Z normalizzati 0..1 (0.5 = centro), indice API = 10 + (s-1)·5 + {0, 1, 2}; un'unica traccia, una sorgente per canale;
- assi: +X destra, +Y davanti, +Z alto, come la pipeline: basta portare x, y, z da -1..1 a 0..1;
- anteprima dal vivo: `/icst/ambi/sourceindex/aed indice azimut elevazione distanza`, azimut 0° davanti, +90° destra, distanza euclidea; Lua manda le righe a un processo Python che spedisce l'OSC.
- Conseguenza: gli stem stanno su tracce proprie e vanno ai canali della traccia dell'encoder; esportarli è già "prima dell'encoder", niente da disattivare.
- `reaper/scrivi_automazioni.lua` riscritto su questa mappatura (bozza, da provare).

**Spunti da prendere:** pannello JSFX letto dallo script (stesso schema già proposto); trasformazioni globali, in particolare lo **zoom come calibrazione per sala**; levigatura = inerzia; quantizzazione come scelta compositiva; modello di distribuzione (pacchetto zip, README, guida online, versioni numerate, video).

**La differenza da dichiarare:** gli strumenti ICST generano il movimento dalla geometria (forme, reticoli, sequencer), indipendente dal suono, come la traiettoria di *Turenas*; la loro interazione dipende dalla vicinanza nello spazio. Il mio strumento ricava la geometria dal suono: le relazioni nascono dalla morfologia. Complementari: stessa uscita (automazioni X/Y/Z dell'AmbiEncoder_64), stessa famiglia di script. **L'eredità per l'ICST (§22) può diventare un modulo di questa famiglia**, costruito con Johannes, sul modello della residenza di Eli Stine.

---

## 24. La versione minima e solida (11 ottobre)

*Dopo il Kristall (2872 righe, in gran parte interfaccia grafica): fare poco, bene, centrato sulle regole.*

**Principio:** niente interfaccia nostra. Si usa quella di Reaper: cursori JSFX, curve di automazione, selezione temporale. La complessità va nelle regole, non nei pulsanti.

**Versione 1 (prima di partire):**
1. *Analisi* (Python): per ogni stem solo quattro descrittori a 25 Hz (brillantezza, rumorosità, intensità, attacchi); risultato salvato e riusato finché lo stem non cambia.
2. *Regole* (Python): due relazioni + inerzia.
   - Distinzione: suoni simili si allontanano, in proporzione alla somiglianza e al peso.
   - Figura e sfondo: il suono più saliente viene avanti e vicino.
   - Inerzia: levigatura esponenziale (come il glide del Kristall).
   - Calcolo semplice e stabile: per ogni istante una posizione "di casa" per traccia (scelta dal compositore) più gli spostamenti dovuti alle relazioni, poi levigatura. Niente simulazione fisica iterativa (rischio di instabilità).
3. *Pannello JSFX*: quattro cursori (distinzione, figura, inerzia, zoom). Automatizzabili.
4. *Un'azione Lua*: lancia l'esportazione degli stem con un preset di render salvato una volta; legge i cursori e le loro curve; lancia Python; scrive le automazioni X/Y/Z dell'AmbiEncoder_64 **solo dentro la selezione temporale**, come il writer ICST. Così le parti ritoccate a mano fuori dalla selezione sono protette per costruzione.
Dimensioni stimate: Python circa 300 righe, Lua circa 150, JSFX 15.

**Versione 2 (novembre, a Zurigo):** affinità con famiglie dichiarate dal compositore nel nome della traccia (es. `A_granuli1`, `A_granuli2`, `B_campane`): una scelta compositiva, non un raggruppamento automatico; zoom e rotazione tarati per le tre sale.
**Versione 3 (gennaio, se c'è tempo):** imitazione; esportazione ADM per Atmos; pacchetto per l'ICST.

**Fuori, per scelta:** interfaccia grafica propria, anteprima OSC dal vivo, rigenerazione automatica, modi macro, profili di sala oltre zoom e rotazione, simulazione fisica.

**Conseguenza per il paper e il brano:** si parte da due relazioni ben fatte (distinzione, figura e sfondo); affinità e imitazione entrano se reggono. Meglio due relazioni che si sentono che quattro che si confondono.

**Infrastruttura da riprendere dagli strumenti ICST (11 ottobre):**
- Precisazione sui ruoli: negli strumenti ICST quasi tutto è in Lua (generazione, interfaccia, scrittura delle automazioni); Python serve solo come ponte OSC per l'anteprima, lanciato da Lua con una pipe. Nel nostro strumento Python fa la parte pesante (analisi e regole) e Lua scrive. Stessa coppia, ruoli diversi.
- Da riprendere: struttura del pacchetto (`scripts/`, `jsfx/`, `README.md`); Lua che lancia Python e gli passa righe di testo (con la gestione Windows: `pythonw`, poi `python`); impostazioni salvate in ExtState di Reaper; pannello JSFX letto con `TrackFX_GetParam`; convenzioni del writer (selezione temporale, cancella le curve esistenti, modalità latch, regione di render `BFormat_TS` per il render B-format della guida ICST); mappatura dei parametri dell'AmbiEncoder_64.
- Licenza degli script ICST non indicata: riprendere gli schemi e scrivere codice nostro; chiedere a Johannes prima di copiare parti.
- Primo esercizio consigliato: installare plugin e Ambi Motion Map, scrivere una traiettoria con il writer ICST e guardare le curve che produce; poi il nostro cerchio di prova con `scrivi_automazioni.lua`.

---

## 25. I suoni per la distinzione (11 ottobre)

**Dubbio di Lorenzo:** un suono complesso, ricco di armoniche, sembra difficile da spostare e da separare da un altro.

**Tre cose diverse da tenere separate:**
1. *Localizzare un suono complesso è più facile, non più difficile.* Lo spettro ricco dà all'orecchio più indizi (differenze di tempo nei gravi, di livello e di filtraggio del padiglione negli acuti). I più difficili sono i suoni quasi puri e i gravi sotto i 200 Hz circa.
2. *La somiglianza si misura sul profilo, non sullo spettro intero.* Due suoni complessi possono essere molto diversi o molto simili; la complessità non decide la somiglianza. Ma un suono che cambia nel tempo ha descrittori che oscillano, quindi la forza di distinzione oscilla: l'inerzia serve anche a questo.
3. *Il vero limite è la fusione.* Due suoni simili che iniziano insieme e hanno armoniche in rapporto semplice possono fondersi in un solo oggetto anche se sono in posti diversi (Bregman: per i suoni simultanei gli indizi spaziali contano poco rispetto ad armonicità e attacco comune). Allora la distinzione non produce "due suoni separati" ma "un suono largo". È un effetto compositivo da sapere usare, non un errore.
Dove la distinzione funziona meglio: suoni simili ma con attacchi sfasati, spettri sovrapposti che si mascherano (la separazione spaziale li smaschera), timbri ricchi di rumore e transitori.

**Set di prova proposto (6 suoni):** due tessiture granulari quasi identiche (semi diversi); una variante più brillante; un suono armonico ricco; uno quasi puro; un impulso. Ascolto con distinzione a 0 e a 1, attacchi insieme e sfasati. Domanda: da quale somiglianza in giù serve allontanare, e quando invece i suoni si fondono comunque.

**Descrittori per la somiglianza:** nella versione 1 bastano brillantezza, rumorosità, intensità, attacchi; aggiungere eventualmente l'armonicità (separa intonato da rumoroso). Alternativa più ricca ma meno leggibile: distanza fra MFCC, la misura standard di somiglianza timbrica.

---

## 26. Prima analisi reale: estratto elettroacustico (12 ottobre)
File `ICST Pipeline/Audio exemples/clip 1.wav` (11,7 s, 48 kHz, stereo, correlazione L/R 0,2). Script `pipeline/analizza.py` (v0.1); uscite in `ICST Pipeline/profili/` (JSON + PNG). Sezioni dalla novità: 1,6 / 6,0 / 8,2 / 11,2 s. Apertura acuta e armonica (0–1,6 s, senza gravi), poi massa grave inarmonica e più forte (1,6–8 s), schiarimento (8,2–10,7 s), dissolvenza. Lezioni: attacchi inutili nelle tessiture dense (usare la novità); le miscele vanno decomposte in strati; la correlazione stereo può guidare la larghezza dell'oggetto. Correzioni fatte: piattezza in dB; i bordi del file esclusi dai confini di sezione.
- 12 ottobre, confronto con iZotope RX (spettrogramma di Lorenzo): confini a 1,6 / 6,0 / 8,2 s confermati (a 6,0 s entrano nuovi parziali a circa 1,2, 2, 3, 4, 8 kHz); a 2,1 s compare una riga a 13 kHz (attacco trovato a 2,12); un cambio nella banda dei 400 Hz verso 7,5 s non è un confine. Lo strato di parziali tenuti per tutta la durata spiega la piattezza bassissima (−56 dB). L e R hanno lo stesso contenuto: la decorrelazione viene da fase e riverbero, non da materiali diversi. Per separare gli strati: RX Deconstruct (tonale/rumoroso) a mano, oppure tracciamento dei parziali (PM2 in Partiels).

## 27. Tracciamento dei parziali e strati (12 ottobre)
`pipeline/parziali.py` (Loris via `loristrck`, installato nel venv). Prima versione con sottrazione dei parziali risintetizzati: fallita (residuo con la stessa energia dell'originale, sintesi non in fase). Seconda versione con maschera sullo spettro originale: residuo 10 dB sotto. Impostazioni: risoluzione 60 Hz, finestra 25 Hz (81 parziali > 2 s, contro 22 con le impostazioni di base). Uscite in `ICST Pipeline/strati/` (wav tonale e residuo, png, json). Profili: tonale 12,6 sone, piattezza −74 dB, percussività −19 dB, centroide 1900 Hz; residuo 4,2 sone, −50 dB, −8 dB, 3000 Hz; sharpness quasi uguale. Distanza media 4,0. Da fare: ascoltare i due wav (artefatti della maschera?); idea: tensione armonica dai parziali come ponte con le regole I3DA.
- 12 ottobre, ascolto degli strati: nel residuo si sentivano acuti continui. Correzioni in `parziali.py`: maschera larga in proporzione alla frequenza (0,6 %) e criterio di continuità nel tempo (filtro mediano orizzontale contro verticale, margine 2; Driedger, Müller, Disch 2014). Continuo sopra 5 kHz nel residuo da −30,7 a −38,1 dB circa (−8 dB). Versioni precedenti conservate come `_v1`. Profili: tonale 12,9 sone, residuo 2,8; distanza 3,6; la brillantezza non distingue gli strati. Considerazione: nel brano i suoni nascono già in strati; la separazione serve al materiale trovato.

---

## 28. L'obiettivo della ricerca: lo spazio relazionale porta forma? (12 ottobre)
Lorenzo: strumento compositivo, non commerciale; relazione timbro–spazio–forma; relazioni fra suoni nello spazio secondo un senso formale.
- **Obiettivo proposto:** metodo in cui la forma spaziale nasce dalle relazioni timbriche; capire a quali condizioni *porta forma* invece di *seguire* la forma del suono (McAdams 1989: discriminabile, categorizzabile, memorizzabile, gerarchizzabile).
- **Tre aspetti su cui concentrarsi:** (1) gli *stati di scena* come vocabolario formale (coesione/dispersione, figura/sfondo, bilanciamento, profondità, numero di gruppi): la "armonia" dello spazio; (2) le *funzioni formali* dello spazio (introduzione, contrasto, culmine, ritorno, chiusura), una per sezione dell'étude; (3) *seguire o portare*: i meccanismi che fanno divergere spazio e timbro (pesi nel tempo su timbro stabile, inerzia e memoria, contraddizione voluta).
- **Verifica:** doppia curva di novità (timbrica e spaziale, Foote) + segmentazione all'ascolto (versione mono contro spazializzata; Deliège 1987, Clarke & Krumhansl 1990), ripetuta nelle tre sale.
- Collegamento col paper Organised Sound in memoria (forma spaziale emergente da regole locali, stato e calibrazione globale). Paper aggiornato: §2.6, §2.7, §3 (obiettivo centrale, D1, H3), §4.7 (punti 3–4).

---

## 29. Analisi del Kristall Motion Map (12 ottobre, codice v2.4.0 installato da Lorenzo)
- **Architettura:** un unico script Lua (2872 righe, circa due terzi interfaccia `gfx`), ciclo `reaper.defer` a ogni fotogramma: lettura del pannello JSFX → lettura OSC in ingresso → aggiornamento delle istanze → trasformazioni globali → invio OSC → disegno.
- **Non scrive automazioni e non tocca i parametri dell'encoder.** Muove le sorgenti solo via OSC `/icst/ambi/sourceindex/aed` (≤ 60 Hz) tramite un processo Python lanciato con `io.popen` (righe di testo su stdin). Usa `TrackFX_GetParam` solo per leggere il JSFX. È uno strumento dal vivo: nulla resta nel progetto, il render offline non lo riproduce (da verificare: registrazione con traccia in modalità latch).
- **Motore per istanza:** posizione = inizio + passo × offset → rotazione → scala → limiti (clamp/wrap/mirror) → quantizzazione → levigatura esponenziale `alpha = 1 − exp(−dt/glide)`; poi globali: rotazione pitch/yaw/roll, zoom, traslazione.
- **Interazione:** forze a coppie con raggio e decadimento (lineare, quadratico, gaussiano), quantità *send* e *receive* per istanza; agiscono su offset e velocità in base alla distanza **spaziale**.
- **Pannello JSFX:** cercato per nome su qualsiasi traccia, riletto a ogni fotogramma, nuova ricerca ogni 3 s se manca, versione riconosciuta dal numero di parametri.
- **Trasporto:** in modalità BPM, Play azzera tutte le istanze (movimento deterministico e ripetibile), Stop mette in pausa.
- **Impostazioni:** preset e sessione salvati in ExtState di Reaper; adattatore dell'host isolato in una sezione (portabilità).
- **Writer ICST (Ambi Motion Map), diverso:** scrive automazioni X/Y/Z per sorgente; **tara ogni parametro** leggendo il valore mostrato dal plugin a 0, 0,5 e 1; prepara le curve (`B_ACTIVE`, `B_VISIBLE`, `B_ARM`); punto di guardia dopo la fine della selezione.

**Cosa prendiamo:** levigatura esponenziale (= inerzia); forme di decadimento e *send/receive* (asimmetria: la figura "manda" distinzione, lo sfondo la "riceve"); ricerca del JSFX per nome; azzeramento al Play per il determinismo; zoom/rotazione globali per la sala; adattatore dell'host; taratura dei parametri come nel writer. **Cosa non prendiamo:** interfaccia `gfx`, sequencer a passi, generazione dal vivo come unica uscita. **La nostra differenza di fondo:** l'interazione dipende dalla distanza timbrica, non spaziale, e il risultato è scritto nel progetto (automazioni), quindi ripetibile, renderizzabile e modificabile a mano.
**Uscite previste:** (A) automazioni, principale; (B) anteprima OSC alla Kristall, in un secondo momento.
**Script di prova scritti:** `reaper/icst_parametri.lua` (elenca nomi, unità e intervalli dei parametri dell'encoder) e `reaper/cerchio_prova.lua` (cerchio per due sorgenti nella selezione temporale, con taratura). `scrivi_automazioni.lua` andrà aggiornato con la taratura dopo l'esito.

### 29.1 Analisi dell'Ambi Motion Map (12 ottobre, bundle installato da Lorenzo)
Due script: interfaccia grafica (1541 righe) e writer (1113 righe). L'interfaccia **non scrive nulla da sola**: mette le impostazioni in una tabella globale (`_G.JS_AMBIENCODER64_SETTINGS`) e lancia il writer con `dofile`. Se il writer parte da solo, chiede i valori con `GetUserInputs`. L'anteprima dal vivo dell'interfaccia usa l'OSC, come il Kristall.
**Writer, in ordine:** selezione temporale → trova l'encoder per nome → **scopre i parametri per nome** (X/Y/Z, azimut/elevazione/distanza, numero della sorgente nel nome), con ripiego sull'indice 10 + (s−1)·5 → tara ogni parametro (valore mostrato a 0, 0,5 e 1) → traccia in modalità *latch* (`I_AUTOMODE = 4`), nasconde le altre curve → `PreventUIRefresh` → per ogni sorgente e asse: cancella i punti nella selezione, scrive 12 punti/s (fino a 120) più un punto di guardia 5 ms dopo la fine → ordina le curve → crea o aggiorna la regione `BFormat_TS` per il render B-format → un solo passo annullabile. Chiede conferma oltre 100 000 punti.
**Scoperta sulle coordinate:** nonostante i nomi "azimut/elevazione/distanza", il writer scrive **X/Y/Z cartesiani lineari**: `X_norm = 0,5 + az/360`, `Y_norm = 0,5 + el/180`, `Z_norm = d`; cioè `X_cart = 2·X_norm − 1` (−1..1) e "distanza" è in realtà l'altezza Z. Conferma la nostra conversione `(coord + 1)/2` in `scrivi_automazioni.lua`. Per l'OSC l'interfaccia riconverte: azimut = atan2(x, y) (0° davanti, +90° destra), elevazione = asin(z/r), distanza = r.
**Forme:** 16 traiettorie parametriche in funzione del solo tempo (linea, archi, S, gradini, zigzag, cerchio, spirale, Fourier, cuore, cardioide, rosa, Bernoulli, astroide, epicicloide, Lissajous), sfasate per sorgente, con curva temporale (lineare, esponenziale, logaritmica) e palindromo. Indipendenti dal suono.
**Da riprendere nel nostro writer:** scoperta per nome con ripiego sull'indice; taratura; `PreventUIRefresh`; punto di guardia; regione per il render; passaggio impostazioni pannello → writer con tabella globale + `dofile`; soglia di conferma sui punti. **Attenzione al latch:** se più avanti mandiamo anche anteprime OSC con la traccia in latch, i movimenti OSC possono essere registrati sopra le nostre curve; per noi meglio la modalità *read*, salvo scelta esplicita.

### 29.2 Parametri reali dell'AmbiEncoder_64 sulla macchina di Lorenzo (12 ottobre)
Da `reaper/icst_parametri.lua` (VST3: AmbiEncoder_64 (ICST), 398 parametri):
- 0 MasterGain (−12..+12 dB); 1 Encoding Mode (None / Standard / Advanced / Inverse Proportional; attuale **Standard**); 2 Unit Circle (0,01..1; attuale **0,1**); 3 dB Unit (0,01..100; attuale 10); 4 Distance Attenuation (0,01..20; 5); 5 Center Curve (0..1; 0,02); 6 Advanced Factor (0..5; 1); 7 Advanced Exponent (0..20; 1); 8 Air Absorbtion Mode (Off / Low-Pass; Off); 9 Air Absorbtion Intensity (0,1..100).
- Dal 10: per sorgente s, **X s = 10 + (s−1)·5, Y s = +1, Z s = +2, Gain s = +3, Mute s = +4**; nomi "X 1", "Y 1", "Z 1", "Gain1", "Mute1"; valori mostrati **0..1** (0,5 = centro). Confermata la conversione `(coord + 1)/2`.
- Correzione: la taratura "alla writer ICST" non serve qui (il plugin mostra il valore normalizzato, non la coordinata) e nella prima versione di `cerchio_prova.lua` avrebbe schiacciato le coordinate negative a 0. Corretto prima della prova; aggiunto controllo sul nome del parametro.
- **Da capire:** la codifica della distanza (modo Standard, cerchio unitario 0,1, 10 dB per unità) attenua le sorgenti fuori dal cerchio unitario: con raggio 0,7 il volume cambia con la distanza. Per le regole conta: la distanza diventa anche dinamica. Verificare nella guida ICST (capitolo Encoders) il significato esatto dei parametri.

### 29.3 Cerchio di prova riuscito (12 ottobre)
`cerchio_prova.lua` su AmbiEncoder 3.2.0: sorgente 1 parte davanti e gira verso destra, sorgente 2 dalla parte opposta. **Convenzione confermata** (+X destra, +Y davanti; azimut da davanti verso destra) e **scala confermata**: raggio 0,7 → punto al 70 % del cerchio unitario dell'interfaccia (normalizzato 0..1 ↔ coordinata −1..+1 = cerchio "1"; il riquadro dell'interfaccia va oltre ±1).
Due cose da sistemare nel writer vero:
1. prima della selezione la curva scivola in rampa dal punto precedente fino all'inizio del cerchio (interpolazione lineare dall'ultimo punto esistente): serve un punto "di tenuta" subito prima dell'inizio, oltre a quello di guardia dopo la fine;
2. Z non è stato scritto e resta al valore precedente (sorgente 1 sotto, sorgente 2 sopra): il writer deve scrivere sempre X, Y e Z.
Ancora da verificare: l'attenuazione con la distanza (modo Standard).
- 12 ottobre, decisione di Lorenzo: **tutte le calibrazioni si fanno nello studio ICST** (codifica della distanza, guadagni, zoom e rotazione per sala, ascolto della percezione). A casa si lavora su catena e regole, senza tarare. Suggerimento per casa: encoder in modalità di distanza "None", così la distanza non cambia il volume e si giudicano solo le direzioni; la scelta del modo si fa a Zurigo.

### 29.4 Dalla regione alle automazioni: chi fa cosa (12 ottobre)
Lua (dentro Reaper): legge la regione → ricava traccia → sorgente dall'instradamento (sorgente N = canale N della traccia dell'encoder; figlie di cartella: offset di canale verso il genitore `C_MAINSEND_OFFS` + 1; send: canale di destinazione `I_DSTCHAN` + 1) → esporta uno stem mono per traccia, pre-encoder, solo per la regione (render "stems" impostato dallo script) → scrive un manifesto (file, sorgente, nome, inizio regione, pesi del pannello) → lancia Python. Python: profili (con cache) → regole → `posizioni.csv` in tempo locale. Lua: aggiunge l'inizio della regione e scrive X/Y/Z con tenuta e guardia. L'instradamento usato per ascoltare è anche la mappa: niente nomi obbligatori; ripiego con prefisso nel nome ("S3 …"). Script di diagnostica: `reaper/icst_instradamento.lua` (scrive `ICST Pipeline/instradamento.txt`). Da verificare nel render: le impostazioni `RENDER_SETTINGS`, `RENDER_BOUNDSFLAG`, file per traccia.
- 12 ottobre, instradamento del template ICST (da `icst_instradamento.lua`): traccia "ICST Encoder" a 64 canali in cartella; figlie `Source_1`, `Source_2` stereo con **invio al genitore spento** e **send mono** verso l'encoder sul canale 1 e 2. Regola del writer: sorgente = canale di destinazione del send + 1 (offset di cartella solo come ripiego). Conseguenze: un file stereo su queste tracce arriva all'encoder per metà (usare file mono); l'esportazione per Python deve prendere il canale sorgente del send (`I_SRCCHAN`), non il mix della traccia.
- 12 ottobre, `reaper/esporta_sorgenti.lua`: per ogni send verso l'encoder legge l'audio della traccia di partenza con l'audio accessor (pre-effetti), nella selezione temporale, prende il canale sorgente del send (se il send è stereo fa la media dei due canali), scrive `ICST Pipeline/regione/sorgente_NN.wav` (mono, float32, frequenza del progetto) e `manifesto.json` (progetto, encoder, inizio/fine, sr, per sorgente: traccia, canale, file, picco). Non tocca le impostazioni di render. Nomi di traccia unici richiesti (il send ricevuto dà solo il nome).
- 12 ottobre, prima esportazione riuscita: 5–18 s, 44,1 kHz, due WAV mono float32 di 13,000 s esatti, manifesto corretto (nome progetto vuoto perché non salvato). Le due sorgenti risultano **identiche** (correlazione 1,0): stesso file su entrambe le tracce. Per provare le regole servono suoni diversi: proposti gli strati di clip 1 (tonale su Source_1, residuo su Source_2).
- 12 ottobre, prima regione reale (4–16 s, due suoni scelti da Lorenzo, correlazione 0): profili in `ICST Pipeline/regione/profili/`. Sorgente 1 più forte (8,5 contro 5,1 sone), più ruvida (0,10 contro 0,03), più percussiva (−13 contro −21 dB), più scura (centroide 600 contro 910 Hz); sharpness e armonicità quasi uguali (0,67/0,70; −3,9/−4,2 dB). Distanza timbrica nel tempo: media 3,3, minima 1,3 a 7,9 s, massima 11,7 a 1,3 s: la distinzione varierebbe molto nel tempo. Catena Reaper → Python verificata fino ai profili.
- 12 ottobre, piano per domani (Lorenzo): test con suoni più semplici, passo per passo, sia coppie di suoni diversi sia coppie di suoni simili; verificare all'ascolto che i profili corrispondano a ciò che si sente prima di chiudere l'anello regola → posizioni.csv → writer.

## 30. Il ContinuuMini come strumento: un overlay che suona e spazializza (13 ottobre, idea di Lorenzo, NON decisa)

**Idea.** Un overlay Haken (app Max) che pilota l'EaganMatrix del ContinuuMini (genera e trasforma il suono) e manda OSC agli AmbiEncoder ICST. Base tecnica già studiata: protocollo `HakenMidi.h`, Motif Lite e Ratio smontati, prova Max riuscita (`EaganMatrix overlay/NOTE_overlay.md`).

**Cosa porta.** L'overlay *conosce* lo stato del suono: macro, poke di formula, X/Y/Z di ogni dito. Il profilo non va stimato dall'audio, si legge dai parametri che lo generano (latenza zero, niente errori di analisi). Il compositore progetta il preset = progetta le parti del suono che poi si separano nello spazio. Legame diretto con "aprire un suono" (memoria del 12 ottobre): un preset con due strati (tonale e rumore, o parziali e residuo) e una curva di apertura. Legame con Loris: l'overlay Loris carica nell'EaganMatrix fino a 40 analisi additive; i parziali estratti con `pipeline/parziali.py` potrebbero diventare suonabili.

**Vincolo tecnico decisivo.** L'EaganMatrix mescola tutte le voci dentro lo strumento: l'uscita è stereo, non una voce per dito. Quindi niente "un dito = una sorgente". Soluzione: il preset instrada uno strato sul canale sinistro e l'altro sul destro (colonne della matrice `cSL`/`cSR` o `cL`/`cR`, effetti master asciutti). Così l'uscita stereo diventa **due segnali mono indipendenti** = due sorgenti dell'AmbiEncoder. Da verificare sullo strumento.

**Rischio di letteratura.** Gesto → posizione diretta è terreno battuto (es. Marshall, Malloch & Wanderley 2007, controllo gestuale della spazializzazione dal vivo; lavori ICST sul gesto, da verificare). La differenza va mantenuta: il gesto cambia il *suono*, le regole ricavano lo *spazio* dallo stato del suono. Il gesto non tocca lo spazio direttamente.

**Rapporto con la versione minima (§24).** La V1 esclude dal vivo, OSC live e interfacce proprie. Proposta: non cambiare la V1. Due usi compatibili:
1. *Subito, offline:* il ContinuuMini come fonte di materiale. Si registrano in Reaper i due strati (L/R) come due stem mono più il MIDI; entrano nella pipeline così come sono. Il MIDI (macro, X/Y/Z) può affiancare il profilo come "profilo dichiarato dallo strumento" e servire da verifica dell'analisi.
2. *Dopo, dal vivo (V3 o dopo il visiting):* l'overlay Max manda `/icst/ambi/sourceindex/...` agli encoder, con le stesse regole in versione leggera. Possibile laboratorio di fine gennaio o tema da discutere con Gottfried (spatial timbre, dal vivo).

**Da decidere con Lorenzo:** adottare il ContinuuMini come materiale dell'étude (sì/no); se l'overlay dal vivo entra nel visiting o resta dopo.

### 30.1 Valore per la ricerca: due strumenti, stesse regole (13 ottobre, deciso come integrazione)
Lorenzo: non sostituisce Reaper e la spazializzazione macro, la integra. Uno strumento *analizza* l'audio e genera la forma spaziale con le regole (fuori dal tempo); l'altro mette in relazione sintesi e spazio con un approccio *esecutivo*.

**Condizione di progetto:** un solo motore di regole condiviso. L'overlay manda lo stato del suono via OSC al motore Python (velocità di controllo, python-osc), che manda le posizioni agli AmbiEncoder. Se le regole fossero riscritte in Max, il confronto fra i due strumenti non varrebbe.

**Cosa se ne ricava:**
1. *Verità di riferimento per il profilo:* parametri di sintesi noti → sweep controllati → il profilo ricavato dall'audio li ritrova? Risponde al limite del paper §4.8 (descrittori validati su note strumentali, non su suoni elettronici). Costo basso, utile subito.
2. *Soglia di fusione con il metodo dell'aggiustamento* (Gescheider 1997): l'esecutore apre un suono a due strati fino a sentirne due; per sala. Misura diretta del "limite atteso" e della soglia uno/molti di "aprire un suono".
3. *Regole come partitura eseguibile:* nel modello a tre livelli L1 (regole) e L3 (esecuzione dell'algoritmo) restano fissi, cambia L2: scritto e rifinito (Reaper) contro improvvisato in tempo reale (overlay). Estende l'argomento allografico dalle sale all'interprete. Aggancio diretto con la ricerca di Toro Pérez sulla performance practice dell'elettroacustica.
4. *Dati incrociati:* registrare MIDI + OSC delle esecuzioni; passare gli stem registrati nella pipeline offline e confrontare le posizioni con quelle generate dal vivo. La differenza misura l'errore dell'analisi.

**Output possibili:** sezione 4.9 del paper Organised Sound (fatto); eventuale paper breve su strumento e soglia (NIME o ICMC 2027, scadenze da verificare); laboratorio di fine gennaio all'ICST.

### 30.2 Verità di riferimento: come si fa (13 ottobre)
- *Cosa valida:* la **misura** (il descrittore segue in modo coerente un cambiamento acustico noto), non la percezione. La verifica percettiva resta l'ascolto.
- *Esperimento:* si varia un solo parametro di sintesi a passi (es. 11 valori), il resto fermo; il computer suona il ContinuuMini via MIDI (note MPE + macro), quindi niente variabilità del gesto, ripetibile; si registra e si passa in `analizza.py`.
- *Sweep previsti:* taglio del filtro → sharpness/centroide; quota di rumore → piattezza/armonicità; tempo d'attacco → percussività; modulazione d'ampiezza 20–150 Hz → roughness (atteso un picco, non una retta); pressione Z → loudness. Ripetere su 2–3 altezze e 2 preset.
- *Quattro controlli:* monotonia (Spearman), selettività (matrice parametri × descrittori: ognuno si muove solo col suo), risoluzione (passo minimo distinguibile dalla variabilità fra ripetizioni), tempo (ritardo del profilo a 25 Hz su un cambio rapido).
- *Uso:* tabella di validazione nel paper §4.3; scelta dei 4 descrittori della V1 (scartare i ridondanti). Non serve per forza Haken (anche sintesi in Python), ma Haken dà materiale vicino a quello del brano e il MIDI registrato dà le curve dei parametri già allineate.

### 30.3 Violino Haken contro timpano registrato: il problema della classe di suono (13 ottobre)
Domanda di Lorenzo: se verifico con un violino a modelli fisici dell'EaganMatrix (profilo dal solo audio contro profilo con i parametri dell'esecuzione), la "calibrazione" vale anche per un timpano registrato?
- *Verificare ≠ calibrare.* La verifica non cambia l'analisi: dice dove funziona. I descrittori sono modelli fissi (DIN 45692, ISO 532-1), non si adattano ai dati, quindi non si "tarano sul violino". Il rischio di sovradattamento sta solo in ciò che si regola sui dati: normalizzazioni, soglie (attacchi, HPSS), pesi della distanza.
- *Dominio di validità.* Il violino (armonico, sostenuto) non dice nulla del timpano (inarmonico, percussivo, in decadimento). Si verifica su più classi: sintesi semplice (selettività pulita), modelli fisici sostenuti e percossi EaganMatrix (realismo; i parametri sono accoppiati, la pressione dell'arco cambia intensità, rumore e ruvidità insieme), campioni con livelli di dinamica e articolazioni etichettati (verità ordinale gratuita, utile per le librerie che useremo). Risultato: mappa classe × descrittore (funziona / in parte / no), non una calibrazione unica.
- *Normalizzazione sul brano*, non sul suono di prova: profilo standardizzato sugli stem della regione. Le regole lavorano su differenze: una distorsione comune a una classe pesa poco; pesa nel confronto fra classi diverse (tenuto contro percosso).
- *Altezza e brillantezza si confondono* (la sharpness sale con l'altezza): i parametri registrati permettono di separarle; ripetere gli sweep su più altezze.
- *Parametri come riferimento, non come ingresso:* la pipeline deve funzionare anche sull'audio registrato (timpano), quindi i dati EaganMatrix restano strumento di verifica (analogia: analisi informata dalla partitura, Ewert et al. 2014). Nel solo strumento esecutivo (§30) possono diventare ingresso.
- Uso per le regole: la fiducia per classe può pesare i descrittori nella distanza (es. attacchi ignorati nelle tessiture dense, come visto al §26). Le famiglie dichiarate nel nome della traccia (V2) danno già la classe.
Modalità precise da definire più avanti (Lorenzo).

## 31. Il fine: un codice composto, non un modello del mondo (13 ottobre, posizione di Lorenzo)
Lorenzo: il fine è la composizione, il rapporto fra morfologia del suono e gestione dello spazio. I due mondi si mettono in relazione con gradi di astrazione e una cognizione che diamo e cerchiamo noi; non devono rispecchiare il mondo fisico e percettivo. Si agganciano la semiotica e la percezione di Schaeffer.
- *Schaeffer:* oggetto sonoro, ascolto ridotto, criteri della tipo-morfologia (massa, dinamica, timbro armonico, profilo melodico, profilo di massa, grana, andatura). I descrittori ne sono un'approssimazione calcolabile: grana ≈ roughness, timbro armonico ≈ sharpness/centroide, massa ≈ armonicità/piattezza, dinamica ≈ loudness e percussività, andatura ≈ modulazioni lente (non ancora misurata). La triade *sonoro / musicale / senso* (nota chion_schaeffer) si legge sui livelli della pipeline: descrittori al sonoro, regole al musicale, codice istituito dal brano al senso.
- *Semiotica plastica:* sistemi semi-simbolici (Floch 1985; Greimas): correlazione fra categorie stabilita dall'opera, non per natura. Adattamento dichiarato: qui fra due categorie dell'espressione (morfologica e topologica). Le categorie topologiche della semiotica plastica (alto/basso, centrale/periferico, inglobante/inglobato) sono già un vocabolario spaziale.
- *Percezione:* non criterio di verità ma materiale e limite (Bregman: ciò che si fonde non è disponibile al codice).
- *Conseguenze per il metodo:* la verifica tecnica (A) = fedeltà della catena al vocabolario scelto, non "verità fisica"; l'ascolto (C) = il codice diventa leggibile nel brano? Le condizioni di McAdams (discriminabile, categorizzabile, memorizzabile, gerarchizzabile) si rileggono come condizioni perché un codice istituito si possa imparare dentro il brano: ponte fra la domanda "da psicologo" e la composizione.
- Nel paper: paragrafo in §4.1 (fatto). Polidoro, Sciarrino, Rothko e "aprire un suono" restano fuori dal paper come deciso il 12 ottobre.

## 32. FluCoMa: tre progetti semplici per timbro, spazio e forma (17 ottobre, proposte NON decise)
Pacchetto letto: FluCoMa 1.0.10 in ~/Documents/FluidCorpusManipulation. Oggetti dal vivo utili: `fluid.spectralshape~` (centroide, spread, skewness, kurtosis, rolloff, piattezza, crest), `fluid.loudness~`, `fluid.pitch~` (altezza + confidenza ≈ armonicità), `fluid.hpss~` (armonico/percussivo come in §4.3), `fluid.onsetfeature~`, `fluid.noveltyfeature~`/`fluid.noveltyslice~`, `fluid.mfcc~`, `fluid.stats` (media mobile). Dati: `fluid.dataset~`, `fluid.standardize~`, `fluid.kmeans~`, `fluid.knnclassifier~`/`knnregressor~`, `fluid.mlpregressor~`, `fluid.umap~`, `fluid.plotter`. Esempi di partenza: `examples/audioreactive.maxpat` (novità + attacchi), `examples/tutorials/corpus-explorer.maxpat`, `regression.maxpat`. Mancano sharpness DIN e roughness: dal vivo si usano centroide e piattezza.

1. **Due strati, una distanza (distinzione dal vivo).** Due sorgenti mono (i due strati del ContinuuMini, oppure flauto + stem). Per ciascuna: spectralshape~, loudness~, pitch~ (confidenza), hpss~ → loudness percussiva − armonica; `fluid.stats` e campionamento a 25 Hz; `fluid.standardize~` addestrato su 30 s del materiale. Distanza d → separazione angolare che cresce con la somiglianza (s = exp(−d²/σ²)); il più saliente va davanti. Uscita OSC `/icst/ambi/sourceindex/aed` agli AmbiEncoder. Serve a: soglia di fusione col metodo dell'aggiustamento (paper §4.9, punto 2); allineamento FluCoMa↔Python sullo stesso file (il rischio di §12.2), da fare prima di tutto il resto.
2. **Spazio che segue, spazio che porta (forma).** `fluid.noveltyfeature~` dà la curva di novità timbrica, `fluid.noveltyslice~` i confini. Il compositore scrive 3–4 stati di scena (raccolto davanti, disperso, figura e sfondo, in alto). Un confine fa passare allo stato successivo; tre controlli: soglia spaziale diversa da quella timbrica, inerzia (tempo minimo fra due cambi), cambi di stato senza confine timbrico (contraddizione voluta). Registro di curve e confini → marker in Reaper. Serve a: H3 e D1 dal vivo (pochi stati, ritorni riconoscibili); la novità spaziale è nota per costruzione e si confronta con i confini marcati dagli ascoltatori (§4.7, punto 4).
3. **Codice per esempi (luoghi appresi).** Offline: stem tagliati con `fluid.bufnoveltyslice~` (lezione di §26: nei suoni densi la novità è meglio degli attacchi), MFCC + forma spettrale + statistiche per frammento in `fluid.dataset~`, vista 2D con `fluid.umap~` + `fluid.plotter`. Il compositore colloca a mano 6–10 frammenti di riferimento; `fluid.knnregressor~` (più prevedibile) o `fluid.mlpregressor~` impara timbro → posizione. Dal vivo un suono nuovo va dove stanno i suoi vicini timbrici. Variante: `fluid.kmeans~` trova le famiglie, il compositore le nomina (affinità, versione 2 delle regole; §11). Serve a: condizione di controllo di H1 (mappatura assoluta, ma composta invece che fissata da un descrittore); il codice semi-simbolico istituito per esempi (§31). Contro D2 per costruzione: le posizioni sono assolute.

Ordine consigliato: 1 → 2 → 3 (il primo costruisce lo strato comune: descrittori dal vivo, normalizzazione, OSC). Nessuno sostituisce la pipeline Reaper + Python.

## 33. FluCoMa nel lavoro di altri (17 ottobre)
Rassegna completa in `flucoma_progetti_esterni.md`. Tre cose utili per noi:
1. **python-flucoma / ReaCoMa:** gli stessi algoritmi FluCoMa in Python e in Reaper, quindi un modo per chiudere il rischio di §12.2 (descrittori diversi in studio e in sala). Mancano però sharpness e roughness: da decidere se tenere MoSQITo per quelli.
2. **Data Knot (Constanzo, ottobre 2025)** è la base più pronta per il dal vivo (attacchi a bassa latenza, classificazione, corpus).
3. **Pluta, Tremblay, Eldridge e Kiefer:** reti piccole addestrate su 4–10 esempi danno risultati più musicali di grandi insiemi: conferma il progetto 3 di §32 (codice per esempi).
Prior art spaziale: Einbond, *Cosmologies* (ICMC 2021), aggiunto al paper §2.1. Nessun progetto FluCoMa trovato usa regole fra suoni per muovere lo spazio.
**Installazione (17 ottobre):**
- *Eseguibili FluCoMa 1.0.10* (stessa versione del pacchetto Max): copiati in ~/Documents/FluCoMa-CLI, con collegamenti `fluid-*` in ~/.local/bin, già nel PATH.
- *python-flucoma 2.0.0*: installato nel venv di ADM RESEARCH. Scrive i risultati in ~/.python-flucoma, cartella da svuotare ogni tanto.
- *ReaCoMa:* l'estensione nativa (flucoma/ReaCoMa, nightly del 2 febbraio 2026) è in REAPER/UserPlugins. È autosufficiente e non richiede ReaImGui; comandi "Reacoma: Show/Hide UI" e "Process Batch". ReaCoMa 2.0 in Lua (2.10.3, che richiede ReaImGui) è solo scompattato in ~/Downloads/flucoma_download_20261017 come riserva.
- *Primo confronto* su flute.wav (FFT 1024, salto 512, frame sopra il 10% dell'RMS): centroide FluCoMa 1351 Hz contro librosa 1348 Hz, correlazione nel tempo 1,000. Script nel quaderno di prova (scratchpad flucoma_test/confronto.py).

### 33.1 Cosa dà FluCoMa alla pipeline Python (17 ottobre, proposta)
- **Gemello dal vivo:** ciò che `fluid-*` calcola offline è identico a ciò che `fluid.*~` calcola in Max (stesso codice, stesse impostazioni FFT). Le regole tarate in studio si comportano allo stesso modo dal vivo. Vale per centroide, piattezza, rolloff, HPSS, novità, attacchi, MFCC e altezza con confidenza.
- **Restano a MoSQITo:** sharpness DIN e roughness. Anche la loudness, perché quella di FluCoMa segue ITU BS.1770 (LUFS) e non ISO 532-1 (sone): due scale da confrontare, non intercambiabili.
- **Strumenti che non avevamo:**
  - `fluid-nmf`: strati delle miscele, lezione 2 di §26;
  - `fluid-transients`: strato dei transitori, la "trappola" del prior art;
  - `fluid-sines`: sinusoidi + residuo, un secondo metodo accanto a Loris;
  - `fluid-audiotransport`: continuo fra due suoni a passi noti, che dà stimoli di somiglianza graduata per verificare la distinzione e la soglia di fusione.
- **Python → Max:** `flucoma.dataset.pack` scrive JSON che `fluid.dataset~` legge. Famiglie ed esempi preparati in Python si caricano nel patch dal vivo (progetto 3 di §32).
- **ReaCoMa in Reaper:** tagli per novità come split degli item, che il compositore corregge a mano prima che Lua li legga.
- **Limiti:** ogni chiamata scrive un WAV (più lento di librosa in memoria) e la frequenza dei frame va riportata alla griglia di 25 Hz. La CLI non ha strumenti di dati (k-means, regressori): per quelli servono scikit-learn o Max.

### 33.2 Flauto dal vivo → FluCoMa → OSC: latenza (17 ottobre, stima non misurata)
A 48 kHz:
- ingresso scheda (128 campioni) ~3 ms;
- analisi: finestra 1024 / salto 512 ~11–21 ms; finestra 512 / salto 128 ~5–11 ms, adatta al flauto;
- regole e OSC <1–2 ms.

Senza levigatura la posizione segue il suono di ~10–25 ms; la levigatura e l'inerzia sono scelte compositive (50–300 ms).
- L'audio non aspetta l'analisi. Per i salti sugli attacchi si ritarda l'audio della durata della finestra (10–20 ms). Attacchi con `fluid.ampslice~` (1–2 ms).
- **Precedenza:** in sala il flauto acustico diretto domina la localizzazione. Lo spazio si sente sul flauto trasformato, su strati derivati (residuo, parziali) o con l'esecutore nascosto o lontano. È un argomento a favore della spazializzazione per strati.
- Da chiedere all'ICST: gli AmbiEncoder levigano da soli le posizioni ricevute via OSC?
- Proposta: patch di prova (microfono → FluCoMa → OSC + test a clic per la latenza reale), base del progetto 1 di §32.

### 33.3 Prima patch dal vivo: flauto → FluCoMa → OSC (17 ottobre, da provare)
`Max/flauto_spazio/` (istruzioni in LEGGIMI.md). Regole chieste da Lorenzo:
- attacco veloce davanti, suono tenuto dietro. Misura con `fluid.ampfeature~` (veloce − lento): soglie 3 e 12 dB, ritorno 600 ms;
- acuto in alto, grave in basso: `fluid.pitch~` in MIDI, da 60 a 96 su un'elevazione da −20° a +60°, confidenza ≥ 0,6;
- silenzio: la sorgente resta ferma.

Uscita `/icst/ambi/sourceindex/aed` sulla porta 9001; il suono va in Reaper all'AmbiEncoder, Max fa solo analisi e OSC. Logica provata con un flauto simulato; soglie verificate su flute.wav con la CLI (attacco 34 dB, tenuto: 90% sotto 2,1 dB). Note:
- È una mappatura assoluta (posizione da un descrittore), cioè la condizione di controllo di H1, non ancora una relazione fra suoni.
- Per due strati (transitori davanti, tenuto dietro) servono `fluid.transients~` e due canali verso Reaper.
- La CLI non accetta `-fftsettings 1024 256 1024` per `fluid-pitch` ("Values wrong type"); in Max la sintassi `@fftsettings` è quella standard.

## 34. Obiettivi e gap: "uno o molti" come asse della ricerca (19 ottobre, proposta NON decisa)
Domanda di Lorenzo: la parte tecnica è fattibile; quali obiettivi, quale gap, cosa ci aspettiamo di trovare? Obiettivi sul tavolo: (1) separare nello spazio le frequenze simili; (2) controllo ad alto livello; (3.1) sensibilità davanti/dietro per frequenza; (3.2) spazio-timbro come codice semiotico; (4) vocabolario di forme macro; (5) nuovi modelli compositivi. Bibliografia nuova in `bibliography.md`, "Aggiunte del 19 ottobre".

**Diagnosi.** I cinque obiettivi non sono dello stesso tipo. (1) è un effetto già coperto dal missaggio automatico (Perez Gonzalez & Reiss; Pestana & Reiss 2014; Tom 2019) e dalla diffusione (Vande Gorne: lo smiscelamento della polifonia è una delle sedici figure; Brant 1967), ed è in parte illusorio: nella stessa banda la separazione non toglie il mascheramento, salvo nei gravi (Bremen & Middlebrooks 2013); fa sentire due cose, non pulisce. (2) è una proprietà dello strumento: diventa ricerca solo dicendo *quale* parametro. (3.1) è psicoacustica nota: non è il gap e non c'è il laboratorio, ma entra come limite del materiale. (3.2) è la domanda più vicina a Lorenzo, troppo larga così. (4) esiste già in forma non relazionale (Vande Gorne, Smalley, Barrett). (5) è il risultato atteso, non un obiettivo.

**Proposta: un solo asse, la soglia fra uno e molti ("aprire un suono", memoria del 12 ottobre).**
- *Gap in una frase:* la composizione spaziale controlla *dove* stanno i suoni, non *quanti* suoni si sentono. La soglia fra uno e molti dipende da somiglianza morfologica × separazione spaziale × regione × sala; nessuno la tratta come parametro compositivo scritto ad alto livello e verificato in sale diverse.
- *Domanda:* nello spazio immersivo, quando due suoni (o due strati di un suono) si sentono come uno e quando come due? Come dipende dalla loro somiglianza, dalla regione dello spazio e dalla sala? Si può comporre questa soglia come forma?
- *Famiglie e cosa lasciano aperto:* orchestrazione (McAdams, Goodchild & Soden 2022; Sandell; Lembke): fusione dal timbro, lo spazio non è variabile. Psicoacustica (Bregman; Middlebrooks & Onsan 2012; Zhong & Yost 2017): toni, parlato, rumore in laboratorio. Spazializzazione timbrica (Normandeau, Kim-Boyle, Lynch & Sazdov 2017): apre un suono per bande, misura l'avvolgimento, non la soglia. Missaggio automatico: massimizza la separazione. Diffusione e portabilità (Harrison & Wilson 2010 assolutisti/relativisti; Catena & Frisk 2024; Catena 2025; Frisk & Schacher 2025): relazioni come atteggiamento d'ascolto e d'interpretazione, non come parametro scritto e misurato.
- *Lignaggio artistico:* Brant (separare per la chiarezza) e Grisey (musica liminale: soglia timbro/armonia) → qui la soglia uno/molti passa per lo spazio, nelle due direzioni.
- *Perché all'ICST:* tre sale con tecnologie diverse (studio 17 canali, cupola, WFS 256); con l'HOA a ordine basso la sorgente a volte "si spezza in due" da sola (Wierstorf et al. 2017), quindi la soglia cambia con la sala. Interlocutori: Gottfried (spatial timbre = stato chiuso ma largo), Toro Pérez (l'apertura come indicazione d'interpretazione, notabile in SSMN), Kocher (quando un pianoforte diventa molti), eredità di Schacher e Bisig (sciami: molti che diventano uno).

**Obiettivi e attese.**
- *O1, mappa del materiale (piccola parte scientifica).* Coppie di strati del brano a tre livelli di somiglianza (dal profilo; fluid-audiotransport per stimoli graduati), separazione crescente in quattro regioni (davanti, lato, dietro, alto), metodo dell'aggiustamento (paper §4.9) + risposta "uno / non so / due"; Lorenzo + 4–6 colleghi, nello studio e poi nelle altre sale.
  - A1, finestra intermedia: suoni molto diversi sono due anche nello stesso punto; quasi uguali con attacco comune restano uno anche lontani. Lo spazio decide nella fascia di mezzo; il profilo serve a trovare le coppie che ci stanno.
  - A2, regione: soglia più piccola davanti, più grande ai lati e dietro; in alto solo suoni lunghi e ricchi (Middlebrooks & Onsan 2012). È la forma concreta di 3.1.
  - A3, morfologia: residui e transitori si aprono prima, strati tonali con attacco comune resistono; nei medio-gravi la separazione orizzontale funziona bene (~8°), sotto ~200 Hz il suono resta campo.
  - A4, sala: angoli diversi, ordine delle aperture uguale. Se l'ordine regge, la partitura scrive "gradi di apertura" e ogni sala li realizza (tesi allografica misurabile); se cambia, la sala è coautrice.
- *O2, strumento.* Un parametro di alto livello: curva "apertura" 0–1 per gruppo sulla timeline di Reaper; il sistema calcola le separazioni da somiglianza (profilo) e soglie della sala (profilo di sala = calibrazione layout-aware con contenuto percettivo). Differenza dai parametri percettivi di Spat (Jot), che sono per sorgente: questo è fra sorgenti. Distinzione e figura/sfondo restano come meccanica interna.
- *O3, brano.* Modi di aprire e chiudere come vocabolario macro: lento (Rothko, il campo che si sfrangia), improvviso (Fontana, il taglio), dall'interno (little bang di Sciarrino), richiudere, restare sul bordo (liminale). I modi sono percorsi sull'asse, quindi indipendenti dalla sala. Attesa: il bordo è lo stato più carico e il più fragile fra le sale.
- *O4, semiotica ristretta.* Aperture e chiusure si sentono come articolazioni della forma anche a timbro fermo? Che cosa significano per chi ascolta? Segmentazione (paper §4.7) + descrizioni libere dopo l'ascolto (metodo di Frisk & Schacher). La categoria uno/molti è discreta per natura: soddisfa la condizione di categorizzazione di McAdams senza farne l'obiettivo.

**Fuori o in secondo piano:** 3.1 come studio a sé; affinità e imitazione; McAdams come obiettivo (resta come lente); test sull'apprendimento del codice da parte del pubblico (secondo paper, forse Greenwich); dal vivo (il ContinuuMini serve a misurare la soglia).

**Rapporto col paper attuale:** H1 → A1–A3; H2 → A4; H3 → O4. Cambiano il centro e la misura, non il materiale. **19 ottobre: proposta ADOTTATA da Lorenzo; paper riscritto (titolo, abstract, introduzione, §2, §3, §4.4, §4.6–4.8, calendario).**

### 34.1 Asse vecchio contro "uno o molti" (19 ottobre, confronto chiesto da Lorenzo)
- *Vecchio (§0, §13–14, §28):* quattro relazioni (distinzione, affinità, imitazione, figura/sfondo); domanda "che forma nasce e regge il cambio di stanza meglio delle posizioni?"; tesi allografica; dal 12 ottobre l'obiettivo forma (McAdams). Punti forti: già scritto, coerente col research plan mandato all'ICST ("Can one rule set compose for different rooms?"), copre più casi. Debolezze: quattro relazioni = quattro misure e quattro sezioni; "affinità" e "imitazione" difficili da verificare all'ascolto; "le relazioni reggono meglio" rischia la tautologia sui metadati (va misurato sul suono reso); il gap è un vuoto di combinazione, meno netto.
- *Nuovo (§34):* una variabile (uno/due), un gap netto (dove stanno contro quanti se ne sentono), sale come variabile e non solo come prova. Debolezze: più stretto; dipende da sessioni d'ascolto con colleghi (da chiedere a Toro Pérez, oltre le 12–15 sessioni del piano); la finestra potrebbe essere stretta o instabile; rischio di sembrare uno studio psicoacustico se il brano non resta al centro.
- *Rapporto:* il nuovo è il vecchio compresso. Distinzione = aprire, affinità = chiudere, figura/sfondo resta come gerarchia secondaria, imitazione esce. La domanda promessa all'ICST resta (A4: cambiano gli angoli, resta l'ordine delle aperture).
- *Raccomandazione:* adottare "uno o molti" come centro, dichiarandolo come concentrazione dell'asse vecchio, non come cambio di rotta.

### 34.2 Risultati attesi e cosa verifica l'étude (19 ottobre)
Tre tipi di risultato: una mappa (soglie per somiglianza × regione × sala), uno strumento (quanto della curva di apertura si realizza senza mano), un brano documentato. Nuova attesa A6: nel brano la soglia dipende dal tempo (accumulo della separazione in alcuni secondi; isteresi: richiudere costa più che aprire; aperture improvvise aiutate dagli attacchi sfasati). L'étude contiene passaggi scritti apposta: (a) timbro fermo, apertura che cambia; (b) entrambi cambiano; (c) timbro che cambia, apertura ferma. Verifiche: soglie in contesto, efficacia della curva, forma (confini nei tre tipi di passaggio), portabilità (sequenza degli stati nelle tre sale contro versione di controllo a posizioni fisse), senso (descrizioni). Paper §3 (A6) e §4.7 aggiornati.

### 34.3 Il posto delle regole nel nuovo asse (19 ottobre)
Le regole restano il motore, non più l'oggetto da dimostrare una per una. Tre livelli (memoria, modello CRE): L1 progetto delle regole (aprire, chiudere, figura/sfondo, inerzia, soglie per regione e sala) = comporre lo strumento; L2 partitura = curve di apertura e pesi; L3 esecuzione = la sala, con le sue soglie. Lo studio produce regole nuove: isteresi (richiudere chiede più ritorno che aprire), accumulo (apertura lenta con meno separazione), attacchi sfasati per le aperture improvvise, nessuna apertura sotto ~200 Hz. Le regole diventano così anche un risultato, scritto in forma leggibile e trasmissibile.

### 34.4 Da Sciarrino a suono-spazio-forma: il passaggio controllato (19 ottobre)
Sillogismo iniziale: forma = disposizione dei raggruppamenti (Sciarrino, p. 19); lo spazio decide i raggruppamenti; quindi lo spazio fa forma. Due correzioni: (1) "decide" è troppo: lo spazio *sposta* il raggruppamento solo nella finestra di somiglianza (A1), timbro e attacchi restano dominanti; (2) i raggruppamenti sono di due tipi: simultanei (quanti suoni ora) e nel tempo (dove cominciano e finiscono le unità). Uno/molti è simultaneo, la forma di Sciarrino è soprattutto nel tempo: il ponte è il cambiamento, che diventa confine (raggruppamento segmentale, McAdams et al. 2022; Deliège 1987). Catena in tre anelli, ognuno con la sua verifica: mappa (A1–A3) → segmentazione nei passaggi (a) (A5) → stati con ritorni e gerarchia nell'étude. Uno/molti è il caso concreto di suono-spazio-forma perché né il timbro né lo spazio da soli decidono il raggruppamento: conta la loro interazione. Limiti: Sciarrino parla di spazio mentale (citarlo come formulazione di compositore, il sostegno teorico è Bregman/Deliège/McAdams); aprire un suono ne cambia anche il colore percepito, quindi nei passaggi (a) il timbro non è mai del tutto fermo: è un'interazione, non un difetto del controllo. Paper §2.6 aggiornato.

### 34.5 Il cursore "apertura" nello script Reaper (19 ottobre, progetto, non implementato)
Idea di Lorenzo: un'automazione 0–127 che decide quanto i suoni di una sezione si raggruppano o si separano, rispetto alla loro morfologia.
- *Principio:* l'apertura è un obiettivo percettivo, non una distanza. Lo stesso valore dà angoli diversi a coppie diverse: coppie simili si allontanano molto, coppie già diverse poco o niente. È questo il "rispetto alla morfologia".
- *Scala:* 0 = chiuso (tutti nel punto di casa del gruppo, eventualmente come campo largo); 64 = bordo (ogni coppia esattamente alla sua soglia); 127 = aperto (ben oltre la soglia, circa 2–2,5 volte). Curva non lineare con 64 ancorato alla soglia. 0–127 permette di suonarla con un fader MIDI (ponte con il dal vivo, §4.9 del paper).
- *Calcolo, diretto e deterministico:* (1) somiglianza s_ij dal profilo a 25 Hz; (2) soglia θ(s_ij, regione) da una tabella di sala: prima di Zurigo valori provvisori dalla letteratura (~8° davanti per medio-gravi e banda larga, circa il doppio per gli acuti, di più ai lati e dietro), tarati all'ICST; (3) angolo voluto fra vicini = θ × g(apertura); (4) membri ordinati per profilo (il vicino nello spazio è il vicino nel timbro, come in Wessel) e disposti su un arco attorno al punto di casa, orizzontale di base, verticale solo per suoni lunghi e ricchi; il più saliente resta al centro e davanti (figura); (5) levigatura (inerzia) e isteresi (per richiudere la curva deve scendere più di quanto era salita).
- *Vincoli:* strati sotto ~200 Hz non si aprono; al massimo 3–4 sottogruppi distinti, oltre si torna massa.
- *Gruppi:* V1 un solo cursore per tutte le sorgenti della selezione; V2 un cursore per gruppo (cartella o prefisso nel nome della traccia).
- *Nella catena esistente:* il cursore va in `reaper/regole_pannello.jsfx` (sostituisce "distinzione" e "affinità", toglie "imitazione"); Lua legge la curva nella selezione a 25 Hz e la scrive nel manifesto; Python calcola le posizioni; Lua scrive X/Y/Z.

## 35. Spazializzare le armoniche di un solo suono: sintesi spaziale dallo spettro (19 ottobre, idea di Lorenzo, ESCLUSA dal lavoro ICST: tenuta per dopo)
Domanda: una nota tenuta (violoncello, EaganMatrix) separata in parziali con Loris; si possono spazializzare le armoniche, singole o in sottogruppi?
- *Prior art:* Lippe & Settel 1994 (spazializzazione spettrale a due canali); Topper, Burtner (e Serafin) 2002, *Spatio-Operational Spectral (S.O.S.) Synthesis*, DAFx: componenti di sintesi additiva o a modelli fisici su canali diversi, per spingere il suono fra fusione e separazione ("objecthood" come strumento espressivo); Torchia & Lippe 2004 (NIME): bin FFT su molti canali, anche secondo l'energia di un altro suono; Kim-Boyle 2008; Normandeau 2009; Schumacher & Bresson 2010 ("spatial sound synthesis"); Lynch & Sazdov 2017; Einbond et al. 2021 (diagrammi di radiazione: uno strumento vero irradia parziali diversi in direzioni diverse).
- *Cosa cambia con le armoniche invece delle bande:* le bande tagliano lo spettro senza guardarne la struttura; i parziali hanno numero d'ordine, altezza, stabilità. Si possono raggruppare per struttura: dispari/pari (le pari da sole suonano un'ottava sopra; le dispari danno il timbro "cavo" del clarinetto), fondamentale contro regione delle formanti, parziali stabili contro instabili. Aprire un suono armonico può quindi far nascere altezze e timbri nuovi: ponte con lo spettralismo (*Partiels* distribuisce i parziali fra strumenti che stanno in punti diversi del palco).
- *Cosa prevede la percezione:* per suoni simultanei le differenze interaurali da sole quasi non separano un'armonica dal resto (Culling & Summerfield 1995; Hukin & Darwin 1995; Darwin & Hukin 1998); conta di più l'attacco sincrono (Turgeon, Bregman & Roberts 2005), poi armonicità e modulazioni comuni (McAdams 1989). Previsione: una nota tenuta aperta solo nello spazio resta un suono, più largo e colorato (vicino allo *spatial timbre* di Gottfried); diventa molti solo se i parziali perdono coerenza: attacchi sfasati, piccole stonature, vibrati indipendenti, movimenti diversi. È il caso estremo dell'attesa A1 (somiglianza massima).
- *Strumento possibile:* Loris → gruppi di parziali → risintesi di ogni gruppo come stem → sorgenti dell'AmbiEncoder; due manopole: separazione (spazio) e coerenza (scarto d'attacco, stonatura, vibrato per gruppo). Il piano separazione × coerenza dà uno / bordo / molti per un suono solo.
- *Nel progetto:* non un secondo progetto ma il polo estremo di "uno o molti" (un modo dell'étude: "aprire dall'interno") e una prova della finestra alla sua estremità. Da decidere.

## 36. FluCoMa nell'asse "uno o molti": comporre la somiglianza (19 ottobre)
Domanda di Lorenzo: FluCoMa serve? Il progetto è suono e spazio, la sintesi e l'elaborazione sono fondamentali.
- *Idea guida:* il piano uno/molti ha due coordinate, somiglianza (suono) e separazione (spazio). La curva di apertura controlla la seconda; FluCoMa dà gli strumenti per comporre la prima. Due vie verso lo stesso stato: chiudere avvicinando gli strati nello spazio o rendendoli più simili sul posto; il bordo come strati simili ma separati, o diversi ma sovrapposti.
- *Usi, in ordine di priorità:* (1) `fluid-audiotransport` / `fluid.bufaudiotransport~`: interpolazione fra due suoni = somiglianza continua; serve agli stimoli graduati della mappa e come gesto compositivo (morph nel tempo insieme all'apertura). (2) Strati apribili: `fluid-sines` (parziali + residuo, accanto a Loris), `fluid-transients`, `fluid-hpss`, `fluid-nmf`; in Reaper con ReaCoMa sugli item. (3) `fluid-nmfcross`: dare a uno strato i profili spettrali di un altro → aumentare la somiglianza; `fluid.nmfmorph~` dal vivo. (4) Corpus (dataset, umap, plotter, knn): scegliere coppie che stanno nella finestra in cui lo spazio decide; dopo.
- *Cosa non fa:* non calcola sharpness, roughness e loudness ISO (restano a MoSQITo); non spazializza.
- *Dove:* offline con la CLI già installata (tutti gli strumenti sopra sono in ~/Documents/FluCoMa-CLI) e ReaCoMa in Reaper; Max solo per il dal vivo, fuori dalla versione minima.
- *Cautela:* trasporto e NMF lasciano artefatti; ogni risultato si ascolta, e la somiglianza ottenuta si rimisura col profilo.
- Paper §4.2 aggiornato.

### 36.1 Audiotransport: da marimba a violino (19 ottobre)
- *Cosa fa:* interpolazione fra gli spettri di due suoni con il trasporto ottimo (Henderson & Solomon 2019, DAFx, "generalized portamento"): l'energia si sposta in frequenza invece di dissolversi, quindi i parziali della marimba scivolano verso quelli del violino. Un crossfade sovrappone due suoni (si sentono due, "molti"); il trasporto dà un suono solo che cambia ("uno"): il contrasto crossfade/trasporto è già un caso di uno o molti.
- *Condizioni:* i due suoni devono suonare insieme, frame per frame, e avere la stessa durata; la marimba decade, quindi serve marimba rullata o tenuta, oppure si accetta che il risultato decada; stessa nota per un passaggio di solo timbro (con note diverse anche l'altezza scivola); gli attacchi si ammorbidiscono (elaborazione per finestre FFT); a metà strada un ibrido, spesso un po' "di fase".
- *Nel tempo:* la versione per buffer (`fluid.bufaudiotransport~`, CLI `fluid-audiotransport`) usa un solo valore di interpolazione per elaborazione. Per una transizione: (a) l'oggetto dal vivo in Max con una curva, registrato; (b) offline in Python: N elaborazioni a valori crescenti (es. 20) e dissolvenza fra le versioni vicine seguendo la curva voluta (anche presa da un'automazione Reaper). Poi il profilo misura la distanza da A e da B nel tempo: la somiglianza composta diventa misurabile.
- *Alternativa:* il morphing di Loris (per parziali, nativamente variabile nel tempo, adatto ai suoni armonici), non esposto da loristrck: servirebbe il modulo Python originale di Loris.

## 37. Catena e Frisk 2024, letto per intero da Lorenzo (20 ottobre)
22 evidenziazioni in Zotero; Lorenzo: "anche noi andiamo verso la spazializzazione organica più che euclidea; gli esempi di opere sono molto vicini alle mie idee".
- *Concetti:* speaker agnosticism (le spaziomorfologie non dipendono dalla tecnologia di riproduzione); euclideo = posizioni istantanee descritte da valori geometrici (nota 3), assolutista; organico = relativista, macro-categorie e macro-direzioni; tre spaziomorfologie: movimento, collocazione, occupazione; "comporre lo spazio" invece di "comporre per lo spazio" (nessun decoder nel codice: si compone per il B-format); la sala come strumento, ogni nuova resa è un'interpretazione; più versioni generate da un algoritmo e scelte all'ascolto.
- *Opere:* *Travelling without moving* (Catena, 2023, Lilla Salen, Buchla): altezza e ampiezza → sorgenti in movimento, pioggia → occupazione, bande spettrali di un suono che ruotano; 256 oggetti con traiettorie pseudo-casuali fra macro-direzioni che si coagulano in una tessitura (SuperCollider, HOA 3° ordine). *For Bill, Rising* (Frisk): direzioni dagli intervalli di una scala a 7-limit (21,5 cent → 6,45°), spazializzazione come sintesi, "space composed into the sound"; VBAP a 29 canali riportato in Ambisonics: precisione delle sorgenti singole sfocata, suoni vorticosi e lontani migliori, nessuna differenza in altre sale.
- *Commenti di Lorenzo nelle note Zotero:* (1) "si potrebbe ignorare davanti e dietro… Ma con il video questo cambia, perché si ha una prospettiva" → per Greenwich: l'immagine reintroduce un davanti; (2) "il mio è un approccio relativista"; (3) tradotta la frase sul rifiuto della sala idealizzata e sulla composizione come principale esercizio d'ascolto spaziale.
- *Rapporto con noi:* vicini su spazio dentro il suono, regole che propongono e ascolto che sceglie, sala come strumento; diversi perché le loro spaziomorfologie descrivono un suono alla volta e le relazioni restano all'orecchio, mentre noi scriviamo la relazione (apertura) e misuriamo le soglie per sala. *For Bill, Rising* è anche un precedente del ramo partitura → spazio (I3DA): angoli dagli intervalli.
- *Correzione:* il "[20] Schumacher" è F. Schumacher et al., *Perceptual Recognition of Sound Trajectories in Space*, CMJ 45(4), 2022, non Marlon Schumacher.
- Paper aggiornato in §1, §2.1, §2.5, §4.1, §4.6.

## 38. Somiglianza non basta: la coerenza temporale (20 ottobre)
Lorenzo riassume: suoni molto simili vanno spostati molto per distinguerli; kick grave e pad acuto si distinguono anche nello stesso altoparlante. Giusto agli estremi, con tre correzioni: (1) la fusione dipende soprattutto da attacco comune, armonicità e modulazioni comuni, non solo dalla somiglianza del timbro: due suoni simili sfasati o a altezze diverse si distinguono nello stesso punto; (2) oltre una certa somiglianza e coerenza lo spazio non separa più: segnali identici in due altoparlanti fanno un'unica immagine fantasma (è il principio del panning), suoni quasi identici e sincroni diventano un suono largo; quindi la relazione non è "più simili = più gradi" all'infinito, ma ha un tetto (la finestra di A1); (3) uno/molti riguarda il numero di oggetti percepiti, non dove stanno: kick e pad nello stesso altoparlante sono due, ma sovrapposti. Conseguenza per lo strumento: la tendenza alla fusione di una coppia = distanza fra profili + coerenza temporale c_ij (correlazione degli inviluppi a 25 Hz, sincronia degli attacchi). Paper §4.4 aggiornato.
- 20 ottobre, precisazione sullo strumento: non separa e basta. Con la curva di apertura il compositore sceglie fra chiudere (fondere), restare sul bordo, aprire (separare); lo strumento calcola la separazione necessaria. Quando lo spazio non può ottenere lo stato voluto (coppia già distinta che si vuole fondere; coppia identica e sincrona che si vuole aprire) lo strumento lo segnala e indica la via del suono: rendere più simili gli strati (trasporto, NMF cross) oppure rompere la coerenza (attacchi sfasati, piccole stonature, modulazioni indipendenti).

## 39. Che cosa si calcola per la soglia (20 ottobre)
Per ogni coppia (i, j), su finestre di ~1 s con passo 25 Hz:
1. distanza timbrica d: profili standardizzati (sharpness, roughness, piattezza, percussività, armonicità);
2. sovrapposizione spettrale o: similarità coseno delle energie in bande mel (40 bande) → quanto si mascherano;
3. coerenza temporale c: attacchi entro ~30 ms + correlazione degli inviluppi di loudness (finestra mobile 1–2 s);
4. relazione armonica h: rapporto fra le fondamentali (FluCoMa pitch con confidenza, o parziali Loris); unisono/ottava/quinta fondono, intervalli complessi meno; h = 0 se uno dei due non è intonato;
5. rapporto di intensità Δ: oltre ~10–15 dB il più debole rischia di sparire (non diventa "due");
6. regione di frequenza: banda dominante (centroide e energia sotto 200 Hz) e durata → quale soglia di sala usare (davanti/lato/dietro/alto; gravi senza posizione; alto solo per suoni lunghi e ricchi).
Indice di fusione F = combinazione pesata di (1 − d̂), o, c, h in [0, 1]; pesi iniziali uguali, da tarare con la mappa. Soglia angolare della coppia = θ_sala(regione, banda) × g(F); se F < F_min la coppia è già due, se F > F_max lo spazio non basta (lo strumento lo segnala, §38). Livello di scena: al massimo 3–4 gruppi distinti; figura = suono più saliente.
La mappa delle soglie a Zurigo serve a stimare g e θ_sala (oggi solo valori di letteratura). Già disponibili: d (profilo), loudness e attacchi; da aggiungere: bande mel, correlazione degli inviluppi, altezza con confidenza. Paper §4.4 aggiornato.

## 40. Come rappresentare la soglia (20 ottobre)
Tre grafici, figura d'esempio con dati inventati in `figure/soglia_esempio.png` (script `pipeline/figura_soglia_esempio.py`): (A) funzioni psicometriche per livello di fusione, soglia al 50%; (B) diagramma di fase indice di fusione F (rapporti fra i suoni) × separazione (spazio), zone uno / bordo / due, limiti F_min e F_max; (C) stesse coppie nelle tre sale: linee che non si incrociano = ordine delle aperture conservato (A4). Possibili aggiunte: una mappa polare per regione (davanti, lato, dietro, alto) e, per l'étude, la curva di apertura scritta sovrapposta ai confini marcati dagli ascoltatori. Paper §4.7 aggiornato.
- 20 ottobre: aggiunta la mappa polare (pannello D) alla figura d'esempio: soglia per direzione sul piano orizzontale per tre livelli di fusione; l'altezza a parte.
- 20 ottobre: la forma della mappa polare d'esempio è inventata (moltiplicatori ipotetici, coerenti solo qualitativamente con Mills 1958 e Makous e Middlebrooks 1990). Dati veri dalla letteratura: angolo minimo udibile ~1° davanti per i medio-gravi, peggiore attorno a 1,5–2 kHz e verso i lati (Mills 1958); separazione dei flussi ~8° davanti per banda larga e medio-gravi, circa il doppio per gli acuti (Middlebrooks e Onsan 2012); poco o nulla su lati e retro con suoni composti. Da fare: una mappa polare per banda (gravi, medi, acuti); eventualmente rifare il pannello D sui valori di Mills dopo averlo letto.

## 41. Decisione: niente direzione né punto d'ascolto privilegiato (20 ottobre)
Lorenzo: senza dati scientifici affidabili meglio non considerare davanti, dietro, lati, alto, né lo sweet spot. Applicato al paper: tolte la regione da domanda, D1, §2.7, §4.4; tolta l'attesa sulla regione (attese ora A1 finestra, A2 morfologia, A3 sala, A4 forma, A5 tempo); tolta la mappa polare (figura di nuovo a tre pannelli); nella mappa delle soglie le posizioni sono scelte a caso attorno all'ascoltatore e la soglia è una media sulle direzioni; dichiarato fra i limiti. Restano: la regola sotto i 200 Hz (il suono resta campo), la differenza fra tecnologie delle sale, l'ascolto dal centro. Coerente con Catena e Frisk (ignorare davanti/dietro); a Greenwich, con l'immagine, il davanti tornerà a contare. Backup del paper prima della modifica nello scratchpad della sessione. Da aggiornare: i due deck Miro (slide 2, 9, 10 parlano di regioni).

## 42. Chi studia già "uno o due?" (20 ottobre)
Paradigma più vicino: Best, van Schaik, Carlile 2004 (due rumori simultanei, una o due posizioni). Numero di sorgenti: Zhong e Yost 2017; Kawashima e Sato 2015 (gruppi omogenei sottostimati: la somiglianza riduce il numero percepito, sostegno ad A1); Byrne e Kidd 2025; Trends in Hearing 2026 "numerosity driven by non-spatial factors" (solo titolo, da leggere: sostiene la decisione del §41). Musica: Huron 1989 (limite fra tre e quattro voci omogenee), Stöter et al. 2013, Siedenburg et al. 2021 (fuga di Bach su altoparlanti separati, timbri eterogenei aiutano; separazione fissa, non variata). Altoparlanti: Santala e Pulkki 2011 (sorgenti distribuite percepite come insieme). Vuoto confermato: nessuno varia in modo sistematico somiglianza di suoni composti × separazione × sala, e nessuno lo usa per comporre. Paper §2.2 aggiornato.

## 43. Illusioni di vicinanza e separazione nel timbro: clarinetto e sinusoide (20 ottobre, idea di Lorenzo, NON decisa)
Due idee: (A) trittico fermo: clarinetto a destra, sinusoide a sinistra, al centro l'interpolazione (audiotransport a 0,5); (B) il clarinetto si trasforma gradualmente in sinusoide mentre si sposta.
- *A, trittico:* conflitto fra due leggi di raggruppamento (Polidoro): il centro è vicino a entrambi nello spazio e simile a metà a entrambi nel timbro. Previsioni: con stessa altezza e attacchi comuni i tre suoni possono diventare un unico suono largo, il centro "cuce" i due lati; con attacchi sfasati, tre; spostando l'interpolazione verso 0,25 o 0,75 il centro viene "catturato" da uno dei due lati (ambiguità di appartenenza). Variante: il valore d'interpolazione del centro che si muove lentamente nel tempo, a posizioni ferme.
- *B, trasformazione in movimento:* da solo rischia la ridondanza (lo spazio segue il timbro). Diventa forte con un secondo suono fermo, una sinusoide alla stessa altezza: 2 × 2 gesti, timbro che converge o diverge × spazio che converge o diverge. Concordi = esiti netti (arriva e si fonde; si allontana e si separa); discordi = bordo (diventa uguale mentre si allontana; diventa diverso mentre si avvicina). Nel paper: passaggi (b) concordi e discordi (§4.7).
- *Un'illusione in più, da verificare all'ascolto:* perdere gli armonici acuti è anche un indizio di lontananza (l'aria assorbe gli acuti); il clarinetto che diventa sinusoide può sembrare allontanarsi anche fermo. L'AmbiEncoder ha già un parametro di assorbimento dell'aria.
- *Realizzazione:* clarinetto tenuto (stessa nota per tutta la durata) + sinusoide intonata alla sua fondamentale (altezza stimata con FluCoMa); audiotransport a valori fissi per il trittico, rendering multipli con dissolvenza per la trasformazione (§36.1). Alternativa più controllabile: Loris, togliendo i parziali dall'alto verso il basso (la sinusoide è la fondamentale del clarinetto). Serve un campione di clarinetto tenuto e asciutto.

### 43.1 Prima prova: clarinetto → sinusoide con l'audiotransport (20 ottobre)
Sample in `~/Desktop/sample interpolation/` (clarinet.wav: La♯4 ~474 Hz, 5,5 s, stereo; sine.wav: Do3 131 Hz, 3,4 s). Script `pipeline/morph_audiotransport.py` (CLI FluCoMa: `-fftsettings` vuole quattro valori, finestra salto FFT FFT-massima, es. 4096 1024 4096 4096). Metodo: mono, stessa RMS, B ripetuto alla durata di A, N rendering a interpolazione fissa, suonati a gradini con passaggi a potenza costante, livello compensato, dissolvenze di 15 ms.
- Scoperta: rendering vicini non sono correlati (r = 0,00): dissolverli a lungo crea un effetto doppio; i gradini corti creano invece rumore grave ai giunti (61 gradini/25 ms: −55 dB sotto 300 Hz; 21 gradini/80 ms: −69 dB, clarinetto originale −74 dB). Scelti 21/80 ms.
- Uscite in `output/`: `clarinetto_a_sine.wav` (con la sinusoide di Lorenzo: l'altezza scende di quasi due ottave, ma a gradini, 21 altezze ~1 semitono l'una: si sente come una scala, non un glissando); `clarinetto_a_sine_stessa_nota.wav` (sinusoide generata a 474,5 Hz: altezza ferma, armonici che si spengono dall'alto, solo timbro); `controllo_morph.png`.
- Per un glissando continuo serve l'oggetto dal vivo `fluid.audiotransport~` in Max con una rampa sull'interpolazione (registrato).

### 43.2 Patch Max per il glissando continuo (20 ottobre, da provare)
Lorenzo vuole il glissando continuo (non a gradini). `~/Desktop/sample interpolation/max/glissando_audiotransport.maxpat`, generata da `pipeline/genera_patch_glissando.py` (connessioni controllate). File di ingresso preparati in Python nella stessa cartella: A_clarinetto.wav (mono), B_sinusoide.wav (sinusoide di Lorenzo allungata a 5,52 s, stessa RMS), B_sinusoide_stessa_nota.wav (474,5 Hz). START: dsp start → interpolazione 0 → apre il file di registrazione (float32) → play~ A e B + sfrecord~ → dopo 500 ms rampa continua 0→1 in 4500 ms (line a 10 ms) sull'attributo interpolation di `fluid.audiotransport~ @maxfftsize 16384 @fftsettings 4096 1024 4096` → stop a 5524 ms. Uscita: `output/clarinetto_glissando.wav`. Non provata in Max (da aprire e ascoltare).
- 20 ottobre, prova di Lorenzo: la patch funziona, ma il file registrato aveva l'intestazione a 24 kHz invece di 44,1 kHz (sfrecord~ aperto nello stesso istante di dsp start): riprodotto suonava ~un'ottava sotto e durava 10 s. Dati corretti (a 44,1 kHz: 474 → 131 Hz, 5,53 s). File riscritto a 44,1 kHz (originale tenuto come _intestazione_errata); patch rigenerata con dsp start, poi delay 300 ms, poi open e avvio. Trappola da ricordare: con sfrecord~ aprire il file solo ad audio già acceso.
- 20 ottobre: anche la versione Max suonava a scalini (registrazione: ~200 tratti fermi di ~15 ms). Causa: FFT 4096/salto 1024 = aggiornamenti ogni ~23 ms e caselle di ~11 Hz (più di un semitono a 131 Hz). Patch rigenerata con @fftsettings 4096 256 16384 (aggiornamenti ogni ~6 ms, caselle ~2,7 Hz), line a 5 ms, tre preset da confrontare. Da riascoltare.

### 43.3 Opere che lavorano su queste illusioni (20 ottobre)
- **Spazio + interpolazione timbrica:** Harvey, *Mortuos Plango, Vivos Voco* (IRCAM 1980): campana di Winchester ↔ voce del figlio, otto sezioni sugli otto parziali più gravi, cubo a otto canali, ascoltatore "dentro" la campana; la voce si muove nello spazio mentre diventa campana. Il precedente più vicino all'idea clarinetto ↔ sinusoide in movimento. Normandeau, *StrinGDberg*, *Kuppel*; Gottfried, *Fluoresce*.
- **Strumento + sinusoide:** Lucier, *In Memoriam Jon Higgins* (1984, clarinetto in La e oscillatore a sweep lento: un semitono ogni ~30 s, note tenute di un minuto; battimenti che cambiano con la distanza fra le altezze e sembrano ruotare nella sala); *Crossings* e altre opere per strumenti e oscillatori; *Still and Moving Lines of Silence in Families of Hyperbolas*. È il caso clarinetto + sinusoide, con lo spazio prodotto dai battimenti.
- **Fusione e fissione, timbro e armonia:** Chowning, *Phoné* (1981: vibrato comune → la voce emerge dai parziali; è la coerenza temporale del §38); Risset, *Mutations* (1969, accordo → gong) e *Inharmonique*; Grisey, *Partiels* (1975).
- **Metamorfosi:** Wishart, *Red Bird* (1977) e *Vox 5* (voce che diventa api, folla, tuono); Stockhausen, *Kontakte* (contatti fra suoni strumentali ed elettronici, con rotazioni).
- **Ascolto consigliato in quest'ordine:** Harvey, Lucier, Chowning, Wishart. Paper §2.1 aggiornato con Harvey, Chowning, Risset, Lucier.

## 44. Letteratura recente (2023–2026) su composizione immersiva, timbro–spazio e forma (21 ottobre)
Ricerca in ICMC, SMC, NIME, Organised Sound, AES, EMS, TENOR, ACTOR. Pochi risultati diretti: questo è già un dato.
- *Tendenza 1, spazio relazionale e percettivo contro euclideo:* Catena e Frisk (SMC 2024), Catena (OS 2025), Frisk e Schacher (OS 2025); Seddon, *Spatial composition: concepts and applications* (InMusic25: il lato compositivo dell'audio spaziale resta poco esplorato).
- *Tendenza 2, strumenti e gesto:* Lindgren, *Exploration of Spatial Composition with a New Electronic Stringed Instrument* (OS, luglio 2025: lo spazio porta a nuove prove sul timbro); Pinheiro, *A Gesture-Based Approach to Spatialization in Dolby Atmos* (NIME 2025).
- *Tendenza 3, automazione e dati:* SPHERE (2026), SPATAI (2026), Einbond, sintesi spaziale da corpus sull'IKO (~2023).
- *Tendenza 4, percezione utile a uno/molti:* Riedel, Frank e Zotter 2023 (IEM Graz: densità degli eventi < ~20 ms → campo diffuso, sopra → eventi localizzati; gli strati alti aumentano l'immersione, non l'avvolgimento); Byrne e Kidd 2025 e Trends in Hearing 2026 (numero di sorgenti, fattori non spaziali); ACTOR: *Space as Timbre* (Diba et al. 2024), fusione corale e distanza fra cantori (Zhang e Thilakan, report 2025).
- *Confronti di sistemi:* Małecki et al. 2024 (Archives of Acoustics): stesso brano in Atmos e Ambisonics su 5.1, 7.1.4 e binaurale.
- *Opere e pensiero recente:* Barrett, seminario CIRMMT ottobre 2025 sulla scomposizione spaziale di scene HOA; Gottfried, *Living intermedia* (OS 2026, teatro materiale sonoro, non timbro–spazio).
- *Conclusione:* nessun lavoro recente tratta la soglia uno/molti come parametro compositivo derivato dal timbro; la tendenza verso il relazionale (Catena, Frisk) e i dati percettivi su densità e fusione (Riedel; ACTOR) sono il contesto più vicino. Paper §2.2 aggiornato con Kendall 2010 e Riedel et al. 2023.


## 45. Confine del lavoro ICST: solo dal suono allo spazio (21 ottobre)
Lorenzo: a Zurigo solo dal suono allo spazio; a Londra dallo spazio al suono (lo spazio fisico impresso nel timbro: Blumberg, *Sotto le nuvole*, registrazioni fatte risuonare sott'acqua a Baia con geofoni e idrofoni; *The Brutalist*, riverbero registrato in una cava di marmo; Lucier; *La zona d'interesse*). Insieme le due tappe chiudono il ciclo timbro–spazio–forma. Per l'ICST: niente misure dell'impronta spaziale nel profilo (riverbero, coda), niente prova "stessa impronta di sala"; restano le misure già previste (la correlazione stereo per la larghezza dell'oggetto).

## 46. Il lavoro sulla soglia ha ancora senso dopo l'inquadramento della tesi? (21 ottobre)
Sì, e si lega meglio di prima al centro della tesi. I film scelti per l'analisi (Glazer–Levi–Burn, Jóhannsson, Reznor e Ross, Göransson, Blumberg) lavorano sul confine fra musica e sound design: è "uno o molti" fra strati (musica / mondo sonoro), non solo fra due suoni. Quattro aggiustamenti proposti, senza allargare il progetto:
1. **Strati come nei film:** nell'étude e nelle coppie della mappa, almeno una famiglia di coppie "strumentale/sintetico contro registrazione sul campo" (fusione fra musica e suono del mondo), accanto alle coppie timbriche.
2. **Stessa misura per analisi e composizione:** l'indice di fusione F e la doppia curva di novità si calcolano anche sulle scene dei film (stem musica contro stem effetti, quando separabili): quanto la musica si fonde con il sound design, scena per scena.
3. **Uscita per il cinema:** esportazione ADM e prova su 7.1.4 / Atmos (Nuendo), oltre all'AmbiEncoder: lo strumento diventa usabile in post-produzione.
4. **Tenere piccola la parte percettiva:** la mappa delle soglie è taratura del materiale, non uno studio di psicoacustica; il centro resta l'étude e lo strumento.
Nulla dell'impronta spaziale nel suono (va a Londra).

## 47. L'apertura è uno strato, non tutto (21 ottobre, osservazione di Lorenzo)
Lorenzo: l'apertura gestisce quanto separare i suoni, ma comporre chiede anche da dove partono, chi va avanti e chi sullo sfondo, le tre spaziomorfologie di Catena e Frisk (movimento, collocazione, occupazione) e i modi macro. Catena proposta (paper §4.4):

| # | Strato | Chi lo scrive | Da cosa dipende | Catena e Frisk |
|---|---|---|---|---|
| 0 | Analisi: profilo morfologico per traccia, relazioni a coppie (F) | regole | audio | |
| 1 | Collocazione: punto di casa per gruppo | compositore | scelta | placement |
| 2 | Gerarchia: figura / sfondo (vicinanza, larghezza) | curva del compositore + regola | salienza (intensità, attacco, novità) | |
| 3 | **Apertura: uno / bordo / molti** | curva del compositore + regola | F, soglie della sala | (relazione: il nostro contributo) |
| 4 | Occupazione: punto ↔ campo | curva + regola | rumorosità, densità, correlazione | occupancy |
| 5 | Movimento | curva + regola | attacchi, novità; oppure scritto | movement |
| 6 | Inerzia e isteresi | parametro | tempo | |
| 7 | Modi (macro) | compositore, come regioni | ripesano 1–6 per sezione | |
| 8 | Calibrazione e uscita | profilo di sala | soglie, zoom, rotazione | |

- Figura e sfondo con vicinanza e larghezza, non come affermazione percettiva su davanti/dietro: la direzione è una scelta di collocazione del compositore (coerente con la decisione del §41).
- Priorità nei conflitti: la collocazione e i modi vincono; l'apertura agisce intorno al punto di casa; il movimento sposta il punto di casa, non la separazione interna.
- Versioni: V1 (prima di partire) collocazione a mano + gerarchia + apertura + inerzia; V2 (Zurigo) occupazione e movimento semplici; V3 (gennaio) modi come regioni, ADM.
- Pannello JSFX da rifare di conseguenza: Apertura, Figura, Occupazione, Movimento, Inerzia, Modo (al posto di distinzione, affinità, imitazione, priorità).
- La ricerca mette alla prova lo strato 3; gli altri sono l'infrastruttura minima per comporre.

## 48. L'asse orizzontale: regole lungo il percorso del brano (21 ottobre, idea di Lorenzo, proposta NON decisa)
Lorenzo: le regole lavorano solo in verticale (istante per istante, fra i suoni presenti); si può leggere anche l'asse orizzontale, con regole (anche le stesse) che governano tutto il percorso. Esempio grafico: la *Hörpartitur* di Rainer Wehinger per *Artikulation* di Ligeti (1970), che mostra proprio ciò che serve all'asse orizzontale: famiglie di suoni (colore e forma che ritornano), gruppi nel tempo (le campiture che tengono insieme eventi diversi per alcuni secondi), confini (i vuoti).
- *Cosa c'è già:* movimento, inerzia/isteresi, modi. Ma sono locali (guardano l'istante precedente) o scritti a mano. Manca la memoria: nessuna regola sa che un suono è già comparso, dove stava, quanto si è già aperto il brano.
- *Teoria:* McAdams, Goodchild & Soden 2022 distinguono raggruppamento concorrente, sequenziale e segmentale; le regole attuali sono solo concorrenti. Lo spazio pesa poco nel raggruppamento simultaneo ma di più in quello sequenziale: le differenze interaurali separano male un'armonica da una vocale, ma permettono di seguire una voce nel tempo (Darwin & Hukin 1999, *Auditory objects of attention: the role of interaural time differences*, JEP:HPP 25(3), da verificare). Anche la soglia di ~8° (Middlebrooks & Onsan 2012) viene da un paradigma di flussi sequenziali: la cifra usata per l'apertura verticale è misurata in orizzontale.
- *Le stesse regole lungo il tempo:*

| Strato | Verticale (ora) | Orizzontale (percorso) |
|---|---|---|
| Apertura | uno o molti nello stesso istante | una linea o molti punti: eventi successivi simili restano vicini (una voce che si muove), diversi saltano; stesso cursore, F calcolato fra un evento e i precedenti |
| Collocazione | punto di casa del gruppo | memoria: una famiglia che torna ritrova il suo posto (riconoscimento) o torna spostata (variazione); leitmotiv spaziale, ponte con la musica per film |
| Gerarchia | chi è figura ora | chi lo è stato: alternanza |
| Occupazione | punto o campo | gruppo temporale (le campiture di Wehinger): eventi diversi dello stesso gruppo condividono una regione |
| Modi / forma | — | regole sulla curva stessa: apertura massima una sola volta (riserva per il culmine), contrasto fra sezioni vicine, ritorno di uno stato (A B A) |

- *Tecnica:* serve un livello a eventi sopra i fotogrammi a 25 Hz: segmentazione (novità e attacchi, già disponibili), famiglie per profilo (cluster FluCoMa), regole sulla sequenza delle famiglie. Offline (Reaper) il brano è tutto noto e le regole possono guardare avanti (preparare un ritorno, tenere da parte l'apertura massima); dal vivo (flauto, §4.9 del paper) conoscono solo il passato: solo memoria.
- *Scopo, proposta:* l'apertura nel tempo (linea / punti) resta dentro l'asse "uno o molti", è la stessa relazione e si verifica con la stessa mappa; memoria e regole di forma sono infrastruttura per comporre (V2/V3), non oggetto della ricerca. V1 invariata.
- *Da decidere con Lorenzo:* regole orizzontali scritte come curve o ricavate dalle famiglie; una famiglia che torna: stesso posto o variazione, a scelta per famiglia?

## 49. Come validare l'indice di fusione F (24 ottobre, domanda di Lorenzo)
F fa una sola affermazione verificabile: più è alto, più separazione serve perché la coppia diventi "due". Validarlo = vedere se predice le soglie su coppie che non sono servite a costruirlo. Rischio da evitare: tarare i pesi sulla mappa e poi dire che F "spiega" la mappa (circolarità).
1. *Prima della mappa, senza ascoltatori (a casa):* stimoli sintetici con una relazione alla volta (asincronia degli attacchi, parziale stonato, sovrapposizione delle bande, FM comune); ogni componente di F deve muoversi nella direzione nota (Darwin e Ciocca 1992: attacchi sfasati di qualche decina di ms; Moore, Glasberg e Peters 1986: parziale stonato ~3%). Distanza timbrica d contro i giudizi di dissomiglianza pubblicati (Thoret et al. 2021, se i dati sono scaricabili, da verificare). Formula e pesi uguali fissati e datati prima dell'ascolto.
2. *Mappa come prova predittiva:* 12–18 coppie che coprono l'intervallo di F (non tre livelli), con componenti decorrelate (non tutte le coppie simili anche sincrone). Regressione logistica a effetti misti: P(due) ~ separazione × F + (1 + separazione | ascoltatore) + (1 | coppia). F vale se sposta la psicometrica nella direzione prevista e batte due modelli più semplici (soglia costante, sola distanza timbrica). Pesi ritarati solo su metà delle coppie, verificati sull'altra (o una coppia esclusa alla volta); misura riportata: correlazione di rango F ↔ soglia sulle coppie escluse.
3. *Sale e brano:* θ = θ_sala · g(F) verificata con correlazione di rango delle soglie fra sale e nessuna interazione sala × F in scala log; poi l'étude (A5).
- *Numeri:* 4–6 ascoltatori esperti con molte prove sono un disegno psicofisico legittimo a piccolo campione (Smith e Little 2018), ogni ascoltatore = una replica; procedura adattiva ~40 prove per soglia → 15 coppie ≈ 1 h per ascoltatore per sala. Mappa completa nello studio, 6 coppie nella cupola e nella WFS. Le posizioni a caso (§41) aggiungono varianza: più prove.
- *Che cosa non si afferma:* F è uno strumento per comporre con questi materiali in queste sale (§31), non un modello della fusione. Se la sola distanza timbrica predice altrettanto, si tiene la più semplice: anche questo è un risultato.
- Paper §4.7 aggiornato (riquadro "Validare l'indice di fusione", 4 riferimenti nuovi).
