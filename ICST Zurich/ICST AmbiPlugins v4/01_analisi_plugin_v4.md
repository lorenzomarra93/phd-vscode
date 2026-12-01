# ICST AmbiPlugins 4.0.0: analisi

Raccolta dell'11 novembre 2026, dopo l'incontro del 10 novembre con Johannes Schütt.
Fonti: il pacchetto `ICST_AmbiPlugins_macOS_4.0.0.pkg`, il codice sorgente pubblico al tag `4.0.0`, la documentazione su ambisonics.ch. Dove un'affermazione viene dal codice cito il file; i percorsi sono relativi a `sorgente_4.0.0/`.

Ciò che segue è letto dal codice e dalla documentazione, non provato all'ascolto. Unica verifica nel plugin, fatta da Lorenzo l'11 novembre: il file di scena scritto a mano (`esempi/scena_esempio_animator.xml`) si importa nell'Animator e i clip compaiono al posto giusto.

---

## 0. In breve

- La 4.0.0 è uscita il **9 novembre 2026**. Il pacchetto in `~/Downloads` è identico, byte per byte, a quello già installato sul Mac.
- Tre plugin: **AmbiEncoder** (1 sorgente), **AmbiEncoder_64** (il "Multi", fino a 64 sorgenti e 8 gruppi), **AmbiDecoder** (fino a 64 altoparlanti). Formati VST3, AU, LV2. Ordini dal 1º al 7º, ACN/SN3D.
- La novità è l'**Animator**: una timeline dentro il Multi-AmbiEncoder_64 che muove, ruota e deforma i **gruppi** di sorgenti, agganciata al trasporto della DAW. Lavora solo sui gruppi, mai sulla singola sorgente.
- Ogni gruppo ha una timeline con due tracce: **Movement** (sposta il punto del gruppo) e **Action** (ruota, allarga o fa tremare le sorgenti attorno al punto).
- Le timeline si esportano e si importano come **file XML** ("XML scores" nel testo ICST). Il formato è semplice e documentato dal codice: uno script può scriverlo.
- Altre novità: filtro di Blauert per sorgente con modo *Height Only*, invio OSC a più destinazioni esterne, menu di gruppo (Reset Stretch, Reset Rotation).

---

## 1. Il pacchetto

