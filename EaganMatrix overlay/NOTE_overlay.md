# Overlay per EaganMatrix: protocollo e anatomia di Motif Lite

12 ott 2026. Base per scrivere un overlay proprio.

## Cos'è un overlay

Un'interfaccia esterna ("skin") che pilota un preset EaganMatrix via USB-MIDI esponendone solo una parte: macro, pokes di formula e di matrice, grafici. Haken li pubblica come patch Max open source (Ratio, Jenny, Ishango Bone); terzi li vendono (Loris, Motif Lite, Electra One). Firmware consigliato ≥ 10.52; Motif Lite chiede ≥ 10.77 su Haken, 10.52 su Osmose.

Fonti: hakenaudio.com/overlays; header ufficiale `reference/HakenMidi.h` (rev. 2026, preso dal repo MIT pachde-CHEM, `src/em/HakenMidi.h`).

## Protocollo in breve

- **Ch1**: macro. i–vi = cc12–17 (0..1, 14 bit con cc86 opzionale prima). m7–m48 = cc40–63 e cc102–119 preceduti da cc86 (lsb); m49–m90 stessi cc preceduti da cc97. m7–m90 bipolari, zero = 0x2000.
- **Ch2–16**: note MPE+. X = pitch bend ±96 semitoni, Y = cc74, Z = channel pressure, cc87 = 7 bit bassi del valore successivo.
- **Ch16**: configurazione.
  - `cc116` ping (valori alternati 85/42), risposta `cc118` pong.
  - `cc109` ccTask: 16 configToMidi (preset corrente), 79 loadsToMidi (anche i preset futuri), 32 userToMidi, 39 sysToMidi, 52/53 preset prec./succ., 22 testo di controllo.
  - Preset: `cc0` categoria, `cc32` hi, program change lo (ch16); salvataggio con `cc112` al posto del program change.
  - Stream: `cc56 n` seleziona, i dati arrivano a coppie come poly aftertouch su ch16 (`AF a b`), `cc56 127` chiude. 0 Name, 1 ConText, 16/17 MacroHi/Lo, 19 Form_Poke, 20 Mat_Poke, 21–23 Graph_Poke.
  - Poke di formula: `cc34 <formula>` (FormSel), poi `cc56 19`, poi coppie `AF id valore`.
  - Matrice: `cc40` riga, `cc41` colonna, `cc44` valore (formula A..V'); `cc45` ccMatOp (124 matRefresh, 109 matNoRefresh).
- Testo di controllo: `i=Nome ii=Nome …`, il suffisso dopo `_` è un valore; `A=` autore.

## Motif Lite (Clément Roussillat)

App standalone Max 8.6.5. La patch è in `Contents/Resources/Motif Lite.mxf`: una collective di 18 patcher JSON leggibili, circa 7.500 oggetti. Accanto c'è `Motif Lite.mid`, il preset EaganMatrix associato (firmware 10.73, `A=C.Roussillat`).

Struttura:
- `p EM_MIDI_Communication` (1.161 oggetti): il nucleo derivato dall'Haken Editor ("This is the only place in the Editor where…"). Contiene ReceiveStreamData, TransmitStreamData, BankHiLoPgmIn/Out, FirmNumAndSysIdent, MessageBar (cc109), Periodic Request (ping), FileIO (archivi .mid), toContinuum/fromContinuum con log.
- `p MidiCentralOUT`: un solo router. Ogni widget manda un messaggio testuale e il router lo formatta in MIDI:
  - `m <n> <v14>` macro 14 bit (split 48 → cc86 o cc97, poi `& 127` e `>> 7`);
  - `i <n> <v>` macro 7 bit;
  - `fpoke <formula> <id> <v>`;
  - `mpoke <id> <v>`;
  - `direct <conn> <col> <row>` patch della matrice, con emulazione di mouse down/up (ccMatOp 116/127);
  - `graph <g> <slider> <v>`.
- `p MidiCentralIN`: rimette insieme le macro a 14 bit in arrivo (coll IDmacros86/97).
- `p formulaPokesRequest`: dopo matRefresh legge i poke di formula per sincronizzare l'interfaccia, poi manda matNoRefresh per non saturare il MIDI (altrimenti "Reduce Poly").
- Interfaccia: 25 `Macro knob.maxpat` (argomenti: macro m10–m34, default, min, max, dimensione, gruppo random, range random) in 7 gruppi (transient, sampling, spectrum, pulse, disto, fx, motif) + master m31; un pulsante random per gruppo e uno globale; Seed; Int per bpm, length e division; NNknob per il range attivo (formula 12, poke 118/119 = LoW/HiW); quantizzazione e scala.

Morale per un overlay proprio: preset dedicato + macro m7–m90 come superficie di controllo + qualche poke di formula; il "comporre" sta nel preset, l'overlay ne espone i gradi di libertà (vedi [[research_framework_three_levels]]: L1 patch design).

## Ratio (Haken, open source, `~/Downloads/Ratio 20250226`)

Patch Max sorgente, non standalone: `Ratio.maxpat` (718 oggetti), 6 bpatcher `_Control *.maxpat`, preset `Ratio.mid`, snapshot `pattrstorage` in `ratio.json`. È il modello più semplice: **solo trasmissione**, niente lettura dello stato del device.

- `p MidiOutput` ha quattro ingressi `send/receive`:
  - `---txMacro <valore -1..1> <macro#>` → MasterTranslator (macro# → cc, cc86 per 1–48, cc97 per 49–90) → `scale -1 1 0 16383`, poi `& 127` su cc86/97 e `>> 7` sul cc della macro, ch1;
  - `---txCtl1 <valore> <cc>` → ctlout ch1 (recirculator cc20–24/95/96, EQ tilt cc83–85, compressore cc90–93, round initial cc28);
  - `---txCtl16 <valore> <cc>` → ctlout ch16 (per lo più `cc34` FormSel prima di un poke);
  - `---txPoke <stream> <id> <valore>` → `cc56 stream` su ch16 + `midiout 175 id valore` (0xAF = sData).
- Esempi di poke: formula C interpolazione `19 48` e `19 82` (primario/secondario); persistenza formula I `19 63`/`19 81`; reluctance formula F `19 96`; tipo osc/filtro `20 72..76`; round mode `20 10`; tipo recirculator `20 62`; IR della convoluzione `26 4..7`.
- I bpatcher: `_Control Small 01` (manopola macro con zona morta ±0.05 e curva `pow`), `_Control Scaler 01`, `_Control Slider 01` (cc ch1), `_Control Large Dual`, `_Control SG Main` (forma e fase dello shape generator per formula, poke 19 117/50).
- Anti-flood: `speedlim 100` + `change` + `del 1000` sui poke continui.

Ratio = modello per un overlay Max leggero; Motif = modello per uno che sincronizza lo stato (legge macro e poke dal device).

## Strumenti

- `reference/decode_preset_mid.py <file.mid>`: legge un preset/archivio EaganMatrix e stampa cc, stream e poke.
- Estrazione dei patcher da una `.mxf`: cercare `{\n\t"patcher" : ` e fare raw_decode JSON (script nella sessione del 12 ott).

## Haken Editor 10.80 (`~/Desktop/Haken Editor 1080`, analizzato 13 ott)

Contenuto: `Haken Editor.app` 10.80 (JUCE/C++, non Max: niente patch da riusare; il nucleo `EM_MIDI_Communication` di Motif viene dal vecchio editor Max); firmware 10.80 per tutti i device (`ContinuuMini 1080.ldr`); 615 preset di sistema per ContinuuMini in `Firmware/SysPresets/ContinuuMini/`; `User Guides/` con **EaganMatrix Overlay Developer's Guide** (192 pp., 22 set 2026, fw 10.77+, Eagan, Haken, Duquesne, Kram), HakenMidi.h aggiornato (ora copiato in `reference/`), EaganMatrix User Guide, Cookbook, Loris Guide; `Tutorials/Simple FM Tutorial.mid` (una macro: `i=Depth`).

Punti della guida che contano per noi:
- **Processo:** prima il preset (nell'Editor) che espone macro m7–m90 su W, X, Y, Z, ancillari e blend; poi una tabella di tutte le macro e cosa controllano (§5.2.5); poi l'overlay. L'overlay può essere solo trasmissione; la lettura serve per nomi, preset, stato.
- **Macro:** l'overlay manda sempre −1..+1 (0..16383, 8192 = 0); il valore reale dipende dalla scala di W nella formula: l'overlay deve tenerne traccia. Valore negativo su W scalato 0..1 dà W negativo: offset iniziale 8192. Valori esatti servono solo per gli zeri (mute).
- **Avvio (dal 10.77):** mandare `ch16 cc45 124` (matRefresh) per avere l'uscita MIDI completa, poi `ch16 cc109 16` per la configurazione corrente; `cc45 109` per spegnerla.
- **Riconoscere il proprio preset:** dal nome fisso, oppure da un marcatore messo **alla fine** del testo di controllo (all'inizio va la categoria). Formato testo: `i=Nome_Basso_Alto ii=… C=categorie A=autore`.
- **Editor e overlay non insieme** (almeno su PC chi apre per primo la porta USB la tiene).
- **Preset autonomo:** deve suonare anche senza overlay (salvato come user preset per il concerto).
- **Mobile View** usa m70–m90 (m70 = −0.9375 attiva il modo XYZ): evitarle nel nostro preset o rinunciare alla Mobile View.
- **Debug:** nell'Editor JUCE, Midi and Global Settings → Console Log, Midi Log Off, Filter On, Hardware Log On: si fa l'azione nell'Editor e si legge il MIDI da copiare nell'overlay.
- **Continuum vs Osmose:** Y e Z codificati diversamente; per noi solo Continuum.

**Due strati su L e R: confermato dal manuale EaganMatrix.** Le colonne Master **L e R** scavalcano la sezione master (niente compressore, saturazione, riverbero): uscita asciutta e separata per canale. Le colonne SL/SR passano invece per la sezione master stereo (compressore/tanh → convoluzioni → recirculator), che mescola. La guida overlay ha un esempio con WaveBank indipendenti a sinistra e a destra. Attenzione: il manuale segnala possibili perdite fra SL e SR (da verificare anche per L/R).

**Preset per la verifica tecnica (classi):** archi/bowed (Harmonic Viol, Bowed BiqBank, Kinetic - Bowed Waveguide, Rub String…), percussioni (Resonant Drum 1/2, Extended Karplus Drum, BassDrum Kick), FM semplice (Simple FM Tutorial).

## Forme d'onda e Minimoog (13 ott)

- Forme d'onda discrete solo nei **WaveBank**: banco A e banco B (`idBankA` 91 / `idBankB` 92 = 5 → WaveBank). Forma con poke di matrice `cc56 20`, poi `AF 99 n` (banco A) o `AF 98 n` (banco B): 0 dente di sega, 1 quadra, 2 triangolo, 3 quadra LeCaine (questa richiede altra programmazione). Massimo due oscillatori a forma selezionabile.
- Oscillatori DSF / DSF integrato: niente forme discrete, "spectral balance" continuo (0 seno → 0,8 circa dente di sega); la guida consiglia una manopola "timbro". Tipo con poke 72–76 (0 DSF, 1 integrato; 5 LPF, 6 HPF, 7 BP, ecc.).
- Ottave discrete (32'–2') come nella guida §6.5.2: l'overlay manda solo i valori esatti della macro.
- **Preset di prova già pronto:** `Analog ADSR.mid` (ContinuuMini): WaveBank A e B + LPF (filtro 2) + inviluppo; macro i Filter, ii Res, iii Attack, iv Decay, g1 EnvDepth. Variante `Diatonic Cluster Saw/Triangle`: stesso preset, cambia solo `99`.

## Un overlay "tipo Loris": analisi spettrale → EaganMatrix (13 ott, studio di fattibilità)

Fonti: Loris User Guide (Duquesne 2025, 127 pp., nella cartella dell'Editor), HakenMidi.h 10.80.
- **Formato:** un'analisi = 512 fette × al massimo 64 parziali, con rumorosità per parziale (modello bandwidth-enhanced di Fitz & Haken). 40 slot in flash (4 decadi da 10), restano dopo lo spegnimento, non si possono rileggere dallo strumento. Campioni ideali 2–4 s, massimo 10 s (le fette sono sempre 512).
- **Codifica (HakenMidi.h, ccTask startData 18):** intestazione di 16 byte (slot 1..40, data 00yymmdd, lunghezza 131088, CRC con formula data) + 512 frame da 256 byte: 64 frequenze log a 16 bit (`nn = v · 0.002746582 − 43.234424`; la prima è nnRef), 64 ampiezze log a 7 bit (`amp = (exp(v · 0.0812294) − 1) / 65536`; ≥ 0x80 = fase con ampiezza zero), 64 rumorosità. Due byte per messaggio `dData00..11` (0xA8–0xAB: i bit alti stanno nello status). Fine con ccTask 20. Handshake di ping obbligatori durante i download.
- **Preset:** banco A o B in modo Additive (`idBankA/B` = 10), decade con `idSSetA/B` (64/65: 1–4), copia di slot con poke 126/127, nomi delle analisi via stream 27 + cc57.
- **Workflow ufficiale (Loris Synth/Loris Lite, Max):** carica campione → analisi → canalizzazione a 64 parziali (conserva le formanti) → estrazione → salva `nome-AnalysisN.mid` (MIDI non standard) → "Send to EM" in flash (LED giallo, percentuale). "Analysis Drop" carica un file salvato. La configurazione dell'overlay sta nel preset stesso (Case 2), riconosciuto da un marcatore.

**Strada proposta (sicura):**
1. Provare **Loris Lite** (gratuito) con i propri suoni: capire cosa rende bene.
2. Convertitore Python (loristrck già nel venv ADM) → stesso formato di file; verificato decodificando un file prodotto da Loris Lite e ricodificandolo identico. Caricamento in flash con il **Drop di Loris Lite**, non con codice nostro (niente rischio sulla flash all'inizio).
3. Overlay Max per un preset additivo nostro: slot, scansione delle fette (X/Y/Z o shape generator), equilibrio parziali/rumore, due banchi additivi su L e R, salvataggio come user preset con nome.
4. Download diretto da codice nostro solo se serve davvero.

### Formato delle analisi: decifrato e verificato (13 ott)
Modulo `loris/em_analysis.py` (`read`, `encode_raw`, `write`, `crc32`). Prova: i 6 file gratuiti di Loris (`~/Desktop/loris synth/Analysis and presets/Analysis/`) letti e riscritti **identici al byte**. Immagine di controllo: `loris/analisi_esempio.png` (Ahaa: armonici puliti con glissando verso la fetta 200; Gong: parziali inarmonici, acuti che decadono).
- **Errore nell'header Haken:** in `dData01/10` il bit 0 dello status porta il bit alto del **secondo** byte, il bit 1 quello del **primo** (il commento dice il contrario). Con la correzione il CRC torna.
- Intestazione: slot (32 bit BE) | `0x40` + data BCD yymmdd | 131088 | CRC (parole a 32 bit big endian, seme 0xAA5555AA, rotazione a sinistra di 1).
- Fetta: [0:64] ampiezze, [64:128] rumorosità, [128:256] 64 frequenze a 16 bit big endian.
- File MIDI: formato 0, 480 tick/qn, nessun running status; `cc109 18`; 8 coppie di intestazione; pausa 3276 tick (portata da `B8 08 40`); dati a delta alternati 1/2 tick; `cc110 n` (percentuale) a fine fetta quando `fette·100 > n·512`; `cc109 20`; `B8 08 40` dopo 1000 tick; fine traccia dopo 10 tick. Durata dell'invio circa 107 s.
- Preset overlay di Loris: testo di controllo che **inizia** con `ovl=LorisCycle` / `ovl=Loris1Shot` (marcatore), banco A Additive (`91:10`), decade `64:1`; macro i start, ii length, iii SetSelect, iv Speed, v formant, vi DevFreq, m16 formant tracking, m18/19 FM.
- Ancora da capire: significato preciso del byte di rumorosità; cosa conta nelle frequenze dei parziali ad ampiezza zero; il "nnRef" citato nell'header.
- Prossimo passo tecnico: convertitore dalla nostra analisi (loristrck) a 512 × 64: ricampionare nel tempo, assegnare i parziali ai 64 canali (armonici per i suoni intonati, per ampiezza per quelli inarmonici, come "Raw"), mappare la bandwidth sulla rumorosità.

### Convertitore audio → analisi EaganMatrix (13 ott)
`loris/em_from_audio.py suono.wav --slot N [--start s --dur s] [--res 30] [--min 8]`: loristrck → 512 fette → 64 canali come nelle analisi Raw (un canale segue un parziale per tutta la durata, poi viene riusato; si tengono i più energici, nel canale libero con la frequenza più vicina) → ampiezza max = 115 → rumorosità = A·√bw (ipotesi) → file .mid + anteprima WAV (risintesi semplificata) + rilettura di controllo.
- Studio dei file ufficiali: nelle Raw i canali sono continui (salto mediano 1–3 c) e riusati; ampiezza max 109–121; rumorosità − ampiezza: voci −3..+4, Raw −21..−30.
- Prima prova: strato tonale di clip 1, 1,6–6,0 s → `prove/clip1_tonale-Analysis11.mid` (slot 11). Confronto delle impostazioni: res 30 Hz, min 8 fette = 96% dell'energia, parziali in media 290 ms (con min 3: 99,7% ma 180 ms, più frammenti). Immagine `prove/clip1_tonale_confronto.png`; anteprime con e senza rumore. Nella nostra analisi rumorosità − ampiezza = −10.
- Da verificare sullo strumento: accettazione del file nostro (prima con `Nnaa-Analysis10.mid`), resa della rumorosità, frammenti negli acuti 2–5 kHz.
- **Fetta 0 e nnRef (13 ott):** in tutte le analisi ufficiali la fetta 0 è muta e la sua frequenza del canale 0 è l'altezza di riferimento (Nnaa 74,04 = fondamentale; Corno 48,10/48,12; Sarrar 60,02/59,99); nelle Raw del Gong vale 0 (nessuna altezza). Il convertitore ora fa lo stesso.
- **Modo armonico** (`--mode auto|harmonic|raw`): fondamentale per fetta con pYIN, canale k = armonico k+1 (tolleranza 60 c), canali spenti sulla frequenza armonica teorica, riferimento = mediana della fondamentale (o `--ref`).
- `prove/flauto-Analysis12.mid` (slot 12): flute.wav intero, 8,24 s (16 ms per fetta), do5, riferimento 523,4 Hz, 37 armonici; confronto in `prove/flauto_confronto.png`. `clip1_tonale-Analysis11.mid` rigenerato con fetta 0 muta (Raw, riferimento 0).
- **clip 1.wav intero (11,7 s > 10 s):** diviso al confine di sezione 8,2 s → `prove/clip1_A-Analysis13.mid` (0–8,2 s, 16 ms per fetta) e `prove/clip1_B-Analysis14.mid` (8,2–11,7 s, 6,9 ms), entrambi Raw; confronto `prove/clip1_confronto.png`.
- **Modo automatico più severo:** armonico solo se ≥ 80% dell'energia dei parziali cade sugli armonici 1..64 (±25 c). Flauto 100%, clip 1 29–36% (pYIN aveva dato "voiced" 0,68 su una massa grave a 76 Hz: falso positivo).
- `prove/violoncello-Analysis15.mid` (slot 15): cello.wav, la2 110 Hz, 4,15 s, 8 ms per fetta, armonico (96%), 64 armonici = taglio a 7 kHz.
- **Violoncello "metallico e tagliato" (ascolto di Lorenzo, 13 ott).** Misure: il file è coerente (rumore tra gli armonici nell'anteprima simile all'originale sopra 1 kHz, −36 contro −25 dB sotto 1 kHz; rumorosità−ampiezza −8, fra voci −4..+2 e corno −42). Ipotesi: (1) l'arco = rumore largo + risonanze del corpo, che 64 parziali stabili con un po' di rumore ciascuno rendono male ("non è campionamento", guida Loris); (2) trasponendo lontano dal la2 si spostano anche le risonanze del corpo: Loris Pro conserva le formanti con la canalizzazione, il nostro file no, quindi i controlli formant dell'overlay possono non funzionare; (3) il Mini ha meno potenza DSP (la guida Loris parla di polifonia da espandere su Mini/Micro), forse rende meno parziali; (4) codifica della rumorosità ancora ipotetica. Varianti per il confronto: slot 16 senza rumore, 17 rumore ×3, 18 solo 32 parziali (opzioni `--noise`, `--maxpart`).

## Zona bassa per i controlli, note dal do centrale in su (18 ott, domanda di Lorenzo)
Fonti: HakenMidi.h 10.80, Continuum User Guide (p. 10, 22, 112, 127, 208, 211–212), EaganMatrix User Guide p. 94, Overlay Developer's Guide §6.11 (p. 102–103).
- **Estensione del Mini:** note 52–80 (`nnLowMini`/`nnHighMini`). Con il taglio a 60: 8 semitoni sotto (52–59, mi–si) per i controlli, 21 sopra (60–80, do–sol#) per suonare.
- **La modalità split non vale per il Mini** ("Split modes do not apply to the ContinuuMini"). `SplitIntH` (= 5, suono interno sopra, solo MIDI sotto) esiste solo sui Continuum grandi.
- **Strada 1, senza computer:** taglio con gli intervalli W delle formule (Developer's Guide §6.11):
  - `formulaPoke(f, 118, 60)` + `formulaPoke(f, 124, 0)`: la formula suona da 60 a C9;
  - `formulaPoke(f, 124, 1)`: torna al campo intero.
  
  Dipende dal preset: vanno toccate tutte le formule W che fanno suono.
- **Strada 2, con Max come smistatore:** si stacca la superficie dal DSP (routing, p. 112). Max riceve tutte le dita, rimanda al DSP solo quelle da 60 in su (stessi messaggi MPE+, canale per canale) e usa quelle sotto 60 come controlli. Non dipende dal preset; aggiunge un giro USB (pochi ms, da misurare).
- **Limiti del Mini:**
  - è a due dita (duo-tactic): una mano sui controlli e l'altra sulle note dà una melodia monofonica;
  - la pressione Z è comune alle due dita (un'unica piastra), quindi la Z della mano sinistra si somma al volume della nota;
  - la Y si restringe verso le estremità, cioè proprio nella zona 52–59.
  
  Per i controlli resta affidabile soprattutto la X: tocco su un semitono = pulsante (8 scelte), dito che scorre = cursore. La leva del Mini (p. 208) e i pedali sono controlli in più.
- **Senza computer (18 ott):** il taglio a 60 con gli intervalli W si salva nel preset, perché gli intervalli sono una proprietà delle formule. Si fa una volta nell'Editor (Zone Note / Zone Octave della formula; nell'Editor la nota 60 si chiama "C5") e si salva in uno dei 16 user preset. Però:
  - la Touch Area NON esiste sul Mini (Continuum User Guide p. 20; Preset Cookbook p. 22);
  - ogni dito è una voce indipendente: un dito sotto 60 non può modulare la nota sopra. L'unico ponte è la media di tutte le dita nella sezione master, che mescola i due diti e quindi non è affidabile.
  
  Senza computer la zona bassa può avere un **secondo suono** (bordone a sinistra, melodia a destra: l'uso a due dita suggerito dalla guida, p. 212), non fare da controllo. Controlli senza computer: pedali sulla presa Ext (assegnabili alle macro), leva, Y e Z del dito che suona.

## Archita enarmonico (18 ott): preset + griglie, in `archita/`
- Griglie utente 80–87:
  - download: ch16 cc109 = slot, sei cc38 per punto (from 3 byte + to 3 byte, nnnnnnn.14 bit), sei zeri finali, cc109 101 (gridToFlash);
  - nel preset: ch16 cc51 = slot, cc25 Round Rate, cc28 Round Initial.
- **Trappola:** un punto 0,0 → 0,0 sono sei zeri e il Mini lo legge come fine della griglia. Si scartano i punti sotto 0,5.
- Preset da Diatonic Cluster Triangle: riga 0 (rumore) → colonne 21 e 24 (ingressi dei filtri 4 e 5) a 0,06 (ccMatDecHi 6 + ccMatVal 49). È un uso comune nei preset di sistema.
- Il formato vecchio (canale 15, testo in channel pressure, es. Analog Overload) non è stato toccato.
- python-rtmidi non si installa su Python 3.13 (nessuna wheel): l'invio si fa con Max (seq → midiout).
- Mapping Mini con la griglia 80: tasto 52 = 104,7 Hz, 60 = 261,6, 67 = 523,3, 80 = 1674 Hz.
