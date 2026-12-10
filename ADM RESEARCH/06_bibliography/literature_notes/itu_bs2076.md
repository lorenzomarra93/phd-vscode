---
title: "Recommendation ITU-R BS.2076-3: Audio definition model"
authors: "ITU-R (International Telecommunication Union, Radiocommunication Sector)"
year: 2025
venue: "Raccomandazione ITU-R, serie BS (Broadcasting service, sound), edizione 02/2025 (2015-2017-2019-2025), Ginevra"
citekey: itu_bs2076
strand: [standard]
tags: [ADM, object-based, renderer-agnostic]
status: letto
pdf: "PDF gratuito ITU: https://www.itu.int/dms_pubrec/itu-r/rec/bs/R-REC-BS.2076-3-202502-I!!PDF-E.pdf (123 pp. di PDF; i numeri stampati partono da 1 alla p. 3 del PDF, quindi 'p. N' = pagina stampata N = pagina N+2 del PDF). Non salvato nel repository. Letto per parti il 10 dic 2026: pp. 1–9 (scopo, §§1–4), pp. 13–25 (§5.4 audioBlockFormat, con §5.4.3.3 Objects alle pp. 21–25), pp. 57–59 (§8 sistema di coordinate, inizio del §9), pp. 69–72 (§13 parametri di posizione). Non letti: §§5.5–5.13, §§6–7, §§9.4–12 (salvo p. 59), Annex 2 e 3."
related: ["[[zbyszynski2023admosc]]", "[[jot2021]]", "[[peters_thesis]]", "[[MOC_standard_tecnici]]"]
---

# ITU-R BS.2076-3 (2025), l'Audio Definition Model

*Nota dell'agente (10 dic 2026, giro del pomeriggio). Voce `citata` di `tesi.bib` (capp. 2 e 4) senza nota di lettura. Letta per il §4.4 e il §4.1: il capitolo 4 nomina l'ADM come formato a oggetti (§4.1, r. 246) e scrive le posizioni nelle coordinate cartesiane di ADM-OSC (§4.4, r. 307: "$x$ va da sinistra ($-1$) a destra ($+1$), $y$ da dietro ($-1$) a davanti ($+1$), $z$ dal basso all'alto"), con il taglio di $z$ a $[0, 1]$ per Atmos (r. 343) e, nel codice, di $x$ e $y$. Serviva sapere dove la norma mette il bordo dello spazio cartesiano (cubo o sfera) e che cosa dice dei valori fuori dal bordo. La verifica del 6 dic aveva già controllato §3 e §5.4.3.3; qui si aggiungono §8 e §13.*

## In una frase
La BS.2076 definisce un modello di metadati in XML che descrive formato e contenuto delle tracce audio (canali, oggetti, HOA, matrici, binaurale) senza trasportare l'audio e senza dire come renderlo.

## Tesi / risultato centrale
- **Che cosa è e che cosa non è.** "The purpose of this model is to formalise the description of audio. It is not a format for carrying audio." (p. 4). L'analogia della ricetta: "The ADM provides the instructions for combining ingredients but does not tell you how to do the mixing or baking; in the audio world that is the role of the renderer." (p. 4).
- **Struttura.** Il modello ha una parte di formato e una di contenuto (p. 5). Formato: audioTrackFormat → audioStreamFormat → audioChannelFormat (con `typeDefinition`: DirectSpeakers, HOA, Matrix, Objects, Binaural) e audioPackFormat (p. 7). Contenuto: audioObject → audioContent → audioProgramme (pp. 7–8). Il chunk `<chna>` del file BW64 lega le tracce al modello con audioTrackFormatID e audioTrackUID (p. 5).
- **Il tempo.** "To allow audioChannelFormat to describe dynamic channels (i.e. channels that may change over time), audioBlockFormat is used to divide the channel along the time axis." (p. 7). Il numero di blocchi non ha limiti, "there could be an audioBlockFormat for every sample if something moves rapidly, though that might be a bit excessive!" (p. 7).
- **Objects, due sistemi di coordinate.** "The primary coordinate system is the polar coordinate system, which uses azimuth, elevation and distance axes. However, it is possible to specify other axes for other coordinates such as X, Y and Z for the Cartesian coordinate system." (§5.4.3.3, p. 21). La scelta la fa il flag `cartesian`: "Shall be set to 0 to indicate that spherical coordinates are used. Shall be set to 1 to indicate that Cartesian coordinates are used." (Tabella A1-19, p. 24; default 0).
- **Polare** (Tabella A1-17, p. 22): azimut −180…180°, elevazione −90…90°, distanza "“r” from origin, where 1 is on the unit sphere surface" (default 1.0); `width` e `height` in gradi (0–360), `depth` come rapporto (0–1).
- **Cartesiano** (Tabella A1-18, p. 23): X "left/right dimension", Y "back/front dimension", Z "bottom/top dimension", in "Relative units" (esempi −0.2, 0.1, −0.5); `width`, `depth`, `height` sono le ampiezze lungo X, Y, Z, da 0 a 1. Il titolo della tabella: "For a Cartesian coordinate system, where the position and size values are relative to the cube, where 1 or −1 are on the surface of the unit cube:" (p. 22).
- **§8, versi degli assi** (p. 57). Polare: "Azimuth – angle in the horizontal plane with 0 degrees as straight ahead, and positive angles to the left (or anti-clockwise) when viewed from above." "Distance – a normalized distance, where 1.0 is assumed to be the default radius of the sphere." Cartesiano: "It is recommended that normalized values be used here, where the values 1.0 and −1.0 are on the surface of the cube, with the origin being the centre of the cube." Poi: "X – left to right, with positive values to the right." "Y – front to back, with positive values to the front." "Z – top to bottom, with positive values to the top." L'origine: "The origin is in the centre, where the sweet-spot would be (although some systems do not have a sweet-spot, so the centre of the space should be assumed)."
- **Distanza assoluta.** "If normalized distances are used in the coordinate system they can be scaled to an absolute distance by multiplying by the absoluteDistance parameter in the audioPackFormat." (p. 58).
- **HOA ha assi diversi** (X avanti, Y a sinistra), da etichettare `X_HOA` ecc. (p. 58). Non riguarda gli oggetti della tesi, ma è una trappola da evitare se un giorno si passa ad Ambisonics.

