# Natasha Barrett, *From the Real World to Musical Fiction*: riassunto e note

CRM "Sound in Motion", XNL / Conservatorio Nicolini, Piacenza, 30 ottobre 2026. Riassunto della [trascrizione](trascrizione_Barrett.md) scritto il 31 ottobre. I minuti rimandano alla trascrizione (P1 = `Via San Siro.m4a`, P2 = `Via San Siro 2.m4a`).

**Che cosa copre.** Solo la mattina. P2 finisce verso le 13 ("it's one o'clock") con la lista dei software. Il pomeriggio, con i decoder, i formati e la cupola del Nicolini, non è registrato. Nella registrazione nessuna delle sei domande preparate viene posta: le risposte qui sotto sono ricavate da ciò che Barrett dice per conto suo.

---

## 1. La lezione in breve

### Parte 1: ascolto, suono 3D, tecnologie

- **P1 0:01. La critica d'apertura.** Molti compositori che lavorano con lo spazio "hanno un suono puntiforme e lo muovono", con figure e cerchi, e il software li spinge a lavorare così. Davanti a un'interfaccia visiva non si compone lo spazio: bisogna ascoltare, andare ai concerti, capire perché il risultato suona così.
- **P1 1:00. La diffusione acusmatica come scuola.** La diffusione stereo sull'acusmonium (BEAST, Gmebaphone di Bourges, acusmonium del GRM) usa trucchi di percezione: acustica della sala, vicinanza, colore degli altoparlanti, riflessioni sulle pareti. Oggi il problema è portare quelle qualità sugli impianti regolari (2D, 3D, Atmos).
- **P1 5:19. *Racing Unseen* (metà anni '90).** Barrett analizzava i suoi pezzi a mano, cronometro alla mano: quali materiali stanno in primo piano, in mezzo e sullo sfondo. Lo chiama *aural focus*: il livello d'attenzione, cioè ciò che l'ascolto mette in primo piano. È legato allo spazio e al timbro ma non coincide con nessuno dei due. Analisi e composizione si alternavano in un ciclo, e la stessa analisi guidava poi la diffusione: lo sfondo andava sullo sfondo della sala.
- **P1 8:41. Dal reale all'astratto.** Lavorare da registrazioni va dal mondo reale verso l'astratto. Conviene estendere gli estremi, perché più sono lontani più scelte restano al compositore.
- **P1 9:36. Emmerson, *The Language of Electroacoustic Music*.** Discorso (il linguaggio dei suoni) e sintassi (l'organizzazione dei materiali): "ancora rilevante". In aula dice 1989; il libro è del 1986.
- **P1 10:25. Che cos'è il suono 3D.** È un continuo da molto direzionale a immersivo, e la direzione informa sulla sorgente. Se riconosci dei passi, li collochi; se non riconosci la sorgente, la sua posizione "è più difficile da stabilire, su cui accordarsi". Chi ascolta fa parte del campo e lo cambia (occlusione, assorbimento). Nel mondo reale vale la parallasse; sugli altoparlanti la mantengono solo il singolo altoparlante (che però diventa la sorgente) e la WFS.
- **P1 18:41. Il nemico è l'effetto di precedenza.** Si combatte con più altoparlanti e con il decoder giusto, che allargano la zona d'ascolto.
- **P1 19:32. WFS.** Serve un impianto denso: all'IRCAM ne hanno costruito uno per MPAC di 160 altoparlanti in 5 m. All'Espace de Projection gli array sulle pareti hanno 64 altoparlanti in circa 10 m e le sorgenti focalizzate sono meno nitide. Software: Spat5, WFS Collider, uno in Python della TU Berlin. Cita la sala di Angelo Farina a Parma.
- **P1 26:14. Canali, oggetti, scene.** Il formato a canali non viaggia: se componi per 8 e trovi 6 o 10 altoparlanti, sei bloccata. Ambisonics separa codifica e decodifica: si compone al settimo ordine (64 canali) e si ascolta a un ordine più basso. Reaper è l'unica DAW con bus da 128 canali. Decodificare una scena 3D su un impianto 2D chiede decoder appositi, non basta ignorare l'elevazione.
- **P1 36:31. Microfoni.** Soundfield SPS200 (ottimo, fuori produzione); Røde NT-SF1 più rumoroso, Sennheiser Ambeo a metà; Zoom H3-VR rumoroso ma da zaino; Eigenmike EM64 (sesto ordine, Dante, circa 20.000 €, poco portatile). Poi un microfono a piastra di quinto ordine con 84 capsule MEMS, USB, circa 2.000 €, "incredibilmente silenzioso", ideale all'aperto (nome da verificare: Whisper scrive "SPC mic"). Zylia: rumoroso, con artefatti dalla riduzione del rumore, "non ci spendo i miei soldi".
- **P1 50:37. Il problema del punto.** Più alto è l'ordine ambisonico, più il punto si sente come punto: il primo ordine sfoca da sé, l'alto ordine dà controllo ma espone il punto. "Non si fa il suono di un camion mettendo un punto nello spazio" (P1 48:29).

### Parte 2: dal campo registrato ai dati

- **P2 0:00. Oggetti e scena insieme.** SPS200 per la scena più quattro microfoni spot in posizioni note (DPA 4060 su una grata d'acqua, due KM in un albero, un DPA all'ingresso). Gli spot si risintetizzano come oggetti nelle loro posizioni: con la scena sotto danno un'"iper-realtà", e si possono trasformare. Le registrazioni ambisoniche invece si trasformano male: si possono ruotare o trasporre come un nastro (giù = sala più grande, su = più piccola), ma ogni trasformazione spettrale rompe la correlazione fra i canali e "si perde l'immagine".
- **P2 8:31. Strumenti di ascolto.** Harpex, l'unico software a pagamento della sua lista, visualizza il campo e decodifica. Per i master stereo usa UHJ, che riporta davanti ciò che sta dietro, invece di un normale decoder stereo. Attenzione a FuMa contro AmbiX.
- **P2 17:02. *Touch*: due tipi di codifica.** L'encoder IEM mette il suono sulla superficie della sfera: "è solo un panner". Spat5 aggiunge indizi percettivi: assorbimento dell'aria, attenuazione con la distanza, Doppler, riverbero calcolato sulla distanza. Soprattutto **alza il canale W quando il suono si avvicina**, così vicino avvolge e lontano è direzionale. In Spat l'ascoltatore si può spostare: "metti un mondo di suoni laggiù e ci porti dentro la testa".
- **P2 24:07. La catena di lavoro.** Reaper → ToscA (OSC, 32 parametri per istanza, circa 10 sorgenti in XYZ) → Spat5 in Max, con l'audio via BlackHole (in studio, mai in concerto). Le automazioni si registrano da Spat in Reaper e si rifiniscono lì. Lavora **sempre in cartesiano**, mai in polare, perché deve muovere l'ascoltatore fra le sorgenti. Per tenere le automazioni attaccate al materiale usa un item audio fittizio a volume zero. OSCA fa le stesse cose di ToscA con più metadati, ma richiede un file di configurazione. Quando un passaggio funziona lo rende come scena codificata e lo rimescola con il resto.
- **P2 44:14. Le nuvole.** Costruisce immagini complesse con molte sorgenti mono, ciascuna con una direzione propria: se una sorgente guarda altrove perde gli acuti. Le sorgenti di una nuvola "hanno una certa somiglianza ma anche differenze, perché se sono troppo uguali la nuvola collassa in un mono". Spostando l'ascoltatore si rivelano caratteri diversi della nuvola.
- **P2 45:42. Dal gesto al suono.** Smalley, *remote surrogacy*: un suono astratto richiama qualcosa per come si muove e cambia spettro. Sonifica dati di motion capture (Qualisys, Università di Oslo) con un mapping parametrico granulare. Lo scaling del mapping fa emergere i tratti, e interagire in tempo reale con lo scaling, con fader MIDI, "può essere davvero parte della composizione". La patch originale non funziona più e non la può ricostruire.
- **P2 56:33. Qualsiasi dato.** Colore di un video, volume, centroide: "ora puoi pensare alla composizione e non alla programmazione".
- **P2 57:31. *Involuntary Expression* (2017).** I dati vengono dal campionato di "stare fermi" di Oslo: 100 persone che cercano di non muoversi. Il circa 80 % dei materiali del pezzo nasce così; il dato rappresenta il gesto della sorgente, non il suo suono.
- **P2 62:57. Beamforming.** Una registrazione di sesto ordine (strada di Parigi, bambini) viene scomposta in **156 fasci** su una griglia a t-design (spat5.grids): le armoniche sono 49, e ne vuole almeno il doppio. Ogni 5 ms calcola l'RMS di ogni fascio e prende la direzione più forte. Ogni nuovo valore diventa un grano in una delle circa 50 sorgenti, in rotazione, quindi si vede la traccia del passato. **La distanza la decide lei: forte = vicino**, perché il beamforming dà solo la direzione. Soglie sul rumore di fondo, un delay a 60 canali per ridare il senso del campo, poi l'ascoltatore che esplora. Ha provato il centroide e altri descrittori FluCoMa sui fasci, ma la CPU costringe a ridurre i fasci e la sincronizzazione dei dati dà problemi.
- **P2 91:41. Lo spazio come strumento.** Anche all'aperto c'è un riverbero, un'impronta acustica. Ha registrato risposte all'impulso 3D con l'Eigenmike (fortezza di Oslo, un cortile a Venezia, il quartiere Barcode con scansioni LiDAR). In un'installazione all'aperto ha fatto passare la musica nella risposta del luogo e l'ha rimessa nel luogo: "ho reso la sua acustica più forte".
- **P2 95:00. *The Swifts of Pesaro* (2024).** Nella Sonosphera di David Monacchi, cortile del museo, non aveva l'attrezzatura per le risposte all'impulso: solo l'SPS200 e qualche battito di mani. Ha analizzato il centroide per trovare le risonanze del cortile e le ha esaltate con feedback a quelle frequenze; i suoni che arrivano "fanno esplodere la risonanza". Nel pezzo cinque convoluzioni, con cinque frequenze di risonanza del luogo, si accendono e si spengono. Per convolvere ambisonico con ambisonico decodifica sorgente e risposta sullo stesso impianto virtuale, convolve altoparlante per altoparlante e ricodifica (convolutore MCFX); la matrice di Farina le dà un risultato "fangoso". Spegne l'ingresso del convolutore, non il convolutore, così la coda resta.
- **P2 106:00. Lista dei software ambisonici gratuiti**, da condividere sul Discord del gruppo.

---

## 2. Le cose più importanti per te

### Per il paper ICST "uno o molti"

1. **Le nuvole che collassano (P2 44:14).** È la cosa più vicina alla tua soglia che Barrett dica in aula. Nella pratica controlla la fusione con la somiglianza, non con lo spazio: sorgenti diverse quanto basta, più una direttività propria. Conferma il tuo §2.2 (somiglianza e separazione insieme) e la sua osservazione del 2002, ma resta un controllo a orecchio. **La soglia continua a non essere scritta come parametro.** Si cita come pratica dichiarata.
2. **L'ordine ambisonico sposta il punto (P1 50:37).** Il primo ordine sfoca, l'alto ordine espone il punto. Per le tre sale significa che **il grado di apertura dipende anche dall'ordine e dal decoder**, non solo dalla geometria della sala. Va fra le variabili da fissare o da dichiarare in §4.6 e §4.8.
3. **Il canale W come apertura (P2 21:54).** Spat apre il suono quando si avvicina: "uno" lontano, campo vicino. È un meccanismo di apertura legato alla distanza, già pronto. Per te l'apertura è scritta e indipendente dalla distanza: differenza da dire.
4. **La critica d'apertura (P1 0:01, 48:29).** Il punto che si muove, il software che lo impone, il camion che non è un punto: sono la tua motivazione dette da lei. Vanno in §1 o §2.5, accanto a Carpentier et al. 2016 e Catena e Frisk 2024.
5. **Il beamforming come precedente suono → spazio (P2 62:57).** Fa nascere la scena dal suono, ma la direzione viene dal campo registrato, e la regola che aggiunge (forte = vicino) riguarda un suono alla volta. **Il tuo differenziatore regge:** nessuna regola fra suoni, nessuna soglia di fusione. Va in §2.1, accanto a Einbond e Schwarz.
6. **La catena è la tua (P2 24:07).** Reaper + OSC + Spat, cartesiano, automazioni registrate a ritroso: lei ci arriva con ToscA e BlackHole, tu con Python e ADM-OSC. Conferma la scelta dei due strati: gli indizi percettivi di Spat (W, assorbimento, direttività, ascoltatore mobile) sono proprio lo strato esteso, non portabile. La sua portabilità passa dalla scena ambisonica e dal decoder, non dai metadati degli oggetti.

### Per la tesi

7. **L'*aural focus* come metodo d'analisi (P1 5:19).** Primo piano, mezzo e sfondo segnati sul tempo, poi usati per comporre e diffondere: è un precedente diretto per l'analisi degli estratti di film (le relazioni R1–R4), e un esempio di ciclo analisi → composizione da citare nel capitolo sul metodo. Da leggere: Emmerson 1986.
8. **Lo scaling come composizione (P2 52:51).** "Interagire in tempo reale con lo scaling può essere parte della composizione": sostiene il livello 3 (esecuzione) del modello CRE, oltre al livello 1 (il disegno della regola). La patch persa è anche un argomento per scrivere regole documentate e portabili.
9. **L'obiezione intrinseco/estrinseco resta (P1 10:25).** Barrett ripete che la posizione si stabilisce meglio quando la sorgente si riconosce, e che i suoni astratti sono più difficili da collocare in modo condiviso. È la sua tesi del 2002, ancora viva. Non l'hai potuta discutere con lei, quindi la risposta va preparata per scritto: il codice istituito dal brano (§4.1) e la verifica d'ascolto della leggibilità.
10. **La portabilità (P1 26:14).** Barrett la affida al decoder: più altoparlanti e decoder giusto allargano la zona d'ascolto. Coerente con *Hidden Values*, dove il ricalcolo per sala era stato abbandonato. La tua calibrazione layout-aware fa un'altra cosa: adatta le regole, non solo il rendering. Il contrasto è utile per argomentare.

### Per Greenwich e Salento

11. ***The Swifts of Pesaro* è un precedente diretto dell'asse dello spazio verso il suono.** Le risonanze del luogo si estraggono (centroide), si esaltano (feedback) e si imprimono nel suono (convoluzione), con mezzi poveri. È la tua domanda di Greenwich già praticata. Quello che manca da lei è l'immagine: Barrett la toglie, tu la vuoi come vincolo. Va nella nota sulla prior art.
12. **Salento: risposta alla domanda 6.** Scena più spot in posizioni note, e beamforming per estrarre sorgenti in movimento. Le trasformazioni spettrali vanno fatte sugli spot, non sulla scena. Per registrare all'aperto: il microfono a piastra di quinto ordine (silenzioso, USB, circa 2.000 €), non lo Zylia; lo Zoom H3-VR per i posti rischiosi. Le risposte all'impulso del luogo si possono ricavare anche dai battiti di mani, e la convoluzione ambisonica si fa altoparlante per altoparlante.

---

## 3. Le domande preparate

| # | Domanda | Nella registrazione |
|---|---|---|
| 1 | Uno o molti come parametro | Non posta. Le nuvole (P2 44:14): la fusione si evita a orecchio con la differenza fra sorgenti, non si compone |
| 2 | Intrinseco contro estrinseco | Non posta. P1 10:25 conferma la posizione del 2002 |
| 3 | Le sale | Non posta. Portabilità affidata a scena ambisonica e decoder (P1 26:14, 18:41) |
| 4 | L'immagine | Non posta. Nessun accenno |
| 5 | Le regole: mapping o ritocco | Risposta indiretta: lo scaling in tempo reale "può essere parte della composizione" (P2 52:51–55:03) |
| 6 | Lo spazio registrato | Risposta piena: oggetti + scena, beamforming, scena difficile da trasformare (P2 0:00–3:55, 63:05) |

Se le hai fatte nel pomeriggio, aggiungi le risposte qui.

---

## 4. Da fare

- [ ] Appunti del pomeriggio (decoder, formati, eventuali risposte), se li hai.
- [ ] Mail a Barrett per confermare le due o tre frasi da citare: le nuvole che collassano, lo scaling come composizione, il ricalcolo per sala. Così diventano comunicazione personale verificata.
- [ ] Verificare il nome del microfono a piastra di quinto ordine.
- [ ] Recuperare la lista dei software dal Discord.
- [ ] Emmerson 1986: capitolo "The relation of language to materials".

**Citazione:** Barrett, N. (2026). *Sound in Motion: From the Real World to Musical Fiction* [masterclass]. CRM / Conservatorio "G. Nicolini", Piacenza, 30 ottobre. Lezione non pubblicata, registrazione dell'autore.
