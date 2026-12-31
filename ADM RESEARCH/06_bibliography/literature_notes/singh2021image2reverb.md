---
title: "Image2Reverb: Cross-Modal Reverb Impulse Response Synthesis"
authors: "Singh, N.; Mentch, J.; Ng, J.; Beveridge, M.; Drori, I."
year: 2021
venue: "Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV 2021), pp. 286-295; preprint arXiv:2103.14201 (v2, 13 ago 2021)"
citekey: singh2021image2reverb
strand: [percettivo, film]
tags: [perceptual-eval, spatialization-tools]
status: letta
pdf: "Preprint arXiv v2 (https://arxiv.org/pdf/2103.14201, 22 pagine: pp. 1-8 testo, pp. 8-10 bibliografia, pp. 10-22 materiale supplementare). Scaricato e letto per intero il 31 dic 2026, didascalie e supplemento compresi; le figure sono immagini e ho letto solo le didascalie. Esempi audio sul sito del progetto non ascoltati. Pagine: quelle del PDF arXiv, non quelle degli atti ICCV."
related: ["[[qiu2025audiovisual]]", "[[oberfeld2022reverberation]]", "[[fraisse2026]]", "[[MOC_percettivo]]", "[[MOC_film_music]]"]
---

# Singh et al. 2021, la stanza ricavata dalla foto

*Nota dell'agente (31 dic 2026). Voce `da-leggere` del cap. 6 dal 7 dic. Nelle versioni della tesi è segnata "per §6.3"; dopo la lettura serve soprattutto al §6.4.*

## Riferimento completo
Singh, N., Mentch, J., Ng, J., Beveridge, M. e Drori, I. (2021). Image2Reverb: Cross-Modal Reverb Impulse Response Synthesis. In *Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV)*, pp. 286-295. Preprint: arXiv:2103.14201 [cs.SD], v2, 13 agosto 2021. MIT (Media Lab, Mechanical Engineering, EECS) e Harvard (SHBT) (p. 1). Modello e codice: https://github.com/nikhilsinghmus/image2reverb (p. 5).

**Discrepanze con i metadati.** In `tesi.bib` la voce è `@misc` con il DOI di arXiv e le pagine 286-295 degli atti, ma senza `booktitle`. Le pagine 286-295 appartengono agli atti ICCV 2021, non al preprint (che ha 22 pagine). Conviene un `@inproceedings` con `booktitle` ICCV 2021, oppure lasciare `@misc` arXiv e togliere le pagine. Il DOI IEEE degli atti non compare nel PDF: da verificare. Il campo `perche` dice "Per §6.3": il testo serve di più al §6.4 (vedi sotto).

## In una frase
Una rete neurale (GAN condizionata) riceve una sola immagine di un ambiente, ne stima la profondità e produce la risposta all'impulso della stanza "vista"; la risposta si usa poi in convoluzione per far suonare un segnale asciutto come se fosse in quel luogo.