## Il bordo dello spazio cartesiano: cubo o sfera?
**Cubo.** Lo dicono due passi: la Tabella A1-18 ("relative to the cube, where 1 or −1 are on the surface of the unit cube", p. 22) e il §8 ("the values 1.0 and −1.0 are on the surface of the cube, with the origin being the centre of the cube", p. 57). La sfera vale per il sistema polare ("1 is on the unit sphere surface", p. 22; "the default radius of the sphere", p. 57).

**Valori oltre ±1.** Nelle parti lette la norma non dice che cosa fare con una posizione oltre la superficie del cubo: niente taglio, niente errore. Ho cercato anche in tutto il testo del PDF ("outside", "clip", "exceed"): le sole occorrenze riguardano il clipping del segnale HOA nei formati interi (§11), non le posizioni. L'unico limite esplicito sulla posizione è nel §13, per la distanza dopo l'offset interattivo: $p'_{total} = \max(0, p_{total})$ (p. 72). La conversione fra polare e cartesiano non è nella BS.2076: il §5.4.3.3 rimanda al §8 (p. 21), e il §8 non dà formule.

**Domanda: un oggetto a (0.71, 0.71) è sul bordo o dentro?** Secondo il testo è **dentro**. Nessuna delle due coordinate vale ±1, e il bordo è la superficie del cubo, dove i valori sono "1.0 and −1.0" (p. 57; anche p. 22). Il punto sta al 71 % della strada verso la parete destra e al 71 % verso quella davanti. Sul bordo, nella diagonale davanti a destra, c'è (1, 1). La norma però non dice come quel punto suoni, né quale azimut gli corrisponda: questo spetta al renderer (p. 4) e alla conversione della BS.2127, che non ho letto.

## Cosa citare (e dove nella mia tesi)
- "It is not a format for carrying audio." e "does not tell you how to do the mixing or baking; in the audio world that is the role of the renderer." (p. 4). → §4.1 e §2.6: il motore scrive descrizioni, il renderer decide il suono. È la base normativa della "sbozzatura indipendente dall'impianto", e insieme il suo limite.
- "audioBlockFormat is used to divide the channel along the time axis" e gli Objects con "‘azimuth’, ‘elevation’ and ‘distance’" (p. 7). → §4.1, già verificata il 6 dic.
- "The primary coordinate system is the polar coordinate system" (p. 21). → §4.4: la tesi usa il sistema secondario (cartesiano). Va detto.
- "the values 1.0 and −1.0 are on the surface of the cube, with the origin being the centre of the cube." e i tre versi "X – left to right, with positive values to the right." / "Y – front to back, with positive values to the front." / "Z – top to bottom, with positive values to the top." (p. 57). → §4.4, r. 307: la fonte normativa dei versi degli assi, che il paper ADM-OSC non scrive in parole.
- "If the jumpPosition flag is set to 0 then the renderer will interpolate a moving object between positions over the full duration of the block. If it is set to 1 it will jump to the new position instantly." (p. 59). → §4.4, il glissando di 250 ms: nel file ADM l'interpolazione fra posizioni è un parametro del blocco (`jumpPosition`, `interpolationLength`), non solo una sequenza di messaggi.

