# Piano di ricerca dei due periodi all'estero (ott 2026 – giu 2027)

*Aperto 2026-08-03. Segue e aggiorna `quadro_TSF_visiting_tesi.md`, che resta valido nell'impianto ma assumeva la ripartizione opposta. Il piano operativo dei soggiorni sta in `09_internship/piano_mobilita_2026-2027.md`.*

---

## 0. Il fatto nuovo, e perché cambia il piano

Il 3 agosto la ripartizione si è **invertita**: Zurigo scende a tre mesi (ott–dic 2026) e Greenwich sale a sei (gen–giu 2027). Il quadro del 27 luglio era scritto sull'ipotesi contraria, sei mesi a Zurigo e tre a Londra.

Non è un dettaglio di calendario. Sposta il peso della tesi.

**Zurigo diventa una commessa, non un'esplorazione.** Tre mesi bastano a costruire uno strumento e una prova, non a cercare cosa costruire. Lo scopo va deciso prima di partire, ed è questo piano.

**Greenwich diventa il soggiorno principale.** Sei mesi con studi, stagione concertistica e pubblico sono abbastanza per fare l'opera, eseguirla, e scrivere il capitolo che la contiene. Il baricentro artistico della tesi sta lì.

**La dipendenza si irrigidisce.** Il front-end audio costruito a Zurigo è ciò su cui gira tutto il lavoro di Londra. Se a dicembre non funziona, a gennaio non parte niente. Da qui la regola che governa il periodo svizzero: a Zurigo si consegna uno strumento funzionante, non una ricerca aperta.

---

## 1. Il criterio: che cosa deve restare di un soggiorno

Un periodo all'estero produce tre cose, e vanno prodotte **durante**, non dopo. Al rientro da Londra restano cinque mesi, e sono già occupati dalla scrittura della tesi. Un soggiorno che finisce con una cartella di appunti è un soggiorno perso.

Per ciascuna tappa, quindi:

1. **Un artefatto.** Un'opera realizzata ed eseguita nel luogo, con i sistemi del luogo.
2. **Un paper**, scritto e sottomesso prima di ripartire.
3. **Un capitolo di tesi in bozza**, che è il documento che tiene insieme opera, regole usate e analisi del risultato.

Il terzo punto è quello che di solito si salta. Non va saltato: la Parte III della tesi ha un capitolo per stadio della progressione, quindi ogni soggiorno *è* un capitolo. Scriverlo mentre il materiale è caldo costa una settimana; ricostruirlo a settembre 2027 ne costa quattro.

### La cornice metodologica, e perché conviene dichiararla

