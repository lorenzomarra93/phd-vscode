# Verifica: commenti del revisore contro il paper "i3da edit 1 Novembre"

Fatta il 1 novembre 2026, dopo i tre cicli di revisione. Per ogni commento: cosa chiede, dove risponde la nuova versione, cosa resta fragile. In fondo, le fragilità che il revisore non ha visto.

Legenda: 🔴 da risolvere prima della consegna · 🟡 da decidere o confermare · 🟢 chiuso

---

## MAIN 1. Equazioni di R1 (riproducibilità)

**Chiede:** equazioni, tabella o pseudocodice per blend angolare e spostamento verticale.

**Risposta nella nuova versione:** Eq. (1) per l'angolo, Eq. (2) per l'altezza, costanti φ = 0.7 rad e λ = 0.3 in Tabella II, definizione di k_i e assegnazione nel caso di studio (violoncello 0, viola 1, violino I 2, violino II 3). Per simmetria sono esplicitate anche R2 (Eq. 3), R3 (Eq. 4) e la calibrazione (Eq. 5). Spiegata la divisione per 11; corretto l'errore sulla classe 6, che a t = 1 sta di lato e non dietro. Aggiunti i casi limite che un replicatore incontrerebbe: voce unica (t = 0), doppie corde (conta la nota acuta), voce senza dinamica (vale mp), momenti senza note (nessun evento). La reimplementazione indipendente delle equazioni riproduce l'output della pipeline con un errore di 10⁻¹⁶.

**Fragilità residue:**
- 🔴 **Il paper descrive codice che nel repository non c'è ancora.** Due correzioni sono pronte in `patch_pipeline.diff`:
  - parsing senza cache (`forceSource=True`);
  - indice di fase fisso per strumento.

  Senza la seconda, il codice attuale reindicizza le voci quando una tace. Sul caso di studio non cambia nulla, perché tutte e quattro le voci suonano a ogni accordo, ma il paper dichiara un indice "fisso". Applicare la patch prima di pubblicare il codice: sul caso di studio l'output è identico byte per byte, l'ho verificato.
- 🟡 **Target fisso delle forcelle** (crescendo verso ff, diminuendo verso p, qualunque sia la dinamica scritta dopo). Ora è dichiarato, ma è una scelta strana che un lettore può contestare. Nel caso di studio non sposta nessun valore. Per la tesi conviene usare la dinamica notata successiva.

## MAIN 2. Altezza della singola voce o media dell'accordo

**Risposta:** frase esplicita nello Score Analyser. p_i entra in R1, come distanza dalla media dell'accordo, e ordina le voci dentro l'accordo; p̄ entra in R3 e sposta l'accordo intero. "No rule maps the pitch of a single voice directly to its absolute height." La stessa distinzione è coerente in Fig. 2, in Tabella II e nelle definizioni di R1 e R3.

**Fragilità:** 🟢 nessuna. Una precisazione per la difesa orale: l'altezza assoluta di una voce dipende da p_i *attraverso* R1 + R3 combinati, ma nessuna regola la mappa direttamente. La frase del paper è esatta.

## MAIN 3. Dettagli dell'uscita ADM-OSC

**Chiede:** frequenza dei messaggi, interpolazione o hold, configurazione di Nuendo e del renderer, layout di ascolto.

**Risposta:**
- **Frequenza:** un messaggio per oggetto a ogni attacco, quattro ogni 8 s, 52 in tutto (più la larghezza a zero).
- **Interpolazione:** nessuna, traiettorie a gradini, con la motivazione (l'unità spaziale è l'accordo).
- **Sincronizzazione:** corretta. Il paper inviato diceva MTC, mentre il codice del percorso R1→R2→R3 parte su `/transport/play` e poi va a orologio. Aggiunta la stima della deriva: circa 5 ms su 100 s con tolleranza di ±50 ppm.
- **Clipping:** dichiarato. x e y vanno a [−1, 1], z a [0, 1] per Atmos, quindi 36 posizioni su 52 sono state rese all'altezza dell'orecchio.

