# I3DA 2026: abstract vicini alla ricerca

Fonte: https://easychair.org/smart-program/I3DA2026/ (letto il 4 nov 2026, 70 abstract su tre giorni).
Testo completo in `programma_completo_19-21nov_easychair.txt`, nella stessa cartella.

## Il tuo slot

**Ven 20 nov, S11 *Creative Practice & Immersive Media*, Warwick hall, chair Jonathan Berger (CCRMA).**
09:00 Rizza et al. · 09:15 Upthegrove et al. · **09:30 Marra** · 09:45 Cieciura & Jackson · 10:00 Grazioli et al.
Gli slot sono di 15' esatti, Q&A compreso. Il deck dura circa 12'30": restano circa 2' per le domande.
Dopo la sessione c'è il keynote di Monacchi (10:15).

**L'abstract nel programma è quello vecchio della submission.** Dice "maps them deterministically onto
ADM-OSC spatial parameters (azimuth, elevation, distance)", mentre la versione DEFINITIVO usa coordinate
**cartesiane**, un oggetto per voce, più la calibrazione globale e i risultati sul quartetto. Conviene
aggiornarlo su EasyChair (se il campo abstract è ancora modificabile) o chiederlo a info@i3da2026.org;
il programma è dichiarato "first draft". Se resta così, chi legge l'abstract in sala si aspetta coordinate polari.

## I più vicini, per filone

### Spazio come parametro strutturale (il tuo vicinato diretto)
- **Pavia, *Toward a Spatial Grammar for Immersive Music*** (poster P6, ven 17–18). Quattro livelli:
  parametrico, funzionale (vicinanza, separazione, raggruppamento), sintattico, gestuale; caso *Risonanze*,
  da WFS a 8 canali. È il paper più vicino al tuo: lei parte dalla percezione (Gestalt) e il suo problema
  è il trasferimento fra impianti; tu parti dalla partitura e dalle regole. Il suo livello "funzionale" è il tuo
  asse "uno o molti". La sua "translation across systems" è la tua calibrazione layout-aware. Lei non ha
  regole che leggono la partitura. Da vedere al poster.
- **Nebbiolo Di Castri, Zane, Ovarini, Sellan (Studio Pase), *Space as Compositional Material*** (sab S12, 9:15).
  Prototipo di authoring: renderer a matrice sullo spazio reale, zone da IR, layout virtuali ("speaker-objects").
  Separa il progetto dallo spazio di riproduzione e tiene la coerenza fra ambienti: è la stessa domanda della
  calibrazione, risolta per simulazione e non per regole. Zane è anche direttrice della Fondazione Levi.
- **Di Furia & Andreuccetti, *Hutchinson Synthesis*** (ven S11b, 16:15). La direzione in HOA (fino al 7° ordine)
  è una dimensione della "nicchia" come tempo, frequenza e ampiezza; distribuzioni stocastiche (GIGP),
  validazione con MMD. Contrasto utile: generativo e stocastico contro deterministico e guidato dalla partitura.

### Timbro → spazio (ICST, "uno o molti")
- **Rizza, Pizzato, Cigana, Novello, *Composing Hybrid Sonic Spaces Through Convolution*** (S11, 9:00,
  subito prima di te). "Spatial perception emerges from timbral interaction": convoluzione con sorgenti non spaziali,
  tre casi (fixed media, live electronics da partitura, improvvisazione), quadrifonia. Da aggiungere alla prior art
  timbro→spazio insieme a Kim-Boyle e Normandeau. Rizza è nel Dottorato d'Interesse Nazionale (Castelfranco), come te.
  Il loro *Anguane di Ferro* è la demo D4 (ven 16:30).
- **Elsom & Kearney, *6-DoF Extended Source Rendering via Spherical Acoustic Holography*** (ven S4, 14:45).
  Le sorgenti estese di forma arbitraria rese in modo fisico, contro decorrelazione e copie multiple. È il versante
  tecnico di "aprire un suono": larghezza e forma della sorgente come proprietà fisica.
- **Sharma & Lercher, *Beamforming as Acoustic Embodiment*** (sab S3, 11:30). IKO, qualità scultoree
  (Directionality, Contour, Plasticity; Sharma, Frank, Zotter 2019), "molti corpi" per una voce. Si collega alla
  nota su Margetson/IKO e alla metafora della scultura. Senza accoppiamento con la stanza "non c'è composizione,
  solo playback": è l'opposto della tua pipeline indipendente dal renderer, da citare come attrito.
- **Canavese, Giomi, Magaglio, Vogli (Tempo Reale), *Reinterpreting Berio's Electroacoustic Music*** (gio S2, 14:45).
  *Thema* e *Visage* da stereo a immersivo, con separazione delle sorgenti e unmixing spettrale per assegnare
  componenti a posizioni. Spazializzazione come lettura critica. Canavese l'hai già sentito al Martini Elettrico.
  Gio pomeriggio: c'è solo se arrivi in tempo.

### Film, immagine, produzione (asse principale e Greenwich)
- **Cieciura, Barreiro, Jackson, *Futures Studio*** (sab S12, 9:45). Studio di virtual production a Royal Holloway
  con 25 canali (5+16+4) attorno al volume e parete LED; banco di prova per uno spazio a Pinewood. Metadati condivisi
  fra immagine e audio immersivo. L'unico paper del convegno dentro la produzione per il cinema, ed è a Londra:
  contatto utile per Greenwich. Cieciura parla anche subito dopo di te (WAVES-4K, 9:45).
- **Apple, *ASAF & APAC*** (ven S4, 15:15) + **keynote di Deep Sen** (sab 10:15). Formato con metadati, canali,
  oggetti e Ambisonics e renderer adattivo, nato per la VR e ora per musica e serie. Rilevante per la questione
  ADM contro altri formati e per la nota su Apple Music spaziale.
- **Dickins & Rogers, *Filling the House*** (sab S3, 12:00). Audio a oggetti in una sala da concerto (City Recital
  Hall, Sydney) per 3–4 anni: la pratica reale contro la promessa del rendering.
- **Yoshida et al., *AI-Assisted Soundscape Generation for 3D Scenes*** (ven S7, 11:30). Scarto fra la stanza
  predetta dall'immagine e quella che l'ascoltatore si aspetta dalla scena visiva: tocca il vincolo dell'immagine
  (lacuna Greenwich).

### Strumenti e workflow
- **McCormack & Estakhrian, controller emisferico** (gio S2, 15:15; demo D5 sab 14:00). OSC, plugin aperti,
  scrittura di automazioni con gesti in Reaper: l'opposto manuale della tua automazione da regole.
- **Majumder & Anderson, *Listener-Aware Objective Evaluation*** (ven S7, 11:45). Valutazione solo DSP
  (rugosità, distanza spettrale) senza ascoltatori; da confrontare con il primo livello della tua validazione (rE/rV).

### Rete e persone
- **Keddie, Bulut, Mahtani, *Spatial Sound Consortium*** (sab S12, 9:30, panel). Rete di studi: Columbia CMC,
  SARC, BEAST, NOTAM, MONOM, Sounding Future, Harvestworks. Micro-residenze circolanti: una possibile occasione
  dopo i visiting.
- Keynote: **Monacchi** (ven 10:15, e installazione ven 15–18 a turni da 15 persone, foglio alla porta),
  **Emma-Kate Matthews** (ven 14:00, *Inhabiting Resonant Bodies in Spatiosonic Fields*), **Deep Sen** (sab 10:15).
