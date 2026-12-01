# Dominic Thibault, *Composing in the Generative Era*: slide e note

Martini Elettrico 2026, Conservatorio di Bologna, 29 ottobre 2026. Thibault insegna all'Université de Montréal (CIRMMT, LFO-lab). Il deck ha 29 slide; le foto di Lorenzo (25, in `Downloads/lezione martini elettrico/`) ne coprono 20. I minuti si riferiscono alla [trascrizione](trascrizione_Thibault.md), parte 1 salvo indicazione.

Paper collegato: Thibault et al. 2025, AIMC, nota di lettura in `06_bibliography/literature_notes/thibault2025.md`.

## Le slide

| # | Titolo | Contenuto | Foto | Min. |
|---|---|---|---|---|
| 3 | Background | Mosaïque: "concatenative synthesis made easy", VST in arrivo. Affordance compositive: i dataset audio come nuova realtà compositiva, navigare un timbro astratto, interazione incarnata. QR verso il paper AIMC 2025 (zenodo 16946851) | 0653, 0654 | prima dell'inizio della registrazione |
| 4 | Current Context in Generative Audio | sezione | 0655 | 0:00 |
| 5 | Large Generative Models | Suno, Udio, Stable Audio. Il prompt testuale genera brani completi: coinvolgimento musicale limitato, problema ambientale, "ethically frightening". Esempio sonoro generato da Stable Audio | 0656, 0006 | 0:00–2:40 |
| 6 | Musical VAE | RAVE, BRAVE, AFTER (diffusione latente), Neutone Morpho; navigazione dello spazio latente, timbre transfer e risintesi. Patch nn~ in Max | 0007, 0008, 0009 | 3:50–7:30 |
| 7 | Problem statement | Gli strumenti neurali portano a interazioni di natura strumentale. Citazione di Zappi & Tatar 2025: *"Neural audio instruments [...] strive for latencies that preserve the tight coupling between performer's gestures and evolving sonic output, fulfilling not only the vision of 'organized sound,' but also the immediate, corporeal demands of musical embodiment."* I musicisti devono capirli meglio. Osservazione: i modelli generativi (a) spingono verso l'interazione testuale, (b) chiedono molta competenza per curare dataset, addestrare modelli e sviluppare interazioni incarnate | 0010 | 7:30–10:00 |
| 8 | Context | CBCS: Schwarz 2012, Tremblay et al. 2022, Mosaïque 2025. Musica elettroacustica: Schaeffer 1966, Chion 1988, Thibault 2014. Sintesi neurale: RAVE, VAE pre-addestrati (Stable Audio Open e SAME-s), text-to-audio. Interazione incarnata: Leman 2007, Tanaka 2019, Zappi & Tatar 2025 | 0011 | 10:05–10:50 |
| 10 | Hypothesis | *"Generalist pre-trained audio VAEs, such as those used in text-to-audio systems, can be repurposed as real-time navigable environments for musical interaction. Rather than retraining the audio model on an artist-specific dataset, this approach could operate within its existing representation in order to encode a user-defined corpus. The practical challenge is to adapt a model designed for offline generation to responsive performance and rapid musical iteration."* | 0012 | 10:50–11:05 |
| 12 | What is a VAE? | Modello di compressione: l'encoder riduce i dati a una rappresentazione più piccola (il latente, 64 numeri per finestra), il decoder rigenera l'audio | 0014 | 11:45–14:00 |
| 14 | WÆnderer Topology | File audio → encoder VAE → sequenze latenti; in parallelo estrazione dei descrittori → riduzione di dimensionalità → spazio timbrico; KD-tree fra spazio timbrico e latenti; controllo da Web GUI o OSC; decoder VAE → audio | 0015 (mossa), 0657 | 16:20–18:10 |
| 15 | WÆnderer Datasets | Segmentazione al passo del VAE (21,5 Hz), audio scelto dall'utente, da 10 s a ore. Due rappresentazioni del corpus: latenti dall'encoder, descrittori ridotti in uno spazio timbrico astratto ("Tatar?") | 0016, 0017 | 18:10–19:00 |
| 18 | WÆnderer Timbre Space | Il corpus come nuvola 3D, spazio timbrico astratto | 0018 | 18:25–19:00 |
| 19 | WÆnderer Audio Generation | Legame semantico fra sequenze latenti e coordinate timbriche; lo spazio si naviga con un KD-tree, le coordinate richiamano le sequenze latenti, il decoder le riporta in audio | 0019 | 19:27–20:05 |
| 22 | Musical Datasets | Dati di proprietà dell'utente: incoraggiare i musicisti a fare i propri dataset, con iterazioni rapide. "What is a good dataset?" Riuso di un VAE generalista. Conducive to dataset crafting: una nuova pratica artistica; addestramento veloce, quindi valutazione migliore del dataset | 0020 | parte 2, 0:16–1:55 (dopo la demo) |
| 24 | Rapid Iteration | Addestramento sulla GPU locale, inferenza su GPU o CPU (ONNX). I VAE pre-addestrati si riusano dal vivo; VAE diversi hanno sonorità diverse. È etico usare un VAE addestrato su CC0? Un grande VAE pre-addestrato è ancora "Small AI"? "WE NEED BETTER, FASTER VAEs!" | 0021 | parte 2, ~2:00–3:00 |
| 25 | Navigation as a Musical Paradigm | Modo manuale: il suono è deludente. Modo Wander: i movimenti nel corpus si controllano in modo creativo, più agentività rispetto alla sintesi concatenativa. Modo riorganizzato: serve altra ricerca | 0022 | parte 2, 3:53–4:04 |
| 26 | Conclusion | WÆnderer è un metodo per proiettare corpora in VAE pre-addestrati e navigarli; serve altra ricerca; invito ai musicisti a esplorare, modificare e adattare le tecniche | 0023, 0024 | parte 2, ~4:04 |
| 27 | Code is available | github.com/LFO-lab/WAEnderer; serve Python | 0025 | parte 2, 4:21–5:20 |
| 29 | Bibliography | vedi sotto | 0026 | — |

