# Greenwich — domanda di ricerca, output, regole timbriche

*Elaborato il 2026-07-27, in preparazione alla call del 29 luglio (14:00 London = 15:00 Italia). Nasce dalla lettura integrale di* Sound and Image *(Routledge 2020) e* Sonic Diegesis *(2019). Contesto: `note_lettura_KnightHill.md`, `../dossier_Greenwich_CentreSoundImage.md`, `../../PhD Tesis/02_avanzamenti/quadro_TSF_visiting_tesi.md`.*

*Rivisto il 2026-07-28. Aggiunta la **§0**, che è quello che si dice in call. Le §§3–4 sono state riscritte sul **contrappunto spaziale** ma restano **materiale da paper**, non da conversazione: l'immagine è la seconda domanda, non la prima.*

---

## 0. Obiettivo e domanda di ricerca — la pagina da leggere prima della call

### Il filo: i metadati, e il rapporto fra spazio e caratteristiche musicali

Una relazione sola, un mezzo solo, tre ingressi in successione.

| | ingresso | uscita | stato |
|---|---|---|---|
| I3DA 2026 | partitura: armonia, dinamica, registro | metadati spaziali | fatto, paper accettato |
| **Greenwich** | **suono: spettro e inviluppo** | **metadati spaziali** | **il lavoro da fare** |
| poi | gli stessi metadati, contro un'immagine | | seconda domanda |

Il motore non cambia, cambia il front-end: in I3DA l'analizzatore legge la notazione, qui legge il suono. A valle resta la stessa idea, una funzione esplicita e composta da una caratteristica musicale a un parametro spaziale.

Il cerchio da dire, perché è vero e si capisce subito: **lo spazio fisico entra nel suono attraverso le IR degli uliveti e i risuonatori di legno (§1), e poi la morfologia di quel suono genera lo spazio del pezzo.** Lo spazio entra come acustica ed esce come geometria.

### Le due domande, in quest'ordine

**Principale.** Quali caratteristiche morfologiche del suono possono generare una forma spaziale, e con quali regole compositive un descrittore diventa un comportamento spaziale?

**Secondaria.** Che ruolo ha il timbro nel legame fra immagine e posizione del suono?

È l'ordine che sta già nel canvas Obsidian `PhD/Visiting London/Schema RICERCA.canvas`, nodo del ramo *TIMBRE – SPACE – IMAGE*: *«cosa succede quando associo caratteristiche timbriche (adsr, spettro, etc) a funzioni spaziali? / rapporto con funzioni narrative del visivo»*.

La prima domanda si lavora ovunque ci sia un buono studio. La seconda richiede una stanza dove anche l'immagine ha un azimut (§3), ed è per quella che si chiede Greenwich. Insieme giustificano il soggiorno meglio di ciascuna da sola.

### La versione parlata, ~50 secondi

> All my research is about one relationship: between musical material and where a sound sits in space. I work on it through metadata, because in object-based audio every position is written down as data. I can read it, and I can generate it.
>
> The first study went from the score. Harmony and dynamics in, spatial positions out, through rules I compose. That is the I3DA paper.
>
> The next one goes from the sound itself. Not the notes, but the spectrum and the envelope, how a sound is shaped while it happens. I analyse that shape, and the analysis generates the spatial metadata.
>
> What makes it research and not just a patch is this. Harmony already has a geometry: pitch classes are a circle, register is a line, so the mapping preserves a structure that is already there. Timbre has no geometry. There is no circle of fifths of timbre. So the geometry has to be built, and building it is the composition.
>
> That is the work I want to make at Greenwich. And then the second question, the one that needs your room: when space comes from the sound's own morphology, what happens to it against an image?

### Cosa contengono davvero i tre mesi

Se chiede *"in pratica cosa fai tutti i giorni"*, la risposta è uno studio approfondito su dinamica e spettro, con quattro problemi concreti. Dettaglio in §6.