## Metodo riusabile
- **Scrivere il sistema di coordinate nel testo.** Una riga nel §4.4: "posizioni in coordinate cartesiane ADM (`cartesian` = 1), cubo normalizzato con le facce a ±1 (BS.2076-3, §8, p. 57)".
- **Controllo sul cubo, non sul cerchio.** Il controllo naturale dei valori è $\max(|x|, |y|, |z|) \le 1$ (dentro o sulla superficie del cubo), non $\sqrt{x^2 + y^2 + z^2} \le 1$.
- **`jumpPosition` e `interpolationLength`** (p. 59) come modo di scrivere i glissandi direttamente nei metadati, se un giorno il motore scrive un file ADM invece di passare per Nuendo.

## Come si collega al mio lavoro
La BS.2076 è il terreno su cui poggia tutta la catena del cap. 4: motore → ADM-OSC → Nuendo → oggetti Atmos → ADM BWF. [[zbyszynski2023admosc]] lo dice esplicitamente: i messaggi ADM-OSC "can be translated directly into sub-elements of an ADM audioBlockFormat tag" (p. 3 del preprint). Con [[jot2021]] condivide l'idea dell'oggetto come posizione descritta e resa altrove. La separazione fra descrizione e resa (p. 4) è la stessa del modello a strati di [[peters_thesis]]. Vedi [[MOC_standard_tecnici]].

## Che cosa conferma, precisa o smentisce del cap. 4
- **§4.4, versi degli assi (r. 307): conferma.** $x$ positivo a destra, $y$ positivo davanti, $z$ positivo in alto, origine al centro (p. 57). La tesi attribuisce i versi ad ADM-OSC: vengono dalla norma, e ADM-OSC li riprende (vedi [[zbyszynski2023admosc]]). Si può citare la BS.2076 accanto a Zbyszyński et al.
- **§4.4, R1 "sul cerchio unitario": precisa.** R1 mette le voci su $(\cos\theta_i, \sin\theta_i)$, ma nel sistema cartesiano ADM il bordo è il cubo (pp. 22, 57). Una voce a 0° o a 90° tocca una faccia; una voce a 45° sta a (0.71, 0.71), dentro il cubo. *Deduzione mia, non della norma:* con un renderer che legge il cubo come la sala, il cerchio di R1 non è equidistante dalle pareti, e le voci in diagonale suonano più "dentro" di quelle frontali o laterali. Il §4.4 dovrebbe dirlo, oppure R1 dovrebbe usare il sistema polare (la distanza 1 è sulla sfera, p. 22).
- **§4.4, R2 con $s$ fino a 1,15: precisa.** Una voce su una faccia del cubo, moltiplicata per 1,15, esce dal cubo. La norma non dice che cosa succede (nessuna regola per valori oltre ±1 nelle parti lette). Il taglio di $x$ e $y$ nel codice è quindi una scelta del motore, non un obbligo della BS.2076, e va detto nel testo.
- **§4.4, taglio di $z$ a $[0, 1]$ (r. 343): conferma che è un vincolo del renderer, non dell'ADM.** La norma ammette $z$ negativo (esempio Z = −0.5 nella Tabella A1-18, p. 23; elevazione fino a −90°, p. 22). La frase della tesi ("Il renderer Dolby Atmos non mette oggetti sotto il piano orizzontale") è giusta come attribuzione. Va con l'obiezione 8/12-3 del valutatore (il taglio dentro o fuori dal motore).
- **§4.1 (r. 246), "rendono facile scrivere un'automazione per ogni oggetto": conferma con la precisazione del 6 dic.** La norma descrive i blocchi nel tempo (p. 7), non la facilità d'uso.
- **Riferimenti (r. 434), "ITU-R BS.2076 (2025)": conferma.** La versione in vigore è la -3 del 02/2025 (copertina).

## Gap / limiti (spazio che lascio io)
La norma descrive dove sta un oggetto, non perché sta lì: nessun campo dice da quale regola o da quale evento della partitura viene una posizione. Non dice come si rende (p. 4), quindi la stessa scena cartesiana può suonare diversa su renderer diversi. Non dà la conversione polare–cartesiano né una regola per i valori fuori dal cubo. Lo spazio fra partitura e metadati, cioè la regola che produce le posizioni, è il terreno della tesi.

## Bibliografia utile da inseguire
ITU-R BS.2127 (renderer di riferimento ADM; contiene la conversione polare–cartesiano, citata dalla quick reference ADM-OSC come "ITU-R BS.2127 §6.8"); ITU-R BS.2094 (definizioni comuni, p. 9); Report ITU-R BS.2388 (linee guida d'uso dell'ADM, p. 4); ITU-R BS.2125 (S-ADM, citato da Zbyszyński et al.); ITU-R BS.2088 (BW64, p. 4).
