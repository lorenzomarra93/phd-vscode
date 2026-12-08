# Variable link v2: lettura del video e proposte di taratura (8 dicembre 2026)

Video: `~/Desktop/Registrazione schermo 2026-12-08 alle 11.58.06.mov` (38 s). Progetto `ICST Ambisonic Reaper Setup/Presentation Setup.RPP`, registro del calcolo `legame_v2_last_run.csv` (11:58). Sorgenti: `~/Desktop/materiale per presentazione ICST/track1.wav`, `track2.wav` (32,6 s, 48 kHz, stereo con L = R).

## 1. Che cosa succede nel video
- Pannello: Link +1, Overlap, Movement and position, Sensitivity 1. Selezione 0–32 s. Percorsi propri fermi a −75° e +75° (distanza 150°).
- Console: somiglianza da 0,28 a 1,00, legame medio 0,69, distanza applicata da 0° a 107,7°, 56 punti scritti per sorgente. Durante la riproduzione le due sorgenti restano larghe (circa ±50°) nei primi secondi e si chiudono al centro dai 21 s in poi.

## 2. Il materiale (misurato sui file)
Due versioni di un do4 (262 Hz) che si scambiano il colore a blocchi:

| Tempo | track1 | track2 | Somiglianza (mediana) | Distanza oggi |
|---|---|---|---|---|
| 0–4 s | scuro (centroide ~350 Hz) | rumoroso e brillante (~9 kHz) | 0,28 | 108° |
| 4,5–5,5 s | scuro | si scurisce | 0,34 | 100° |
| 6,5–7,5 s | ~1,6 kHz | ~2 kHz | 0,81 | 28° |
| 8,5–9,5 s | ~2,3 kHz | ~1,1 kHz | 0,74 | 39° |
| 10,5–13,5 s | brillante e rumoroso | scuro | 0,29 | 107° |
| 14,6–15,4 s | identici (differenza −94 dB) | | 1,00 | 0° |
| 16,6–19,4 s | scuro | ~1,6 kHz | 0,45 | 82° |
| 21–32 s | identici (−97 dB) | | 1,00 | 0° |

La misura di sovrapposizione fa quello che deve: l'ordine delle somiglianze segue le differenze di colore. I problemi sono nella traduzione in spazio.

## 3. Quattro problemi di taratura
1. **La distanza non arriva mai ai percorsi propri.** Il minimo della sovrapposizione, anche fra un suono quasi sinusoidale e un rumore brillante, è 0,28, non 0. Lo alzano la compressione d'intensità (esponente 0,23) e le 24 bande. Quindi il legame non scende sotto 0,28 e la distanza massima è (1 − 0,28) × 150° = 108°: i suoni più diversi possibili non si separano del tutto.
2. **La sensibilità dipende dalla selezione.** Il contrasto si calcola attorno alla media della selezione (0,69 qui). Cambiando selezione cambia il centro, e lo stesso rapporto di timbro dà distanze diverse. Con sensibilità alta il legame satura e il moto diventa tutto o niente.
3. **Lo spazio anticipa il suono.** La lisciatura di 1 s è centrata, cioè guarda anche il futuro. *Correzione dell'8 dicembre, dopo la misura sui campioni:* l'anticipo vero è circa 0,5 s (mezza finestra). Al cambio netto di 15,95 s la v2 apriva già a 15,5 s. Ai 14 e ai 20 s invece il materiale scivola da solo per circa mezzo secondo prima del cambio, quindi lì il movimento anticipato era in parte giusto. La stima di 0,7 s era sbagliata. Inoltre unione e separazione hanno la stessa velocità.
4. **Segnali identici.** Fra 14 e 16 s e da 21 s in poi i due file sono uguali al campione. Messi nello stesso punto vanno bene, ma separati non darebbero due suoni: due segnali identici su altoparlanti diversi formano un'immagine fantasma in mezzo. Per provare la separazione servono copie decorrelate (rumore con seme diverso, fase diversa), altrimenti il risultato "uno" è garantito dal segnale e non dalla regola.

## 4. Proposte per la v2.1 (piccole, stesso pannello)
- **A. Finestra al posto della sensibilità.** Due soglie assolute: *Uno* (somiglianza da cui il legame è 1, proposta 0,85) e *Molti* (somiglianza sotto cui il legame è 0, proposta 0,35), lineare in mezzo. Un pulsante può proporle dalla selezione (percentili 10 e 90). Con questo materiale le distanze diventerebbero: 150°, 150°, 12°, 33°, 150°, 0°, 120°, 0° (oggi 108°, 100°, 28°, 39°, 107°, 0°, 82°, 0°). Il campo si apre da 0° fino ai percorsi propri e i casi intermedi si distinguono meglio.
- **B. Lisciatura causale con due tempi.** *Tempo di unione* e *Tempo di separazione*, che guardano solo il passato; più una tenuta minima contro lo sfarfallio. Lo spazio non anticipa più il suono, e l'asimmetria diventa una scelta di forma: unione lenta e separazione rapida è l'accumulazione che esplode; l'inverso è la rarefazione che si raccoglie piano.
- **C. Avviso sui segnali identici.** Se la differenza fra le due tracce è sotto −80 dB, la console lo dice.
- **D. Nel registro del calcolo** scrivere soglie e tempi, così ogni prova si ripete.

## 5. Verso accumulazione e rarefazione timbrica (v3)
1. **N sorgenti** (le quattro tracce di GR-Motion) invece di una coppia: per ogni sorgente, la somiglianza con il colore medio delle altre (colore in comune con il gruppo).
2. **Corsia *Riempimento*** scritta a mano, da 0 (tutte in un punto: uno) a 1 (ognuna al suo posto: molti). È la curva della forma.
3. **La distribuzione dai descrittori.** La distanza di ogni sorgente dal centro = Riempimento × (1 − legame con il gruppo, dalla finestra A). Con la stessa curva il suono più diverso esce per primo e rientra per ultimo; nella rarefazione si fondono prima i più simili.
4. **Posti** al posto dei percorsi propri: ogni sorgente ha una regione verso cui va quando si separa. Quota e distanza restano per dopo.
5. **Selettore del controllo**: distribuzione *dai descrittori / a caso / rovesciata*, per la prova regola/mano/caso del protocollo.
6. Tempi di unione e separazione come in B.

Ordine proposto: prima la v2.1 (A–D) provata su questi stessi `track1`/`track2`, che sono già un segnale di prova con relazioni note (tabella del §2); poi la v3.

## 6. Realizzato: v2.1 (8 dicembre)
Costruiti A–D più i posti (vedi `reaper/legame_v2_README.md`). Osservazione di Lorenzo: la regola portava sempre i suoni ai bordi. Causa: raggio fisso 1 sul piano orizzontale, posizioni dell'encoder ignorate, e nel progetto le corsie dei percorsi ferme a ±75°. Ora ogni sorgente ha un posto con azimut, distanza e altezza, preso dall'encoder al primo calcolo; con L = 0 i suoni stanno ai loro posti, con L = 1 si incontrano nel punto medio. Simulazione: distanze 150, 150, 19, 26, 150, 0, 119, 0° (tempi 0); al cambio netto di 15,95 s l'angolo apre a 16,05 s.