1. **Cos'è un oggetto quando non c'è un rigo.** In I3DA l'oggetto lo dà la partitura, un rigo un oggetto. Con audio continuo il criterio di segmentazione lo scegli tu, ed è già una scelta compositiva. È il primo paper (§5).
2. **Quali descrittori portano un senso spaziale.** Fase d'inviluppo, centroide, planarità, flusso, energia. La fase d'inviluppo è la più forte perché non è un valore ma uno **stato**: attacco, tenuta ed estinzione governano il comportamento, non la posizione.
3. **La scala temporale.** L'armonia cambia al ritmo degli accordi, i descrittori ogni 10 ms. Serve uno strato che decida cosa conta come cambiamento, e va dichiarato come decisione compositiva invece che nascosto nel codice.
4. **Mappare su comportamenti, non su coordinate**: convergenza, apertura, allontanamento, stabilità.

### Architettura tecnica in due righe

L'ambisonico dà una **scena**, non oggetti, quindi non è governabile da regole per-oggetto. Struttura: **bed HOA non governato dalle regole** (il luogo, fisso) più **oggetti governati** (eventi di campo da spot mic, e le stem musicali). Conseguenza per le riprese in Salento: senza spot mono si torna con un bed e niente da regolare.

---

## 1. Il soggetto artistico

Videoarte immersiva senza dialoghi sul disseccamento da *Xylella fastidiosa* e sugli incendi dolosi nel Salento: circa 21 milioni di ulivi secolari morti dal 2013, molti ridotti in cenere da piromani seriali, un paesaggio agricolo millenario trasformato in landa. L'impostazione, dalle parole di Lorenzo, è **perlustrativa**: cercare le tracce naturali e le forme antropiche sopravvissute ai roghi. Immagini girate da un artista visivo; suono da registrazioni sul campo e risposte all'impulso degli uliveti bruciati.

**Perché funziona a Greenwich**: il progetto finanziato di punta di Knight-Hill è *A Sonic Palimpsest* sui cantieri navali di Chatham, cioè il paesaggio sonoro di un sito la cui industria non esiste più; uno dei cinque filoni del centro è *Heritage and Place*; il loro artista in residenza 2025 lavora sul suono come accesso al più-che-umano. Stessa forma di progetto, spostata di duemila chilometri.

**Tono**: forense, non elegiaco. La versione debole è il lamento sul paesaggio perduto, che scivola nell'estetizzazione della catastrofe.

**Da procurare**: una fonte citabile per i 21 milioni.

### Come il contesto entra nel suono: trasferimento fisico, non semantico

Il modello è Daniel Blumberg per *Sotto le nuvole* di Gianfranco Rosi. Blumberg registra i sassofoni di John Butcher e Seymour Wright in un appartamento a Londra, poi porta quelle registrazioni a Baia, le riemette sott'acqua con geofoni e idrofoni fra le rovine sommerse, e le ri-registra. Il luogo non viene rappresentato: entra nel materiale come funzione di trasferimento fisica.

È il principio che protegge tutto il progetto dalla trappola dell'illustrazione (cfr. §7). *Albero morto → suono lontano* è semantica, quindi sound design narrativo, e fa collassare l'argomento sulle regole come atto compositivo. Materiale composto e ri-registrato dentro l'uliveto bruciato è fisica, quindi resta timbro. Il contesto entra nel materiale **prima** che le regole lo leggano, e le regole continuano a leggere solo proprietà acustiche.

Operativamente: risposte all'impulso degli uliveti, tronchi cavi come risonatori, geofoni nel terreno, e riemissione in campo del materiale composto.

---

## 2. Il buco nel loro discorso, con i numeri

Conteggi sul testo completo delle 415 pagine di *Sound and Image*:

| termine | occorrenze |
|---|---|
| synchresis | **72** |
| counterpoint | 64 |
| surround | 26 |
| stereo | 18 |
| ambisonic | 4 (3 in un solo capitolo sulla VR) |
| spatialisation | 4 |
| off-screen / offscreen | **2 + 2** |
| Atmos · object-based · spatial audio · binaural | **0** |

La *synchresis* è il concetto portante del volume, e il capitolo 2 la definisce esplicitamente come fatto temporale: *"Synchresis addresses time and the synchronicity of sound and image events"*. Il superfield di Chion e l'ultrafield di Kerins compaiono solo in una nota di Knight-Hill.

