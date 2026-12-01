# Otto nastri

Strumento in Max 9 per lo studio ICST: 8 voci leggono due campioni con altezza (A e B) con **grani lunghi in fase**, come un nastro che scorre, e passano dallo **spettro di A a quello di B** con il trasporto ottimo di FluCoMa (`fluid.audiotransport~`), non con una dissolvenza di volume. Ispirazione: Instruō Arbhar (Scan, Spray, Intensity, Length, Strike, Hold) portato verso il nastro (varispeed, wow, flutter, saturazione). Ogni voce ha la sua uscita: 8 voci = 8 sorgenti dell'AmbiEncoder. Scala, Slop, registrazione, uscite separate, BlackHole e cuffie come in *Otto archi* (`../otto_archi/LEGGIMI.md`).

**File:** `otto_nastri.maxpat` (Presentation Mode), `nastri_lettura.genexpr` (primo `gen~`: 16 flussi, A e B per voce), `nastri_uscita.genexpr` (secondo `gen~`: compensazione, brillantezza, saturazione, inviluppo, Strike, uscite), `nastri_trasporto.maxpat` (voce del `poly~`, rigenerata da `make_patch.py`), `otto_nastri.js`, `make_patch.py`, `prototipo.py`, `prove/`.

## Catena

`gen~` di lettura → `poly~ nastri_trasporto 8 @parallel 1` (in ogni voce `fluid.audiotransport~`: ingresso sinistro A, destro B, `interpolation` = morph della voce, scelti con `thispoly~`) → `gen~` d'uscita → 8 uscite + mix.

## Perché suona "fermo"

- **Grani in fase.** Un grano nuovo non parte esattamente dalla Posizione, ma dal punto in cui è in fase con il grano in corso (spostato di un numero intero di periodi del campione). Le dissolvenze si sommano come un nastro continuo. Con una sinusoide come sorgente il livello oscilla di 0,6 dB con qualsiasi Intensità e Forma; senza l'allineamento oscillava di 20–30 dB (è l'effetto "grani" che si sentiva in *Otto grani*).
- **Varispeed.** La velocità di lettura decide l'altezza, come un nastro: lo Slop stona le voci come nastri a velocità diverse.
- **Wow e flutter**, diversi per voce; **saturazione** morbida dopo il passaggio fra gli spettri.

## Saltelli di volume: da dove venivano e che cosa li toglie

Misure del 30 novembre (prototipo, volume a finestre di 20 ms, sovrapposto sul periodo dei grani):
- con un suono a intonazione ferma il volume è piatto (0,0 dB); con un'intonazione che deriva di ±20 cent compaiono saltelli di 2,5 dB a ogni grano: due grani sovrapposti leggono punti del file con intonazioni diverse e **battono** fra loro (a 110 Hz, 25 cent danno ~1,6 Hz), e ogni grano nuovo fa ripartire il battimento;
- **Appiattisci** (predefinito 1): `fluid.bufpitch~` misura l'intonazione del file istante per istante (YIN, finestre 4096, salto 256; affidabile al 100 % su violoncello e flauto, con finestre da 1024 il violoncello a 110 Hz non veniva riconosciuto), `otto_nastri.js` la ripulisce e ogni grano legge alla velocità che porta la nota *locale* all'altezza della voce. Deriva sintetica: 2,5 → 0,0 dB; flauto: 10 → 0,6 dB;
- **giuntura cercata** (WSOLA, sempre attiva): il grano nuovo parte, entro mezzo periodo dal punto agganciato, dove la sua forma d'onda somiglia di più a quella del grano in corso; con il periodo *locale*. Flauto: 2,9 → 0,6 dB;
- **Livella** (predefinito 0,7): tiene costante il volume di ogni grano e della somma; da solo cambia poco (i saltelli non venivano dal volume del file), aiuta un po' insieme agli altri due;
- resta il **violoncello**: 3,8 → 2,3 dB. Il resto viene dal rumore d'arco e dal timbro che cambia dentro il file (grani di puro rumore calano comunque di ~1,4 dB nelle dissolvenze). Per questi materiali c'è il motore additivo.

## Se l'audio fa clic o buchi

Gli otto trasporti fanno le FFT nello stesso istante: senza margine il processore non finisce in tempo e l'audio salta.
1. **Max → Options → Audio Status:** *Parallel Processing* acceso (gli 8 trasporti sono in un `poly~` a 8 voci con `@parallel 1`, che Max distribuisce su più core); *I/O Vector Size* 1024 e *Signal Vector Size* 512 (la latenza non conta per lo studio, i picchi delle FFT si distribuiscono meglio).
2. Guarda **CPU %** nella patch, accanto all'interruttore dell'audio: sotto il 60 % non dovrebbero esserci buchi.
3. Se salta ancora: FFT *piccola*, poi Intensità 1.

