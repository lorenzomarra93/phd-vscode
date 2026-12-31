---
title: "SEE-2-SOUND: Zero-Shot Spatial Environment-to-Spatial Sound"
authors: "Dagli, R.; Prakash, S.; Wu, R.; Khosravani, H."
year: 2025
venue: "Versione letta: preprint arXiv:2406.06612v2 [cs.CV], 7 lug 2025, 13 pp. (University of Toronto). In tesi.bib: @misc, doi 10.1145/3721250.3742965 (ACM), pages 1-2; la versione ACM a due pagine non l'ho letta."
citekey: dagli2025sound
strand: [film, standard]
tags: [object-based, spatialization-tools, perceptual-eval, gap-narrative-vs-element]
status: letta
pdf: "https://arxiv.org/pdf/2406.06612 ; scaricato il 31 dic 2026 (13 pagine: pp. 1-7 testo, pp. 7-9 bibliografia, pp. 10-12 appendici A-D). Testo estratto con pdftotext (con e senza -layout, perché è a due colonne). Letto per intero, appendici e protocollo dell'ascolto compresi; le figure sono immagini e ho letto solo le didascalie. Esempi audio non ascoltati. Il PDF arXiv non ha numeri di pagina stampati: cito 'p. N del PDF'."
related: ["[[singh2021image2reverb]]", "[[qiu2025audiovisual]]", "[[rothe2019guidance]]", "[[andre2013validated]]", "[[knighthill2019sonic]]", "[[MOC_film_music]]", "[[MOC_standard_tecnici]]"]
---

# Dagli et al. 2025, SEE-2-SOUND: l'immagine decide dove sta ogni suono

*Nota dell'agente (31 dic 2026, per §6.4 e §1.3). Sostituisce Oja 2024 (De Gruyter, pagina protetta contro i programmi automatici). Il primo sostituto in lista, Kuwahara e Oikawa 2026, non si scaricava (ACM, stessa protezione). Voce `da-leggere` dei cap. 1 e 6 dal 25 dic; la mappa del cap. 1 chiedeva di leggerla "per dire con precisione che cosa ricavano dall'immagine e che cosa lasciano al fonico".*

**Discrepanze con i metadati.** In `tesi.bib` la voce ha DOI ACM e `pages = {1--2}`: è con ogni probabilità il riassunto breve uscito presso ACM. Ho letto invece la versione lunga di arXiv (v2, 13 pagine), che non riporta la sede ACM. Autori, titolo e anno coincidono. Le pagine citate qui sono quelle del PDF arXiv, non quelle della versione ACM.

## In una frase
Una catena di modelli già pronti che prende un'immagine o un video, trova gli oggetti, stima la loro profondità, genera un suono mono per ciascuno e li mette in un 5.1 secondo la loro posizione 3D.

## Tesi / risultato centrale
Il metodo, detto dagli autori: "a zero-shot approach that decomposes the task into (1) identifying visual regions of interest; (2) locating these elements in 3D space; (3) generating mono-audio for each; and (4) integrating them into spatial audio." (p. 1 del PDF). I pezzi sono Segment Anything per gli oggetti, Depth Anything per la profondità e CoDi per il suono di ogni ritaglio (p. 2 e p. 4 del PDF). Gli oggetti diventano riquadri; "We find that using AABBs usually works better for generating spatial audio." (p. 4 del PDF).

La resa spaziale è molto semplice. Con pyroomacoustics gli autori simulano solo il suono diretto: "our implementation focuses solely on direct sound propagation without computing room impulse responses (RIRs) or reflections, making the room geometry irrelevant to the final output." (p. 5 del PDF). Ogni canale riceve la somma dei suoni con un ritardo e un'attenuazione dati dalla distanza (eq. 4, p. 5 del PDF). I microfoni seguono, secondo il testo, la disposizione ITU-R BS.775 (p. 5 del PDF); le coordinate dell'appendice però mettono i sei microfoni sui tre assi a distanza 100, non sugli angoli ITU (p. 10 del PDF). Il punto non è chiarito.

La valutazione ha due parti. La prima è una metrica nuova: somiglianza fra il suono generato e la sua versione passata per AViTAR (tab. 1, p. 5 del PDF) e un punteggio CLIP fra suono e immagine su 1000 immagini COCO (tab. 2, pp. 5-6 del PDF). La seconda è un questionario con 43 valutatori, in cuffia, anche se "the optimal testing condition involves 5.1 surround speakers" (p. 10 del PDF). I test χ² misurano lo scarto da una risposta uniforme (tab. 3, p. 6 del PDF). L'identificazione "vero spaziale o mono" non è significativa (p = 9,345 × 10⁻², tab. 3): chi ascolta non distingue in modo affidabile il risultato dal mono. Gli autori non commentano questo dato.