**Il presupposto mai discusso**: suono e immagine sono co-localizzati. Il suono viene dallo schermo o da un campo stereo frontale. In quelle condizioni la saldatura si testa solo nel tempo, perché nello spazio i due termini stanno già insieme.

---

## 3. La seconda domanda: il contrappunto spaziale

> ⚠️ **Materiale da paper, non da call.** Questa è la domanda *secondaria* di §0, e vale solo dopo che i metadati spaziali sono già derivati dalla morfologia. In call si nomina in una frase, quella in fondo alla versione parlata; l'apparato teorico qui sotto si tira fuori **solo** se è Knight-Hill ad aprire la porta. Serve per il paper SOUND/IMAGE 2027 (§5).

> **Lo scostamento spaziale fra suono e immagine può funzionare come parametro compositivo, cioè come contrappunto spaziale? E che cosa governa la soglia oltre la quale il legame audiovisivo si rompe?**

Con l'audio object-based un suono può stare a 120° dietro lo spettatore mentre il suo correlato visivo resta davanti. Il legame regge? A quale scostamento cede? E soprattutto: lo scostamento si può **comporre**?

La formulazione precedente chiedeva cosa succede alla synchresis quando suono e immagine si separano nello spazio. Restava una domanda percettiva, e una domanda percettiva la risolve meglio un laboratorio. Questa mette lo scostamento fra i parametri della composizione, e la soglia smette di essere un dato da misurare per diventare il confine di uno spazio d'azione.

### Il contrappunto audiovisivo nasce dalla musica

Va detto subito, perché oggi il termine evoca il sound design e l'elettroacustica. Il *Statement on Sound* del 1928 di Ejzenštejn, Pudovkin e Aleksandrov chiede l'uso "contrappuntistico" del suono contro l'immagine, e prende la parola di peso dalla musica. Ejzenštejn poi sviluppa il **montaggio verticale**, dove l'analogia smette di essere metaforica: allinea i fotogrammi sotto le battute di Prokof'ev e analizza così la Battaglia sul ghiaccio dell'*Aleksandr Nevskij*. Il caso fondativo del contrappunto audiovisivo è quindi un compositore che scrive contro le immagini.

Anche in Chion il repertorio musicale è centrale: la **musica anempatica**, che procede indifferente al dramma sullo schermo, è contrappunto audiovisivo puro e riguarda la musica per definizione.

Usare il termine per un progetto guidato dalla musica non è un prestito dall'elettroacustica, è una restituzione. In *Sound and Image* *counterpoint* compare 64 volte (§2).

### L'obiezione di Chion, e perché questa proposta la soddisfa

Chion è scettico sull'espressione "contrappunto audiovisivo". La sua obiezione: nella musica il contrappunto funziona perché le voci vivono nelle stesse dimensioni, altezza e tempo, e quindi sono confrontabili. Suono e immagine non hanno una dimensione comune in cui essere contrappuntistici, così il termine finisce per significare genericamente "contrasto", che è molto meno.

**La proposta fornisce la dimensione comune che manca.** In una sala a 360° con audio object-based, suono e immagine hanno entrambi un **azimut**: stessa grandezza, stessa unità, misurabile su entrambi. È il primo parametro davvero condiviso fra i due termini. Il contrappunto spaziale non è un'altra metafora musicale applicata al cinema: è il caso in cui la condizione di commensurabilità richiesta da Chion viene soddisfatta letteralmente.

Formula per la call:

> Chion doubted audiovisual counterpoint could exist, because sound and image share no common dimension to be contrapuntal in. In a 360-degree room with object-based audio they share one: azimuth. That is the condition his objection asks for.

**Perché solo nella loro stanza.** L'Immersive Digital Theatre (ex piscina vittoriana, Woolwich Bathway) ha un anello di truss circolare da 9 m che porta 8 Genelec e fa da binario a un **cicloramma a 360°**; audio fisso **28.2** Genelec (8030, 8050, 8350, sub 7382) espandibile a 40.2; capienza 200; schermo smontabile in 10 minuti; contatto SHIFTLAB@gre.ac.uk. Vuol dire che **immagine e suono hanno entrambi un azimut**. In una sala normale l'esperimento non esiste, perché l'immagine ha una sola posizione possibile. Questo rende il soggiorno necessario e non comodo.

