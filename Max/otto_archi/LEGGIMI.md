# Otto archi

Synth in Max 9: 8 oscillatori con morph della forma d'onda e uno Slop che porta le voci dall'unisono, attraverso una deriva casuale, ai gradi di una scala microtonale. Ogni voce ha la sua uscita, per lo studio ICST: 8 voci = 8 sorgenti dell'AmbiEncoder.

**File:** `otto_archi.maxpat` (si apre in Presentation Mode), `otto_archi.genexpr` (il suono, incorporato nel `gen~`), `otto_archi.js` (scala, gradi, registro dei parametri, registrazione), `make_patch.py` (rigenera la patch dopo una modifica al `.genexpr`), `prototipo.py` (stesso suono in Python, per le verifiche), `prove/` (esempio e anteprima).

## Controlli

| Controllo | Che cosa fa |
|---|---|
| Morph | forma d'onda: sinusoide → triangolo → dente di sega → quadra, a volume costante |
| Spread | sposta ogni voce lungo il Morph e la Brillantezza: timbri diversi fra le voci |
| Brillantezza | passa-basso a 12 dB/ottava che segue l'altezza |
| Arco | rumore d'arco, più forte in una parte del periodo |
| Fondamentale Hz | altezza dell'unisono (predefinita: Fa 174,6 Hz) |
| Slop | 0 unisono; fino a 0,45 deriva casuale lenta (fino a ±60 cent); da 0,45 a 1 le voci scivolano sui gradi della scala |
| Ambito | quanto si aprono le voci sulla scala, in ottave, centrato sulla fondamentale (0 = grappolo di gradi vicini) |
| Vibrato | vibrato con velocità diversa per voce (4,6–5,8 Hz) |
| Vita | piccole instabilità di altezza e di ampiezza |
| Suona, Attacco, Rilascio | inviluppo; ogni voce entra un po' prima o dopo |
| Volume, Larghezza | livello; larghezza del solo mix stereo d'ascolto |
| Uscite separate | spento: mix sui canali 1–2; acceso (BlackHole): voci sui canali 1–8, mix su 9–10 |
| Carica .scl | scala Scala; senza file vale 24-EDO |
| Nuovo caso | nuove derive, fasi, velocità del vibrato, scarti di timbro e di attacco |

## Registrare

Accendi l'audio con l'altoparlante, poi il toggle REGISTRA. In `registrazioni/` escono tre file con data e ora:
- `_voci.wav`: 8 canali, uno per voce (float 32 bit);
- `_mix.wav`: lo stereo d'ascolto;
- `_parametri.csv`: ogni movimento dei controlli con il tempo dall'inizio, la scala e i gradi (serve al protocollo: parametri noti).

## In REAPER, per lo studio

1. Trascina `_voci.wav` nel progetto ICST, seleziona l'item ed esegui l'azione *Item: Explode multichannel audio or MIDI items to new one-channel items*: escono 8 tracce mono.
2. Mettile al posto delle tracce sorgente del modello ICST (invio mono all'encoder, Source 1…8).
3. Protocollo, blocco 6: per i passaggi di controllo scrivi **prima** l'automazione dello spazio a mano, con il pannello *timbro e spazio* chiuso; poi Applica.

Lo strumento *timbro e spazio* misura il timbro senza l'altezza: con Spread a 0 le 8 voci gli sembrano uguali, anche se lo Slop le ha aperte sulla scala. Lo Spread decide quanto la regola ha da leggere.

## Dal vivo in REAPER con BlackHole 16ch

1. **Configurazione Audio MIDI:** BlackHole 16ch con il **volume master al massimo** in ingresso e in uscita (il 30 novembre era a −40 dB e in REAPER arrivava tutto bassissimo; si abbassa se BlackHole diventa l'uscita di sistema e si usano i tasti del volume). Stessa frequenza di campionamento per Max, BlackHole, Audient e aggregato.
2. **Max:** Options → Audio Status → Output Device *BlackHole 16ch*, Sampling Rate 48000. Nella patch accendi **Uscite separate**: voci sui canali 1–8, mix su 9–10. Da qui Max non suona più dagli altoparlanti: si ascolta da REAPER, già spazializzato.
3. **Dispositivo aggregato** (REAPER usa un solo dispositivo audio): in *Configurazione MIDI Audio* → **+** → *Crea dispositivo aggregato*, nome "Audient + BlackHole". Spunta **prima l'Audient iD44, poi BlackHole 16ch** (l'ordine decide i numeri dei canali). *Sorgente clock*: Audient iD44. *Correzione deriva*: solo su BlackHole 16ch. Formato 48 kHz.
4. **REAPER:** Preferences → Audio → Device: *Audient + BlackHole*, *Request sample rate* 48000. Uscite 1–2 = Audient (cuffie); i canali di BlackHole sono gli **ingressi 23–30** (l'iD44 occupa gli ingressi 1–22). Max resta in uscita su BlackHole 16ch, canali 1–8.
5. **Tracce:** nelle 8 tracce sorgente del modello ICST scegli come ingresso *Mono* 23, 24 … 30, arma la registrazione e accendi il monitoraggio. Gli invii all'encoder restano quelli del modello.

**Ascolto in cuffia da REAPER.** L'encoder ICST scrive Ambisonics di 7° ordine, 64 canali, AmbiX (ACN, SN3D). Nel progetto `ICST Setup.RPP` la catena è: tracce sorgente → *Multi-AmbiEncoder* → *Bformat-Master* → *ICST-Decoder* → master (2 canali) → uscite 1–2. Sulla traccia *ICST-Decoder* però c'è un *AmbiEncoder_64* (AU), non un decoder. Per le cuffie:
1. FX della traccia *ICST-Decoder*: metti in bypass l'*AmbiEncoder_64* e aggiungi **BinauralDecoder (IEM)**. Nella sua testata: ordine 7th, normalizzazione **SN3D**.
2. Nell'app iD controlla che le cuffie dell'Audient ascoltino le uscite 1–2.
3. In studio, all'ICST: bypass del BinauralDecoder e decoder per altoparlanti.

Per lo studio, se registri in REAPER accendi insieme anche Registra in Max: il `_parametri.csv` (i parametri noti del protocollo) parte da lì. Lo strumento *timbro e spazio* lavora sugli item registrati, non sull'ingresso dal vivo.

## Stato

Verificato fuori da Max (30 novembre 2026): il prototipo Python dà le forme d'onda giuste (quadra solo armonici dispari, dente di sega −6 dB al secondo armonico), volume costante nel Morph, unisono a Slop 0 e gradi esatti a Slop 1 (errore < 0,5 cent), nessun valore non numerico con tutti i controlli al massimo. La logica della scala è provata in JavaScriptCore con un file .scl vero. **Mai aperta in Max:** il `gen~` deve compilare (eventuali errori compaiono nella finestra del `gen~` e nella Max Console).
