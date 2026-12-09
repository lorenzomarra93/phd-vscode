---
title: "Adaptive Digital Audio Effects (A-DAFx): A New Class of Sound Transformations"
authors: "Verfaille, V.; Zölzer, U.; Arfib, D."
year: 2006
venue: "IEEE Transactions on Audio, Speech, and Language Processing 14(5): 1817–1831, DOI 10.1109/TSA.2005.858531"
citekey: verfaille2006
strand: [compositivo, analitico]
tags: [spectral-descriptors, spatialization-tools, rules-as-composition]
status: letto
pdf: "copia aperta su HAL (CC BY 4.0): https://hal.science/hal-00095922v1/file/Verfaille2006.pdf. Il PDF ha una copertina HAL e poi 15 pagine numerate 1–15 in basso, che corrispondono alle pp. 1817–1831 della rivista (pagina n = p. 1816+n). Cito le pagine della rivista. Letto per intero il 9 dic 2026."
related: ["[[perezgonzalez2010]]", "[[peeters2011]]", "[[timbre_spatialisation]]", "[[MOC_filone_compositivo]]"]
---

# Verfaille, Zölzer e Arfib 2006, gli effetti adattivi

*Nota dell'agente (9 dic 2026, giro del pomeriggio). Voce `citata` di `tesi.bib`, cap. 5. Cercavo soprattutto che cosa dice sulla spazializzazione adattiva: c'è una sezione intera (V-E, pp. 1826–1828).*

## In una frase
Gli autori definiscono una classe di effetti audio, gli A-DAFx, i cui parametri cambiano nel tempo seguendo descrittori estratti dal suono stesso (o da un altro suono), attraverso una mappatura in due stadi. Poi mostrano molti esempi, fra cui tre effetti spaziali adattivi.

## Tesi / risultato centrale
"We define adaptive digital audio effects (A-DAFx) as effects with a time-varying control derived from sound features transformed into valid control values using specific mapping functions" (p. 1821). L'idea di fondo è che il suono contiene già il gesto musicale che lo ha prodotto: "The intelligence is in the sound" (p. 1817). Il compressore, l'auto-tune e la sintesi incrociata erano già effetti adattivi; il quadro li generalizza e ne propone di nuovi (p. 1821). Non c'è nessuna prova d'ascolto formale: gli autori stessi chiedono test formali, ma solo per la prosodia (p. 1829).

## Il quadro (con le pagine)
- **Classificazione percettiva** (p. 1817). Gli effetti si ordinano secondo l'attributo percettivo che cambiano di più: intensità, altezza, tempo, spazio, timbro. Per lo spazio l'ascolto ha tre attributi: posizione, direttività, effetto della sala (p. 1818).
- **Quattro forme** (p. 1821). Auto-adattivo: descrittori dal segnale d'ingresso. Esterno-adattivo: da un altro segnale. A retroazione: dal segnale d'uscita. Cross-adattivo: almeno due segnali, ognuno trattato con i descrittori dell'altro. È la forma che usa [[perezgonzalez2010]] (lo citano a p. 2).
- **Mappatura in due stadi** (pp. 1821–1822). Primo stadio: normalizzare i descrittori, deformarli (soglie, filtro passa-basso, scala logaritmica), combinarli in modo lineare. Secondo stadio: condizionare il segnale di controllo (deformazione specifica dell'effetto, filtro passa-basso, scala ai limiti dati dall'utente). Il gesto dell'esecutore può modificare la mappatura, non il controllo diretto (p. 1822).
- **Breve e lungo termine** (p. 1822). I descrittori a breve termine (energia, centroide, voiciness) danno un controllo continuo, simile a un gesto di modifica. Quelli a lungo termine, calcolati dopo la segmentazione (vibrato, durata, altezza della nota), danno un controllo a passi, simile a un gesto di selezione.
- **L'esattezza del descrittore conta poco** (p. 1821): "any feature can provide a good control: Depending on its mapping to the effect’s controls, it may provide a transformation that sounds." Gli autori aggiungono che i descrittori percettivi sono un punto di partenza migliore.