---

## 4. L'ipotesi, le tre famiglie di materiale, il metodo

*Segue da §3, quindi anche questa è materia da paper. La parte che invece serve subito, e che alimenta la domanda principale, è la riga **nettezza del transitorio** in §6: un descrittore che non decide dove va il suono ma quanta libertà ha.*

> **La tolleranza del legame audiovisivo allo scostamento spaziale dipende dal carattere timbrico del suono.**

Materiale transitorio e spettralmente ricco si localizza con precisione, quindi la saldatura cede appena lo sposti. Materiale sostenuto e testurale si localizza male, quindi sopporta scostamenti larghi restando legato all'immagine.

Se regge: **è il timbro a decidere quanto lontano un suono può allontanarsi dalla sua immagine**. Cioè la TSF applicata all'audiovisivo, con una direzione prevista e un modo di essere smentita.

Il materiale del Salento fornisce entrambe le famiglie senza costruirle: incendi e scricchiolii danno transitori, vento negli ulivi secchi e droni ambientali danno texture.

### Le tre famiglie di materiale

Lo scostamento non fa la stessa cosa a tutti gli oggetti, e la differenza è graduata. Serve tenerle distinte, perché la terza è quella dove vive la tesi.

| famiglia | correlato visivo | cosa fa lo scostamento | statuto della soglia |
|---|---|---|---|
| suono con sorgente visibile | in campo | rompe la saldatura | soglia di rottura, governata dal timbro: è l'esperimento |
| suono senza sorgente visibile | fuori campo | costruisce spazio invece di rompere | non c'è rottura, c'è estensione del campo |
| **musica non diegetica** | **nessuno** | **posiziona qualcosa che non ha una posizione corretta** | **non c'è soglia: lo scostamento è libero** |

La terza riga è il problema nuovo. Un passo ha una posizione giusta, quella del piede sullo schermo, e spostarlo rompe qualcosa. La musica non diegetica non sta nella scena, quindi non ha una posizione giusta. Per settant'anni questo non è stato un problema perché la musica stava nel campo frontale o "dappertutto", cioè in nessun luogo. **Con l'audio object-based sei obbligato a darle una posizione, e non esiste una convenzione che ti dica quale.** Per la musica la domanda cambia natura: non *quando si rompe*, ma *che cosa fa*. È il punto in cui il progetto tocca il centro della tesi, che è la musica per film.

*Da tenere presente*: la terza famiglia mette in tensione la tipologia stessa, perché nell'*off-screen* di Chion il fuori campo è comunque diegetico mentre la musica non lo è. La distinzione che conta qui non è diegetico/non diegetico ma **esiste un correlato visivo a cui riferire lo scostamento, sì o no**.

### Il rule set resta cieco alle famiglie

Le regole leggono fase d'inviluppo, centroide, planarità. Non leggono la categoria, e non sanno se un oggetto è un ramo che brucia o un sassofono. In un file ADM la distinzione non esiste nemmeno come struttura dati: ci sono oggetti con posizioni.

Quindi lo stesso rule set tratta allo stesso modo le tre famiglie, e in sala si osserva che lo stesso scostamento produce esiti diversi: rottura, spazio, libertà. **Le regole non sanno cosa sia musica; le orecchie sì**, e la differenza fra le due cose è il risultato, non un difetto del progetto. È anche la versione eseguibile della *sonic diegesis* di Knight-Hill: la divisione musica/effetto/dialogo non regge, e qui non regge operativamente e non solo in teoria.

### Metodo

Per ogni unità audiovisiva (usare il loro termine, dal cap. 2) il rule set deriva dal timbro la posizione e un valore di **tolleranza** (cfr. la riga *nettezza del transitorio* in §6). Poi si fa variare sistematicamente lo scostamento angolare fra suono e immagine sul cicloramma (0°, 45°, 90°, 180°) e si osserva dove il legame cede, se cede ad angoli diversi per materiale gestuale e testurale, e come si comportano le tre famiglie.

