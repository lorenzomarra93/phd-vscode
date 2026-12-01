# Arco della tesi: analisi → tecniche → metodo compositivo

*Sessione del 27 settembre 2026. Proposta di Lorenzo per chiudere il cerchio con il punto di partenza del dottorato.*

## Il problema di partenza
L'idea iniziale era analizzare film con audio immersivo leggendo i metadati ADM. I file ADM dei film non sono reperibili; le analisi esistenti lavorano sul 5.1 con statistiche generali, sull'audio e senza legame con il film.

## La proposta
1. Analizzare estratti di film in cui lo spazio della musica è usato in modo riconoscibile.
2. Capire se compositori e re-recording mixer hanno tecniche per trattare lo spazio come parametro compositivo.
3. Descrivere e discutere la letteratura esistente.
4. Proporre con il proprio metodo (regole micro + modi macro) un modo nuovo di comporre con lo spazio nella musica per film e nella musica in generale.

## Come renderla fattibile senza ADM
- **Posizioni stimate dal segnale.** Dal render multicanale si stimano direzione (vettore energia rE per banda e nel tempo), larghezza (correlazione fra canali), uso di surround e altezze: una sorta di "pseudo-metadati". Verificare se la validazione oggetti/bed già fatta (r = 0.997) copre questo caso.
- **Isolare la musica.** Nel mix finale musica, dialoghi ed effetti sono sommati. Separazione in tre stem per canale: filone "cocktail fork problem" (Petermann et al., ICASSP 2022, dataset DnR). Da verificare la qualità sul multicanale.
- **Collegare al film.** Annotare per ogni estratto inquadrature, presenza del dialogo, tipo di scena, e leggere i descrittori *condizionati* al contesto (musica con/senza dialogo, in campo/fuori campo). È ciò che mancava alle analisi statistiche sul 5.1.
- **Oltre il 5.1.** Verificare cosa è tecnicamente e legalmente accessibile per i render Atmos consumer (7.1.4); i soundtrack album in Atmos sulle piattaforme musicali sono solo musica, senza film. Chiedere materiali (stem, sessioni) direttamente a compositori e studi: contatti Guildhall e Greenwich.
- **Triangolare.** Misura + interviste a compositori e mixer + crediti: chi decide lo spazio della musica, il compositore o il mixer? (tag `gap-narrative-vs-element`).

## Corpus
Pochi estratti scelti con criteri espliciti (8–12 casi studio), non statistica su grandi numeri.

**Disegno in due fasi (28 set).** Fonte: Blu-ray (7.1 lossless quando c'è, altrimenti 5.1). L'unità di analisi è la scena con il suo cue musicale, non il film.
1. *Esplorazione*: 20–30 scene da 12–15 film, passata veloce (pipeline + tabella di annotazione). Si ferma quando 4–5 scene di fila non aggiungono strategie nuove (saturazione). Prodotto: una tipologia delle strategie spaziali della musica e delle condizioni in cui compaiono. È il background di conoscenze, non una descrizione globale.
2. *Approfondimento*: 4–6 scene per un paper, 8–12 per il capitolo di tesi, una per strategia, con misura, mascheratura di Chion e lettura della scena.

**Criteri di scelta da dichiarare**: formati diversi (Dolby Digital 5.1, 7.1, Atmos) per vedere se l'uso cambia con il formato; casi marcati *e* casi ordinari (score frontale convenzionale) come termine di confronto; copertura delle condizioni della tabella (con/senza dialogo, diegetica/non, scene statiche/di movimento); compositori, mixer, generi e tipi di score diversi; partire dai casi già letti in letteratura (*Gravity* in Idrovo & Pauletto, i film spaziali di Mera, gli esempi di Kerins) per confrontare la misura con una lettura pubblicata; *Arrival* come caso con legame diretto (lo strumento a nastro digitalizzato).

**Limiti del materiale**: il mix dei Blu-ray è spesso ribilanciato per l'ascolto domestico (near-field) e non coincide con quello di sala; dichiararlo. Il 5.1 e il 7.1 non hanno altezze: per la parte immersiva servono alcuni titoli Atmos, decodificati in render 7.1.4 o letti come cluster (truehdd, Cavern; da provare, anche la conversione dei cluster in ADM per la pipeline esistente).

## Letteratura
Gli 8 stub del filone film in `06_bibliography` (beyond_dolby, burson_thesis, carreiro_filmsound, enlarging_diegetic, idrovo_thesis, laine_sami, manolas_pauletto, role_audio_storytelling) sono il materiale della rassegna: vanno compilati per primi.

## Il ponte
Le tecniche trovate nell'analisi diventano i **modi macro contestuali** (fuori campo, gesti stazionari, centro libero nel dialogo); le regole micro dal suono sono il contributo nuovo. Analisi e composizione con lo stesso strumento, puntato in due direzioni.

## Limiti da dichiarare
Le posizioni stimate dal segnale non sono l'intenzione: descrivono il risultato del mix. La separazione introduce errori. Il corpus è piccolo e scelto.

## Analisi qualitativa ("vecchio stile") accanto alla misura (27 set)
Guardare le scene e commentare come lo spazio della musica interagisce con inquadratura, dialogo e narrazione. Strumenti:
- **Chion, *L'audiovisione***: lessico (in campo / fuori campo / off, punto d'ascolto, sincresi, valore aggiunto, musica empatica/anempatica) e **metodo delle mascherature** (guardare la scena senza suono, ascoltare senza immagine, poi insieme).
- **Tabella per scena, allineata al timecode**: inquadratura, dialogo sì/no, posizione e larghezza della musica percepite in ascolto, funzione narrativa, e accanto i descrittori misurati sullo stesso intervallo.
- Metodo misto: la lettura qualitativa dice *cosa significa*, la misura dice *quanto e dove*; i punti in cui divergono sono i più interessanti.

## Analisi del rapporto musica–film oltre la statistica (28 set)

