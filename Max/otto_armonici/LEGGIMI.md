# Otto armonici

Strumento additivo in Max 9 per lo studio ICST: 8 voci risuonano gli armonici di due campioni (A e B) come oscillatori stabili. **Nessun grano, nessun ciclo, nessun battimento**: lo spettro segue il file lentamente (Posizione + Scorrimento, levigato dalla Lentezza) e il Morph passa dalle ampiezze degli armonici di A a quelle di B. Nato il 30 novembre 2026 perché con i grani (anche in fase e con l'intonazione appiattita, `../otto_nastri/`) il violoncello conservava saltelli di ~2,3 dB. Scala, Slop, Strike, uscite separate, BlackHole e cuffie come negli altri strumenti (`../otto_archi/LEGGIMI.md`). I buffer hanno il prefisso `oa_`: Otto nastri e Otto armonici possono stare aperti insieme.

**File:** `otto_armonici.maxpat`, `armonici_sintesi.genexpr` (gen~ di sintesi), `otto_armonici.js` (campioni, nota, intonazione, armonici, scala, registro, registrazione), `make_patch.py`, `prototipo.py`, `prove/`. Il gen~ d'uscita è quello di Otto nastri (`../otto_nastri/nastri_uscita.genexpr`), con la compensazione spenta.

## Analisi al caricamento

1. nota del file (YIN, nello script) e livello portato a −12 dBFS efficaci;
2. FluCoMa, in catena e su un thread a parte (`@blocking 0`, Max resta libero): `fluid.bufpitch~` (intonazione, YIN 4096/256) → `fluid.bufsinefeature~` (i 128 picchi sinusoidali più forti per finestra di 4096 ogni 2048, frequenza e ampiezza interpolate; buffer `oa_X_sf`, `oa_X_sm`) → `fluid.bufloudness~` (RMS della stessa finestra, senza K-weighting; `oa_X_ld`) → messaggio `altezze X` allo script;
3. lo script pulisce l'intonazione e assegna i picchi: per k = 1…32 il picco più forte entro ±3 % (almeno ±2 bin) da k volte la nota locale; quota di rumore = 1 − potenza degli armonici (somma di a²/2) / potenza della finestra. Nel buffer `oa_X_harm`, 33 valori per finestra.

Accanto al nome del file compare *analisi degli armonici…* finché l'analisi non finisce.

**Perché così (30 novembre 2026, sera).** In Max i campioni non si caricavano. Causa più probabile, ricostruita senza vedere la Max Console: nella prima versione la FFT la faceva lo script. Il [js] di Max è SpiderMonkey 1.8.5 (`libmozjs185`, del 2011): con un file di 70 s (*Alva noto2.wav*) servivano già 5,7 s in JavaScriptCore, molti di più in Max, e Max restava bloccato, due volte di fila perché il ripiego a 1,5 s rilanciava l'analisi (ora corretto). Inoltre `fluid.bufpitch~` di serie lavora sul thread principale (`@blocking 1`). Ora lo script impiega 0,17 s sullo stesso file.

Verifiche della versione nuova (CLI FluCoMa 1.0.10 al posto degli oggetti): ampiezze degli armonici uguali alla versione con la FFT entro 0,5–1 dB (violoncello fino al 32°, flauto fino al 16°; più alte di poco perché il picco interpolato non perde il guadagno fra un bin e l'altro); oltre il 16° del flauto la vecchia leggeva il fondo di rumore a −65 dB sotto la fondamentale, ora 0. Con 64 picchi ordinati per frequenza mancavano gli armonici alti del flauto: servono `@order 1` e 128 picchi. La quota di rumore è un po' più alta (violoncello 0,064 → 0,096, flauto 0,005 → 0,016) perché la vecchia contava come armonico anche il rumore attorno agli armonici assenti: a parità di cursore Aria il soffio sale di circa 2 dB sul violoncello e 5 dB sul flauto. `fluid.bufloudness~` senza K-weighting dà l'RMS meno 0,691 dB (verificato con sinusoidi e rumore), lo script lo compensa.

## Controlli

| Controllo | Che cosa fa |
|---|---|
| Morph, Spread | dalle ampiezze di A a quelle di B (interpolazione in dB); Spread sposta per voce morph, punto di lettura e brillantezza |
| Armonici | quanti armonici suonano (1–32) |
| Aria | rumore moltiplicato per la somma degli armonici (sincrono col periodo), dosato sulla quota misurata nel campione |
| Posizione, Scorrimento, Freeze | punto del file da cui si prendono gli armonici; lo spettro segue il file (1 = un file in 10 s, predefinito 0,05); Freeze lo ferma |
| Lentezza | quanto lentamente cambiano le ampiezze (0,02–5 s, predefinito 0,5 s) |
| Vita | ogni armonico respira: deriva d'ampiezza ±3 dB e d'intonazione ±2 cent |
| Fondamentale, Slop, Ambito, Vibrato, Wow, Flutter | come negli altri strumenti; gli armonici sono esatti multipli della frequenza della voce |
| Brillantezza, Saturazione, Suona, Strike, Attacco, Rilascio, Volume, Larghezza | gen~ d'uscita di Otto nastri |

## Stato

Verificato fuori da Max (30 novembre 2026), prototipo Python riga per riga: fondamentale esatta (+0,01 cent); Morph violoncello → flauto con baricentro 537 → 327 → 237 Hz; con Vita, Scorrimento e Aria il volume varia di 0,64 dB (deriva lenta voluta degli armonici, nessun battito ai grani); nessun valore non numerico; 12 s di audio per 8 voci in 0,7 s. Esempio di 40 s: `prove/demo_otto_armonici_mix.wav`, rigenerato con l'analisi nuova (livello per secondo fra −17,7 e −22,8 dB durante il passaggio, prima −18,4 e −23,3). Aperto in Max il 30 novembre: i campioni non si caricavano (vedi *Perché così*); versione corretta **da riprovare in Max**.

Per lo studio: gli armonici sono parametri noti e registrati (ampiezze misurate, Morph per voce), quindi la verifica dell'analisi del timbro con valori noti (D2) è più forte qui che con i grani.