Nella letteratura sulla ricerca artistica la distinzione corrente è quella di [Linda Candy](https://www.creativityandcognition.com/wp-content/uploads/2011/04/PBR-Guide-1.1-2006.pdf): la ricerca è **practice-based** se l'artefatto creativo è la base del contributo alla conoscenza, ed è **practice-led** se produce anzitutto nuova comprensione della pratica. Il criterio che rende un artefatto ricerca e non solo lavoro è che il sapere prodotto sia **condivisibile e contestabile**.

Questa è la tua posizione più forte, e vale la pena metterla in apertura del piano e dirla a entrambi gli istituti. Una spazializzazione fatta a orecchio non lascia traccia leggibile: la decisione resta nel routing del segnale. Una **regola esplicita che genera metadati** è pubblicabile, ispezionabile, riproducibile da altri e falsificabile. Il tuo metodo non è artistico *malgrado* sia formalizzato: è formalizzato, quindi soddisfa il criterio di condivisibilità che la ricerca artistica fatica a soddisfare.

Ne segue che la tesi è practice-based sul portfolio (le opere sono il contributo) e practice-led sul rule engine (produce comprensione sul comporre lo spazio). Le due cose convivono, e la seconda è ciò che rende difendibile la prima.

---

## 2. Zurigo, ICST — ott/dic 2026, tredici settimane

### La domanda

> Quali descrittori del segnale audio possono sostituire la partitura come ingresso del rule layer, e la geometria che ne risulta sopravvive al cambio di renderer?

Due parti. La prima estende il sistema. La seconda lo mette alla prova, e la prova si può fare solo lì.

### Perché queste due, e non altre

La prima è obbligata: senza front-end audio, Londra non parte.

La seconda sfrutta l'unica cosa che ICST ha e nessun altro ti dà nello stesso posto: **dome Ambisonics e array WFS a 256 canali**, entrambi di proprietà dell'istituto, più il rendering a oggetti. Tre famiglie di rendering nello stesso edificio, con persone che fanno ascolto comparativo per mestiere. È anche la risposta al caveat percettivo che ti porti dietro dall'I3DA: il modello è agnostico rispetto al renderer, la salienza percettiva no. Finora era una limitazione dichiarata in nota. Lì diventa uno studio.

### I pacchetti di lavoro

| | Settimane | Cosa | Risultato |
|---|---|---|---|
| **Z1** | 1–4 | **Front-end audio.** Estrazione dei descrittori (centroide, flatness, flusso, energia, fase d'inviluppo) e segmentazione del flusso in oggetti. Sostituisce il parser MusicXML lasciando invariata l'uscita ADM-OSC. | Modulo funzionante, stesso rule layer, ingresso diverso |
| **Z2** | 3–9 | **Étude elettroacustica** sul dome ICST. Sei-otto minuti, ciclo chiuso: l'analisi sta dentro il loop di studio e lo stesso strato di regole genera spazio e materiale. | L'opera, e insieme il banco di prova di Z1 |
| **Z3** | 8–12 | **Portabilità.** Lo stesso rule set reso su renderer a oggetti, dome HOA e WFS 256. Sessioni di ascolto comparativo con persone dell'istituto. | I dati del paper principale |
| **Z4** | 11–13 | **Scrittura.** Paper sottomesso, capitolo in bozza. | Il materiale che parte con te |

Z1 e Z2 si sovrappongono di proposito: l'étude serve a scoprire che cosa manca al front-end mentre lo costruisci. Z3 richiede che i primi due siano chiusi, ed è la ragione per cui non può slittare.

### Il problema tecnico che vale un paper da solo

**Che cos'è un oggetto quando non c'è un rigo.** Nella partitura la segmentazione è data: una voce, una nota, un attacco. Nel segnale va decisa, e deciderla è una scelta compositiva, non un preprocessing. Questo è il punto in cui il tuo modello a tre livelli si estende con naturalezza: la segmentazione appartiene a L1, il livello del progetto delle regole, non a L3. Detto a ICST, è esattamente il genere di problema che li interessa.

### Che cosa esce

- **Z-paper 1 (principale):** *un rule set, tre renderer*. Portabilità dei metadati spaziali generati da regole fra oggetti, HOA e WFS. Sede naturale: I3DA 2027, AES, DAFx.
- **Z-paper 2 (secondario, con co-autore ICST):** dalla partitura al segnale, con la segmentazione come atto compositivo. Sede naturale: **TENOR 2027**, che è casa loro e dove vive SSMN.
- **L'étude**, eseguita al Labor prima di ripartire.
- **Capitolo di tesi**: stadio due della progressione (timbro come ingresso accanto alla partitura).

La co-autorship su Z-paper 2 è una richiesta da fare presto e a voce. Per un istituto che teme di doverti seguire, un paper con il proprio nome sopra è la cosa che trasforma l'ospite in collega.

---

## 3. Greenwich, Centre for Sound and Image — gen/giu 2027, ventisei settimane

### La domanda

> Quali caratteristiche morfologiche del suono generano una forma spaziale, e con quali regole un descrittore diventa un comportamento spaziale?

Poi la seconda, che si apre solo se la prima sta in piedi: *lo stesso strato di regole può generare spazio e immagine dalla stessa sorgente?*

### Il nucleo, in una frase

L'armonia ha già una geometria: le classi di altezza fanno un cerchio, il registro una retta. In I3DA la mappatura conserva una struttura che esisteva. **Il timbro non ha geometria. Non esiste un circolo delle quinte del timbro, quindi la geometria va costruita, e costruirla è l'atto compositivo.** Questa è la frase che regge sei mesi di lavoro e il capitolo che ne esce.

### I pacchetti di lavoro

| | Mesi | Cosa | Risultato |
|---|---|---|---|
| **G1** | gennaio | **Materiale e segmentazione.** Corpus dal Salento: risposte all'impulso degli uliveti, risuonatori di legno, spot mono di campo. Prima mappa descrittore → comportamento. | Il materiale, e le famiglie di comportamento (convergenza, apertura, allontanamento, stasi) |
| **G2** | feb–mar | **Regole timbriche.** Costruzione della geometria: quali descrittori portano senso spaziale, con la fase d'inviluppo come candidata più forte perché è uno stato e non un valore. Strato di soglie per riconciliare le scale temporali. | Il rule set timbrico, in Spatial Audio Studio |
| **G3** | mar–apr | **L'immagine.** Un solo livello di regole che emette metadati spaziali e parametri visivi dalla stessa sorgente. Collaborazione con un filmmaker del centro, Virtual Production o Digital Immersive Theatre. | Il prototipo audiovisivo |
| **G4** | maggio | **Realizzazione e prove**, Loudspeaker Orchestra. | L'opera montata |
| **G5** | giugno | **Esecuzione pubblica e scrittura.** | Opera eseguita, paper sottomesso, capitolo in bozza |

### Che cosa esce

- **G-paper 1 (principale):** la forma spaziale dalla morfologia del suono. Sede: *Organised Sound* (rivista, quindi conta di più) o EMS.
- **G-paper 2:** lo spazio audiovisivo unificato, con il contrappunto spaziale come parametro. Sede: **SOUND/IMAGE 2027**, novembre, chiamata in primavera. Presentare a casa loro è anche il modo di chiudere il soggiorno bene.
- **L'opera** *Born of Fire*, eseguita nella stagione del centro.
- **Capitolo di tesi**: stadio tre, la TSF senza notazione, nel dominio audiovisivo.

### Margetson, IKO e l'attrito da cui nasce il capitolo migliore

Fatto scoperto il 3 agosto. Emma Margetson è in residenza di ricerca artistica all'**IRCAM** dall'inizio del 2026, col team Espaces acoustiques et cognitifs, su un progetto intitolato *Spatial Materiality: From Centripetal to Centrifuge* ([IRCAM Magazine](https://www.ircam.fr/en/magazine/emma-margetson-spatial-materiality-from-centripetal-to-centrifuge)). Lavora su **IKO**, l'altoparlante icosaedrico a venti facce dell'IEM di Graz, che Greenwich possiede.

La sua tesi: i sistemi tradizionali, stereo e Ambisonics, sono **centripeti**, puntano a uno sweet spot e perseguono una neutralità astratta che cancella la stanza. IKO è **centrifugo**, irradia dal centro come uno strumento e ingloba l'architettura invece di neutralizzarla. Il metodo passa da Eigenmike a 64 capsule, risposte all'impulso, modellazione dei pattern di irradiazione degli strumenti acustici e prove con pannelli riflettenti. La conclusione è che la proiezione del suono entra nel processo di scrittura.

**L'attrito, che va nominato e non evitato.** La tua pipeline produce metadati indipendenti dal renderer, cioè esattamente la neutralità astratta che lei critica, e lo studio di portabilità Z3 ne è la versione forte. Il suo lavoro afferma il contrario: sistema e stanza sono materiale compositivo, non un canale trasparente.

Non è un ostacolo, è il capitolo di discussione della tesi già scritto per metà. La cosa ha peraltro già un nome nel tuo lavoro: è il caveat percettivo dell'I3DA, il modello agnostico contro la salienza che dipende dal layout. Con Z3 lo misuri su tre renderer; con lei lo discuti da una posizione teorica opposta e informata. Le due cose insieme fanno la Parte IV.

**Tre conseguenze operative.**

1. **IKO entra nel piano di Greenwich**, e adesso non c'è. Su IKO la direzionalità è una proprietà del suono invece che una coordinata assegnata, quindi il problema dichiarato del timbro senza geometria lì si scioglie: la geometria è il pattern di irradiazione. È anche il sistema su cui Margetson è oggi fra le persone più attrezzate, il che rende naturale chiederle il mentoring.
2. **Le riprese in Salento si fanno con Eigenmike e risposte all'impulso**, come lavora lei. Il cerchio che avevi già formulato (lo spazio fisico entra nel suono con le IR degli uliveti, e la morfologia di quel suono genera lo spazio del pezzo) è la stessa mossa della *spatial materiality*, e registrarlo nel suo formato rende il materiale compatibile con IKO.
3. **La si nomina nella prima mail utile.** Sapere che è all'IRCAM e su cosa lavora, e collegarlo al proprio Salento, vale più di qualsiasi dichiarazione d'interesse generica.

### Brona Martin, e la posizione che occupi in quel centro

Scoperta il 3 agosto. **Dr Brona Martin**, Lecturer in Music and Sound a Greenwich e **Knowledge Exchange Lead** del Centre for Sound and Image. Dottorato al NOVARS di Manchester con David Berezan, formazione BEAST/Birmingham, elettroacustica ed ecologia acustica. Insegna nel MA il modulo **"Audiovisual Composition for Film, Games and Media"**, cioè l'intersezione esatta della tesi, che nessun altro nel centro copre così frontalmente.

Il centro, per intero ([iko-sound.co.uk/team](https://iko-sound.co.uk/team/)): Knight-Hill guida, Margetson acusmatica e IKO, **Angela McArthur** audiovisivo ed estetica spaziale, **Amit D. Patel** suono sperimentale, **Ian Thompson** binaurale, Martin elettroacustica. Sei persone, workshop e residenze dichiarati come programmi attivi senza procedura pubblica. L'interlocutore non è Knight-Hill da solo.

**Il paper di riferimento:** Martin, B. (2023), *3D Spatialisation Technologies and aesthetic practice within electroacoustic composition: A journey through Listening, Composition and Performance*, Musica/Tecnologia 17, pp. 69-94, DOI 10.36253/music_tec-15197. Esempi sonori su Zenodo, DOI 10.5281/zenodo.10252743. È un percorso in prima persona attraverso i formati: 8.0 a canali, oggetti (SpatGRIS, L-ISA), ambisonica (IEM, ALLRAD), IKO, formati ibridi, diffusione dal vivo.

**Il buco, che è la tua posizione.** La domanda dichiarata del paper è *"how do these technologies affect the way we compose and listen?"* e la risposta è la documentazione del proprio flusso di lavoro. In venticinque pagine sulla composizione dello spazio **non compare una sola regola**: ogni decisione è manuale e caso per caso, e il metodo per prenderla è l'ascolto ripetuto. Non è una critica, è lo standard del campo.

È la stessa lacuna già vista in Margetson, che estrae parametri spaziali e poi *spera di sviluppare approcci compositivi*. Due persone su sei, indipendentemente, si fermano dove comincia il tuo strato di regole. Da qui la frase con cui ti presenti al centro: loro pongono la domanda su come questi strumenti cambino il comporre, tu porti una risposta formalizzata, condivisibile e contestabile.

**Come ti distingui da lei.** *Aisling* (2021-22) è già un pezzo audiovisivo su IKO con proiezione, eseguito a St Alfege's Church. Il precedente esiste, ma lo dice lei: *"the composition was a direct response to the visuals"*, il suono segue l'immagine. La tua proposta è l'opposto, in una riga: un solo strato di regole che genera spazio e immagine dalla stessa sorgente, invece di far rispondere l'uno all'altra.

#### Il vincolo tecnico che il piano deve assorbire

Martin riferisce che su IKO **il materiale a banda larga non funziona**: le registrazioni di campo del mare "sembravano sedersi sull'altoparlante", mentre i suoni sintetici a banda stretta creavano distanza, e ha dovuto abbandonare il purismo del solo field recording. Cita gli studi di Zotter e Frank: la distanza percepita dipende dal **tempo di attacco**, i transitori sono tirati vicino dall'effetto di precedenza, i suoni stazionari con attacco lungo arrivano fino al muro.

*Conseguenza negativa:* il materiale del Salento, registrazioni in un uliveto, è largamente a banda larga e su IKO rischia di restare incollato alla sorgente. Va previsto materiale sintetico o filtrato accanto a quello di campo.

*Conseguenza positiva, e vale più della prima:* **la fase d'inviluppo, già indicata come il descrittore più promettente perché è uno stato e non un valore, è esattamente il parametro per cui esistono dati percettivi pubblicati su IKO.** Attacco breve va vicino, stazionario va lontano. La prima regola timbro→spazio da scrivere a Greenwich ha quindi una base sperimentale citabile. È il caso raro in cui la geometria decisa poggia su una misura, e si aggancia alla trappola sui transitori già nota dalla prior art Kim-Boyle/Normandeau.

#### Bibliografia da prendere da questo paper

- **Normandeau et al. (2018)**, p. 291, ICMC/SpatGRIS: *«La composizione dello spazio deve essere concomitante alla composizione del tempo. Lo spazio non è un aroma aggiunto, un colore spruzzato alla fine.»* La tesi, detta dal team di SpatGRIS.
- **Barreiro (2010)**, *Organised Sound* 15(3): la **spectral diffusion**, spettro affettato in bande distribuite sui canali. Terzo precedente per spettro→spazio accanto a Kim-Boyle e Normandeau.
- **Tremblay**, *Bucolic and Broken*: tre paradigmi in conflitto (HOA 3° ordine, cinema 7.1, orchestra acusmatica) in 28 canali, decodificati da 12 a oltre 100 altoparlanti, dichiaratamente per la portabilità. È la versione artigianale dello studio Z3, e citarlo sposta quello studio dall'ingegneria alla tradizione compositiva.
- **Barrett (2007)**, p. 245: i campi sonori 3D producono *"spatial clarification doing away with the ambiguous phantom imaging"*. Contro-posizione autorevole al caveat percettivo.
- **Barrett (2016)**, CMJ 40(4): i P-HDLA, array permanenti ad alta densità.
- **Zotter e Frank (2019)**, Springer: i dati percettivi su IKO, distanza e transitori.
- **Sharma, Zotter, Frank**, *OSIL*: pubblicato come **esposizione su Research Catalogue**, cioè il formato JAR, sullo stesso strumento. Precedente diretto per l'ipotesi di esposizione.
- **Smalley (1991, 2007)**, **Harrison (1999)**, **Carpentier et al. (2016)**.

*Nota sulle sedi:* Martin pubblica su **Organised Sound** (2018), il che conferma la scelta per il G-paper 1. **Musica/Tecnologia** (Firenze University Press, open access, italiana) è una sede in più a bassa frizione per un paper su tecnologia e pratica.

### La cue cinematografica entra qui (deciso 2026-08-03)

La quarta tappa della progressione, il cinema, resta dentro la tesi come **cue breve**: tre-cinque minuti su materiale visivo già esistente, non un progetto originale. Con sei mesi a Londra ci sta, e chiude la promessa che la tesi fa fin dal titolo, dove il cinema è il contesto primario.

Va tenuta piccola con disciplina, perché è la voce che può gonfiarsi e mangiare l'opera principale. Tre vincoli: **materiale visivo di repertorio o di terzi**, mai girato da te; **durata sotto i cinque minuti**; e collocazione in **G3–G4**, cioè accanto al lavoro sull'immagine, riusando lo stesso rule layer invece di aprirne un altro. Se a maggio l'opera principale è in ritardo, la cue è la prima cosa che si taglia, e diventa lavoro futuro senza danni.

Il guadagno è che la cue è il caso in cui tornano tutti gli ingressi insieme, partitura, elettronica e timbro, quindi è anche il soggetto naturale del paper per SOUND/IMAGE 2027.

### Un canale in più, se il tempo tiene

[JAR, Journal for Artistic Research](https://www.jar-online.net/en/submissions) pubblica **esposizioni**, non articoli: testo, audio, video e immagine sulla stessa tela, con peer review a singolo cieco e circa sei mesi fra invio e pubblicazione. È il formato in cui l'opera *è* la pubblicazione, ed è fatto apposta per una tesi come la tua, dove il contributo non si legge senza sentire il risultato. Il materiale è lo stesso del capitolo, quindi il costo marginale è basso. Da valutare a maggio, non prima.

---

## 4. Quanti paper, davvero

Quattro paper in nove mesi, mentre componi due opere e prepari una tesi, non è realistico. Il conto onesto:

- **Due paper principali** (Z1, G1), scritti dentro il soggiorno che li produce. Questi sono impegni.
- **Due secondari** (Z2 a TENOR con co-autore, G2 a SOUND/IMAGE), che costano poco perché riusano materiale già scritto e vanno in sedi che ti stanno già intorno. Questi sono opportunità: si fanno se il principale è chiuso.
- **Una esposizione JAR**, che ricicla il capitolo. Opzionale.

Il criterio per decidere in corsa: **il capitolo di tesi viene prima del paper secondario.** Un paper in più è una riga nel CV, un capitolo mancante è un mese di ritardo sulla tesi.

---

## 5. Due cose che questo piano non copre, e vanno decise

### Il ramo analitico corre dentro i soggiorni (deciso 2026-08-03)

Nel canvas di Obsidian la ricerca ha due rami: quello compositivo (regole, metadati, opere) e quello **analitico quantitativo** (parsing dei metadati ADM di mix esistenti, statistica descrittiva, clustering, forme delle traiettorie, con l'archivio della Cineteca di Bologna). Il secondo è la Parte II della tesi.

Lorenzo ha deciso di portarselo dentro i due soggiorni invece di anticiparlo all'estate o di rinviarlo a lavoro futuro. È la forma più fragile, perché la produzione vince sempre sull'analisi quando competono per la stessa giornata. Tre accorgimenti la rendono sostenibile, e vanno applicati tutti e tre.

**Primo: l'analisi entra come strumento di misura, non come progetto parallelo.** Lo studio di portabilità Z3 produce traiettorie su tre renderer, e per confrontarle servono esattamente statistica descrittiva, clustering e forme delle traiettorie. La pipeline analitica quindi si costruisce e si valida a Zurigo **perché serve al paper principale**, non in aggiunta. Quando poi la si punta su un corpus di film, è già collaudata.

**Secondo: il parsing è calcolo, la lettura è attenzione.** Estrarre e processare i metadati di un corpus gira da solo, anche di notte. Quello che costa tempo è interpretare i risultati e scriverli. Solo la seconda parte va messa a calendario; la prima si lancia e si dimentica.

**Terzo: uno slot fisso e difeso, non "quando c'è tempo".** Un giorno a settimana, sempre lo stesso, sia a Zurigo sia a Londra. Senza un giorno con un nome, in sei mesi di produzione questo ramo sparisce e te ne accorgi a luglio.

C'è un vantaggio che l'anticipo all'estate non avrebbe dato: a Greenwich il corpus di colonne sonore è **materiale di conversazione**. Knight-Hill viene dal film sound e Margetson dalla composizione acusmatica, quindi i risultati dell'analisi si possono discutere con loro invece di leggerli da solo. Il ramo analitico smette di essere solitario, ed è la ragione principale per cui la scelta può funzionare.

### Le riprese in Salento cadono dentro il periodo di Zurigo

Il materiale visivo e sonoro del Salento va raccolto **entro Natale 2026**, e da ottobre a dicembre sei a Zurigo. Servono spot mono di campo, senza i quali torni con un bed ambisonico e niente da governare, cioè senza il materiale su cui G1 e G2 lavorano da gennaio.

Va messo a calendario adesso come trasferta dentro il periodo svizzero, probabilmente a ridosso delle feste, con la lista dell'attrezzatura decisa prima di partire per Zurigo.

---

## 6. Che cosa serve dire nella call ICST

Non tutto il piano. Tre cose, in quest'ordine:

1. **Che cosa costruisci lì**: il front-end audio, con la segmentazione come problema compositivo aperto. È il pacchetto Z1, ed è concreto.
2. **Che cosa chiedi al loro impianto**: dome e WFS per lo studio di portabilità. È l'unica richiesta di risorse, è limitata nel tempo e va calendarizzata in anticipo.
3. **Che cosa esce col loro nome**: l'étude eseguita al Labor e un paper a TENOR con un co-autore dell'istituto.

Il resto (l'immagine, il Salento, Londra nel dettaglio) sta fuori. A Zurigo Londra si nomina solo come sequenza: lo strumento si costruisce lì e va in scena a Londra.
