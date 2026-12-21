---
title: "Maps As Scores: \"Timbre Space\" Representations in Corpus-Based Concatenative Synthesis"
authors: "Bell, Jonathan"
year: 2023
venue: "Proceedings of the International Conference on Technologies for Music Notation and Representation (TENOR 2023), Northeastern University, Boston, maggio 2023. doi:10.5281/zenodo.8079315; HAL hal-04182706v2."
citekey: bell2023maps
strand: [compositivo, notazione]
tags: [spectral-descriptors]
status: letta
pdf: "https://hal.science/hal-04182706/document (HAL v2, depositata il 28 nov 2023, licenza CC BY 3.0; scaricata il 21 dic 2026). Copia uguale su Zenodo (record 8079316), che il 21 dic 2026 non ha risposto. Letta per intero il 21 dic 2026. Il PDF HAL ha una copertina e poi 9 pagine senza numeri stampati: qui le pagine sono contate da 1 a partire dalla prima pagina dell'articolo (copertina esclusa). Nel volume degli atti la numerazione è diversa: da verificare prima di citare."
related: ["[[schwarz2007]]", "[[einbond2010]]", "[[einbond2017]]", "[[wessel1979]]", "[[thibault2025]]", "[[tremblay2021]]", "[[reid_project]]", "[[timbre_spatialisation]]", "[[MOC_filone_compositivo]]"]
---

# Bell 2023, la mappa del timbro come partitura

*Nota dell'agente (21 dic 2026, modulo B, capitolo 2). Prima nota su questa voce; era segnalata da [[thibault2025]] e in `TODO_papers_da_recuperare.md`. Serve al §2.3 (la bozza del 5 dic la cita per "la mappa può diventare una partitura") e al §2.6 (FluCoMa).*

## Riferimento completo
Bell, J. (2023). Maps as scores: "Timbre space" representations in corpus-based concatenative synthesis. In *Proceedings of the International Conference on Technologies for Music Notation and Representation (TENOR 2023)*. Northeastern University, Boston. https://doi.org/10.5281/zenodo.8079315

## In una frase
Bell analizza registrazioni di strumenti con FluCoMa (MFCC, poi UMAP), mette ogni frammento in un mondo 3D di realtà virtuale (PatchXR) e chiede se questa mappa del timbro, che non rappresenta il tempo, possa fare da partitura.

