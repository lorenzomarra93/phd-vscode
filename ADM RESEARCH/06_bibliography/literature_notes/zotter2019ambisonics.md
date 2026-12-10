---
title: "Ambisonics: A Practical 3D Audio Theory for Recording, Studio Production, Sound Reinforcement, and Virtual Reality"
authors: "Zotter, F.; Frank, M."
year: 2019
venue: "Springer, Springer Topics in Signal Processing 19; DOI 10.1007/978-3-030-17207-7 (accesso aperto)"
citekey: zotter_frank_ambisonics
strand: [percettivo, standard]
tags: [phantom-imaging, perceptual-eval, spatialization-tools]
status: letto
pdf: "PDF aperto Springer (link.springer.com/content/pdf/10.1007/978-3-030-17207-7.pdf), 223 pp. di PDF; pagina stampata = pagina PDF − 14. Letto PER PARTI il 10 dic 2026: cap. 2 intero (pp. 23–38); abstract del cap. 4 (pp. 53–54); §4.5–4.6 (pp. 61–67); §4.9.2–4.10 e inizio §4.11 (pp. 73–85); §5.2.3–5.2.4 (pp. 107–110). Figure viste solo attraverso le didascalie (testo estratto con pdftotext)."
related: ["[[kronlachner2014]]", "[[blauert_spatialhearing]]", "[[sharma2014]]", "[[lossius2009]]", "[[MOC_percettivo]]"]
---

# Zotter e Frank 2019, Ambisonics: percezione, vettore energia, AllRAD

*Nota dell'agente (10 dic 2026, giro del pomeriggio). Citato nel cap. 4 della tesi, §4.8 ("Impianti con più altoparlanti, come le cupole ambisoniche o la Wave Field Synthesis, rendono la direzione molto meglio (Zotter e Frank 2019)"), e usato come fonte secondaria per la* forward dominance *e il* warping *del §4.5 (verifiche dell'8 dic in `salute_della_tesi.md`). Letto per capire che cosa il libro dice davvero sulla direzione delle immagini fantasma, sul confronto fra disposizioni e sul 4+5+0 dell'ITU, e per controllare le pagine già citate.*

## In una frase
Manuale aperto dell'IEM di Graz: dai modelli percettivi della riproduzione multi-altoparlante (sonorità $E$, vettore energia $\mathbf r_E$, larghezza) costruisce panning e decodifica Ambisonics di ordine alto, compresa la decodifica AllRAD per impianti irregolari, e la confronta su studi e sale reali.

