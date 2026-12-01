---
title: "Navigating Abstract Timbre Spaces: Instrumental Affordances of Concatenative Synthesis in Mosaïque"
authors: "Thibault, Dominic; Piazza, David; Allard, Mimi; Arseneault, Mathieu; Moriceau, Gaël"
year: 2025
venue: "6th Conference on AI Music Creativity (AIMC 2025), Bruxelles, 10–12 set 2025; Zenodo 10.5281/zenodo.16946851"
citekey: thibault2025
strand: [compositivo]
tags: [timbre-space, concatenative-synthesis, corpus, flucoma, umap, navigation, research-creation, comprovisation]
status: letto
pdf: "Zotero: storage/EFLTSQKE (aggiunto il 29 ott 2026)"
related: ["[[MOC_filone_compositivo]]", "[[reid_project]]", "[[normandeau2009]]", "[[kim-boyle2008]]"]
---

# Navigating Abstract Timbre Spaces (Mosaïque)

> Lo spazio di cui parlano è lo spazio timbrico astratto (UMAP sui descrittori), non quello fisico. Qui sta l'aggancio: loro navigano il timbro come un territorio; io uso il timbro per decidere lo spazio fisico.

## In una frase
Mosaïque è un dispositivo Max for Live per la sintesi concatenativa su corpus, pensato per musicisti che non scrivono codice: analizza le fette di un corpus con i descrittori FluCoMa, le proietta con UMAP in uno spazio timbrico 3D e lo fa suonare come uno strumento (MIDI, OSC, LFO, tavolette grafiche, mosaicking).

## Tesi / risultato centrale
Con uno strumento accessibile la sintesi concatenativa diventa una pratica strumentale: ogni corpus è uno strumento virtuale che si impara a suonare con la pratica sensomotoria, e la forma nasce dal movimento nello spazio timbrico invece che da una sequenza nel tempo. Il metodo è la ricerca-creazione (Chapman & Sawchuk 2015), senza valutazione formale.

## Cosa citare (e dove nella mia tesi)
- §3.2: *"Mosaïque emphasizes transition over juxtaposition — discovering how one sound flows into another rather than stacking them vertically. Navigation becomes a form of composition, where sonic gestures emerge as horizontal articulations akin to micro-montage."* → per le regole lungo il tempo ([[project-horizontal-rules]]).
- §4.2: *"Rather than being predetermined, musical form arises from movement through sound space."* e l'approccio "comprovisational" (ambiente preparato prima, forma decisa nell'interazione) → forma emergente nel paper Organised Sound ([[project-organised-sound-paper]]). Ma loro intendono lo spazio timbrico, non la sala.
- §3.1.4: UMAP non è deterministico, quindi ogni proiezione è diversa anche con lo stesso corpus; *"navigation is not about memorizing fixed layouts"*. → Se uso una riduzione di dimensionalità per decidere le posizioni fisiche, la stessa fonte darebbe una spazializzazione diversa a ogni analisi: va fissato il seme o scelto un metodo deterministico. WÆnderer lo fa già: UMAP con `random_state=42`, PCA come default e un caso deterministico (analisi del codice in `PhD Tesis/strumenti/esterni/WAEnderer_analisi.md`).
- §3.1.3: dichiarano di non aver quasi mai cambiato i descrittori, perché la disposizione "sembra percettivamente coerente". Nessuna verifica d'ascolto → stesso limite del mio caveat percettivo ([[research-psychoacoustic-caveat]]).
- §4.1: rischio che l'opera mostri lo strumento invece di un'idea (McCormack et al. 2019).
- Riferimento da recuperare: Bell 2023, *Maps as Scores: "Timbre Space" Representations in CBCS*, TENOR → la mappa timbrica come partitura, vicino a SSMN ([[reference-ssmn-zhdk]]).

## Metodo riusabile
Pipeline: fette → descrittori FluCoMa → UMAP 3D → KD-tree per richiamare la fetta più vicina a un punto. È la stessa catena che userei per il ramo timbro→spazio a Zurigo, solo che l'uscita qui è la scelta del suono e non la sua posizione.

## Come si collega al mio lavoro
Thibault usa la metafora spaziale (territorio, navigazione, traiettoria) per il timbro. Io faccio l'inverso: dal timbro ricavo posizioni e movimenti reali. La traiettoria nello spazio timbrico potrebbe diventare traiettoria nella sala: l'hanno già fatto Einbond & Schwarz 2010 (descrittori di un corpus proiettati nella sala con WFS e VBAP), e in altro modo Kim-Boyle 2008 e Normandeau 2009 ([[project-prior-art-timbre-space]]), e Thibault non la fa. È la distinzione di Reid 2013 fra "timbre space" e "timbre in space" ([[reid_project]]): Mosaïque e WÆnderer stanno tutti dal primo lato. Il suo "suono come terreno da percorrere" e l'"aprire un suono" del paper ICST ([[project-icst-aesthetic-direction]]) parlano della stessa cosa da lati opposti.

Contatto Greenwich: *Navigating Calmer Oceans* (duo Tout Croche, Thibault & Harvey 2024) è stato sviluppato per il festival SOUND/IMAGE di Greenwich ([[project-greenwich-visiting]]).

## Gap / limiti (spazio che lascio io)
Nessuna spazializzazione fisica: il "3D" è solo l'interfaccia. Nessuna regola esplicita fra i suoni, solo vicinanza nello spazio dei descrittori. Valutazione solo per resoconti in prima persona. Il paper dichiara l'uso di LLM per la stesura.

## Seguito: WÆnderer (lezione al Martini Elettrico, 29 ott 2026)
Il passo successivo, presentato a Bologna: invece della fetta audio richiama la sequenza latente di un VAE pre-addestrato (Stable Audio Open), quindi corpus da ore senza RAM e addestramento di pochi minuti in locale. Un agente con parametri (Jump Rate, Drift, Timbre Lock, Repeat Avoid, Phrase Scale) si muove da solo nello spazio timbrico. Trascrizione e slide in `PhD Tesis/masterclass/2026-10-29_Thibault_Martini_Elettrico/`. Codice: github.com/LFO-lab/WAEnderer.

Il codice (clone in `PhD Tesis/strumenti/esterni/WAEnderer/`, analisi in `WAEnderer_analisi.md`) non usa FluCoMa: ne riscrive in torch lo stesso set di descrittori (i sette di `fluid.spectralshape`, MFCC 1–13, chroma, pitch, loudness). Il modo Wander usato dal vivo è una funzione di costo scritta a mano con sei pesi, non la GRU.

## Bibliografia utile da inseguire
- Bell, J. (2023). Maps as Scores: "Timbre Space" Representations in Corpus-Based Concatenative Synthesis. TENOR. https://hal.science/hal-04182706
- Schwarz, D. (2012). The Sound Space as Musical Instrument: Playing Corpus-Based Concatenative Synthesis. NIME.
- Roma, Green & Tremblay (2019). Adaptive Mapping of Sound Collections for Data-driven Musical Interfaces. NIME.
- Zbyszyński et al. (2021). Gesture-Timbre Space. Springer LNCS 12631.
- Dalle slide della lezione: Zappi & Tatar (2025), Neural audio instruments, *Frontiers in Computer Science* 7; Vigliensoni & Fiebrink (2024), *JNMR* 53(1–2) (rivista Classe A, [[reference-riviste-anvur]]); McAdams (2019), Timbre as a structuring force in music; Zheng, Sadó? & Bryan-Kinns (2024), A Mapping Strategy for Interacting with Latent Audio Synthesis Using Artistic Materials, arXiv 2407.04379.