## Tesi / risultato centrale
- **La domanda.** Le partiture sono mappe? Bell parte da Miller (TENOR 2017) e dalle partiture "a isole" del secondo dopoguerra (Boulez, Boucourechliev), poi da Vear sulla partitura digitale (pp. 1–2). Ricorda che Schwarz chiamava già i piani di CataRT "navigable scores": una partitura che non rappresenta il tempo (p. 2).
- **Il metodo.** Taglio del file in frammenti (onset), MFCC per frammento, statistiche, normalizzazione, riduzione a 2 o 3 dimensioni con UMAP, scelta del frammento vicino con k-d tree e k-NN (pp. 4–7). Il mondo VR si genera da un file JSON con le coordinate di ogni frammento (p. 7).
- **Assi leggibili contro gruppi utili.** Nelle prime prove x, y e z erano loudness, altezza e centroide. Con UMAP le coordinate non hanno più un significato diretto (l'acuto non sta più in alto), ma i gruppi di timbro (modi di suonare) vengono meglio (p. 4; pp. 6–7).
- **Timbro, registro e dinamica insieme.** In pratica il sistema raggruppa frammenti con lo stesso registro, la stessa dinamica e la stessa tecnica: le tre cose non si separano (p. 3). Bell richiama la distinzione di Schwarz fra spazio del timbro e spazio dei suoni (p. 3).
- **La forma.** Senza l'asse del tempo, la composizione diventa una "tela" alla Feldman più che un racconto (Manovich sul database contro la narrazione) (pp. 2, 8).
- **Lo spazio acustico è solo un progetto.** L'uso di un'orchestra di 64 moduli Pré (Raspberry Pi) per diffondere i frammenti sta nella sezione dei lavori futuri (p. 8). Lo spazio del lavoro è lo spazio di navigazione della VR, non la posizione dei suoni nella sala.

## Cosa citare (e dove nella mia tesi)
Citazioni copiate dal testo estratto; pagine contate come detto nel campo `pdf`.
- "When porting to VR such representation of sonic data, the score becomes a 3-dimensional map (or world) in which the user typically navigates freely." (p. 1, abstract) → §2.3: il timbro acquista una geometria in cui ci si muove. È la frase che regge "la mappa diventa una partitura" della bozza.
- "Whether or not such maps identify as musical scores, they contribute to addressing a problem formulated by Lev Manovitch: “how to merge database and narrative into a new form”." (p. 1) → §2.3: attenzione, Bell lascia aperto se la mappa sia una partitura. La bozza del §2.3 ("la mappa può diventare una partitura (Bell 2023)") regge solo con questo "può"; non scrivere che Bell lo dimostra.
- "After a few trials in which the x y z coordinates of a world directly represented audio descriptors such as loudness pitch and centroid, I more systematically used mfcc analysis and dimensionality reduction" (p. 4; nel testo dopo "centroid" c'è il rimando alla nota 9) → §2.3 e §5.2: il passaggio dagli assi leggibili alla riduzione di dimensione.
- La riduzione "renders a world in which the absolute coordinates of each point has no more link to the descriptor space (the high sounds cannot be mapped to the y axis for instance)" (p. 4) → §5.2 e §5.4: è il prezzo di UMAP. Per la tesi, che vuole regole leggibili da chi compone, è un argomento per tenere descrittori con un senso (centroide, loudness) e non coordinate apprese. Detto così, è una lettura nostra.
- "The workflow described in Chapter 5 gave in practice strong evidence of inter-dependance between register, timbre and dynamics" (p. 3) → §2.3 e §5.2: un appoggio pratico al fatto che i descrittori di timbro portano con sé registro e dinamica. Da tenere presente quando il cap. 5 dice "distanza di timbro".
- Sull'uso di CataRT, Bell cita Einbond: frammenti brevi e secchi danno "a convincing impression of motion of the single WFS source", con "a virtual instrument moving through the concert hall in tandem with changes in its timbral content, realizing Wessel’s initial proposal." (p. 5, citazione da Einbond e Schwarz 2010) → §2.3: citare dalla fonte, [[einbond2010]], non da Bell.
- "the disappearance of the x time axis prompts to envisage composition not in a narrative sense [...] but rather, as “time canvasses”, as understood by Morton Feldman." (p. 8) → §2.3, poi cap. 3: una mappa senza tempo è l'opposto della musica per film, che segue il montaggio. Utile per dire perché la tesi lega lo spazio a regole che corrono nel tempo del brano.

## Metodo riusabile
La catena FluCoMa è la stessa che il §2.6 descrive per il controllo dei descrittori: segmentazione (`fluid.onsetslice`), MFCC, `fluid.bufstats`, `fluid.normalize`, UMAP, `fluid.kdtree` (pp. 4–7). Due dettagli pratici: con la normalizzazione 0–1 l'attributo `@max` dà direttamente le misure del mondo 3D (p. 6); la durata dei frammenti conta più di tutto, perché i frammenti brevi si analizzano meglio ma suonano meno naturali (pp. 5, 8). Per il cap. 5 serve come termine di confronto: Bell usa la geometria del timbro per scegliere il prossimo suono; la tesi la usa per decidere dove sta il suono.

## Come si collega al mio lavoro
- **§2.3.** Sta nel passo "descrittori e corpus", dopo [[schwarz2007]] e prima di [[einbond2010]]. Bell porta la mappa in 3D e in VR, ma la tiene come spazio di navigazione: lo spazio acustico resta un progetto (p. 8). [[einbond2010]] ed [[einbond2017]] invece mandano le coordinate dei descrittori agli altoparlanti.
- **§2.6.** È un esempio d'uso di FluCoMa da parte di un compositore, utile insieme a [[tremblay2021]] (ancora non letto per intero).
- **cap. 5 e [[reid_project]].** Bell mostra la scelta fra assi interpretabili e gruppi appresi. Il cap. 5 sceglie gli assi interpretabili perché le regole devono restare leggibili; questa nota dà un precedente esplicito della scelta opposta e del suo costo.
- **Notazione.** La domanda "la mappa è una partitura?" tocca il cap. 4 (come si scrive lo spazio) solo di lato: Bell non nota posizioni, nota un repertorio di suoni.

## Gap / limiti (spazio che lascio io)
- Lo spazio della mappa non diventa spazio d'ascolto: nessun suono viene posizionato in sala in base al timbro (la parte Raspberry Pi è futura, p. 8).
- Nessuna prova d'ascolto né confronto con giudizi di somiglianza: il giudizio sui gruppi "più intelligenti" di UMAP è dell'autore (pp. 6–7).
- Un solo strumento per corpus e soprattutto uso monofonico (p. 7): non tratta rapporti fra suoni simultanei, che sono il centro del cap. 5.
- Niente musica per film.
- Attenzione a un errore nella bibliografia: il rimando [12], usato per Grey (pp. 3–4), porta a Fitz, Burk e McKinney 2009, non a Grey 1977. Per Grey usare `grey1977multidimensional`.

## Bibliografia utile da inseguire
- Miller, D. (2017). Are scores maps? A cartographic response to Goodman. *TENOR 2017*, pp. 57–67. Per la questione partitura e mappa (§2.3, cap. 4).
- Schwarz, D. (2012). The sound space as musical instrument: Playing corpus-based concatenative synthesis. *NIME 2012*, pp. 250–253 (HAL hal-01161442). La distinzione spazio del timbro e spazio dei suoni.
- Hackbarth, B., Schnell, N., Esling, P., Schwarz, D. (2013). Composing morphology: Concatenative synthesis as an intuitive medium for prescribing sound in time. *Contemporary Music Review* 32(1), 49–59. Il lato "nel tempo" della sintesi per corpus.
- Roma, G., Green, O., Tremblay, P. A. (2019). Adaptive mapping of sound collections for data-driven musical interfaces. *NIME 2019*. Le riduzioni di dimensione in FluCoMa.
- Vear, C. (2019). *The Digital Score: Musicianship, Creativity and Innovation*. Routledge.