## Tesi / risultato centrale
- **Tre stimatori di Gerzon bastano per la maggior parte dei suoni stazionari.** Gli esperimenti del cap. 2 permettono "to firmly establish Gerzon's [1] E, r E and ‖r E‖ estimators for perceived loudness, direction, and width that apply to most stationary sounds in typical studio and performance environments" (pp. 23–24). Direzione percepita: $\mathbf r_E = \sum g_l^2\theta_l / \sum g_l^2$ (eq. 2.7, p. 32). "Figure 2.6 indicates that in most cases focusing on r E is reasonable and sufficiently precise" (p. 30).
- **Larghezza.** La lunghezza di $\mathbf r_E$ dà la larghezza: gli ascoltatori di Frank indicano circa 5/8 dell'apertura geometrica, da cui lo stimatore ASW = 5/8 · 2 arccos‖$\mathbf r_E$‖ (eq. 2.11, p. 35). Un altoparlante centrale aggiunto restringe l'immagine (p. 34).
- **Panning per differenza di livello sul ±30°.** Con differenze di livello la dispersione delle direzioni percepite è "clearly smaller [...] than 10◦" (p. 25), contro dispersioni fino a 15° con differenze di tempo; le differenze di tempo sono "seldom applicable to reliable angular auditory event placement" (p. 25).
- **Coppie laterali.** Sulla coppia laterale di 60° le curve di panning hanno, a confronto con la coppia frontale, "pretty much the same tendency", "Despite the considerably different spread" (didascalia fig. 2.4, p. 28). In camera anecoica molte distorsioni di localizzazione spariscono se l'ascoltatore muove la testa di qualche centimetro (p. 27).
- **Movimento e colorazione.** Una sorgente che si sposta fra due altoparlanti produce una colorazione udibile (filtro a pettine), mentre le sorgenti ferme, secondo Theile, "are perceived without coloration" (p. 37). Conviene "to activate always a few loudspeaker to stabilize the coloration" (p. 37). La qualità complessiva del surround dipende per il 70% dalla fedeltà timbrica (p. 36).
- **Ordini alti, più stabilità.** Gli esperimenti di Frank sull'IEM CUBE (12 altoparlanti) "indicate a more stable localization with high orders" (didascalia fig. 4.5, p. 62); il punto d'ascolto utile copre quasi tutta l'area del CUBE ed "is smallest for 1st-order Ambisonics" (didascalia fig. 4.8, p. 65).
- **AllRAD sul 4+5+0 dell'ITU.** Sul 4+5+0 (BS.2051, cit. [44] nella versione 2018) AllRAD permette il 5° ordine, "which resolves the frontal loudspeaker triplet much better for horizontal panning" (p. 80). Nel complesso AllRAD, per errore di direzione, larghezza, flessibilità e semplicità, "has often proven to be clearly superior in practice" rispetto a EPAD (p. 81). Ma sul fronte del 4+5+0 AllRAD tende ad attenuare i segnali "in too closely spaced loudspeaker ensembles as in the front section of the ITU [44] 4 + 5 + 0" (p. 81).
- **Molti canali, mappe più lisce.** "it is easier for loudspeaker systems of many channels such as IEM CUBE, mAmbA, Lobby, and Ligeti Hall in Fig. 4.22 to yield smooth loudness and width mappings" (p. 82); anche con pochi altoparlanti piccoli spostamenti aiutano, come nell'IEM Production Studio, i cui ±45° nello strato alto sono "superior to a ±30◦ spacing" (p. 82).

## Cosa citare (e dove nella mia tesi)
- "indicate a more stable localization with high orders" (didascalia fig. 4.5, p. 62) e "it is easier for loudspeaker systems of many channels [...] to yield smooth loudness and width mappings" (p. 82). → §4.8: sono le due frasi che reggono "le cupole ambisoniche rendono la direzione molto meglio". Nessuna delle due confronta direttamente una cupola con il 7.1.4.
- "which resolves the frontal loudspeaker triplet much better for horizontal panning" (p. 80) e l'attenuazione "in too closely spaced loudspeaker ensembles as in the front section of the ITU [44] 4 + 5 + 0" (p. 81). → §4.5 e §4.8: anche in un impianto ITU il fronte è la zona più fitta di altoparlanti, il che appoggia la calibrazione frontale, ma con un renderer Ambisonics il fronte fitto ha i suoi problemi.
- "Despite the considerably different spread, frontal and lateral stereo pairs seem to yield pretty much the same tendency" (didascalia fig. 2.4, p. 28). → §4.8: precisa "le immagini fantasma [...] diventano ambigue ai lati": per il panning di livello il libro mostra la stessa tendenza ai lati, con una dispersione diversa. L'ambiguità laterale va appoggiata su Ratliff 1974 (p. 18) e Blauert, non su Zotter e Frank.
- Colorazione dei movimenti (p. 37). → §4.4 (glissandi di 250 ms) e §4.8: un oggetto che si sposta fra altoparlanti cambia timbro; le posizioni ferme no. Un limite in più per l'ascolto su altoparlanti, che il binaurale nasconde.
- "Gerzon [27, Eq. 4a] described the effect dominance that is meant to warp the Ambisonic surround scene to modify how vitally the essential parts in front of the scene are presented." (p. 109). "In the same fashion, Kronlachner [17] describes another warping curve that warps with regard to fixed horizontal plane and pole" (p. 110). → §4.5, accanto a Gerzon e Barton 1992 e Kronlachner 2014. **Attenzione alle pagine:** in `salute_della_tesi.md` (riga dell'8 dic) sono indicate p. 110 e p. 111; nel PDF Springer le pagine stampate sono 109 e 110 (verificato sull'intestazione delle pagine).