## Che cosa dicono della spazializzazione adattiva (sez. V-E, pp. 1826–1828)
- **Panoramica adattiva** (p. 1826). Solo panning d'intensità con la legge di Blumlein; niente ritardi, per evitare l'effetto Doppler. L'azimut segue un descrittore. Esempio: trombe sintetiche in FM, azimut guidato dalla brillantezza. "Low-brightness sounds are left panoramized whereas high brightness sounds are right panoramized" (p. 1826). L'attacco va in fretta da sinistra a destra, la coda torna piano: "This adaptive control then provides a spatial spreading effect" (p. 1826).
- **Moto veloce e separazione** (p. 1826). Un controllo sinusoidale troppo rapido si sente come modulazione ad anello, non come moto; con descrittori reali questo non accade perché il moto non è sinusoidale e resta quasi sempre sotto i 20 Hz. E poi: "The fast motions cause a stream segregation effect [87], and the coherence in time between the sound motion and the sound content gives the illusion of splitting a monophonic sound into several sources" (p. 1826).
- **Panoramica spettrale adattiva** (pp. 1826–1827). Ogni bin della STFT riceve il suo azimut, ricavato dai descrittori: lo spettro si distribuisce fra i due altoparlanti. Serve una curva liscia (per esempio l'inviluppo spettrale) per evitare la phasiness. "Adaptive spectral panoramization adds envelopment to the sound when the panoramization curve is smoothed. Otherwise, the signal is split into virtual sources having more or less independent motions and speeds" (p. 1827). Con la voiciness come controllo, "the sound localization varies between a point during attacks and a wide spatial spread during steady state, simulating width variations of the sound source" (p. 1827).
- **Spazializzazione adattiva** (pp. 1827–1828). VBAP su otto altoparlanti, provata con A. Sédès a Paris VIII (ringraziamenti, p. 1829). L'utente dà una traiettoria (per esempio un'ellisse); il suono la percorre con posizione, velocità o accelerazione guidate dai descrittori. L'azimut può seguire il chroma, e allora le note si dispongono su una "scala cromatica" nello spazio (pp. 1827–1828). La velocità guidata dalla voiciness fa muovere il suono solo negli attacchi e nei silenzi, oppure, con la mappatura inversa, solo nelle parti tenute (p. 1828).
- **Ritardo granulare adattivo** (pp. 1828–1829): un effetto multidimensionale che cambia "spatial perception and timbre" (p. 1828); i confini fra attributi percettivi si sfumano (p. 1829).

## Cosa citare (e dove nella mia tesi)
- La definizione di A-DAFx (p. 1821) → §2.3 e §5.4: è il quadro generale di "descrittore → parametro". La regola 1 del plugin è un caso cross-adattivo applicato allo spazio.
- La panoramica guidata dalla brillantezza (p. 1826) → §2.3: un precedente esplicito di "descrittore → posizione", già nel 2006.
- La separazione per moto veloce (p. 1826) → §5.3: se il moto segue il contenuto, un suono solo può sembrare più sorgenti. È un rischio e una risorsa per le regole che muovono le sorgenti.
- Punto contro larghezza con la voiciness (p. 1827) → §5.4: un precedente per legare la larghezza dell'immagine al carattere del suono (attacco stretto, parte tenuta larga).
- Velocità del moto legata agli attacchi o alle parti tenute (p. 1828) → §5.3–5.4: idea di regola temporale, non solo di posizione.
- "There is a complex and subjective equation involving the sound to process, the audio effect, the mapping, the feature, and the will of the musician" (p. 1821) → §5.5: la mappatura resta una scelta del musicista.

## Metodo riusabile
La mappatura in due stadi (combinare e poi condizionare, con filtro passa-basso e limiti dell'utente) è uno schema chiaro per descrivere come il plugin passa dai descrittori alle coordinate. Anche la distinzione fra controllo continuo (breve termine) e controllo a passi (lungo termine) serve per separare regole che seguono il suono istante per istante da regole che decidono per segmenti.

## Come si collega al mio lavoro
È la base teorica del mix automatico cross-adattivo ([[perezgonzalez2010]]) e del filone "descrittore → spazio". A differenza del mix automatico, qui il fine è creativo: gli autori parlano di strumenti per compositori elettroacustici (p. 1829). È quindi più vicino al mio uso delle regole come composizione. Si lega a [[timbre_spatialisation]] (spettro distribuito nello spazio) e a [[peeters2011]] (i descrittori).

## Gap / limiti (spazio che lascio io)
Gli effetti spaziali sono soprattutto stereo; la spazializzazione su otto altoparlanti è descritta in poche righe, senza risultati. Ogni suono è trattato da solo: manca il rapporto fra più sorgenti (chi maschera chi, chi sta vicino a chi), che è il cuore della regola 1. Nessuna prova d'ascolto. Nessun discorso su forma, narrazione o audio a oggetti.

## Bibliografia utile da inseguire
Verfaille 2003, tesi di dottorato (Marseille), più dettagli sulla mappatura e sulla spazializzazione; Verfaille e Arfib 2001, "ADAFx: Adaptive digital audio effects", DAFx-01; Sédès, Courribet, Thiébaut, Verfaille 2003, "Visualisation de l'espace sonore", *Espaces Sonores*, pp. 125–143; Amatriain et al. 2003, "Content-based transformations", JNMR 32(1); Verfaille, Wanderley, Depalle 2005/2006 sulla mappatura gestuale degli effetti adattivi.

## Per la tesi
- §2.3: il quadro "descrittore → parametro" e il primo esempio di posizione guidata da un descrittore (pp. 1821, 1826).
- §5.4: la mappatura in due stadi e i tre effetti spaziali adattivi come precedenti tecnici (pp. 1821–1822, 1826–1828).
- §5.3: separazione per moto e moto legato agli attacchi (pp. 1826, 1828).