*Domanda di Lorenzo: con i film digitali della Cineteca di Bologna (DVD 5.1, Blu-ray 7.1), che analisi fare oltre la statistica sui file spaziali? Che letteratura e che strumenti esistono?*

### Il materiale
- DVD = 5.1 Dolby Digital o DTS, compresso (AC-3 a 448–640 kbps). Il 7.1 viene dai Blu-ray (TrueHD o DTS-HD MA, lossless): per misurare, meglio i Blu-ray.
- Decodifica AC-3 con ffmpeg: disattivare la compressione dinamica (`-drc_scale 0`), altrimenti i livelli misurati sono quelli compressi.
- Trappola del catalogo di una cineteca: molti 5.1 di film vecchi sono remix successivi (restauri, upmix dal mono). Scegliere film il cui mix multicanale è quello dell'uscita in sala, oppure dichiarare che si analizza il remix.

### Due vie per metadati spaziali veri (da verificare)
- **Blu-ray Atmos (TrueHD) e streaming (Dolby Digital Plus JOC)**: esistono decoder open source che estraggono le posizioni (Cavern per DD+ JOC; truehdd per TrueHD). Limite decisivo: l'Atmos domestico è *spatially coded* in 12–16 cluster dinamici, quindi si ottengono le posizioni dei cluster, non degli oggetti del mixer; musica, dialogo ed effetti possono stare nello stesso cluster.
- **DCP Atmos per la sala**: il master cinema è a oggetti completo (IAB, SMPTE ST 2098-2, o Dolby Atmos Cinema MXF). Il Dolby Atmos Conversion Tool converte IMF IAB in ADM BWF (confermato; costo e licenza da verificare); secondo la documentazione Dolby legge anche le Cinema MXF (da provare su un file vero). I DCP sono spesso cifrati (KDM) e serve il permesso della Cineteca. **Domanda da fare alla Cineteca: quali titoli hanno in DCP con traccia Atmos.** Se ci sono, l'ADM dei film diventa reperibile per alcuni casi.
- **Correzione (28 set, dopo verifica di Lorenzo): via DCP improbabile.** Le sale della Cineteca non sono Atmos: Lumière, Sala Scorsese e Sala Mastroianni in 7.1; il Modernissimo (server Dolby IMS3000, audio gestito con Q-SYS) non dichiara il formato. L'impianto da solo non esclude i DCP Atmos: sono compatibili all'indietro (traccia 5.1/7.1 più dati Atmos), quindi un film Atmos può arrivare anche in una sala 7.1. Ma quei DCP sono dei distributori, cifrati con chiavi (KDM) legate a server e date, spesso con una chiave a parte per l'Atmos, e vengono cancellati dopo la programmazione. L'archivio proprio della Cineteca sono restauri di classici, quasi sempre mono. Restano: Blu-ray Atmos (cluster) e richieste dirette a studi di post-produzione e compositori. Dalla Cineteca si possono chiedere piuttosto i DCP dei propri restauri (PCM non compresso) e ore di ascolto in sala 7.1 tarata per l'analisi qualitativa.

### Sette analisi, tutte sullo stem musicale separato per canale
| Domanda | Cosa si misura | Cosa si annota | Riferimenti |
|---|---|---|---|
| La musica diegetica è localizzata e quella di commento avvolge? Cosa succede nel passaggio? | larghezza e direzione (rE) per cue, cambi alla transizione | stato diegetico di ogni cue | Stilwell 2007; Manolas & Pauletto 2009; Elvemo 2013; Kerins; Idrovo & Pauletto 2019 |
| La larghezza della musica segue la scala dell'inquadratura? | larghezza per inquadratura | scala (primo piano / campo lungo), soggettive | Altman 1992 (scale matching); Chion (punto d'ascolto) |
| Lo spazio della musica taglia con il montaggio o lo cuce? | punti di cambio della serie rE contro i tagli | tagli, punti di sincronizzazione | Gorbman (continuità); Lipscomb & Kendall 1994; Chion |
| La musica sta ferma sul fronte o si muove con la camera? | varianza della direzione, correlazione con il flusso ottico | movimenti di camera | Mera 2016 (musica emancipata dal fronte fisso) |
| Il centro si libera quando parlano? | larghezza e livello della musica con e senza voce, ducking | dialogo (VAD sul canale centrale) | OpenBMAT per lo schema di annotazione del livello relativo |
| Lo spazio cambia con la funzione della musica? | profili spaziali per tipo di relazione | conformità / complementarità / contrasto; empatica / anempatica | Cook 1998; Chion; Coulter 2010 |
| Lo spazio segue l'arousal? | inviluppo spaziale contro valenza/arousal stimati | — | Cohen (Congruence-Association Model) |

Più un'estensione del metodo delle mascherature di Chion: con gli stem separati si può rimontare la scena con la musica ridotta al fronte o al mono e confrontarla con il mix vero. Cosa aggiunge lo spazio si vede per differenza. Eventuale piccolo esperimento con ascoltatori sulla stessa base (presenza e immersione come in Langiulli et al. 2023).