## Metodo riusabile
- **Il vettore energia come controllo della scena senza test d'ascolto.** Con i guadagni di un panning (es. VBAP) sulle posizioni nominali del 7.1.4, $\mathbf r_E$ (eq. 2.7, p. 32) dà la direzione prevista e ‖$\mathbf r_E$‖ la larghezza (eq. 2.11, p. 35). Si potrebbe calcolare per le dodici posizioni d'arrivo del caso di studio: quanto si allontana la direzione prevista da quella scritta dalle regole, soprattutto dietro? È un modello, non un ascolto, e il Renderer Dolby non usa per forza VBAP.
- **L'area utile** (errore previsto sotto 30° per una direzione, p. 33; media su tutte le direzioni, fig. 2.10, p. 34): utile per il cap. 5 nelle sale dell'ICST, dove gli ascoltatori sono più di uno.
- **Il numero di altoparlanti attivi costante** come regola pratica contro la colorazione dei movimenti (p. 37).

## Come si collega al mio lavoro
È la fonte percettiva e tecnica per il passaggio dal 7.1.4 in binaurale (cap. 4) alle cupole dell'ICST (cap. 5). Dà al §4.8 un linguaggio misurabile (direzione e larghezza da $\mathbf r_E$) e mostra che il fronte di un impianto ITU è la zona più fitta, il che è coerente con la calibrazione frontale del §4.5. Con [[kronlachner2014]] chiude la genealogia della *forward dominance* (p. 109–110). Con [[blauert_spatialhearing]] e Ratliff 1974 copre la localizzazione; con [[sharma2014]] (stesso gruppo IEM) il formato dell'ascolto fra colleghi.

## Gap / limiti (spazio che lascio io)
Tutto il libro tratta il panning e la decodifica come problema di fedeltà: dove arriva l'immagine rispetto a dove l'ho messa. Non dice nulla su perché mettere un suono in un posto. La logica che ricava il posto dalla partitura (R1–R3) è fuori dal suo campo. Gli esperimenti usano rumore rosa e impulsi, quasi mai musica (eccezioni: Lee, pp. 25–26); il confronto fra impianti è fatto con modelli (figg. 4.20–4.23), non con ascolti comparativi cupola contro 7.1.4.

## Bibliografia utile da inseguire
Gerzon 1992, *General metatheory of auditory localization* (AES prepr. 3306, gli stimatori $E$ e $\mathbf r_E$); Frank 2013 e Frank e Zotter 2017 (*Exploring the perceptual sweet area in ambisonics*, AES 142); Zotter e Frank 2012, AllRAD (*JAES* 60(10)); Stitt (localizzazione fuori centro); Theile e Plenge 1977 (panning a coppie sul cerchio); Lee 2013 (panning con materiale musicale).

## Che cosa conferma, precisa o smentisce del cap. 4
- **§4.8, "Impianti con più altoparlanti [...] rendono la direzione molto meglio (Zotter e Frank 2019)": conferma, con una precisazione.** Il libro mostra localizzazione più stabile con ordini alti (p. 62), area utile più grande (p. 65) e mappe di sonorità e larghezza più lisce con molti canali (p. 82). Non confronta mai direttamente una cupola con il 7.1.4; il confronto è un'inferenza del capitolo. Proposta: "rendono la direzione più stabile, anche fuori dal centro (Zotter e Frank 2019, pp. 62, 65, 82)".
- **§4.8, immagini fantasma "ambigue ai lati e dietro": non è nel libro.** Per il panning di livello, coppia frontale e laterale di 60° danno "pretty much the same tendency" (p. 28). Il libro non va citato per l'ambiguità laterale; restano Ratliff 1974 e Blauert.
- **§4.5, palcoscenico frontale: appoggio indiretto.** Nel 4+5+0 il fronte è la zona più fitta (L, C, R), e il 5° ordine "resolves the frontal loudspeaker triplet much better" (p. 80). Ma il libro non parla di stabilità percettiva del settore ±30° in quanto tale.
- **§4.5, *forward dominance* e *warping*: conferma**, con le pagine corrette: p. 109 (Gerzon) e p. 110 (Kronlachner), non 110 e 111.
- **§4.4, glissandi: aggiunge un limite** non detto nel capitolo: il movimento fra altoparlanti colora il suono (p. 37).