| | |
|---|---|
| File | `~/Downloads/ICST_AmbiPlugins_macOS_4.0.0.pkg` (55 MB, scaricato l'11 nov alle 13:14) |
| SHA-256 | `bc5e61667ad885a5e3a5cd8799b6634038e6a32bdc540b2b233e2304392aab26` |
| Costruito | 9 novembre 2026, 13:28 |
| Installato | 11 novembre 2026, circa 13:15 (ricevuta `com.icst.pkg.ICSTAmbiPluginsVST3`, versione 4.0.0) |
| Sorgente | github.com/schweizerweb/icst-ambisonics-plugins, tag `4.0.0` = commit `27fd2f3` (11 ott 2026), ramo `animator-3` |
| Licenza | GPL v3 |
| Autori | Christian Schweizer (codice), Martin Neukom, Johannes Schütt |
| Framework | JUCE 8 (sottomodulo, non copiato qui) |

Il ramo `main` pubblico è fermo all'11 novembre 2025 (versione 3.2). L'Animator vive nel ramo `animator-3`, che il tag 4.0.0 fissa. Chi vuole compilare deve partire dal tag, non da `main`.

Cinque sotto-pacchetti:

| Sotto-pacchetto | Dove installa |
|---|---|
| VST3 | `/Library/Audio/Plug-Ins/VST3/` → `AmbiEncoder_1ch.vst3`, `AmbiEncoder_64ch.vst3`, `AmbiDecoder_64ch.vst3` |
| AU | `/Library/Audio/Plug-Ins/Components/` (stessi tre nomi, `.component`) |
| LV2 | `/Library/Audio/Plug-Ins/LV2/` (senza parametri di automazione) |
| Reaper Track Templates | `~/Library/Application Support/REAPER/TrackTemplates/ICST_AmbiPlugins/` e `ICST_AmbiPlugins_3rdParty/` |
| Reaper Project Templates | `~/Library/Application Support/REAPER/ProjectTemplates/` |

Identità del Multi (`Encoder/Multi/CMakeLists.txt`): nome del plugin `AmbiEncoder_64`, prodotto `AmbiEncoder_64ch`, bundle `com.icst.ambiencoder_multi`, codice `AEXF`, produttore `ICST`. Binari universali (arm64 e x86_64).

I preset dell'encoder stanno in `~/Library/ICST AmbiEncoder/` (copia in `preset_installati/`).

Nota dell'installer: chi ha una versione precedente deve ripulire a mano le cartelle dei template di Reaper prima di installare.

---

## 2. Architettura generale

Catena consigliata in Reaper (pagina *How it Works*):

```
sorgenti mono → Encoder → Bformat Master (64 canali) → Decoder → altoparlanti
                                        └→ decoder binaurale → cuffie
```

L'export finale si fa dal Bformat Master, non dal decoder.

Mono e Multi sono **lo stesso codice** (`Encoder/Source/`), compilato due volte con `MAX_NUM_INPUT=1` oppure `64`. La macro `MULTI_ENCODER_MODE` accende gruppi, preset, cancellazione dei punti. L'Animator è compilato in entrambi, ma senza gruppi non ha nulla da muovere: la documentazione dice che il Solo non ha Animator.

`Common/` contiene le classi condivise con il decoder: punti, gruppi, radar 2D e 3D, OSC di base, preset, filtri.

---

## 3. Multi-AmbiEncoder_64

### 3.1 Ingressi e uscite

- **Ingresso:** da 1 a 24 canali, oppure 64 (`isBusesLayoutSupported`). Ogni canale è una sorgente mono.
- **Uscita:** da 4 a 16 canali, oppure 64. L'ordine si sceglie nelle impostazioni: 1º (4 canali), 2º (9), 3º (16), 4º (25), 5º (36), 6º (49), 7º (64). Se i canali dell'host calano, l'ordine scende da solo.
- **Formato:** ACN, SN3D (ambiX). Il codice chiama `getAmbisonicsCoefficients(..., flipDirection = true, inverseNormalisation = true)` in `Common/Point3D.h`.
- Nessun MIDI. Nessuna coda (`getTailLengthSeconds` = 0).

### 3.2 Coordinate

`Common/Point3D.h`:

- **X** = destra, **Y** = davanti, **Z** = alto. Il dato di base è sempre XYZ.
- Azimut = `atan2(x, y)`: 0° davanti, cresce verso destra (orario visto dall'alto), da 0 a 360°.
- Elevazione da −90° a +90°.

Gli assi coincidono con quelli cartesiani dell'ADM (X destra, Y fronte, Z alto). L'azimut invece gira al contrario rispetto all'ADM polare, dove è positivo verso sinistra.

**Distance Scaler** (`Common/ScalingInfo.cpp`): i parametri host vivono fra −1 e +1. Lo scaler dice a quanti "metri" corrisponde 1. Con *Infinite* la compressione è `atan(x) / (π/2)`, che proietta uno spazio infinito dentro il cubo. Valore predefinito 1,0. Cambiarlo a progetto avviato sposta tutte le automazioni (lo dice la pagina *ICST Encoders* fra gli errori comuni).

### 3.3 Sorgenti e gruppi

`Common/AmbiDataSet.h`, `AmbiGroup.h`, `AmbiSource.h`.

- **Sorgente** (`AmbiSource`): id, nome, colore, posizione, guadagno, mute, solo, flag Blauert, RMS, più uno scarto di jitter che l'Animator somma alla posizione.
- **Gruppo** (`AmbiGroup`): punto del gruppo, elenco delle sorgenti associate, **quaternione di rotazione**, **fattore di stretch**. Massimo **8** gruppi (`MAXIMUM_NUMBER_OF_GROUPS`).
- Nel Multi il "group mode" è sempre attivo: la posizione di una sorgente associata a un gruppo è **relativa** al punto del gruppo.

Posizione assoluta di una sorgente (`AmbiDataSet::getAbsSourcePoint`):

```
assoluta = rotazione(relativa) × stretch + punto_del_gruppo + jitter
```

La rotazione agisce prima, poi lo stretch. Questa è la formula che decide cosa si sente: tutto ciò che l'Animator fa passa da questi quattro termini.

Cancellare un gruppo lo disabilita soltanto, lo slot resta. Per questo l'Animator lega la timeline N allo **slot** N, non all'N-esimo gruppo attivo (`Encoder/Source/TimelineGroupBinding.h`).

### 3.4 Catena audio per blocco

`Encoder/Source/PluginProcessor.cpp`, `processBlock`. Per ogni blocco:

1. Legge il playhead dell'host. Se l'Animator è acceso chiama `animatorEngine.processAnimationAt(tempo in ms)`.
2. Copia l'ingresso, azzera l'uscita.
3. Per ogni sorgente attiva (rispettando mute e solo):
   1. calcola la posizione assoluta e la distanza;
   2. **assorbimento dell'aria**, se la codifica di distanza è accesa: passa-basso del primo ordine, `f = 20000 · exp(−0,1 · distanza · intensità)`;
   3. **filtro di Blauert**, se acceso per quella sorgente: usa Y e Z della sorgente e l'intensità globale; modo *Standard* o *Height Only*;
   4. misura l'RMS (per il radar e per l'OSC);
   5. calcola i coefficienti ambisonici dalla direzione;
   6. applica il **guadagno di distanza**, uno per W e uno per tutti gli altri canali;
   7. **Doppler**, se acceso: linea di ritardo variabile, ritardo = distanza / 343 m/s;
   8. somma in uscita con guadagno di sorgente e master, **interpolando linearmente** fra i coefficienti del blocco precedente e quelli nuovi.

Conseguenza: le posizioni si aggiornano **una volta per blocco audio**. L'interpolazione dei coefficienti evita gli scatti, ma la risoluzione temporale del movimento è la durata del blocco (512 campioni a 48 kHz ≈ 10,7 ms). In un render offline dipende dal blocco di render.

Quattro modi di codifica della distanza (`DistanceEncodingParams.h`, formule nella wiki): *Standard* (Neukom, opcode Csound), *Advanced*, *Exponential*, *Inverse Proportional*. Tutti ruotano attorno al raggio del cerchio unitario (predefinito 0,1).

### 3.5 Parametri host

Ordine di registrazione (`initializeAudioParameter`). Totale: **394** parametri.

| Indice | Parametro | Intervallo |
|---|---|---|
| 0 | `MasterGain` | −12…+12 dB |
| 1–9 | codifica di distanza: `EncodingMode`, `UnitCircle`, `dBUnit`, `DistanceAttenuation`, `CenterCurve`, `AdvancedFactor`, `AdvancedExponent`, `AirAbsorbtionMode`, `AirAbsorbtionIntensity` | vari |
| 10 + (s−1)·5 … | sorgente *s* (1–64): `X`, `Y`, `Z`, `Gain`, `Mute` | X/Y/Z −1…+1 (compressi), Gain −88…+12 dB |
| 330 + (g−1)·8 … | gruppo *g* (1–8): `GX`, `GY`, `GZ`, `G_Q0`…`G_Q3`, `G_Stretch` | GX/GY/GZ −1…+1, quaternione −1…+1, stretch 0…100 (centro in 1) |

L'indice `10 + (s−1)·5` conferma quello che usano gli script Motion Map (vedi `ICST_Zurich.md` §38).

Non sono parametri host: l'acceso/spento dell'Animator, i suoi valori, il flag Blauert, l'ordine, il Doppler. La versione LV2 non espone nessun parametro.

### 3.6 Interfaccia

Finestra principale (400 × 700, ridimensionabile; `PluginEditor.cpp`):

- in alto a sinistra **Settings** (ingranaggio) e **Help** (?);
- al centro la riga dei messaggi di stato;
- in alto a destra il pulsante **play** (Animator ON/OFF) e il pulsante **Animator** (apre la timeline);
- sotto, il **radar**: vista dall'alto (Front/Back, Left/Right) e vista laterale (Top/Bottom). I punti di gruppo sono stelle (G1, G2…), le sorgenti cerchi collegati al loro gruppo. In basso la riga con nome, A, E, D del punto selezionato e i pulsanti per raggruppare e separare.

Finestra **Settings**, cinque schede (`EncoderSettingsComponent.cpp`):

| Scheda | Contenuto |
|---|---|
| **Sources** | ordine ambisonico, Distance Scaler e *Infinite*, Master Gain, preset (save, manage…), import/export; tabella **Sources** (canale, nome, XYZ/AED, gain, colore, mute/solo, **Blauert**); tabella **Groups** (canale, nome, posizione, stretch, rotazione, numero di punti con *Edit…*, colore; menu contestuale *Reset Stretch*, *Reset Rotation*, *Apply color to sources*) |
| **Encoding** | Distance Encoding (attiva, modo, parametri, grafico, assorbimento dell'aria), Doppler, Blauert (attiva, *Standard* / *Height Only*, Intensity Factor) |
| **Radar** | scala dei punti e dei punti di gruppo, etichetta dentro il punto, centro X/Y/Z e raggio dello zoom |
| **OSC In** | ricezione sì/no, porta, *Listen for Standard OSC*, log, tabella dei messaggi personalizzati con codice JavaScript |
| **OSC Out** | *Internal* (posizioni al decoder), *External* (più destinazioni, intervallo, *Continuous*, stima del traffico) |

Scorciatoia nascosta: Ctrl+Shift+D apre una finestra di log di debug.

### 3.7 OSC

**In ingresso, sintassi standard** (`Resources/xml/osc_syntax.xml`; porta predefinita 50001, spenta di default):

```
/icst/ambi/source/aed        nome  A  E  D
/icst/ambi/source/xyz        nome  X  Y  Z
/icst/ambi/source/gain       nome  dB
/icst/ambi/sourceindex/aed   indice(da 1)  A  E  D
/icst/ambi/sourceindex/xyz   indice  X  Y  Z
/icst/ambi/sourceindex/gain  indice  dB
/icst/ambi/sourceindex/name  indice  nome
/icst/ambi/group/aed         nome  A  E  D  modo      (modo 1 = muove anche le sorgenti)
/icst/ambi/group/xyz         nome  X  Y  Z  modo
/icst/ambi/group/stretch     nome  distanza           (incrementale)
/icst/ambi/group/setstretch  nome  fattore            (assoluto)
/icst/ambi/group/rotate      nome  X  Y  Z            (incrementale)
/icst/ambi/group/setrotation/euler       nome  X  Y  Z   (assoluta, gradi)
/icst/ambi/group/setrotation/quaternion  nome  Q1 Q2 Q3 Q4
/icst/ambi/group/rotateorigin  nome  X  Y  Z  modo
/icst/ambi/distanceencoding/...   (modo e parametri della codifica di distanza)
```

**In ingresso, messaggi personalizzati con JavaScript** (`CustomOscReceiver.h`): si definisce un pattern OSC e un codice JS. L'oggetto `s` offre `path(n)`, `arg(n)`, un buffer (`getBufferValue`, `setBufferValue`) e i metodi sulle sorgenti (`setXYZ`, `setAED`, `setGain`, `setName`, `getX`…`getD`, `getAbsX`…) e sui gruppi (`setGroupXYZ`, `setGroupAED`, `rotateGroup`, `rotateGroupAroundOrigin`, `stretchGroup`, `setGroupRotation`, `setGroupRotationEuler`, `setGroupStretch`, ciascuno anche `…ByName`). Esempio dal testo d'aiuto: pattern `/path/to/source/*/xy`, codice `s.setXYZ(s.path(4), s.arg(1), s.arg(2), s.arg(3))`.

**In uscita:** *Internal* manda le posizioni al decoder (porta 50000, ogni 50 ms, formato proprietario). *External* manda a un numero libero di destinazioni; quattro formati predefiniti (XYZ o AED, per nome o per indice) e formati personalizzati con espressioni JS (`{expr, …}` sull'oggetto `p`). Dalla 4.0 si sceglie cosa mandare: tutte le sorgenti, tutti i gruppi, entrambi, oppure una selezione. La selezione è per posizione in lista: riordinare le sorgenti cambia ciò che parte.

Non esiste OSC per l'Animator: non si accende, non si legge, non si scrive da fuori.

### 3.8 Stato e preset

Lo stato del plugin è un XML (`getStateInformation`): radice `AMBISONICENCODERPLUGINSETTINGS` con versione, `EncoderSettings`, sorgenti e gruppi, zoom, e un nodo **`Timelines`** con una `Timeline` per gruppo. Salvare il progetto della DAW salva anche l'Animator.

Quattro famiglie di preset, tutte in `~/Library/ICST AmbiEncoder/`: scena (sorgenti e gruppi), `DistanceEncoding/`, `CustomOscRx/`, `CustomOscTx/`.

---

## 4. L'Animator

Documentazione ufficiale completa: `documentazione_web/11_animator.md` (con schermate in `immagini_animator/`). Qui la struttura, più ciò che la documentazione non dice e il codice sì.

### 4.1 File

| File (`Encoder/Source/`) | Ruolo |
|---|---|
| `TimelineModel.h` | modello dati: clip, tipi, lettura e scrittura XML |
| `TimelineTypes.h` | tempo in millisecondi (`ms_t` = intero a 64 bit), stato del playhead |
| `TimelineGroupBinding.h` | timeline N ↔ slot di gruppo N |
| `AnimatorEngine.h/.cpp` | motore: gira nel thread audio, una volta per blocco |
| `AnimatorMath.h` | tutta la matematica, funzioni pure condivise fra motore e anteprima |
| `AnimatorMainView.h/.cpp` | finestra: menu, barra, import/export, demo, validazione |
| `TimelineComponent.h/.cpp` | la timeline disegnata: clip, trascinamento, snap, selezione |
| `MovementClipEditor`, `ActionClipEditor`, `ActionEditDialog.h`, `CommonClipSettings.h` | editor dei clip |
| `ClipPreviewComponent.h`, `SpeedCurveComponent.h` | anteprima e curva di velocità |
| `AnimatorUndoManager.h` | annulla e ripeti |
| `ImportSceneDialog.h`, `PreferencesDialog.h` | importazione, preferenze |

Circa 13 700 righe sulle 26 100 dell'encoder: più di metà del codice dell'encoder è Animator.

### 4.2 Modello

```
Plugin
└── timelines[ ]                 una per slot di gruppo (fino a 8)
    └── TimelineModel
        ├── MovementLayer        traccia Movement
        │   └── MovementClip[ ]
        └── ActionLayer          traccia Action
            └── ActionClip[ ]
                └── ActionDefinition[ ]   più azioni nello stesso clip
```

Campi comuni a ogni clip (`struct Clip`):

| Campo | Significato |
|---|---|
| `id` | il nome mostrato sul clip |
| `start`, `length` | in millisecondi; minimo 10 ms nell'editor |
| `colour` | ARGB |
| `muted` | saltato in riproduzione, tasto M |
| `repetitions` | N cicli compressi nella durata del clip |
| `palindrome` | ogni ciclo va e torna |
| `easingEnabled`, `easeX1/Y1/X2/Y2` | curva di velocità, Bézier cubica |
| `easePerRepetition`, `easePerDirection` | a cosa si applica la curva |

Il tempo della timeline è il **tempo assoluto del progetto** in millisecondi (`getTimeInSeconds() × 1000`). Niente battute, niente tempo metronomico.

### 4.3 Traccia Movement: dieci tipi

Il movimento sposta il **punto del gruppo**; le sorgenti lo seguono. Enumerazione `MovementType`, salvata come intero:

| N. | Tipo | Percorso | Parametri propri |
|---|---|---|---|
| 0 | MoveTo (Cartesian) | retta da partenza a destinazione | – |
| 1 | MoveTo (Polar) | arco, interpola azimut, elevazione e distanza per la via più corta | – |
| 2 | Circle | cerchio attorno a un centro | `count` (giri, anche frazionari, negativo = verso opposto) |
| 3 | Spiral | cerchio con raggio che cambia | `count`, `radiusChange` (per giro) |
| 4 | Spline | curva liscia per punti (Catmull-Rom con tensione) | `waypoints`, `tension`, `closedPath` |
| 5 | Polygon | segmenti retti per punti | `waypoints`, `closedPath` |
| 6 | Lissajous | figura attorno a un centro | `freqRatioA`, `freqRatioB`, `phaseDeg`, `count`, `closedPath` |
| 7 | Rose | rosa attorno a un centro | `freqRatioA` (petali), `phaseDeg`, `count` |
| 8 | Helix | spirale che sale | `count`, `radiusChange`, `heightRise` |
| 9 | Random Walk | vagare liscio da rumore di Perlin | `count` (cicli), `randomSeed` |

Per i tipi con un centro (2, 3, 6, 7, 8, 9) il campo `targetPointGroup` **è il centro**, non una destinazione.

Dettagli che contano, dal codice (`AnimatorMath.h`):

- **Spline e Polygon percorrono il tracciato a velocità uniforme.** Il progresso si mappa sulla lunghezza d'arco, non sull'indice dei punti. I punti di passaggio **non portano tempo**: il tempo sta solo nei bordi del clip e nella curva di velocità.
- Un waypoint con `newSegment` apre un sotto-percorso: il gruppo ci salta in tempo zero.
- Circle, Spiral e Rose sono piatti: restano all'altezza del centro. Solo Helix sale.
- Circle gira in senso orario visto dall'alto con `count` positivo.
- Random Walk è deterministico: stesso seme, stesso percorso, anche tornando indietro.

**Partenza definita o ereditata** (`useStartPoint`). Con la partenza definita il gruppo salta lì all'inizio del clip e il risultato è identico a ogni passaggio. Senza, il clip parte da dove il gruppo si trova: funziona solo se la riproduzione arriva al clip senza interruzioni. La documentazione insiste: definire sempre la partenza, salvo voler concatenare i clip.

### 4.4 Traccia Action

L'azione trasforma le sorgenti **attorno** al punto del gruppo, che resta fermo. Un clip può contenere più azioni.

`ActionType`: 0 None, 1 RotationX, 2 RotationY, 3 RotationZ, 4 Stretch, 5 Jitter.

| Azione | Effetto | Dove scrive |
|---|---|---|
| Rotation X/Y/Z | ruota la costellazione attorno all'asse per il punto del gruppo | quaternione del gruppo |
| Stretch | allarga o stringe le distanze dal punto del gruppo | fattore di stretch (minimo 0,01) |
| Jitter | ogni sorgente oscilla per conto suo attorno alla propria posizione | scarto per sorgente, rumore di Perlin |

`TimingType`: 0 None, 1 AbsoluteTarget, 2 RelativeDuringClip, 3 ConstantPerSecond.

| Timing | Stretch | Rotazione |
|---|---|---|
| Absolute Target | da valore iniziale a `value`, lineare | da angolo iniziale a `value` |
| Relative During Clip | iniziale × (1 + `value` × progresso) | iniziale + `value` × progresso |
| Constant Per Second | iniziale × (1 + `value` × secondi) | iniziale + `value` × secondi |

Lo stretch relativo è **moltiplicativo**: `value = 1` raddoppia, `value = −0,5` dimezza.

Rotazione: i tre assi di un clip si sommano in un unico orientamento. Se anche un solo asse ha un valore iniziale, tutto il clip diventa assoluto e il gruppo scatta a quell'orientamento. L'asse Z ruota attorno a (0, 0, −1), come `AmbiGroup::rotate`. Le ripetizioni di una rotazione **continuano** a girare, non ripartono.

Jitter: ignora timing e valore iniziale. `value` è l'intensità (lo scarto reale è circa metà), `jitterSpeed` i cicli al secondo. Alla fine del clip le sorgenti tornano esattamente alla base.

Ruotare attorno all'ascoltatore non è un'azione: è un movimento Circle con centro 0/0/0.

### 4.5 Tempo dentro il clip

Tre trasformazioni, in quest'ordine:

1. **Curva di velocità**: Bézier cubica da (0,0) a (1,1), come nel CSS. Le maniglie stanno in [0,1], quindi il tempo non torna mai indietro e non c'è sovraelongazione. Preset: Linear, Ease In, Ease Out, Ease In-Out, Slow Start, Slow End.
2. **Ripetizioni**: N cicli nella stessa durata.
3. **Palindromo**: ogni ciclo avanti e indietro. Obbligatorio per i percorsi aperti che si ripetono (MoveTo, Spline e Polygon aperti, Random Walk).

### 4.6 Il motore

`AnimatorEngine::processAnimationAt(ms)`, chiamato da `processBlock`:

1. se il tempo è tornato indietro (loop, salto), svuota i clip attivi e ricomincia la scansione;
2. avvia i clip il cui inizio è passato, togliendo quelli finiti;
3. per ogni movimento attivo calcola la posizione e chiama `setGroupXyz(gruppo, x, y, z, true)`;
4. per ogni azione attiva calcola stretch, jitter, rotazione e chiama `setGroupStretch`, `setJitterOffset`, `setGroupRotation`;
5. aggiorna la **proprietà** dei gruppi.

Principio di progetto dichiarato in `AnimatorMath.h`: ogni valore si ricalcola da zero da (clip, progresso), mai per accumulo. Per questo salti e loop funzionano, quando la partenza è definita.

Un solo movimento e una sola azione attivi per timeline: un clip nuovo sostituisce quello in corso. La validazione segnala in rosso le sovrapposizioni.

**Animator e automazione.** Posizione, rotazione e stretch dei gruppi sono anche parametri host. Tre flag atomici per gruppo (`animatorOwnsPosition`, `…Rotation`, `…Stretch`) bloccano l'automazione quando l'Animator comanda. Quattro modi, in *File → Preferences → Automation Control*:

| Modo | L'Animator comanda… |
|---|---|
| `WhileEnabled` | finché è acceso |
| `PerLayerSpan` | dal primo all'ultimo clip, traccia per traccia |
| `CombinedSpan` (predefinito) | dal primo all'ultimo clip di entrambe le tracce |
| `DuringClipsOnly` | solo durante i clip |

Una proprietà viene presa solo se la timeline ha clip che la pilotano. L'automazione **delle singole sorgenti** (X, Y, Z, Gain) resta sempre libera: l'Animator non la tocca.

L'animazione continua con la finestra chiusa. Con l'Animator acceso i gruppi non si spostano a mano nel radar.

### 4.7 Interfaccia

Finestra **Animator** (schermata `AT-BAS-05-Animator-Overview.webp`):

- menu **File** (Add Timeline, Remove Timeline, Import, Export, Load Demo, Preferences), **Edit** (Undo, Redo, Cut, Copy, Paste, Duplicate, Delete, Select All), **View** (zoom, Auto-follow), **Playback** (ON/OFF);
- barra: Add Movement Clip, Add Action Clip, Delete, Zoom −/+, Reset Zoom, Auto-follow, e a destra ON/OFF;
- righello in secondi o millisecondi;
- per ogni gruppo un'intestazione colorata e le due tracce *Movement* e *Action*; le timeline senza gruppo sono tratteggiate e marcate *(No Source)*;
- barra di stato con l'esito della validazione.

**Edit Movement Clip** (schermata `AT-MOV-N08-Movement-Typ-Auswahl.png`), tre colonne: *Clip Properties* (nome, inizio, durata, fine, colore, Muted, Palindrome, Repetitions, Speed curve), *Preview* (vista XY e vista XZ, con punti trascinabili, *Real-world scale*), *Movement Properties* (tipo, *Show Polar Coordinates (AED)*, *Use Defined Start Position*, partenza e destinazione con il pulsante *Apply* che cattura la posizione attuale del gruppo, parametri del tipo, tabella dei waypoint).

Come leggere l'anteprima (`ClipPreviewComponent.h`): rombo verde = partenza, rombo arancione = destinazione o centro, linea azzurra = percorso, puntino chiaro = punto del gruppo in movimento. I pallini blu **non sono le sorgenti vere**: sono una formazione sintetica di tre punti attorno al punto del gruppo, che serve solo a far vedere rotazione e stretch. Con *Real-world scale* spento il cerchio non è il bordo della scena: l'anteprima ingrandisce sul clip. I pulsanti *Apply x (X); y (Y); z (Z)* mostrano la posizione attuale del gruppo e, premuti, la copiano nella partenza o nella destinazione.

**Edit Action Clip**: stesse *Clip Properties*, lista delle azioni con *Add* e *Remove*; per ogni azione *Action Type*, *Timing Type*, *Value*, *Use Start Value*, *Start Value*, e per il jitter *Intensity* e *Speed (cycles/s)*.

### 4.8 File di scena XML

Dettaglio completo ed esempio in `02_animator_formato_XML.md`. In sintesi: *File → Export → All Groups* scrive

```xml
<AnimatorTimelines distanceScaler="…">
  <Timeline>
    <MovementLayer> <MovementClip …/> … </MovementLayer>
    <ActionLayer name=""> <ActionClip …><Actions><Action …/></Actions></ActionClip> … </ActionLayer>
  </Timeline>
  …
</AnimatorTimelines>
```

L'importazione chiede, per ogni gruppo del file: *Ignore*, *Replace* (su un gruppo esistente o nuovo, tempi originali) o *Insert at Cursor* (i clip slittano al cursore). Se lo scaler del file è diverso da quello del progetto offre di riscalare posizioni, waypoint, `radiusChange`, `heightRise`.

### 4.9 Limiti

Dichiarati nella documentazione (v4.0):

- senza partenza o valore iniziale definiti, pausa e ripresa, loop e salti danno risultati diversi a ogni passaggio;
- un Absolute Target di rotazione senza valore iniziale si somma all'orientamento attuale;
- fermando a metà un clip di jitter, l'ultimo scarto resta fino al Play successivo;
- le modifiche ai clip durante la riproduzione a volte valgono solo dal Play successivo;
- i movimenti possono fermarsi fino a un blocco audio prima della destinazione;
- non è accurato al campione, non è sincronizzato al tempo metronomico;
- valori e ON/OFF non sono parametri host;
- i nomi dei gruppi non arrivano all'Animator ("Group N");
- la cronologia di annullamento si perde chiudendo la finestra;
- provato solo su REAPER 7.74–7.82, macOS arm64; Windows non provato.

Letti nel codice:

- **agisce solo sui gruppi**, quindi al massimo 8 oggetti indipendenti; una sorgente da sola si muove con l'Animator solo se sta in un gruppo tutto suo;
- nessun controllo su **guadagno**, mute, filtro o distanza come parametro a sé;
- stretch e rotazione seguono rampe lineari sagomate da una Bézier: una curva arbitraria richiede più clip in fila;
- l'elenco dei tipi di movimento è chiuso e salvato come intero: aggiungerne uno vuol dire modificare il C++ (`MovementType`, il limite nel lettore XML, `calculatePosition`, l'editor);
- nessun ingresso esterno in tempo reale: l'Animator legge solo la propria timeline.

---

## 5. Novità 4.0 fuori dall'Animator

Dalla pagina *What's New* e da *ICST Encoders*:

- **Blauert per sorgente**: colonna nella tabella Sources. Due modi, *Standard* e *Height Only* (solo asse Z, per una presentazione sferica senza fronte), più *Intensity Factor*. Il filtro colora il suono secondo le bande direzionali di Blauert per rinforzare davanti, dietro, sopra (`Common/BlauertDirectionalFilter.h`: bande a 350 Hz, 700 Hz, 1 kHz, 4 kHz, 8 kHz).
- **Doppler e Blauert** si accendono separatamente nella scheda Encoding.
- **Gruppi**: *Edit…* apre la scelta fra tutte le 64 sorgenti; menu contestuale con Reset Stretch, Reset Rotation, Apply color to sources.
- **OSC Out esterno** a più destinazioni, con scelta di cosa mandare e stima del traffico.

Il vecchio Animator a finestre di dialogo è stato tolto nella 3.2.0.5: le sue configurazioni non si leggono più.

---

## 6. AmbiDecoder, in breve

`AmbiDecoder` (prodotto `AmbiDecoder_64ch`): ingresso B-format fino al 7º ordine, uscita fino a 64 altoparlanti. Geometria degli altoparlanti (XYZ o AED), compensazione dei ritardi, pesi per ordine, filtri per altoparlante. Riceve via OSC le posizioni dall'encoder per mostrarle nel proprio radar. Il **MultiDecoder** fa girare fino a quattro decoder in parallelo sullo stesso B-format, per trattare in modo diverso anelli e livelli (Top, Mid, Bottom, Sub).

Preset di altoparlanti inclusi nel sorgente (`Resources/Presets/Decoder_SpeakerSettings/`): 48 file, fra cui 5.1.4, 7.1.4, 9.1.6, 22.2, Auro 9.1, cubi, ottagoni, cupola, e le sale ICST: **ICST Kompositionsstudio**, **ICST DOM SUB**, **ZHdK IA Space**, Notam Studio 3. I template Reaper hanno le tracce decoder già pronte per Kompositionsstudio, Labor e IA Space.

Non ho analizzato il decoder oltre questo. Le pagine sono in `documentazione_web/08_icst_decoder.md` e `09_icst_multidecoder.md`.

---

## 7. Gli altri strumenti ICST di movimento

La documentazione affianca all'Animator due script Lua per Reaper, già annotati in `ICST_Zurich.md` §38:

| Strumento | Livello | Come scrive |
|---|---|---|
| **Animator** (4.0) | gruppi, dentro il plugin | timeline propria, salvata nello stato del plugin e in XML |
| **Ambi Motion Map** v2.2 | singole sorgenti (fino a 64), 17 forme geometriche | automazioni X/Y/Z di Reaper nella selezione temporale; anteprima OSC con Python |
| **Kristall Motion Map** v2.4 | singole sorgenti su un reticolo cristallino, sequencer a passi | OSC dal vivo e automazioni; nato con Eli Stine |

Sono due piani diversi dello stesso plugin: il Motion Map scrive i parametri delle **sorgenti**, l'Animator comanda i **gruppi**. Possono convivere, perché l'Animator non tocca l'automazione delle sorgenti.

---

## 8. Punti di contatto con la mia pipeline

Questa parte è una **lettura mia**, non qualcosa che Johannes ha detto. Lui ha detto che il lavoro "potrebbe esistere dentro l'Animator": resta da chiedergli che cosa intende.

Ciò che il codice permette, in ordine di costo:

**A. Scrivere file di scena XML.** Le regole producono clip invece di automazioni. È possibile oggi, senza toccare il plugin: il formato è aperto e l'importazione gestisce scaler e posizione al cursore. **Verificato l'11 novembre**: un file scritto a mano fuori dal plugin si importa e i clip compaiono con nomi, tempi e colori giusti. Corrispondenze:

| Nella pipeline | Nell'Animator |
|---|---|
| collocazione di una voce o di una famiglia | punto del gruppo; un clip MoveTo per ogni spostamento |
| rampa che finisce sull'attacco (250 ms nel paper I3DA) | clip MoveTo di 250 ms con partenza definita, fine sull'onset |
| **apertura** (uno, bordo, molti) | **Stretch** del gruppo: da 0,01 (un punto) in su |
| orientamento della costellazione | Rotation X/Y/Z |
| micro-variazione, "simili ma non uguali" | Jitter |
| inerzia | curva di velocità del clip |

Lo stretch è il punto più interessante: è già, nel plugin, un parametro unico che porta un gruppo da un punto a una costellazione. La curva di apertura del paper "uno o molti" si scriverebbe come una fila di clip Stretch con valore iniziale definito.

Vincoli da tenere presenti: 8 gruppi; i waypoint non portano tempo, quindi una traiettoria guidata dalla partitura va spezzata in un clip per evento; niente guadagno; lo stretch scala tutte le distanze insieme e non decide la forma della costellazione, che resta nelle posizioni relative delle sorgenti (scritte a mano o via automazione X/Y/Z).

**B. Tenere le due vie insieme.** Animator per i gruppi (forma grande, apertura), automazione X/Y/Z per le sorgenti (disposizione interna). Richiede di decidere chi scrive che cosa; il plugin non lo impedisce.

**C. Un tipo di clip nuovo, in C++.** Un movimento o un'azione "guidati dai dati": una curva campionata nel tempo, oppure un'azione che cambia la disposizione interna del gruppo. È lavoro sul codice di Christian Schweizer, sotto GPL v3, e va concordato con loro. Il codice è ordinato e la matematica è isolata in funzioni pure, quindi l'innesto è localizzato.

Rispetto alla distinzione fra i due strati (ADM-OSC come spina dorsale portabile, Spat come strato esteso; `ICST_Zurich.md` §24), l'Animator è un terzo caso. Non è portabile fuori dai plugin ICST, ma il file XML è una **partitura leggibile dello spazio**, fatta di gesti con nome e durata. Questo tocca l'argomento sulle regole come notazione (TENOR 2027) e la domanda di SSMN.

## 9. Domande per Johannes

1. "Dentro l'Animator" vuol dire scrivere file di scena, oppure aggiungere un tipo di clip al codice?
2. I file XML sono un formato che intendono tenere stabile? C'è un numero di versione previsto?
3. È previsto il controllo della singola sorgente, o l'Animator resterà sui gruppi?
4. È prevista la sincronizzazione al tempo metronomico (battute)?
5. Lo stretch potrà seguire una curva libera dentro un solo clip?
6. Chi è l'interlocutore per il codice: lui o Christian Schweizer?
7. L'otto come numero massimo di gruppi è un limite tecnico o una scelta?

---

## 10. Come ho raccolto il materiale

1. `pkgutil --expand` sul pacchetto, confronto SHA-256 con i binari installati (identici).
2. `git clone` del repository e della wiki, checkout del tag `4.0.0`.
3. Lettura diretta di `PluginProcessor`, `AnimatorEngine`, `AnimatorMath`, `TimelineModel`, `AnimatorMainView`, `AudioParams`, `AmbiDataSet`, `AmbiGroup`, `Point3D`, `EncoderSettings`, `CustomOscReceiver`, `osc_syntax.xml`.
4. Scaricate 22 pagine di ambisonics.ch e convertite in testo.

5. Importazione dell'esempio XML nel plugin: fatta da Lorenzo l'11 novembre, riuscita.

Non fatto: ascolto dell'esempio in riproduzione, confronto con la demo esportata, analisi del decoder, video della documentazione (elencati nel README).