## Tesi / risultato centrale
- **Il compito.** "This work generates an IR from a single image, which can then be applied to other signals using convolution, simulating the reverberant characteristics of the space shown in the image." (p. 1). Gli autori dicono di essere i primi a farlo da capo a fondo (didascalia fig. 2, p. 2).
- **Il punto di partenza è umano.** "This work is based on the finding that experienced acoustic engineers readily estimate a space’s IR or reverberant characteristics from an image" (p. 2, cita Kon e Koike 2018).
- **Dati deboli.** 265 spazi, 1169 immagini, 738 risposte all'impulso, 11234 coppie (p. 3), in parte da OpenAIR. Molte coppie sono inventate: "we may have a “kitchen” impulse response without an image of the kitchen in which it was recorded." (p. 3). In quel caso gli autori aggiungono foto plausibili di cucine. Tutto è ridotto a mono (canale W per l'Ambisonics, p. 3), a 22,05 kHz, 5,94 s, solo spettrogramma di ampiezza (p. 3).
- **Che cosa impara davvero.** Il dataset "allows us to learn characteristics of late-field reverberation" (p. 3); la funzione di perdita aggiunge una stima differenziabile del T60 (p. 4). Le prime riflessioni, il rapporto diretto/riverbero (DRR) e l'EDT restano fuori: le variazioni di questi parametri "we cannot semantically connect to paired images" (p. 8).
- **Prova con esperti.** 31 ascoltatori con esperienza audio, 8 immagini in 4 categorie (piccola, media, grande, esterno), voto 1-5 su qualità e su "match" fra l'immagine e il riverbero (p. 6). Lo scopo dichiarato è la plausibilità, non l'autenticità: "this experiment is designed to estimate comparative perceptual plausibility, rather than (physical) authenticity" (p. 6). Risposte reali e generate risultano equivalenti entro un punto della scala per quasi tutte le categorie; gli esterni fanno eccezione, perché quasi tutti i dati sono interni (p. 7).
- **La profondità come manopola.** Con una mappa di profondità costante si spinge il modello verso stanze più piccole o più grandi: "Manipulating the depth value allows us to “suggest” smaller or larger scenes, i.e. bias the output of the model." (didascalia fig. 10, p. 7). Il T60 medio passa da 2,01 s (profondità 0) a 3,62 s (profondità 0,5) (tab. 5, p. 8).
- **Che cosa guarda la rete.** Le mappe Grad-CAM si spostano verso le grandi superfici riflettenti (pareti, soffitti, finestre) nelle stanze riverberanti e verso le zone a trama fitta in quelle assorbenti (p. 8).
- **Immagini non fotografiche.** Dipinti, film d'animazione Blender, videogiochi, immagini di DALL·E, sfondi per videoconferenza (pp. 13-20). "Artistic depictions of spaces were not included in our training dataset." (didascalia fig. 15, p. 13). Nei videogiochi la scala sbaglia: "the large hall shown in the Skyrim screenshot and the cavern in the Minecraft example do not have correspondingly long reverberant tails as would be expected" (didascalia fig. 21, p. 19).

## Cosa citare (e dove nella mia tesi)
Citazioni copiate dal testo estratto e ricontrollate con grep pagina per pagina; pagine del PDF arXiv.
- "This work generates an IR from a single image, which can then be applied to other signals using convolution, simulating the reverberant characteristics of the space shown in the image." (p. 1) → §6.4: la versione automatica e letterale dell'"immagine come vincolo". L'immagine decide la sala in cui suona il suono. Utile come termine di confronto: che cosa resta al compositore quando la macchina fa questo passo da sola?
- "Many images of spaces may offer inaccurate portrayals of the relevant properties (size, shape, materials, etc.), or may be misleading" (p. 8), con gli esempi della porta dipinta e del murale (didascalia fig. 17, p. 15) → §6.4 e §6.5: l'immagine inganna anche la macchina. È proprio lo spazio in cui la scelta del compositore (seguire o contraddire l'immagine) diventa visibile.
- "this experiment is designed to estimate comparative perceptual plausibility, rather than (physical) authenticity" (p. 6) → §6.4 e §6.3: la misura giusta per il cinema è la plausibilità rispetto all'immagine, non la fedeltà fisica. Si lega a [[qiu2025audiovisual]], dove con la sola immagine si sceglie la stanza giusta meno di una volta su due.
- "Manipulating the depth value allows us to “suggest” smaller or larger scenes, i.e. bias the output of the model." (p. 7) → §6.4: anche nel sistema automatico c'è una manopola che allarga o stringe la sala oltre ciò che si vede. È un piccolo "segno" (contraddizione voluta) dentro uno strumento nato per la coerenza.
- "with applications to XR, music production, television and film post-production, video games, videoconferencing, and other media." (p. 8) → §6.3 e §1: la post-produzione per lo schermo è un uso dichiarato. Il paper però non contiene nessun esempio musicale per immagini in movimento: solo singole foto e un segnale di voce o di canto asciutto.

