# Gatti & Fiorini 2025, Automated Corpus Spatialization in Somax2

**Riferimento:** Gatti, A. M., & Fiorini, M. (2025). Spatial Awareness and Influence for Co-Creative Agents: Introducing Automated Corpus Spatialization in Somax2. *Sound and Music Computing Conference (SMC 2025)*, Graz, luglio 2025. HAL: hal-05093043.
**Chiave:** `gatti2025`. PDF in ~/Downloads (`SMC2025_Spatial_Agents_Camera_Ready.pdf`). Letto per intero il 24 nov 2026. Fiorini = IRCAM (vedi anche la sua tesi in reference_ircam_theses).

## Che cosa dice
- Estensione di **Somax2** (improvvisazione uomo-macchina, IRCAM REACH): ogni sorgente viene spazializzata in tempo reale dai propri descrittori (loudness percettiva, centroide, rolloff, spread, variazione spettrale) e dagli attacchi.
- Modulo **Circular Auto Spat (CAS):** traiettorie **circolari**. Velocità = variazione spettrale × numero di attacchi in 8 s ("più transitori, più veloce"; fino a 8 Hz); verso che si inverte con i picchi di loudness o un attacco forte; raggio da centroide + rolloff ("grave al centro, acuto verso il bordo"); elevazione dal centroide.
- **Metafore percettive esplicite** (§2.4): suoni tenuti si espandono, attacchi cambiano direzione, l'altezza va in alto. §3.3: "più il suono è sinusoidale, più lo spazio si contrae; un rumore bianco occupa più volume" (via spat5.hoa.focus).
- **Influenza spaziale fra agenti:** modo *Influencer Leader* (le altre sorgenti messe a 180° o a intervalli angolari dall'influencer, per non sovrapporsi: separazione garantita) e modo *Emergent* (ogni sorgente si muove per conto suo dal proprio timbro).
- Valutazione: demo all'IRCAM Forum 2025, solo feedback informale; gli autori dicono che non è una valutazione strutturata.

## Perché conta per me
1. **È il precedente più diretto della regola 2:** "tonale = punto, rumoroso = campo" è già la loro metafora. Va citato; la mia differenza è il peso con segno (si può rovesciare) e la lettura di rapporti fra suoni nelle regole 1 e 3.
2. Anche loro usano **regole esplicite** (metafore euristiche): non posso dire "nessuno usa regole". Posso dire: regole sulle caratteristiche di un suono, non sui rapporti fra suoni.
3. Il rapporto fra sorgenti c'è, ma è **di ruolo e di angolo** (influencer, 180°), non di somiglianza timbrica, e mira sempre alla separazione.
4. Traiettorie circolari = figure geometriche, che io evito (stati, non traiettorie).
5. Tempo reale e improvvisazione contro composizione in studio con registro delle correzioni.
6. La sezione 2.2 sui descrittori è una buona spiegazione da manuale (citata nella versione da studio del paper LaTeX).

## Che cosa ha sottolineato Lorenzo (annotazioni Zotero, esportate il 16 dic 2026; nota dell'agente del 19 dic)

Chiave Zotero `NS97A5NY`. Una sola sottolineatura, lunga, a p. 3: copre le sezioni 2.2 e 2.3. Nessun commento.

- §2.2, descrittori: «Audio descriptors, also known as audio features, provide numerical representations of sound characteristics and are widely used for analysis, synthesis, and interactive applications. These descriptors can be categorized into temporal, spectral, and harmonic features.» Temporali: «RMS energy, zero-crossing rate (ZCR), and transient detection»; spettrali: «spectral centroid, spectral flux, spectral flatness, and Mel-Frequency Cepstral Coefficients (MFCCs)»; armonici: «pitch estimation, chroma features, and inharmonicity». Per il tempo reale in Max/MSP: «MuBu [27] is a powerful framework for real-time feature extraction and corpus-based concatenative synthesis. FluCoMa [28] enables advanced machine-learning-driven audio descriptor analysis.»
- §2.3, la spazializzazione in tempo reale come parametro di composizione, con una piccola storia: *Répons* di Boulez, dove «The spatial placement of sound sources responded dynamically to spectral transformations, highlighting spatialization as an essential compositional parameter»; *Mortuos Plango, Vivos Voco* di Harvey; *Gesang der Jünglinge*, *Kontakte* e *Oktophonie* di Stockhausen; *Turenas* di Chowning, che «embodies both sound localization and Frequency Modulation (FM) synthesis to create illusory motion of sound in space»; poi Barrett, *Little Animals* (2008), e Giannini, *Le vent qui hurle*, che «leverage real-time spectral analysis and Ambisonics to create evolving spatial trajectories».

**Dove serve.** La divisione temporale/spettrale/armonica è la seconda tassonomia dei descrittori sottolineata da Lorenzo, accanto a quella a tre livelli di Ghisi 2017 (p. 26, stessa esportazione): §5.2. È anche nel documento di metodologia per Hanna («gruppi temporale/spettrale/armonico, MuBu e FluCoMa», ICST_Zurich §148, verificato il 15 dic). La storia del §2.3 serve al §2.3 della tesi e al §5.4: *Répons* è la famiglia "spazio guidato dalla morfologia" del log ICST §124 (verificato su Boulez e Gerzso 1988). Barrett 2008 e Giannini sono citati da Gatti e Fiorini attraverso le loro note [33]–[35]: prima di usarli nella tesi vanno cercate le fonti primarie (non sono in `tesi.bib` con questi titoli).