Mancano dalle foto le slide 1–2, 9, 11, 13, 16–17, 20–21, 23 e 28.

## Il pannello di WÆnderer (foto 0022–0026, colonna destra dello schermo)

- **Navigation mode:** ingresso OSC (127.0.0.1, controller), tre modi: *Wander*, *Reorganized*, *Manual*.
- **Wander:** Frame Source (K Nearest), Frame Order, Latent Colour (Dither), Phrase Scale, Jump Rate, Timbre Lock, Drift, Repeat Avoid, Crossfade.
- **Decoder:** backend onnxruntime, CPUExecutionProvider; latenza visualizzata intorno ai 70–79 ms.

Nella demo (28:17–28:35) abbassa Timbre Lock e alza Drift per far evolvere un loop; alza Jump Rate senza Drift per farlo restare sugli hi-hat (37:10–37:33).

## Bibliografia della slide 29

- Bošić, M. & Horvat, M. (2024). A Survey of Deep Learning Audio Generation Methods. arXiv:2408.00146.
- Caillon, A. & Esling, P. (2021). RAVE: A variational autoencoder for fast and high-quality neural audio synthesis. arXiv:2111.05011.
- Evans, Z., Parker, J. D., Carr, C. J., Zukowski, Z., Taylor, J. & Pons, J. (2024). Stable Audio Open. arXiv:2407.14358.
- Leman, M. (2007). *Embodied Music Cognition and Mediation Technology*. MIT Press.
- McAdams, S. (2019). Timbre as a Structuring Force in Music. In Siedenburg, Saitis, McAdams, Popper & Fay (eds.), *Timbre: Acoustics, Perception, and Cognition*, 211–243. Springer.
- Schwarz, D. (2012). The Sound Space as Musical Instrument: Playing Corpus-Based Concatenative Synthesis. NIME, 250–253.
- Thibault, D., Piazza, D., Allard, M. & Arseneault, M. (2025). Navigating Abstract Timbre Spaces: Instrumental Affordances of Concatenative Synthesis in Mosaïque. AIMC. doi:10.5281/zenodo.16946851.
- Tremblay, P. A., Roma, G. & Green, O. (2021). Enabling programmatic data mining as musicking: The Fluid Corpus Manipulation toolkit. *Computer Music Journal* 45(2), 9–23.
- Vigliensoni, G. & Fiebrink, R. (2024). Data- and interaction-driven approaches for sustained musical practices with machine learning. *Journal of New Music Research* 53(1–2), 19–32. doi:10.1080/09298215.2024.2442361.
- Zappi, V. & Tatar, K. (2025). Neural audio instruments: Epistemological and phenomenological perspectives on musical embodiment of deep learning. *Frontiers in Computer Science* 7, 1575168. doi:10.3389/fcomp.2025.1575168.
- Zheng, S., Sadó(?), A. X. & Bryan-Kinns, N. (2024). A Mapping Strategy for Interacting with Latent Audio Synthesis Using Artistic Materials. arXiv:2407.04379.

Letti dalla foto, quindi da controllare sulle fonti prima di citarli (secondo autore di Zheng incerto).

## Cosa serve alla mia ricerca

1. **Spazio timbrico e spazio della sala.** Thibault naviga un timbro astratto, il suo "3D" è solo l'interfaccia. È il polo "timbre space" della distinzione di Reid 2013, senza il "timbre in space". Le coordinate del suo spazio timbrico (UMAP sui descrittori) sarebbero un ingresso pronto per le regole timbro→spazio del paper ICST: traiettoria nel timbro, traiettoria in sala. Prior art da tenere presente: Einbond & Schwarz 2010 (descrittori di un corpus proiettati nella sala, già nel paper ICST), Kim-Boyle 2008, Normandeau 2009.
2. **Regole lungo il tempo.** L'agente Wander, con Jump Rate, Drift, Timbre Lock e Repeat Avoid, è un piccolo insieme di regole di transizione addestrato su un corpus. È vicino all'idea delle regole sull'asse orizzontale: un modo di comporre una linea con regole locali, da cui viene fuori la forma.
3. **I dataset devono contenere le transizioni** (parte 2, 0:49–1:55): se i timbri sono registrati separati, il modello non sa passare dall'uno all'altro. Per lo strumento ICST vale lo stesso: il corpus per le prove "uno o molti" va registrato anche nei passaggi, non solo negli stati.
4. **Strumento pratico.** WÆnderer gira in locale, in Python, con OSC in ingresso, e si potrebbe usare in Reaper accanto alla pipeline. Da provare a Zurigo.
5. **Greenwich.** *Navigating Calmer Oceans* (Thibault & Harvey 2024) è nato per il festival SOUND/IMAGE di Greenwich: Thibault conosce già l'ambiente di Knight-Hill.