La mappa che ne esce rientra poi nella composizione: dove il pezzo vuole coesione lo scostamento resta dentro la tolleranza, dove vuole rottura la supera deliberatamente. **Il punto di cedimento è una risorsa compositiva, non un dato da mettere in appendice.**

**Valutazione**: ascolto comparativo strutturato con ricercatori e studenti MA del centro, che è il metodo che quel centro già pratica. **Non** un esperimento percettivo con soggetti reclutati: non ci sono tempo, numeri né approvazione etica. Domanda da fare in call: registrare le sessioni richiede approvazione etica dell'ateneo?

**Onestà metodologica da dichiarare per primo**: non uscirà una soglia in gradi. Uscirà una mappa dipendente dal materiale, dal contenuto e dall'osservatore. Va bene così: Normandeau chiedeva la soglia percettiva relativa all'angolo, e rispondere *non è una costante, è una funzione del timbro* è un risultato più forte di un numero.

---

## 5. Gli output

**Paper 1 — la formazione dell'oggetto.** In I3DA l'oggetto spaziale è dato dalla partitura (un rigo, un oggetto). Con audio continuo nessuno lo dà più. Confrontare tre o quattro criteri di segmentazione — banda spettrale, evento delimitato dall'attacco, unità morfologica alla Smalley, stream separato per sorgente — sullo **stesso materiale** attraverso lo **stesso rule set**. Dimostra che il criterio di formazione dell'oggetto è già una scelta compositiva. È il punto in cui l'*objet sonore* di Schaeffer e l'*audioObject* dell'ADM, che usano la stessa parola senza essersi mai parlati, si incontrano. Sede: TENOR 2027 (Gent, apr 2027, scadenza ~gen 2027, cioè mentre è a Zurigo) o ICMC.

**Paper 2 — la regola contro la diffusione, con Margetson.** Il pezzo esiste in due stati: spazializzazione derivata dalle regole e diffusione dal vivo sulla Loudspeaker Orchestra. I gesti di diffusione sono automazioni di fader, quindi confrontabili numericamente con l'uscita delle regole. Dimostra dove regola e interpretazione divergono e se le divergenze sono sistematiche. Rende una persona del centro co-autrice. Sede: SOUND/IMAGE 2027 (novembre, subito dopo il soggiorno) e poi *Organised Sound*, dove Knight-Hill è nel comitato editoriale.

**L'opera** è l'output artistico e va rivendicata come tale, non travestita da risultato misurato.

**Contributo alla loro tipologia**: il cap. 2 propone una tipologia delle relazioni suono-immagine in cui lo spazio compare come una voce sola (*spatial behaviour*, riferita a campo "stereo o surround"). Proporre di aggiungervi lo **scostamento angolare fra suono e immagine**, con soglia di rottura legata al timbro e comportamento distinto per le tre famiglie di §4. Estendere una tipologia pubblicata nel volume curato dall'ospite è la forma più elegante di contributo.

L'argomento su Chion (§3) non è un terzo paper ma la **cornice teorica** dei due sopra, e va in apertura del paper per SOUND/IMAGE: il contrappunto spaziale soddisfa la condizione di commensurabilità che Chion riteneva mancante, e la musica non diegetica è il caso in cui il parametro è interamente libero.

---

## 6. Le regole timbriche

Passando da armonia a timbro cambiano quattro cose, e sono quelle che fanno ricerca.

1. **L'armonia ha già una geometria, il timbro no.** Classi di altezza = cerchio, registro = retta, tensione = scalare: in I3DA la mappatura conserva la struttura. Non esiste un circolo delle quinte del timbro: lo spazio dei descrittori è continuo, multidimensionale, correlato, con unità disomogenee. **La geometria va costruita**, e quella costruzione è l'atto compositivo, molto più esposto che in I3DA.
2. **La scala temporale.** L'armonia cambia al ritmo degli accordi; i descrittori a ogni frame (griglia da 10 ms nella pipeline esistente). Mappare il centroide sull'azimut a quella frequenza produce tremolio. Serve uno strato che decida cosa conta come cambiamento: soglie, lisciatura, limiti di velocità. Anche questa è decisione compositiva, va dichiarata.
3. **L'ADSR non è un descrittore, è una morfologia.** Attacco, tenuta, estinzione sono *stati*, non valori: la regola può comportarsi diversamente in ciascuno. È la tripartizione di Smalley (onset, continuant, termination), quindi arriva con il loro vocabolario. Famiglia di regole forte: **l'inviluppo governa il comportamento spaziale, non la posizione** — l'oggetto nasce localizzato e stretto, si allarga, si allontana e si dissolve.
4. **Mappare su funzioni, non su coordinate.** Con descrittori continui e rumorosi, mappare su un punto è fragile; mappare su un comportamento (convergenza, divergenza, rotazione, apertura, allontanamento, stabilità) è robusto e musicalmente più sensato.

