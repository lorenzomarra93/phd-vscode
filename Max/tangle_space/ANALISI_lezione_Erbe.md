# Plexiphon: cosa dice Tom Erbe e cosa cambia in Tangle Space

Fonte: *Make Noise Plexiphon Deep Dive w/ Tom Erbe*, Perfect Circuit, 16 ottobre 2026, 43 min (https://www.youtube.com/watch?v=gb0byNsjEh4). Trascrizione automatica letta il 17 ottobre 2026.

## Il progetto secondo Erbe

- **Filosofia.** Il riverbero non imita una stanza: è uno strumento funzionale, "una compressione nel tempo" che riempie lo spazio fra le note. Le parti del sistema si spingono l'una contro l'altra; si deve poter andare oltre il gusto ("non so fare un buon suono se non so farne uno brutto"); anche perdere il punto in cui si era fa parte del gioco.
- **Base (Erbe-Verb).** 4 linee di ritardo e una matrice di somme e differenze: ogni uscita contiene tutte le linee, combinate in modo diverso. Le uscite L e R sono mix diversi delle stesse linee.
- **Plexiphon.** Matrice **8×8** per canale, con **tre stadi** di combinazione (2³ = 8). Con 16 linee "restava troppo nel bello". Prototipo in Pure Data.
- **Tempi di ritardo.** Non bastano i numeri primi: il suono attraversa anche 2 o 3 linee di seguito, e una somma che coincide con un altro tempo crea risonanza. Erbe ha fatto una **ricerca combinatoria ricorsiva**, coi criteri di F. Alton Everest sulla progettazione delle stanze (Audio Engineer's Handbook), e una gara con un dottorando a chi otteneva il riverbero più uniforme.
- **Size.** Modula i tempi fino a valori piccolissimi: la stanza "collassa". Il disagio nasce da un suono familiare che si comporta in modo anomalo. Con Size piccola il suono risuona di più: "è una caratteristica, non un difetto".
- **Plexus.** Taglia metà dei percorsi a ogni stadio: il segnale attraversa tutte le linee in serie e diventa **un'eco semplice**. I percorsi compaiono e scompaiono gradualmente. A metà strada il riverbero si rompe in grappoli. La parte difficile è stata non farlo esplodere. Il controllo è volutamente non del tutto lineare: "alcune irregolarità sono rimaste".
- **Couple.** Percorsi incrociati sostituiscono quelli interni. A metà il suono va e viene fra i canali a tempi diversi; al massimo diventa un unico spazio stereo, coi lati diversi. È "il controllo più sottile".
- **Altri dettagli.** Guadagno d'ingresso oltre 1 (distorce, voluto) con compressione interna. Send = muto dell'ingresso, da usare in ritmo. Retroazione oltre il 100% controllata da **compressione**, come un pedale *sustainer*, non da distorsione (diversamente da Erbe-Verb ed Echophon).
- **Due equalizzatori.** Uno **nell'anello**: toglie acuti a ogni giro e insieme cambia la diffusione, come materiali diversi. L'altro **sull'uscita**: più filtri shelving con frequenze e guadagni che si spostano, inclinazione da "acuti su, bassi giù" a "bassi su, acuti giù", neutro verso le ore 14.
- **Prime riflessioni** che crescono con Size, con tempi diversi da quelli della rete (scorrelate). **Niente pre-delay.** Il velvet noise è stato provato e scartato.
- **Hardware.** Nuova scheda Make Noise (convertitori AKM, processore più veloce, memoria accanto al processore). CV a frequenza di campionamento su Size e sul filtro d'uscita.

## Cosa cambia da Tangle Space v1 a v2

| Aspetto | v1 | v2 (dalla lezione) |
|---|---|---|
| Matrice | Householder parziale, linee che si spengono | farfalla di 3 stadi di rotazioni (45° = Hadamard) + giro ciclico; Plexus ruota le farfalle verso 0°, tagliando i percorsi |
| Eco a Plexus massimo | una linea sola | le 8 linee in serie: un'eco col periodo uguale all'anello |
| Ingresso/uscita | sempre tutte le linee | da tutte le linee a una sola entrata e una sola uscita |
| Tempi di ritardo | serie fissa, con coincidenze esatte fra somme (0,00%) | ricerca combinatoria: somme di 1-3 linee e multipli distanziati almeno dello 0,21% |
| Retroazione oltre il 100% | tanh | compressore sull'energia dell'anello (sustain) |
| Diffuse | allpass sull'ingresso | "materiale" nell'anello: passa-basso + allpass correlati |
| Color | filtro nell'anello | EQ d'uscita a scaffale, neutro a 0,65 |
| Prime riflessioni | assenti | 6 tap per canale, crescono con Size, scorrelati |
| Curva di Plexus | lineare | esponente 1,8 + piccola irregolarità voluta |

Verifiche in simulazione Python (16 kHz):
- Plexus 0 = più di 1000 riflessioni nei primi 0,5 s.
- Plexus 0,5 / 0,75 / 0,9 = 590 / 158 / 40.
- Plexus 1 = un'eco ogni 219 ms, cioè la lunghezza dell'anello.
- Couple 0 = canali separati.
- Decay massimo = sustain limitato.
- Nessuna instabilità con parametri casuali.

## Da provare all'ascolto

- Couple a metà: si sente il "va e vieni" fra i canali?
- Size piccola: risonanza metallica (voluta) troppo forte o troppo debole?
- Color: il neutro a 0,65 è davvero neutro?
- Diffuse: la corrispondenza fra perdita di acuti e diffusione suona come "materiali"?

## v2.1 dopo il primo ascolto (17 ottobre)

Ascolto di Lorenzo sulla v2, con la correzione applicata a ciascun punto:
- **Couple sbilanciato** (a 0 più a sinistra, al massimo più a destra): la rotazione spingeva il contenuto mono sempre dallo stesso lato. Ora il verso della rotazione è alternato linea per linea. In simulazione con ingresso mono, lo scarto L-R a couple 0 / 0,5 / 1 passa da +0,4 / +2,3 / +1,0 dB a −0,1 / −0,6 / −1,0 dB.
- **Risonanza a Size minima troppo debole:** modulazione (±0,35 ms) e allpass nell'anello (1–2,7 ms) erano fissi e coprivano linee di 1–3 ms. Ora scalano con Size, e l'anello parte da 5 ms invece che da 20. Picco spettrale a Size 0: da 22 a 31 dB sopra la media.
- **Plexus fra 0,4 e 0,8 confuso:** ingresso e uscita si stringono prima (q = p invece di p²); diffusione dell'anello e prime riflessioni calano verso il lato eco. Cresta dell'inviluppo a p 0,4 / 0,6 / 0,8: da 10,6 / 12,8 / 18,2 a 11,8 / 15,7 / 20,0 dB. Chiudere la farfalla uno stadio alla volta peggiorava (7,7 dB a 0,6), quindi è stato scartato.
- **Color al 65%:** confermato neutro.

La v2.0 è conservata come `Tangle Space v2.0.amxd`.

## v2.2: confronto con il modulo vero (video di John Schussler, 9 ottobre 2026)

Fonte: *MakeNoise Plexiphon - Just listening...* (https://www.youtube.com/watch?v=54oOQFHr4BQ), 19 min, una manopola alla volta su una sequenza semplice e mono. Analisi: audio misurato in finestre da 2 s (correlazione L/R, bilanciamento, rapporto side/mid, centroide, cresta) + fotogrammi ritagliati sul pannello.

Cosa fa il modulo vero:
- **Couple a 0:** ingresso mono → uscita mono (correlazione 1,00). Le due reti sono identiche (doppio mono vero).
- **Couple alzato** (0:52–1:30, mano sulla manopola Couple): lo stereo si apre e il suono oscilla fra i canali (correlazione da 0,98 a −0,06, scarti istantanei di ±5–10 dB, side/mid fino a 0 dB).
- **Skew attivo** (LED giallo = inverso a 5:06 e 5:30, verde = tandem a 6:10): uscita sbilanciata di 8–11 dB verso sinistra e correlazione intorno a 0. Lo sbilanciamento forte viene da Skew, non da Couple.
- Il riquadro LED di Size cambia colore con Size (azzurro, blu, verde, arancio).

Cosa non andava in Tangle Space v2.1: già a Couple 0, con ingresso mono, correlazione 0,15 e un canale 4 dB più forte, perché L e R avevano uscite, prime riflessioni e allpass diversi. Era questo lo sbilanciamento sentito da Lorenzo.

Correzioni v2.2:
- Reti L e R identiche (uscite, prime riflessioni, allpass).
- Couple accoppia la linea i di L con la linea i+3 di R: lunghezze diverse, quindi simmetria rotta e stereo con va e vieni.
- Rotazione fino a 90°: il percorso incrociato sostituisce quello interno, come dice Erbe.

Simulazione con note mono:
- Couple 0 → correlazione 1,00, 0 dB.
- Couple 0,25 / 0,5 / 0,75 / 1 → correlazione 0,78 / 0,52 / 0,10 / 0,31, sempre centrato entro ±1,6 dB.
- Al massimo il suono si richiude un poco: "un unico grande spazio coi lati diversi", come dice Erbe.

La v2.1 è conservata come `Tangle Space v2.1.amxd`.