## Cosa citare (e dove nella mia tesi)
Citazioni copiate dal testo estratto e ricontrollate con grep; pagine del PDF arXiv.
- Il metodo in quattro passi (p. 1 del PDF, citato sopra) → §1.3 e §6.4: è la forma più pura della posizione presa dall'immagine. Ogni oggetto visibile diventa una sorgente nel punto in cui si vede. È il modello "element-driven" che la tesi mette in discussione (tag `gap-narrative-vs-element`).
- "By generating spatial audio that accurately corresponds to visual elements, we can significantly enhance the immersion of images and videos" (p. 2 del PDF) → §6.4: l'ipotesi implicita è che corrispondenza = immersione. Non c'è fuori campo, né contrappunto, né scelta di cosa far sentire.
- "the task of spatial audio generation is challenging since there are multiple possible ground truth spatial audios for a given image or video." (p. 6 del PDF) → §6.4 e §7.5: gli autori ammettono che per una stessa immagine esistono molti suoni spaziali possibili. Per un ingegnere è un problema di valutazione; per la tesi è lo spazio della scelta compositiva.
- "SEE-2-SOUND does not generate audios based on any motion cues but solely based on the image priors." (p. 6 del PDF) → §6.4: il sistema non conosce il tempo del montaggio, solo il fotogramma.
- "our implementation focuses solely on direct sound propagation without computing room impulse responses (RIRs) or reflections, making the room geometry irrelevant to the final output." (p. 5 del PDF) → §6.2 di lato, accanto a [[singh2021image2reverb]]: qui l'immagine dà la posizione ma non la sala. Image2Reverb fa il contrario (la sala senza le posizioni).
- Il dato sull'identificazione "spaziale o mono" non significativo (tab. 3, p. 6 del PDF) → §6.4 e §3.6: anche chi lo progetta non mostra che l'ascoltatore senta la differenza. Va riportato con cautela: 43 persone in cuffia, prova online, su un 5.1 reso in cuffia.

## Metodo riusabile
- La catena segmentazione → profondità → coordinate (pp. 4 e 10 del PDF) si può usare *come analisi*, non come generazione: per un video dell'opera di Greenwich (§6.3) dà una mappa automatica di "dove sono gli oggetti visibili". Si può poi misurare quanto il suono composto si allontana da quella mappa. È un modo per rendere misurabile il contrappunto spaziale del §6.4.
- Il protocollo dell'ascolto in appendice B (pp. 10-11 del PDF): scale da 1 a 5 per realismo, immersione, accuratezza, chiarezza e coerenza, con le definizioni; domande su direzione e distanza di due sorgenti; prova "vero o falso". Riprendibile in parte per il §5.7, correggendo i punti deboli (cuffia invece di altoparlanti, test χ² contro l'uniforme).

## Come si collega al mio lavoro
Il testo appartiene alla linea "l'immagine sceglie il suono" della mappa del cap. 6, con [[singh2021image2reverb]] e [[qiu2025audiovisual]]. Per la tesi è utile come termine di confronto netto. Qui lo spazio del suono è una copia dello spazio dell'immagine: un oggetto, un suono, una posizione. Il cap. 3 mostra che i mix reali non funzionano così (il fronte domina, la musica non ha posto nella scena), e il §6.4 vuole usare lo scarto fra immagine e suono come mezzo di scrittura. SEE-2-SOUND porta a zero proprio quello scarto. Per il §1.3 è la prova che la posizione degli oggetti oggi si può ricavare in automatico dall'immagine; quindi la domanda della tesi non è "come si posiziona", ma "che cosa si sceglie di non far coincidere". Va letto con [[rothe2019guidance]] (il suono che guida lo sguardo nel 360°) e [[andre2013validated]] (coerenza fra posto dell'immagine e posto del suono in sala), che misurano la percezione, mentre qui la percezione è appena sfiorata ([[MOC_film_music]], [[MOC_standard_tecnici]]).

## Gap / limiti (spazio che lascio io)
- Nessuna musica, nessun montaggio, nessun fuori campo: solo oggetti visibili in un fotogramma.
- Solo suono diretto, niente sala (p. 5 del PDF).
- Il 5.1 è dichiarato ITU, ma le coordinate dei microfoni in appendice non lo sono (p. 10 del PDF).
- Valutazione debole: 43 persone in cuffia; i test misurano lo scarto dall'uniforme, non una preferenza fra metodi; la prova "spaziale o mono" non è significativa (tab. 3).
- La metrica quantitativa confronta il sistema con sé stesso passato per un altro modello (AViTAR), non con un suono di riferimento (tab. 1).
- Niente oggetti ADM: le posizioni non sono metadati ma si perdono nel mix a canali.

## Bibliografia utile da inseguire
- Chen, C. et al. 2022a, "Visual acoustic matching" (AViTAR), CVPR 2022, pp. 18858-18868 (p. 7 del PDF): l'acustica di una sala ricavata dall'immagine e applicata al suono. Vicino a [[singh2021image2reverb]].
- Li, D., Langlois, T. R. e Zheng, C. 2018, "Scene-aware audio for 360 videos", *ACM Transactions on Graphics* 37(4) (p. 8 del PDF).
- Morgado, P. et al. 2018, "Self-Supervised Generation of Spatial Audio for 360 deg Video", NeurIPS 31 (p. 8 del PDF): l'audio ambisonico ricavato dal video a 360°.
- Gao, R. e Grauman, K. 2019, "2.5 d visual sound", CVPR 2019 (p. 7 del PDF): dal mono al binaurale guidato dall'immagine.
- Ratnarajah, A. et al. 2023, "AV-RIR: Audio-Visual Room Impulse Response Estimation", arXiv:2312.00834 (p. 8 del PDF): per §6.2.

## Note dell'agente (31 dic 2026)
Letto per intero. Tutte le citazioni testuali sono state cercate con grep sul testo estratto (senza -layout, dopo aver riunito le righe) e trovate alla pagina del PDF indicata. I valori della tab. 3 sono stati controllati sull'estrazione con -layout, dove la tabella resta allineata. La lettura della tab. 3 (p del test "Adversarial Identification" sopra 0,05) è mia: il testo degli autori dice solo che i valori sotto 0,05 indicano uno scarto significativo dall'uniforme.