### Set di partenza

| descrittore | cosa sente | funzione spaziale | perché |
|---|---|---|---|
| fase d'inviluppo | morfologia | attacco: fisso e stretto · tenuta: apertura · estinzione: allontanamento e dissolvenza | Smalley, ciclo di vita dell'oggetto |
| centroide spettrale | brillantezza | elevazione | la corrispondenza meno arbitraria; era già *Timbral Gravity* nel piano di marzo |
| planarità spettrale | suono contro rumore | apertura, diffusione | il rumore non dà indizi di localizzazione: renderlo letteralmente diffuso |
| flusso spettrale | velocità di cambiamento | velocità del movimento | timbro che muta in fretta muove in fretta |
| energia | dinamica | distanza | *Dynamic Breathing* del piano di marzo |
| **nettezza del transitorio** | **quanto è localizzabile** | **quanta libertà ha rispetto alla propria immagine** | **ponte con l'esperimento sullo scostamento angolare** |

L'ultima riga non esiste in nessun lavoro precedente: il descrittore non decide dove va il suono, decide **quanta libertà ha rispetto all'immagine**. Il rule set diventa così lo strumento che rende possibile l'esperimento, invece di essere una cosa a parte.

### Due avvertenze

**Non mappare tutto.** Sei descrittori su sei parametri producono una macchina che muove tutto sempre: si sente che è una dimostrazione tecnica e non un pezzo. In I3DA erano tre. Lasciare deliberatamente fermo un parametro è una decisione compositiva quanto muoverlo.

**"Questo esiste già".** Precedenti noti nel mondo acusmatico: *spectral spatialization* di Kim-Boyle, *timbre spatialisation* di Normandeau, Einbond su corpus e IKO. Margetson li conosce e le verranno in mente subito. Risposta in una riga, da dire per primo: quelli lavorano per bande FFT instradate sui diffusori, o per corpus e apprendimento; qui si lavora a livello di **descrittore**, con **regole esplicite composte**, e l'uscita sono **metadati object-based portabili** invece di instradamento di segnale legato al layout.

---

## 7. Nodi aperti

