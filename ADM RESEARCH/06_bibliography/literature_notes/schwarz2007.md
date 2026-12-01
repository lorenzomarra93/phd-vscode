# Schwarz 2007, Corpus-Based Concatenative Synthesis

**Riferimento:** Schwarz, D. (2007). Corpus-based concatenative synthesis: Assembling sounds by content-based selection of units from large sound databases. *IEEE Signal Processing Magazine*, 24(2), 92–104. doi:10.1109/MSP.2007.323274
**Zotero:** `schwarzCorpusBasedConcatenativeSynthesis2007` (aggiunto il 23 nov 2026). Letto per intero il 23 nov 2026 (13 pagine, figure comprese).
**Chiave nei paper:** `schwarz2007`

## Che cosa dice

La sintesi concatenativa per corpus costruisce un suono montando frammenti registrati (unità) scelti da un grande archivio in base al loro contenuto. Non c'è un modello del segnale: il materiale vero porta con sé tutte le sfumature. Viene dalla sintesi vocale (text-to-speech per selezione di unità, Hunt & Black 1996) ed è uno dei tre modi di recuperare suoni per contenuto: cercarne uno (ricerca per somiglianza), sovrapporne diversi (orchestrazione automatica), metterli in sequenza (sintesi concatenativa).

**Data-driven contro rule-based (p. 92).** Schwarz oppone il suo approccio a quello per regole: "instead of supplying rules constructed by careful thinking as in a rule based approach, the rules are induced from the data itself".

**Classificazione (Fig. 2).** Sintesi parametrica (modelli del segnale, modelli fisici) e concatenativa. Nella concatenativa: inventario fisso (campionamento, granulare) e corpus (per distanza fra descrittori o per corrispondenza spettrale).

**Quattro usi.** Sintesi strumentale di alto livello (da MIDI, transizioni naturali: Synful); sintesi esplorativa (bersaglio come curva nello spazio dei descrittori, CataRT in tempo reale); risintesi o *audio mosaicing* (un audio bersaglio ricostruito con unità del corpus); sintesi di tessiture e ambienti (installazioni, cinema).