## Il passaggio fra gli spettri

Morph per voce = Morph + Spread × scarto casuale della voce. Il trasporto ottimo fa scivolare i parziali di A verso quelli di B. A metà passaggio perde livello (misurato con violoncello e flauto: −2,7 dB a 0,25, −4,5 a 0,5, −8 a 0,75, irregolare vicino a 0,95, nessuna perdita a 0 e 1, con tutte le FFT provate). **Compensa** confronta per ogni voce il livello d'uscita con quello atteso fra A e B (interpolato in dB) e lo corregge in ~0,3 s fra −6 e +12 dB: scarto residuo ±0,2 dB. FFT, tutte con 4 finestre sovrapposte (FluCoMa di serie ne usa 2): *piccola* (1024 256 2048) più nitida e reattiva, *media* (2048 512 4096, predefinita), *grande* (4096 1024 8192) più liscia. Con 8 sovrapposizioni (prima versione) gli otto trasporti pesavano il doppio sul processore.

## Controlli

| Controllo | Che cosa fa |
|---|---|
| Morph, Spread | passaggio fra gli spettri; Spread lo sposta per voce, insieme a Posizione e Brillantezza |
| Brillantezza, Saturazione | passa-basso 200 Hz – 20 kHz (1 = aperto); tanh morbida, picco di 0,3 invariato |
| Posizione, Scorrimento, Freeze | punto di lettura; la testina avanza da sola (1 = un file in 10 s); Freeze la ferma |
| Dispersione | oscillazione casuale della Posizione (0–2000 ms), sempre agganciata in fase |
| Grano, Intensità, Forma | durata 100–4000 ms; grani sovrapposti 1–4; dissolvenze lunghe (0) o quasi un taglio di nastro (1) |
| Appiattisci, Livella | toglie le oscillazioni d'intonazione del file (i grani non battono); tiene costante il volume dei grani e della somma |
| Fondamentale, Slop, Ambito, Vibrato, Vita | come in Otto archi |
| Wow, Flutter | oscillazione lenta (0,3–0,9 Hz, fino a ±25 cent) e veloce (6–10 Hz, fino a ±6 cent) della velocità |
| Suona, Strike | inviluppo; Strike chiude i grani in 20 ms e riparte con un attacco di 5 ms e un accento; da solo suona una volta e si spegne col Rilascio |

## Strumenti simili (ricerca del 30 novembre 2026)

- **Make Noise Morphagene**: il modulo più "a nastro" (varispeed, loop, splice); Arbhar e Mutable Beads sono più granulari.
- **Zynaptiq MORPH 2**, **MeldaProduction MMorph**, **United Plugins Transmutator**: morphing fra due ingressi nel dominio spettrale, in tempo reale; **Morphex** (open source) morfa gli armonici di due suoni.
- **FluCoMa**: `fluid.audiotransport~` (trasporto ottimo, Henderson e Solomon, DAFx 2019) e `fluid.nmfmorph~` (NMF + trasporto ottimo, Roma, Green e Tremblay, DAFx 2020), già installati in Max 9.
- In Max, la cross synthesis classica moltiplica gli spettri in `pfft~` (tutorial MSP Analysis 4): se i due suoni non hanno energia nelle stesse bande il risultato è nullo, per questo qui si usa il trasporto.

## Stato

Verificato fuori da Max (30 novembre 2026), prototipo Python riga per riga dei due `gen~` + `fluid-audiotransport` da riga di comando a blocchi sovrapposti: altezza dei flussi esatta (±0,4 cent); continuità 0,6 dB; Strike (silenzio → picco in 18 ms → silenzio); nessun valore non numerico con tutto al massimo; compensazione ±0,2 dB. **Mai aperta in Max:** da controllare che i due `gen~` compilino, che gli 8 `fluid.audiotransport~` si creino e il carico della CPU (se è troppo, FFT *piccola*).

**Caricamento (30 novembre 2026, sera).** Correzioni portate da Otto armonici, dove i campioni non si caricavano: `fluid.bufpitch~` ora lavora su un thread a parte (`@blocking 0`; di serie FluCoMa usa il thread principale e Max resta fermo finché non finisce); il ripiego a 1,5 s non rilancia più l'analisi quando `buffer~` ha già avvisato (prima l'analisi poteva partire due volte); l'intonazione pulita si scrive nel buffer~ con una sola chiamata invece che un valore alla volta. Nota e guadagno dallo script invariati (violoncello 110,0 Hz, flauto 523,1 Hz). Da riprovare in Max.