### Letteratura trovata e verificata
- **Spazio sonoro nel cinema.** Chion (superchamp); Altman 1992 "Sound Space"; Kerins 2011 *Beyond Dolby (Stereo)* (ultrafield) e "Constructing the Diegesis in a Multi-Channel World"; **Mera 2016**, "Towards 3-D Sound: Spatial Presence and the Space Vacuum" (Palgrave Handbook, open access): nel suono 3-D la musica si emancipa dal palco fisso; **Idrovo & Pauletto 2019**, "Immersive Point-of-Audition: Alfonso Cuarón's Three-Dimensional Sound Design Approach", *Music, Sound, and the Moving Image* 13(1) (rivista di Classe A per 10/C1); Manolas & Pauletto 2009, *The Soundtrack* 2(1); Elvemo 2013, *The New Soundtrack* 3(1).
- **Rapporto musica–immagine.** Cook 1998 *Analysing Musical Multimedia*; Cohen, Congruence-Association Model (in *The Psychology of Music in Multimedia*, OUP 2013); Stilwell 2007 "The Fantastical Gap"; Coulter 2010 (Organised Sound, media pairing isomorfico/idiomorfico); Kulezic-Wilson 2020 *Sound Design is the New Score*.
- **Percezione.** Lipscomb & Kerins 2004 (ICMPC8, stereo contro 5.1 con e senza immagine); **Langiulli, Calbi, Sbravatti, Umiltà, Gallese 2023**, *Frontiers in Neuroscience* 17 (mono/stereo/surround, presenza + HD-EEG; gruppo di Parma); Woodcock, Davies, Cox 2019, JAES 67(7/8) (l'immagine cambia gli attributi percepiti dell'audio spaziale); Västfjäll 2003; Komiyama 1989 (tolleranza angolare fra immagine e suono).
- **Computazionale.** Ma, Greer, Knox, Narayanan 2021, PLOS ONE (110 film, musica e genere, nessuno spazio); separazione: Petermann et al. 2022 (Cocktail Fork), **Watcharasupat et al. 2024 (Bandit, IEEE OJSP, codice su GitHub)**, Sound Demixing Challenge 2023 traccia cinematografica.

### Il vuoto
Non trovato nessuno studio che misuri su un corpus di film dove sta la musica nello spazio multicanale in relazione a inquadratura, dialogo e diegesi. La letteratura sul surround è teorica o su casi singoli, quella computazionale sulla musica per film ignora lo spazio, quella percettiva confronta formati e non scelte compositive. È il posto del contributo analitico della tesi.

### Strumenti
- Annotazione allineata al video: **ELAN** (livelli di annotazione + tracce di serie temporali, ci si importano le curve dei descrittori), Advene, **VIAN** (Università di Zurigo, progetto FilmColors di Barbara Flückiger: contatto possibile durante il visiting, verificare se è ancora attiva), Sonic Visualiser.
- Separazione: Bandit (dialogo / musica / effetti), applicata canale per canale.
- Dialogo: pyannote.audio o Silero VAD sul canale centrale.
- Immagine: PySceneDetect o TransNetV2 (tagli), classificatori della scala dell'inquadratura (dataset CineScale, Università di Brescia), flusso ottico con OpenCV.
- Musica: librosa, Essentia (anche modelli di valenza/arousal), pyloudnorm (EBU R128).
- Spazio: la pipeline esistente, con rE calcolato sui canali 5.1 agli angoli ITU-R BS.775.

### Contatti che emergono
Parma (Gallese, Calbi, Umiltà: neuroscienze del cinema) e Brescia (Benini: analisi computazionale del film) per un eventuale esperimento; Pauletto (coautrice di Idrovo e di Manolas) per il filone spazio e diegesi; UZH Film Studies a Zurigo.

## Perché l'analisi sta nella tesi, e a quali condizioni (28 set)
**Dieci scene bastano per un capitolo** se: vengono da un'esplorazione documentata di 20–30 scene con criteri fissati prima; ognuna rappresenta una strategia o fa da caso ordinario di confronto; la tesi del capitolo è tipologica (la strategia esiste, come funziona, in quali condizioni), non statistica (quanto è diffusa, come è cambiato il cinema).

**Perché ha senso:** (1) è nel titolo ("metodologie e tecnologie per l'archiviazione e l'analisi") e nella metodologia a due direzioni dei metadati; (2) è il punto in cui la musica per film entra davvero nella tesi prima di Greenwich; (3) le strategie trovate diventano i modi macro contestuali, cioè lo stesso strumento puntato in due direzioni. Possibile esito aggiuntivo, non impegno: una scheda della dimensione spaziale delle colonne sonore provata sul catalogo della Cineteca (la parola "archiviazione" del titolo).

**Condizioni:** l'analisi serve il metodo compositivo (se non alimenta un modo o un'affermazione del capitolo, si taglia); criteri e scene fissati prima di definire i modi, per evitare la circolarità; esplorazione prima di Greenwich, approfondimento durante o dopo; limiti dichiarati (segnale ≠ intenzione, mix Blu-ray ≠ sala, errori di separazione) e triangolazione con interviste o crediti su 2–3 casi.

## Film disponibili alla Cineteca di Bologna (verificato il 21 ottobre 2026)
Catalogo interrogato con `strumenti/cerca_cineteca.py` (lista in `strumenti/film_candidati.txt`). Prestito solo per gli Amici della Cineteca, prenotazione via mail a cinetecabiblioteca@cineteca.bologna.it. Il catalogo indica il supporto (Blu-ray, UHD, DVD) ma non le tracce audio: canali e formato (5.1, 7.1, Atmos, italiano/originale) vanno controllati sulla custodia o nel menu.
- In Blu-ray: Gravity, Birdman, Mad Max: Fury Road (anche UHD), Arrival, Dunkirk, Blade Runner 2049, Dune (anche UHD), Under the Skin, The Zone of Interest (anche UHD), Sicario, Baby Driver, Apocalypse Now, Interstellar, The Revenant (anche UHD), Oppenheimer, La grande bellezza, Suspiria (2018), 2001: Odissea nello spazio, Inception.
- Solo DVD: Atonement, Children of Men, A Quiet Place, Mulholland Drive. Roma (Cuarón) non trovato.
- Tipologia proposta per l'esplorazione: (1) musica come campo avvolgente; (2) musica ancorata davanti contro musica intorno; (3) musica che segue la camera o il personaggio; (4) passaggi diegetico ↔ extradiegetico con cambio di spazio; (5) musica fusa con il sound design; (6) musica come pressione grave; (7) sottrazione e silenzio; (8) brani preesistenti rimixati per il multicanale (caso limite). Prima esplorazione 20–30 scene da 12–15 film, poi 10 scene, una o due per strategia.
- Vincolo (29 set) da risolvere prima di estrarre audio: i Blu-ray commerciali sono protetti; analisi all'ascolto con annotazione, oppure copie digitali con permesso; parere dell'ufficio legale del Conservatorio. Analizzare la traccia originale (di solito il mix più ricco), non il doppiaggio.