## Metodo riusabile
- **Linea di base automatica per l'opera di Greenwich (§6.3).** Il codice è aperto (p. 5). Si possono estrarre alcuni fotogrammi del video altrui, ricavarne le risposte all'impulso e confrontare il riverbero "che l'immagine suggerisce" con quello scelto a orecchio. Le differenze diventano dati per il registro delle decisioni.
- **Due domande separate all'ascoltatore.** Qualità del riverbero e "match" con l'immagine come due scale distinte (p. 6). Riprendibile in un piccolo ascolto del cap. 6.
- **Plausibilità e non autenticità** come criterio dichiarato (p. 6, citando Pellegrini 2001).

## Come si collega al mio lavoro
**Né precedente né appoggio: è un termine di confronto, e in parte un'obiezione.** La freccia è quella del cap. 6 (dallo spazio, qui lo spazio visto, al suono), ma senza composizione:
1. Il passo immagine → sala è automatico e punta alla coerenza. Il §6.4 tratta l'immagine come vincolo che si può seguire o contraddire; qui si segue sempre, salvo la manopola della profondità.
2. La sala ricavata è solo coda tardiva, mono, un numero (il T60) più una forma spettrale. Niente direzione, niente prime riflessioni, niente rapporto diretto/riverbero (p. 8). Il fronte, il fuori campo e il contrappunto spaziale del cap. 6 non hanno qui nessun corrispettivo.
3. Una sola immagine ferma. Il film cambia inquadratura; il paper non dice nulla dei tagli, né di che cosa fare quando la sala vista cambia ogni pochi secondi.

L'obiezione possibile: se una rete stima la sala dalla foto in modo plausibile per esperti, il riverbero "guidato dall'immagine" non è più una scelta d'autore. La risposta della tesi: la rete copre solo il riverbero tardivo e solo la coerenza; la parte compositiva sta in ciò che il modello non rappresenta (direzione, profondità relativa fra suoni, fuori campo) e nella scelta di quando non seguire l'immagine. Gli errori del modello sulle immagini ingannevoli (p. 15) e sui videogiochi (p. 19) mostrano che anche la coerenza è un'interpretazione. Per [[oberfeld2022reverberation]] la freccia opposta (il suono cambia lo spazio visto) è piccola ma costante: insieme i due testi danno al §6.4 le due direzioni del rapporto fra stanza vista e stanza udita.

## Gap / limiti (spazio che lascio io)
- Solo riverbero tardivo mono; DRR ed EDT fuori dal modello (p. 8).
- Dati deboli: coppie immagine-risposta spesso ricostruite a mano (p. 3).
- Esterni poco rappresentati e valutati peggio (p. 7).
- Solo immagini fisse, nessun montaggio, nessun suono in movimento.
- Nessuna musica in prova d'ascolto: lo stimolo è un segnale asciutto qualsiasi (p. 6); negli esempi voce e canto.
- Valutazione con 8 immagini e 31 esperti, scala a 5 punti; equivalenza dichiarata entro un punto intero, cioè una tolleranza larga (tab. 4, p. 7).

## Bibliografia utile da inseguire
- Kon, H. e Koike, H. 2018, "Deep neural networks for cross-modal estimations of acoustic reverberation characteristics from two-dimensional images", AES Convention (p. 9, rif. 16). L'osservazione sugli ingegneri del suono che stimano il riverbero dalla foto.
- Kon, H. e Koike, H. 2019, "Estimation of late reverberation characteristics from a single two-dimensional environmental image using convolutional neural networks", *JAES* 67: 540-548 (p. 9, rif. 17).
- Remaggi, L., Kim, H., Jackson, P. J. B. e Hilton, A. 2019, "Reproducing real world acoustics in virtual reality using spherical cameras", AES Immersive and Interactive Audio (p. 9, rif. 32).
- Li, D., Langlois, T. R. e Zheng, C. 2018, "Scene-aware audio for 360° videos", *ACM Trans. Graph.* 37(4) (p. 9, rif. 20).
- Traer, J. e McDermott, J. H. 2016, "Statistics of natural reverberation enable perceptual separation of sound and space", *PNAS* 113(48): E7856-E7865 (p. 10, rif. 40).
- Pellegrini, R. S. 2001, "Quality assessment of auditory virtual environments", ICAD (p. 9, rif. 28). Plausibilità contro autenticità.