**Fragilità residue:**
- 🔴 **Segnaposto rossi da riempire con dati veri:** versione di Nuendo, versione del renderer, sistema di ascolto (7.1.4? cuffie?). Il revisore li chiede esplicitamente. Se hai ascoltato in binaurale in cuffia, va scritto così: è onesto e coerente con i limiti.
- 🟡 **Quale timeline hai inviato, calibrata o no?** Ho scritto "uncalibrated" in rosso perché il default della pipeline è senza calibrazione. Va confermato.
- 🟡 **Confermare due dettagli di sessione:** Nuendo mandava davvero `/transport/play` (in memoria risulta confermato da te il 29 maggio)? E le posizioni sono state davvero registrate come automazione?

## MAIN 4. Cautela sulle affermazioni percettive

**Risposta:** passata sistematica. Il testo usa solo linguaggio geometrico ("places", "lies", "behind the listener"); tolti "reads as", "separate cleanly", "spatial tension follows harmonic tension", "image". L'abstract dichiara "geometry, not perception". La sezione dei limiti aggiunge due punti nuovi: il clipping di z nel render e il fatto che il raggio di R2 non è una distanza percepita senza un modello di distanza (livello, riverbero).

**Fragilità residue:**
- 🟢 Nel testo restano solo usi geometrici di "listener" (l'origine delle coordinate) e due frasi che parlano esplicitamente di cosa non è stato verificato.
- 🟡 "Louder chords move closer, softer ones recede" (R2) è geometrico, ma un lettore di psicoacustica lo leggerà come distanza percepita. Ora la sezione dei limiti lo disinnesca, ma se vuoi blindarlo scrivi "move toward the listener in the metadata".

## MINOR 1. Perché quei pesi di dissonanza

**Risposta:** l'ordine dei pesi coincide con la Series 2 di Hindemith (quinta e quarta, poi terze e seste, poi seconde e settime), salvo il tritono, che Hindemith mette a parte in fondo e che qui sta subito sotto il semitono. La spaziatura è una scelta dichiarata (il salto fra 0.70 e 0.20 rende t sensibile soprattutto a seconde, settime e tritoni). Verificabile nei dati: triadi a 0.10–0.13, battuta 19 a 0.39.

**Fragilità:**
- 🟡 **Va confermato che sia la tua motivazione.** È formulata come *concordanza* con Hindemith, non come derivazione, quindi resta vera anche se i pesi li hai scelti a orecchio. Se l'origine era un'altra (per esempio Huron 1994), si cambia la frase.

## MINOR 2. Pause

**Risposta:** l'oggetto resta attivo e la posizione resta tenuta e inviata. Il silenzio sta nello stem, perché la pipeline non tocca mai il segnale. Una voce che non ha ancora suonato sta all'origine. In più, il caso di studio ora dice che ogni battuta pari è una pausa: la regola della pausa agisce davvero tra un accordo e l'altro.

**Fragilità:** 🟢 nessuna.

## MINOR 3. La calibrazione altera distanze e azimut?

**Risposta:** sì, ed è detto con i numeri.
- **Cosa conserva:** l'ordine sinistra–destra dentro ogni accordo, y e z.
- **Cosa altera:** gli azimut si spostano di 17° in mediana (29° al massimo); le voci a sinistra si avvicinano all'ascoltatore fino a 0.53; l'asse x è compresso del 22%.

Quindi dopo la calibrazione la distanza non codifica più solo la dinamica. Aggiunta l'alternativa della rotazione di 42°, che conserva le distanze ma porta dietro due posizioni in più (7 invece di 5). La scelta fra le due è una decisione L1.

**Fragilità:**
- 🟢 Risposta piena.
- 🟡 Nella discussione orale qualcuno può obiettare che la calibrazione "rompe" R2. La difesa è nel testo: rendere esplicito e misurabile il compromesso è il punto, mentre un mix manuale lo affronta senza vederlo.

---

## Fragilità che il revisore non ha visto (tutte corrette nella nuova versione)

| # | Problema nel paper inviato | Gravità | Stato |
|---|---|---|---|
| N1 | MTC dichiarato, mai usato nel percorso R1→R2→R3 | alta | corretto |
| N2 | z tagliata a [0, 1]: 36/52 posizioni rese all'altezza dell'orecchio | alta | dichiarato |
| N3 | **Velocità degli eventi 2–6 sbagliate per un bug della cache di music21** (rampa fantasma pp→p, cancellato il mp di b.7). Errate Fig. 3 e posizioni di quegli eventi | alta | dati rigenerati, nota a piè di pagina, patch |
| N4 | b.1 descritta come "semicerchio frontale bilanciato sul cerchio unitario": in realtà una voce è dietro e tutto l'accordo è sotto il piano (−0.35) | alta | corretto |
| N5 | "b.19 è l'unica dietro": falso, anche b.1 e b.21 hanno un Si♭ dietro | media | corretto |
| N6 | "le due estreme di tensione" (b.1 e b.19): b.1 non è la minima | media | corretto |
| N7 | pianissimo = 0 e fortissimo = 1 in R2, ma il codice usa pp = 0.25 e ff = 0.875 | media | corretto |
| N8 | b.19 "spostato in alto da R3": Δz = +0.03, cioè quasi nulla | media | corretto |
| N9 | "pc ≥ 6 nel semicerchio posteriore sinistro": a bassa tensione stanno davanti a sinistra | media | corretto |
| N10 | prima frase quasi identica all'abstract di Dobos senza citazione | media | riformulata e citata |
| N11 | abstract: dice azimuth/elevation/distance, ma l'uscita è cartesiana; manca il risultato | media | riscritto |
| N12 | "authors" al plurale; SMPTE ST 2098-2 attribuito a "Dolby Atmos"; Ircam Spat come renderer ADM-OSC | bassa | corretto |
| N13 | coordinate fuori dal cubo dichiarato [−1, +1] | bassa | dichiarato |
| N14 | Fig. 4: frammento di b.19 senza chiavi, assi 3D senza etichette; Fig. 5 etichetta z tagliata; Fig. 6 "−0.00" | bassa | figure rifatte |

**Correzione di un mio errore precedente:** in chat ti avevo detto che "11 eventi su 13" stanno a t ≈ 0.1. Sono **10**: le eccezioni sono tre (b.1, b.19, b.21), non due. Ho corretto anche `lavoro_review_1.md` e la memoria.

---

## Cose da fare prima del 4 dicembre (in ordine)

1. 🔴 Riempire i segnaposto rossi:
   - Nuendo e versione del renderer;
   - sistema di ascolto;
   - timeline calibrata o no;
   - URL del codice;
   - ringraziamento PNRR (DM 629 o 630, CUP).
2. 🔴 **Art. 20 del bando:** chiedere al Conservatorio l'autorizzazione a pubblicare il codice. Se non arriva in tempo: "available from the author on request".
3. 🔴 Applicare `patch_pipeline.diff` al repository e rigenerare (deve tornare identico ai CSV in `dati_corretti/`).
4. 🟡 Confermare la frase su Hindemith (minor 1).
5. Compilare su Overleaf. Non ho potuto compilare in locale (nessun LaTeX installato, download bloccato), quindi ho fatto controlli statici: graffe, ambienti, riferimenti, citazioni, figure, caratteri speciali. Verificare in particolare che stia in 9 pagine e che Fig. 4 (a due colonne) cada vicino al testo.
6. Mettere `\notefalse` prima della consegna, inserire la riga di copyright IEEE, passare il PDF in IEEE PDF eXpress.