### Analisi quantitativa e diritto d'autore (21 ottobre 2026, non è un parere legale)
- **Analizzare si può, con condizioni.** Art. 70-ter L. 633/1941 (D.Lgs. 177/2021, recepisce l'art. 3 della Direttiva UE 2019/790): consentite le riproduzioni per l'estrazione di testo e di dati a fini di ricerca scientifica, da parte di organismi di ricerca e istituti di tutela del patrimonio culturale, su opere a cui si ha accesso legittimo; copie conservate in sicurezza e solo per la ricerca; si possono comunicare i risultati. Calcolare descrittori (rE, correlazioni, spettri) è estrazione di dati. https://brocardi.it/legge-diritto-autore/titolo-i/capo-v/sezione-i/art70ter.html
- **Il nodo è la protezione, non l'analisi.** Decifrare un Blu-ray (AACS) o l'HDMI (HDCP) è una questione separata; la regola sulle misure tecnologiche (art. 71-quinquies) non è stata verificata qui.
- **Vie, in ordine di sicurezza:** (1) accordo di ricerca Conservatorio–Cineteca: la Cineteca è anch'essa beneficiaria dell'art. 70-ter e può fornire copie non protette o eseguire le riproduzioni; (2) richiesta ai titolari (distributori, post-produzioni, compositori); (3) registrazione dalle uscite analogiche multicanale di un lettore, che non decifra nulla ma resta una zona grigia: da sottoporre all'ufficio legale.
- **Domande per l'ufficio legale:** il Conservatorio è "organismo di ricerca" ai sensi dell'art. 70-ter? Il prestito della Cineteca vale come accesso legittimo? È ammessa la registrazione dalle uscite analogiche? Come conservare e cancellare le copie? Che cosa si può pubblicare (descrittori, grafici, brevi estratti a fini di critica)?

### Letteratura, aggiornamento del 21 ottobre 2026
Confermato il vuoto: nessuno studio su corpus misura dove sta la musica nello spazio multicanale in relazione al film. Aggiunte alla mappa del 28 settembre:
- **Idrovo e Pauletto 2019** (*Music, Sound, and the Moving Image*): *Gravity* e il punto d'ascolto immersivo; effetti, musica e dialogo collocati secondo la posizione delle fonti nella diegesi. Precedente diretto, qualitativo, su un solo film: usare *Gravity* come caso di confronto del metodo. https://muse.jhu.edu/article/732644
- **Hill 2019** (*Quarterly Review of Film and Video*): prospettive dell'elettroacustica sul suono del film, ogni suono come possibile motore della diegesi. Archivio dell'Università di Greenwich: probabilmente Andrew Knight-Hill (da verificare). https://gala.gre.ac.uk/id/eprint/22848/
- **Kerins 2007** (*Offscreen*): le surround di Dolby Stereo portano l'ambiente diegetico in sala, il dialogo resta ancorato allo schermo. https://offscreen.com/pdf/kerins_diegesis.pdf
- **EMORSION** (arXiv 2026): parametri audio, compresa la direzionalità stereo/5.1/Atmos, ed effetti su emozione e immersione nel film. https://arxiv.org/pdf/2606.18266
- **Dewey, Moore, Lee 2024** (JAES 72): pratiche dei professionisti in Atmos e binaurale, ma per la popular music. 
- Bresler 2023: diegesi della musica pop nei video a 360°.

### Selezione provvisoria di Lorenzo (21 ottobre 2026)
Gone Girl, Oppenheimer, Sicario, Arrival, Suspiria, La zona d'interesse, Under the Skin: tutti in Blu-ray alla Cineteca (anche Gone Girl; di Suspiria ci sono sia il 1977 sia il 2018, da chiarire quale).
- *Coerenza:* quasi tutti partiture elettroniche o ibride, a campi, droni e tessiture fuse con il sound design: un sottoinsieme estetico compatto, vicino all'estetica di Lorenzo (campi alla Rothko, fusione).
- *Coppie utili:* Glazer–Levi–Burn (Under the Skin 2013, La zona d'interesse 2023: stessi autori, dieci anni di formati); Villeneuve–Jóhannsson (Sicario 2015, Arrival 2016: stesso compositore, strategie diverse); Nolan–Göransson (Oppenheimer) e Fincher–Reznor/Ross–Klyce (Gone Girl) come altre poetiche del campo.
- *Cosa manca alla tipologia:* musica che segue la camera o il personaggio (Gravity, anche caso di confronto con Idrovo e Pauletto 2019); passaggi diegetico ↔ extradiegetico (Birdman); una partitura orchestrale frontale convenzionale come termine di controllo. Proposta: tenere i sette come nucleo, aggiungere 2–3 casi di contrasto. Attenzione: La zona d'interesse ha pochissima musica (soprattutto inizio e fine): caso del silenzio, pochi cue da misurare.

### Salaborsa e biblioteche di Bologna (verificato il 21 ottobre 2026)
Catalogo Sebina (sol.unibo.it), script `strumenti/cerca_biblioteche_bologna.py`. In Salaborsa quasi solo **DVD** (Dolby Digital 5.1, compresso): Gone Girl, Oppenheimer, Arrival (anche un'edizione Blu-ray del 2017), Suspiria 2018 (DVD con DTS 5.1 e Dolby Digital 5.1) e Suspiria 1977, Under the Skin, Gravity, Birdman (il Blu-ray è in un'altra biblioteca della rete). Sicario: non in Salaborsa, in DVD in 13 altre biblioteche della rete. La zona d'interesse: non trovato nella rete. Uso consigliato: DVD per l'ascolto preliminare e l'annotazione qualitativa; Blu-ray della Cineteca (audio senza perdita, a volte 7.1/Atmos) per l'analisi vera.

### Formato per l'analisi (decisione proposta, 21 ottobre 2026)
- **Corpus principale: 5.1 da Blu-ray** (senza perdita, traccia originale), per tutti i film: denominatore comune, confronto omogeneo, già gestito da `multichannel_motion_analysis.py`.
- **7.1 dove esiste**, come sotto-analisi (lati e retro separati); sui Blu-ray Atmos il flusso TrueHD contiene già una presentazione 7.1.
- **Atmos (altezze) solo all'ascolto**, per l'analisi qualitativa: il risultato dipende dal renderer e dall'impianto, e i file contengono cluster, non il mix originale. Limite dichiarato.
- Da registrare per ogni scena: edizione del disco, traccia usata, formato. DVD e Apple TV solo per esplorazione e ascolto.
- **Mix di sala e mix per la casa (21 ottobre):** di solito non è una semplice conversione ma un adattamento degli stessi stem in una sala piccola (*near-field*): dinamica più compressa, dialoghi più presenti, rapporto fra fronte e surround ribilanciato (in sala i surround sono schiere di altoparlanti, a casa punti singoli), bassi e curva di equalizzazione diversi; l'Atmos di sala viene ridotto ai cluster della versione domestica. Le scelte di posizione restano in gran parte, livelli assoluti e dinamica no; la pratica varia per film e studio (a volte il disco include il mix di sala). Conseguenza per il metodo: misure relative dentro la scena (dove sta la musica rispetto al dialogo, come cambia), non conclusioni sui livelli assoluti dei surround; cercare nei titoli di coda o nelle note dell'edizione chi ha fatto il mix per la casa.

### Campo ristretto: musica e sound design nello spazio (21 ottobre 2026, proposta di Lorenzo)
Sei film: Oppenheimer (Göransson), The Brutalist (Blumberg), Gone Girl (Reznor e Ross), La zona d'interesse (Levi, sound design Burn), Sicario (Jóhannsson), Assassinio a Venezia / A Haunting in Venice (Guðnadóttir).
- *Reperibilità:* Oppenheimer, Gone Girl, Sicario, La zona d'interesse in Blu-ray in Cineteca (Zona anche UHD); Assassinio a Venezia solo DVD in Salaborsa (non in Cineteca); The Brutalist in nessuna delle due (acquisto del Blu-ray o streaming per l'ascolto).
- *Proposta di ordinamento:* lungo un asse "separazione ↔ fusione" fra musica e sound design (da musica riconoscibile come tale a musica indistinguibile dal suono del mondo del film). L'asse rispecchia "uno o molti": la ricognizione dei film e la proposta compositiva parlano dello stesso rapporto.
- *Da valutare:* recuperare Under the Skin per la coppia Glazer–Levi–Burn (2013 / 2023); un caso di controllo con musica e sound design ben separati.
- *21 ottobre, seconda lista (8 film):* aggiunti Under the Skin e Sotto le nuvole (Rosi, 2025: solo DVD, in Cineteca e in Salaborsa). Proposta di selezione a 6: nucleo in Blu-ray (La zona d'interesse + Under the Skin come coppia, Sicario, Gone Girl, Oppenheimer) + uno fra The Brutalist (da comprare) e Assassinio a Venezia (solo DVD); Sotto le nuvole come caso limite italiano e documentario, solo qualitativo.

## Fonte del materiale per le analisi: il Blu-ray (26 ottobre 2026)

Senza accesso ai DCP, la fonte è il mix 5.1/7.1 dei Blu-ray, nella lingua originale e senza perdita (TrueHD, DTS-HD MA, PCM). I DVD si evitano: codifica con perdita, coupling, PAL a 25 fps.

- **Precedenti.** Gli studi sul suono surround nel cinema lavorano sulle edizioni per la casa:
  - Kerins, *Beyond Dolby (Stereo)* (2011), cap. 4–6, sullo "stile surround digitale";
  - Høier, "Surrounded by Ear Candy?", *Nordicom Review* 35 (2014): 251–262, dieci film candidati all'Oscar 2000–2012, ascolto canale per canale di voci, musica, ambienti ed effetti.

  La separazione automatica di dialogo, musica ed effetti (DnR, cinematic audio source separation) lavora su mix finiti.
- **Cosa si dichiara nella tesi.**
  - Si analizza il mix per la casa, non quello per la sala: rimissato per l'ascolto ravvicinato, con livelli dei surround e dinamica spesso corretti. È comunque una versione pubblicata e approvata.
  - Il formato è a canali, senza oggetti: dei Blu-ray Atmos si decodifica solo il nucleo 7.1.
  - L'analisi è grossolana: cosa sta dove, quanto è largo, quando si apre, come la musica si fonde con il sound design. Non serve una misura fine.
- **Legale.** Estrarre l'audio da un Blu-ray significa aggirare l'AACS. L'eccezione per la ricerca (estrazione di testo e dati) non chiarisce l'elusione: da verificare con il conservatorio. Non pubblicare estratti audio, solo figure e misure.

## Kerins 2011 e Høier 2014 letti (26 ottobre 2026): cosa cambia nel metodo

Note di lettura: `06_bibliography/literature_notes/beyond_dolby.md`, `hoier2014.md`.

- **Fonte confermata.** Kerins analizza dal DVD con un mixer 5.1 (mute e solo), Høier su un impianto 5.1 domestico. I Blu-ray sono una fonte legittima, con il limite del mix per la casa da dichiarare.
- **Da adottare nella fase di esplorazione** (Kerins cap. 6):
  1. Prima visione intera, con due domande per film: centrato sullo schermo o aggressivo? Ultrafield o superfield?
  2. Scelta delle scene come scarti dalla norma del film stesso, non solo dalla convenzione.
  3. Ascolto per coppie (surround, L/R), centro per differenza.
  4. Annotare schemi e rotture, non ogni suono.
- **Mascheratura per differenza** (Høier): 5.1 contro downmix, più l'ascolto direzionale per canali. Sostiene l'idea di rimontare la scena con la musica al fronte o al mono.
- **Norma di riferimento.** La musica di commento è quasi sempre frontale, con i surround per il riverbero (Høier: *direct/ambient*); *inside the band* è raro. I casi marcati del corpus vanno letti contro questa norma.
- **Ponte con suono–spazio–forma.** Disturbia (codice spaziale istituito e poi rotto) e The Rock (musica che passa dallo schermo a tutto lo spazio quando si rompe l'ordine) sono forma ottenuta con lo spazio, a scala di film. Lo spazio conta di più per i suoni non linguistici (Murch in Kerins p. 145).
- **Cosa resta mio.** Entrambi:
  - classificano per tipo di suono (dialogo, musica, effetti), non per morfologia;
  - non misurano;
  - lasciano la musica di commento ai margini;
  - non chiedono chi decide (compositore o mixer).

  Il contributo dell'analisi è leggere lo spazio della musica rispetto alla sua morfologia e al sound design (asse fusione–separazione), con misura accanto all'ascolto.

## Analisi quantitativa combinata suono/spazio: cosa si ottiene davvero (26 ottobre 2026)

*Domanda di Lorenzo, dopo Murtezaoglu (AES 2026): ha senso unire energia per canale e analisi spettrale? Che risultati realistici? Cosa aggiungo alla letteratura?*

**Cosa misura Murtezaoglu e cosa no.**
- *Misura:* loudness per gruppo di canali rispetto al mix (δ), correlazione degli inviluppi RMS fra gruppi, centroide medio per gruppo, presenza di centro e LFE. Tutto mediato sull'intero brano e confrontato fra due gruppi di tracce.
- *Non misura:* il tempo, la forma, le relazioni fra suoni, il contenuto (niente separazione).
- *Due limiti tecnici.* (1) La correlazione degli inviluppi non distingue un'immagine fantasma coerente da un campo decorrelato: per la larghezza serve la coerenza del segnale fra canali, per banda. (2) Il centroide per gruppo dice dove sta la brillantezza, non che forma ha il suono.
- È un Express Paper: la sintesi è stata rivista, il testo completo no.

**Cosa si ottiene in modo affidabile da un 5.1/7.1 per la casa.**
- *Spazio (serie a 10–25 Hz):*
  - S1: energia per zona (fronte, centro, surround, LFE) nel tempo, cioè il δ di Murtezaoglu reso dinamico;
  - S2: direzione dell'energia (rE) per banda;
  - S3: coerenza fra canali per banda, cioè punto contro campo;
  - S4: movimento (velocità di rE, spostamenti netti).
- *Suono (sul mix o sugli stem separati):*
  - M1: loudness;
  - M2: brillantezza;
  - M3: rumorosità e armonicità;
  - M4: attacchi e percussività;
  - M5: curva di novità e sezioni;
  - sullo stem musicale, parziali e strati.
- *Non si ottiene:* l'intenzione e chi l'ha avuta (compositore o mixer); posizioni e distanze vere; le altezze dal 5.1; giudizi percettivi; statistiche fra film.

**Le relazioni, cioè il contributo.**
- *R1, accoppiamento.* Dentro un cue, correlazione con ritardo fra serie morfologiche e spaziali: la larghezza segue densità e rumorosità? I surround seguono la loudness? Ne esce una tipologia: accoppiato, indipendente, opposto. Sono le "regole implicite" dei film, ricavate al contrario.
- *R2, spettro e spazio.* Distribuzione per banda: gravi al fronte o all'LFE, acuti intorno? Parziali dello stesso suono su canali diversi (spazializzazione timbrica nel film)?
- *R3, confini.* Novità spaziale contro novità morfologica contro tagli dell'immagine. Lo spazio segue la forma della musica o il montaggio? Rende misurabile Smalley ("when space changes, so often will temporal structures, but not always") e gli "schemi e scarti" di Kerins.
- *R4, musica e sound design.* Sovrapposizione spettrale, coerenza temporale e sovrapposizione spaziale fra gli stem separati: è l'indice di fusione del paper ICST applicato al film. Trappola: la separazione fallisce proprio dove musica e sound design sono fusi, quindi R4 va letto sul mix intero e verificato all'ascolto.

**Come trattare film tutti diversi.**
- Ogni misura si normalizza sulla norma del film: Kerins quantificato, la scena come scarto dal proprio film.
- Fra film si confrontano i tipi di accoppiamento e di confine, non i valori.
- Niente test fra gruppi alla Murtezaoglu: il corpus è piccolo e scelto, la tesi è tipologica.

**Procedura.**
1. Poche ipotesi fissate prima di misurare (6–8 misure, non 40).
2. Prima l'ascolto con il protocollo di Kerins, poi la misura; i punti in cui divergono sono i più interessanti.
3. Uno studio pilota su una scena prima di allargare.

**Cosa aggiunge alla letteratura.**
- La linea AES (Bourbon et al. 2023, Murtezaoglu 2026) misura quanto si usa il contenitore, su brani interi, senza tempo né forma.
- Kerins, Høier e Idrovo & Pauletto descrivono senza misurare, per tipi di suono.
- La musica per film computazionale (Ma et al. 2021) ignora lo spazio.

Nessuno misura, scena per scena, come lo spazio di una colonna sonora si accoppia alla morfologia dei suoni e alla forma. In più, gli stessi descrittori e le stesse relazioni sono quelli delle regole compositive di Zurigo: le relazioni trovate nei film diventano modi macro o regole da mettere alla prova.

## Variante: solo analisi quantitativa su film interi (26 ottobre 2026, domanda di Lorenzo)

*10 film Blu-ray interi, morfologia più uso dello spazio alla Murtezaoglu, senza analisi qualitativa: cosa si ottiene?*

**Il punto decisivo è l'unità d'analisi.** Con 10 film, N = 10 per i confronti fra film: nessun test fra gruppi ha senso (Murtezaoglu con 15 + 15 era già sotto la potenza necessaria). Dentro i film, invece, le unità sono centinaia: cue musicali o finestre di qualche secondo. Una stima: 20–25 ore di audio, 300–600 cue. Il disegno corretto è gerarchico: cue dentro film, modello misto con il film come effetto casuale. Le correlazioni fra serie temporali si testano con surrogati (spostamento circolare), perché i campioni vicini non sono indipendenti.

**Cosa si può scoprire solo con la misura.**
1. La norma spaziale di ogni film (fronte/surround, centro, LFE, coerenza, cioè larghezza) e la sua curva su tutta la durata: dove il film apre lo spazio. È la macro-forma spaziale.
2. Il profilo spaziale della musica contro dialogo ed effetti, con la separazione in stem: primo test quantitativo della norma "musica frontale" di Høier e Kerins.
3. Accoppiamenti morfologia → spazio sull'insieme dei cue (larghezza contro rumorosità e densità, surround contro loudness), con l'effetto stimato e la sua variazione fra film.
4. Confini: i cambi spaziali coincidono più con le sezioni della musica o con i tagli? I tagli si rilevano in automatico dal video.
5. Tipi emergenti: raggruppamento non supervisionato dei cue in tipi spazio-morfologici.

**Cosa non si può scoprire.**
- Intenzione, attribuzione (compositore o mixer), funzione narrativa, significato.
- Diegetico contro extradiegetico: non si rileva in modo affidabile in automatico.
- Generalizzazioni sul cinema da 10 film scelti; differenze fra compositori (un film ciascuno); tendenze storiche.
- Percezione.

**Validità minima, senza analisi qualitativa.** Ascolto di controllo su un campione di cue (circa il 10 %) per verificare che le misure dicano ciò che si crede, e controllo degli errori di separazione. È una verifica della misura, non un'interpretazione.

**Quanti film e quale insieme.**
- *Esplorativo, tipologico:* 10–12 film scelti, film interi. Bastano per norme, accoppiamenti dentro i film e tipi.
- *Comparativo:* serve una popolazione definita e 20–25 film per gruppo (la potenza stimata da Murtezaoglu), quindi 40–50 film.
- *Insieme proposto:* candidati all'Oscar per la migliore colonna sonora originale 2015–2025, circa 55 film, eventualmente uniti ai candidati per il miglior sonoro. È una popolazione esterna e centrata sulla musica, e contiene già Sicario, Oppenheimer e The Brutalist.
- *Disegno ibrido consigliato:* corpus di 20–30 film interi da quell'insieme, disponibili in Blu-ray, più i 6–8 film scelti come casi approfonditi. Il corpus fornisce la norma, i casi la mettono in discussione.
- *Prima cosa:* verificare con `strumenti/cerca_cineteca.py` quanti candidati sono in Blu-ray.

## DECISO (26 ottobre 2026): domanda tipologica

**Domanda.** Quali rapporti fra la morfologia della musica e il suo uso dello spazio multicanale si trovano nelle colonne sonore recenti, e come si combinano nel tempo di un film?

**Disegno.**
- *Unità:* il cue, segmentato in automatico dalla presenza della musica nello stem separato.
- *Film interi:* servono per la norma di ciascun film e per la curva su tutta la durata.
- *Dimensioni del tipo, fissate prima di misurare:*
  - D1, stato: punto o campo; fronte o intorno;
  - D2, accoppiamento morfologia → spazio: accoppiato, indipendente o opposto (larghezza contro rumorosità e densità; surround contro loudness; movimento contro attacchi e novità);
  - D3, distribuzione spettro-spaziale: gravi davanti o all'LFE con acuti intorno, uniforme, inversa;
  - D4, confini: lo spazio segue le sezioni della musica, segue i tagli, o è indipendente;
  - D5, rapporto con il sound design: separata, bordo, fusa.
- *Costruzione della tipologia:* le dimensioni sono teoriche e i dati riempiono le celle; un raggruppamento non supervisionato fa da controllo per i tipi non previsti; ascolto di controllo su circa il 10 % dei cue.
- *Campione:* a variazione massima (Patton), non statistico.
  - Variare: tipo di partitura (orchestrale, elettronica, ibrida, vicina al sound design), formato (5.1, 7.1, Atmos ridotto al 7.1), coppie regista–compositore; più un caso frontale convenzionale di controllo.
  - Partire da 8 film, allargare fino a 12–15. Criterio di arresto per saturazione: si chiude quando due film di fila non aggiungono tipi nuovi.
- *Esiti utili in ogni caso.* Se lo spazio segue la morfologia, i tipi diventano modi compositivi. Se ne è indipendente, è la prova che il rapporto suono–spazio–forma manca nella pratica, e il metodo compositivo lo colma.

**Prossimi passi.**
1. Fissare per iscritto misure e dimensioni.
2. Pilota su un film intero (proposta: Sicario), che verifica anche la qualità della separazione.
3. Scelta degli 8 film iniziali, controllando le tracce audio sui dischi.

## Test di fattibilità su un film intero (26 ottobre 2026, NON materiale di tesi)

*File di prova: Oppenheimer, AC-3 5.1 a 320 kbps, da fonte non legittima, usato solo per provare la catena. Script: `strumenti/test_cluster_spazio_spettro.py`; uscite nella cartella temporanea della sessione.*

- **Catena.** Finestre di 1 s su tutto il film (10.822). Spazio con i vettori ITU della pipeline (baricentro, spread, quote di centro, surround e LFE, correlazioni fra canali). Spettro del mix (centroide, quote di gravi e acuti, contrasto fronte/surround alla Murtezaoglu). Poi k-means con k scelto dalla silhouette.
- **Tempo:** 52 s per 3 ore di film. Quindici film interi sono fattibili.
- **Struttura.** I due assi principali sono lo spazio (PC1, 36 %: centro ↔ aperto) e lo spettro (PC2, 19 %: scuro ↔ chiaro).
- **Tre stati (k = 3):**
  - centro, presumibilmente dialogo: 64 % del film;
  - aperto e chiaro: 18 %;
  - aperto e scuro con LFE: 18 %.

  L'apertura si divide in due tipi secondo lo spettro.
- **Struttura debole.** Silhouette 0,26: un continuo più che tipi netti, sul mix intero senza separazione.
- **Falso accoppiamento.** Sul film intero l'apertura correla con l'LFE (ρ = +0,44). Escludendo le finestre dominate dal centro, sparisce (+0,01) e compare l'apertura che cresce con il livello (+0,42). Senza separare o condizionare sul dialogo le correlazioni ingannano.
- **Macro-forma.** Le aperture si concentrano fra 90 e 120 minuti e negli ultimi minuti. Avvallamenti quasi mono precedono alcune aperture (per esempio intorno a 100–103 minuti, poi apertura a circa 104). Da verificare all'ascolto.
- **Limiti del test.** Mix intero (non sappiamo se è musica o effetti); finestre fisse invece dei cue; le correlazioni fra canali sono falsate dalla compressione AC-3.
- **Passi seguenti sul Blu-ray vero:**
  1. separazione degli stem (Bandit);
  2. stessa analisi sullo stem musicale;
  3. segmentazione in cue;
  4. un secondo descrittore morfologico (piattezza o novità);
  5. raggruppamento per cue.
- **Spettro e surround (stesso test, domanda di Lorenzo).**
  - *Il surround non dipende dallo spettro.* Senza le finestre dominate dal centro, la quota di surround è la stessa nei terzili scuro, medio e chiaro (mediane 0,12 / 0,12 / 0,14; ρ = +0,12).
  - *Lo spettro decide l'LFE:* −3,8 dB nel terzile scuro, −14 dB nel chiaro.
  - *Lieve gradiente spettrale.* Il fronte è più chiaro dei surround nel 69 % delle finestre (mediana +0,26 ottave), ma soprattutto per il dialogo al centro; senza dialogo dominante, 62 % e +0,06. È coerente con Murtezaoglu (fronte più chiaro del retro nella musica).
  - *Ipotesi per il corpus:* (1) il surround come parametro d'intensità, che si apre con il livello, non come parametro timbrico; (2) lo spettro organizza l'asse della pressione (LFE), non l'avvolgimento; (3) gradiente fronte chiaro / surround scuro come norma, e le eccezioni come scelte marcate; (4) due aperture distinte dallo spettro.
- **A cosa servono agli studenti di composizione.**
  1. Rendere esplicita la norma, per seguirla o romperla con intenzione.
  2. Scrivere stem pensando alla destinazione nello spazio: sono quelli che il compositore consegna al mix finale.
  3. Vedere la drammaturgia spaziale di un film intero.
  4. Guidare l'ascolto: la misura dice dove ascoltare.
  5. Impronte spaziali dei compositori per l'analisi di stile.
  6. Provare le stesse relazioni come regole nei propri lavori.

## Strumenti esistenti per l'analisi di file multicanale (26 ottobre 2026)
- **Misuratori in tempo reale.** Mostrano il mix ma non esportano serie temporali, non segmentano, non raggruppano.
  - Logic Surround MultiMeter: spettro in terzi d'ottava più posizione nel campo surround.
  - RTW Surround Sound Analyzer (modulo SW20004 per TouchMonitor): posizione e larghezza delle sorgenti fantasma, correlazione a colori. È il più vicino a spread e coerenza.
  - Nugen Halo (vista del panorama).
  - Da mia conoscenza, non verificati in questa ricerca: iZotope Insight; per l'Ambisonics IEM EnergyVisualizer e SPARTA.
- **Metodi di ricerca vicini.**
  - *Directional Loudness Maps* (Delgado e Herre, ICASSP 2019; AES 147): loudness per direzione e per banda, per valutare la qualità di stereo e codec. È la mappa spettro × spazio più vicina alla nostra; solo stereo, codice non trovato.
  - Indice di panning e coerenza per cella tempo-frequenza (Avendano e Jot, per l'upmix; non verificato qui).
  - Vettori di Gerzon rE/rV, la base della pipeline: usati per valutare i decoder, non per analizzare mix esistenti.
- **Studi con script propri:** Bourbon et al. 2023, Murtezaoglu 2026; nessuno strumento pubblicato trovato.
- **Analisi musicale** (Sonic Visualiser, Partiels, EAnalysis): spettrogrammi per canale, niente spazio.
- **Film:** VIAN per il colore, Cinemetrics per le inquadrature, niente per il suono multicanale.
- **CULT DSP** (AES AVARIG 2026): open source, estrae i metadati di scena da export Atmos e ADM. Lavora sui metadati, non sul segnale.
- **Conclusione.** I pezzi esistono, ma nessuno strumento unisce morfologia e spazio nel tempo su mix multicanali interi, con segmentazione e raggruppamento. Può diventare un contributo a sé: uno strumento aperto, con un articolo software (DAFx, ICMC, AES, JOSS).
- **Flux MiRA Studio** (aggiunto dopo).
  - Fino a 24 canali.
  - Nebula 3D, uno spettrogramma spaziale (spettro × direzione): la visualizzazione più vicina a D3.
  - Scope surround, loudness, statistiche anche su lotti di file.
  - Nessuna esportazione di dati documentata, nessuna segmentazione né descrittore morfologico.
  - Utile in Nuendo come strumento d'ascolto e di validazione visiva delle misure; da chiedere a Flux l'esportazione dei dati di Nebula. Perpetua 330 €, sconto accademico 50 %, prova su richiesta.