- **Il girato deve esistere prima di Londra.** Ott–mar è a Zurigo, a Greenwich arriverebbe ad aprile: le riprese in Salento vanno fatte fine estate 2026 o a Natale. Senza materiale visivo, tre mesi non bastano. È il rischio più concreto del piano.
- **L'immagine girata da altri non è "derivata".** La formula "un solo rule layer deriva spazio e immagine" è falsa se il video arriva già fatto. Versione onesta e sufficiente: le regole derivano il **trattamento** dell'immagine (quale porzione dei 360° occupa, scala, densità, stratificazione, velocità di riproduzione).
- **Immagini fatte da solo (26 ott 2026).** Probabilmente non ci sarà un artista visivo: Lorenzo farà sia l'audio sia il video. Scelta consigliata: **inquadrature fisse su cavalletto**, formato normale (non 360°), audio registrato insieme sul posto, con lo spot mono vicino all'evento visibile. Solo le foto non bastano: in una foto non succede niente, quindi manca l'evento visibile a cui agganciare un transitorio. Con le foto la sincresi non nasce e la famiglia gestuale dell'esperimento sullo scostamento resta senza oggetto. Le foto già fatte servono come condizione di controllo (immagine ferma, quindi solo legame di texture) e come strato. Il video a 360° è da evitare: occupa tutti gli azimut e cancella il parametro dello scostamento. *(Correzione del 26 ott: non lo cancella, lo sposta. In un film a 360° lo scostamento si misura fra il suono e l'evento visibile, non fra il suono e l'inquadratura. Il disegno a scostamenti 0°/45°/90°/180° del cicloramma va quindi riscritto, non buttato. Per chi gira da solo il 360° resta comunque più complicato.)* Riferimento: *Toxic Colour* di Natasha Barrett, nato dalle foto aeree di Arthus-Bertrand e risolto togliendo l'immagine.
- **Orientamento di Lorenzo (26 ott 2026, sostituisce il punto precedente):** Salento spostato all'estate 2027, fuori dal soggiorno. A Greenwich Lorenzo lavora con un videoartista o su un video già in produzione e si occupa solo dell'audio. Così sparisce il rischio del girato da avere prima di Londra. È anche la condizione normale del compositore per film, quindi più vicina al centro della tesi. Il materiale sonoro è tutto composto, quindi è fatto di oggetti governabili dalle regole, e il problema del bed HOA senza spot mono si chiude da solo. Restano tre condizioni. (1) Il video deve contenere sia eventi visibili (per la famiglia gestuale e la sincresi) sia scene statiche (per la texture). (2) Serve un accordo scritto sui diritti d'uso: tesi, paper, proiezioni. (3) Il collaboratore va trovato prima di febbraio, chiedendo a Knight-Hill e Brona Martin (modulo MA *Audiovisual Composition*). La differenza con *Aisling* di Martin, dove il suono segue l'immagine a mano, resta: qui sono le regole ricavate dal timbro a decidere posizione e tolleranza rispetto all'immagine.
- **Le regole non devono illustrare.** Se la mappatura diventa semantica (albero morto → suono lontano) l'argomento sulle regole come atto compositivo collassa in sound design narrativo. La mappatura resta **timbrica**: deriva dalle proprietà del suono, non da ciò che l'immagine mostra.
- **Durata**: 3 mesi (dagli appunti Obsidian), non le 6–10 settimane del piano di giugno. Con Zurigo fino a marzo fanno 9 mesi fuori nell'ultimo anno, mentre si scrive la tesi.
- **Il canvas Obsidian `Schema RICERCA` va aggiornato**: il ramo *timbre → space* non contiene ancora l'immagine.

---

## Micro e macro: modi semiotici spaziali (sessione del 27 set 2026)

**Due livelli.** *Micro*: regole sui singoli oggetti guidate dai descrittori del suono (semi-generativo, è la prima domanda: la morfologia genera i metadati). *Macro*: modi che danno alla scena una funzione semiotica e riconfigurano le regole micro (guadagni, smoothing, regole relazionali attive, larghezza di scena).

**Due famiglie di modi macro.**
- *Morfologici* (dalla musica): le UST di Delalande/MIM (*en flottement*, *élan*, *chute*, *par vagues*, *trajectoire inexorable*). Si lavorano a Zurigo, arrivano a Londra già provati.
- *Contestuali* (dall'immagine e dal dialogo): fuori campo per certe inquadrature, gesti stazionari su scene statiche, centro libero durante il dialogo. Sono il contributo di Greenwich, cioè la seconda domanda (l'immagine): si presentano dopo la morfologia, non prima.

**Da dove vengono i modi contestuali.** Dall'analisi di estratti di film (render multicanale 5.1/7.1.4, perché i file ADM dei film non sono reperibili) (es. larghezza della musica con e senza dialogo, musica nei surround nelle scene d'azione): le convenzioni misurate diventano modi compositivi. Il modo "dialogo" si rileva in automatico dallo stem dei dialoghi (voice activity); l'inquadratura la marca il compositore.

**Consonanza e contrasto.** Il compositore può scegliere un modo contrario all'immagine (Chion, musica anempatica): è il contrappunto spaziale già annotato in §§3–4, ora con un meccanismo. Senza questa scelta i modi diventano cliché.

**Per la lezione a Londra:** il ponte da Zurigo è "stesso motore micro, due fonti di modi macro"; il brano di Zurigo mostra i modi morfologici, il lavoro a Greenwich aggiunge quelli contestuali.