**Schema generale (Fig. 3).**
1. *Analisi:* segmentazione in unità (allineamento a partitura, attacchi, cambi spettrali o grani arbitrari) e descrittori. Tre tipi: di categoria (classe, strumento), statici (un valore per unità), dinamici (curva nel tempo). Descrittori anche dati a mano ("glassiness", "anxiousness").
2. *Modellazione temporale:* la curva di un descrittore si riduce a un vettore fisso di "valori caratteristici", di solito la media.
3. *Database e corpus* (il corpus è il sottoinsieme scelto per una sintesi).
4. *Bersaglio:* sequenza di unità con i descrittori voluti, da una partitura simbolica (note o descrittori) oppure da una "partitura audio" analizzata come il corpus.
5. *Selezione:* funzioni di distanza. Costo di bersaglio (quanto l'unità somiglia al bersaglio) e costo di concatenazione (quanto è discontinuo il passaggio fra due unità). Selezione locale (la migliore per ogni bersaglio) o globale (la sequenza con costo totale minimo: Viterbi). Alternativa: soddisfazione di vincoli (Zils & Pachet), per musica: evitare ripetizioni, e "composing sounds is generally an iterative process, after an initial synthesis we'd want to refine the result, lock some units in place, and throw out some unpleasing units" (pp. 96–97).
6. *Sintesi:* trasformazione (loudness, altezza, durata, spettro verso il bersaglio) e concatenazione (dissolvenza di 10–100 ms ai giunti).

**Descrittori in Caterpillar (pp. 97–98).** Di segmento (ID, inizio, durata, file); di categoria (gerarchie: violino → archi → strumento); simbolici e di partitura; di segnale (energia, f0 e sua derivata, che distingue portamento da glissando a gradini; zero crossing; autocorrelazione); **percettivi** (loudness specifica in 24 bande Bark, loudness totale, *sharpness*, *timbral width*); spettrali (centroide, tilt, spread, asimmetria); armonici (rapporto di energia armonica, parità, tristimolo, deviazione armonica). Definizioni da Peeters 2004 (CUIDADO), la stessa linea della Timbre Toolbox.

**Valori caratteristici (pp. 98–100, Figg. 5–7).** Media, media geometrica, deviazione standard, minimo, massimo, escursione, valore iniziale e finale (mediana su 100 ms); inviluppo AR e ADSR del descrittore; centro di gravità temporale; pendenza e curvatura (polinomi di Legendre) e residuo; **spettro del descrittore** (quanto e come oscilla: vibrato fra 1 e 10 Hz, shimmer e tremolo), in cinque bande con confini 0, 1, 10, 20, 40, 100 Hz.

**Distanze (p. 101).** Euclidea sui valori caratteristici normalizzati sul corpus (Mahalanobis), per non far pesare di più i descrittori con numeri grandi. Per le categorie: uguaglianza, matrice di distanze o distanza nell'albero della gerarchia. Il costo di concatenazione dipende dal tipo di unità: un attacco ammette discontinuità, un sostegno no.

**Unità sotto la nota (p. 101, Fig. 8).** Attacco, sostegno, rilascio, mezze note, "dinote" (giunto a metà del sostegno). "The attack phase bears most of the identity of the instrument" (cita Schaeffer & Reibel).

**CataRT (Fig. 9).** Proiezione dello spazio dei descrittori su un piano scelto dall'utente (per esempio centroide × loudness): si suonano i grani vicini al mouse. Estende la sintesi granulare con l'accesso diretto per contenuto.

**Problemi aperti (pp. 102–104).** Segmentazione (soprattutto dei suoni non musicali); scelta dei descrittori fra le centinaia di MPEG-7; e "an important open research question is how to map the descriptors we can automatically extract from the sound data to a perceptual similarity space that allows us to obtain distances between units" (p. 103). Conclusione: con archivi enormi c'è un limite di gestibilità a mano; solo un supporto automatico al comporre per corpus può superarlo.

## Collegamenti con la ricerca ICST

1. **Regole contro dati.** Schwarz sceglie i dati al posto delle regole. Il mio lavoro sta dall'altra parte, ma usa gli stessi dati: i descrittori *descrivono*, le regole (scritte dal compositore) *prescrivono* il rapporto nello spazio. Frase utile: "corpus-based synthesis lets the data choose the sound; here the data describe the sounds and the composer writes the rule that places them".
2. **Stessa catena d'analisi.** Segmentazione in unità, descrittori, modellazione temporale = il mio profilo morfologico (eventi, serie a 25 Hz, mediana e IQR). Anche i descrittori percettivi coincidono: 24 bande Bark e *sharpness*, gli stessi del mio colore in comune e del nucleo dei quattro descrittori.
3. **Il problema aperto è il mio.** Il passaggio da descrittori a una somiglianza percepita era aperto nel 2007 e lo è ancora: è ciò che ho trovato il 18 novembre (la sovrapposizione dipende dall'altezza). Sostiene l'argomento "proposta, non prescrizione" e il controargomento della scheda di Academic English.
4. **Due costi, due direzioni.** Costo di bersaglio (somiglianza a un modello) e costo di concatenazione (continuità nel tempo). Nello spazio: il rapporto fra suoni simultanei (verticale) e la continuità della posizione nel tempo (inerzia, glide: orizzontale). Selezione locale contro globale = regole per accordo contro calibrazione globale in I3DA.
5. **Il compositore nel ciclo.** Schwarz riconosce che comporre è iterativo: bloccare unità, scartarne altre. Da lui le correzioni restano gesti di lavoro; da me diventano dati (curva di correzione, registro).
6. **Partitura simbolica o audio come bersaglio.** È il passaggio del mio dottorato: I3DA parte dalla partitura simbolica, ICST dall'audio.
7. **Dallo spazio dei descrittori alla sala.** CataRT naviga uno spazio astratto di descrittori; Einbond e Schwarz (2010) lo proiettano nella sala, così la posizione di un suono è il suo timbro (posizione assoluta). Da me la distanza fra due suoni è il loro rapporto: lo stesso suono può stare ovunque e lo spazio può contraddire il timbro. È il modo più chiaro per spiegare la differenza all'ICST.
8. **Gestibilità.** "Solo un supporto automatico supera il limite di ciò che si gestisce a mano" = l'argomento della scala (molte sorgenti, molti altoparlanti) della figura 1 di I3DA.

**Spunti da parcheggiare (non decisi):**
- Lo spettro del descrittore (bande di modulazione 0–1–10–20–40–100 Hz) come misura del "destino comune": due suoni che oscillano allo stesso modo tendono a raggrupparsi. Vicino alle modulazioni spettro-temporali (Patil, Thoret) viste il 18 novembre e alla curva di sincronia.
- L'attacco porta l'identità del suono: separare nello spazio attacco e sostegno di uno stesso suono come modo di "aprirlo".
- Un corpus delle registrazioni modulari per costruire le famiglie di suoni dell'étude e coppie di prova con descrittori noti (CataRT, FluCoMa).
