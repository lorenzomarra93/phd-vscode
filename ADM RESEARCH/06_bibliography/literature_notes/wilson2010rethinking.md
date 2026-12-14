---
title: "Rethinking the BEAST: Recent developments in multichannel composition at Birmingham ElectroAcoustic Sound Theatre"
authors: "Wilson, S.; Harrison, J."
year: 2010
venue: "Organised Sound 15(3): 239–250 (dicembre 2010), Cambridge University Press, doi:10.1017/S1355771810000312"
citekey: wilson2010rethinking
strand: [compositivo, standard]
tags: [diffusion, spatialization-tools, renderer-agnostic, rules-as-composition]
status: letto
pdf: "https://pure-oai.bham.ac.uk/ws/files/17448848/WilsonS1355771810000312a.pdf (copia nel deposito dell'Università di Birmingham, PDF dell'editore, tutti i diritti riservati, uso di studio). Letto per intero il 14 dic 2026, pp. 239–250 (bibliografia compresa). Le pagine sotto sono quelle della rivista."
related: ["[[smalley1997]]", "[[pulkki1997vbap]]", "[[topper2002]]", "[[verfaille2006]]", "[[peters2011current]]", "[[peters2012]]", "[[abay2026compositional]]", "[[MOC_filone_compositivo]]", "[[MOC_standard_tecnici]]"]
---

# Wilson e Harrison 2010, ripensare il BEAST

*Nota dell'agente (14 dic 2026).* Tag: `diffusion` e `spatialization-tools` per BEAST e BEASTmulch; `renderer-agnostic` per stems e n-channel, pensati per sistemi non noti in anticipo; `rules-as-composition` solo per un caso (la granulazione che sceglie le uscite in base all'ampiezza, p. 248). Testo di pratica e di riflessione, senza dati d'ascolto.

## In una frase
Gli autori descrivono come al BEAST (Birmingham) si compone per grandi sistemi multicanale: diffusione multicanale, composizione in "stems", composizione "n-channel", con il software BEASTmulch; e notano che così il confine fra composizione ed esecuzione si sfuma.

## Tesi / risultato centrale
BEAST è un sistema di altoparlanti non omogeneo, nato sul modello dell'acousmonium, con oltre 100 altoparlanti possibili e circa 80 di solito (p. 240). Due virtù guidano la pratica: adattabilità e pragmatismo (pp. 240–241). Gli autori sostengono che per la musica la localizzazione precisa conta meno di qualità generali come frontalità, altezza, moto, diffusività, avvolgimento (p. 241). Distinguono approcci "non specifici" (non simulano posizioni precise) e "specifici" (p. 241). Poi presentano le tecniche: BEASTmulch (SuperCollider, VBAP, Ambisonics, controller, p. 243), diffusione multicanale (p. 243), stems (p. 245), n-channel (pp. 246–248), decorrelazione e "spectral splitting" (pp. 246–247), esempi di brani (p. 248). Chiudono con i rischi: fine dello standard a otto canali, sistemi istituzionali chiusi, mancanza di formati di scambio (pp. 248–249).

## Cosa citare (e dove nella mia tesi)
- Dall'abstract: "new and pragmatic approaches to composing for large-scale multichannel systems, such as n-channel composition and composing in ‘stems’, and issues arising from a resulting blurring between composition and performance practices." (p. 239) → §2.1, presentazione del filone diffusione e multicanale.
- "Such spatialisations need not be conceived of in terms of real world spatial scenes, but could instead be realised using artistic (i.e. compositional) and musical criteria." (p. 241) → §2.1: lo spazio come scelta compositiva, non come riproduzione di una scena.
- Gli approcci non specifici sono quelli "that do not attempt to simulate precise locations and or directions of (usually point) sources." (p. 241) → §2.1 e §2.6.
- Sulla diffusione: la strategia BEAST si occupa di "interpreting the character and behavioural implications of the stored sonic image (intimate, distant, high, low, dramatic, ‘in your face’, slowly evolving, erratic, etc.) and turning them into an appropriate acoustic reality in the performance space" (p. 241) → §2.1: il diffusore legge il carattere del suono e decide a mano lo spazio. È il parente più vicino alla tesi, ma la lettura resta un giudizio dell'esecutore.
- Sulla soglia del brano "finito": la distinzione è "between decisions which are taken or processes which are applied prior to the piece reaching its ‘finished’ state" e quelle prese dopo, "in order to adapt the piece to a given presentation context." (p. 243) → §4.1, "lo spazio arriva tardi".
- "Whether or not those later processes are performed or automated is not relevant in terms of the present discussion." (p. 243) → §4.1: per gli autori conta il momento della decisione, non chi la prende.
- Sugli stems: "one can compose in stems, separating out elements that need to be treated discretely in a final spatialisation, which in itself may vary to a small or great extent from one performance to another." (p. 245) → §2.1 e §4.1.
- "The division of material into stems need not be based on spatial location, however. One might easily imagine a piece consisting of stems for foreground and background or figure and landscape elements, or one distinguishing between moving stems versus static ones." (p. 245) → §2.1: gli stems sono divisi per ruolo musicale, non per posizione. Utile per il confronto con oggetti e letti in ADM.
- "Naturally this approach blurs the boundaries between composition and performance, since some choices (or at least their specific realisation) are deferred at least until the performance situation is known. The ‘finished’ work is necessarily in some sense not quite finished." (pp. 245–246) → §4.1, la citazione centrale per "lo spazio arriva tardi".
- "n-channel composition is an approach in which sources may be spatialised over arbitrary sub-arrays whose sizes are not known in advance." (p. 246) → §2.1 e §2.6, vicino all'idea renderer-agnostic.
- "What makes VBAP a useful ‘n-channel’ technique is that sound direction is abstracted from speaker location." (p. 246) → §2.6: la direzione separata dall'altoparlante, come nei metadati a oggetti.
- In *Gotlandic Miscellanea* (Wilson 2008) c'è "a granulation approach which determines routing based on input amplitude, increasing the perceived physical volume of the result by expanding the number of outputs from the front to the back of the space as the amplitude increases." (p. 248) → §2.1 e §4.1: un precedente di spazio ricavato da una misura del suono.
- Sullo stesso brano: "This amplitude-dependent approach works in a similar fashion to what is arguably ‘good’ stereo diffusion practice (i.e. spatialising ‘with’ a musical gesture rather than ‘against’ it), but by automating the process allows for a degree of detail and control that might be difficult to achieve manually in performance." (p. 248) → §2.1: il passaggio dalla regola del diffusore alla regola automatica.
- Sui formati: "Non-specific approaches present even more problems in this regard, since the qualitative descriptors involved, while certainly meaningful and useful, may not lend themselves to automated interpretation." (p. 249) → §2.6 e §4.1: il problema di salvare e trasmettere lo spazio (gli autori citano la nascita di SpatDIF, p. 249).
- "it seems likely that some aspects of adaptation will always require a certain amount of ‘hand-tuning’." (p. 249) → §4.1.

## Metodo riusabile
- La distinzione "pre-finished" e "post-finished" (p. 243) è una griglia semplice per la practice review: per ogni brano o produzione si chiede *quando* si decide lo spazio.
- La coppia specifico e non specifico (p. 241) serve a classificare le tecniche nel §2.6.
- Il caso di *Gotlandic Miscellanea* (p. 248) è un modello minimo di regola: un descrittore (l'ampiezza) comanda un parametro spaziale (quante uscite, dal fronte al retro).

## Come si collega al mio lavoro
- **§2.1.** Il testo rappresenta la tradizione della diffusione britannica (acousmonium, BEAST) e il suo passaggio al multicanale. Gli autori dicono che lo spazio va pensato con criteri musicali, non come scena reale (p. 241). Qui la tesi è d'accordo.
- **§2.6 (strumenti).** BEASTmulch è un ambiente che distribuisce canali, li elabora e ne automatizza il controllo, con VBAP e Ambisonics (p. 243). Gli autori prevedono che possa diventare anche ambiente di composizione (p. 249) e citano gli A-DAFx (p. 249), cioè effetti che si regolano sul suono in ingresso; vedi [[verfaille2006]]. Il problema dei formati (p. 249) porta a SpatDIF ([[peters2012]]) e, per la tesi, ad ADM.
- **§4.1 ("lo spazio arriva tardi").** Qui lo spazio arriva tardi per scelta: gli stems e l'n-channel rinviano le decisioni alla sala, e il brano resta "not quite finished" (p. 246). Nella musica applicata lo spazio arriva tardi per ragioni di filiera (il mix). La tesi può usare Wilson e Harrison per dire che il ritardo ha anche una tradizione artistica, ma deve tenere distinti i due motivi.
- **Che cosa la tesi deve distinguere.** Nel BEAST lo spazio si decide in tre modi: a mano dal diffusore che interpreta il carattere del suono (p. 241), per ruoli scelti dal compositore negli stems (p. 245), per adattamento al sistema disponibile (n-channel, p. 246). In nessuno di questi casi una regola scritta lega in modo sistematico i rapporti dentro il suono alla posizione. L'eccezione è la granulazione guidata dall'ampiezza (p. 248): è un precedente diretto, ma usa un solo descrittore, dentro un solo brano, ed è uno strumento d'esecuzione più che un principio di scrittura. La tesi fa di questo legame il centro del metodo e lo fissa prima, in modo indipendente dal sistema di riproduzione.

## Gap / limiti (spazio che lascio io)
- Nessuna valutazione: gli autori dicono che uno studio formale "was not within its remit" (p. 248). I risultati sono giudizi soggettivi da concerto.
- Il quadro è la sala da concerto elettroacustica con un sistema grande e in tour. Cinema, televisione, formati di consegna (5.1 a parte) e musica applicata restano fuori.
- Le qualità non specifiche (frontalità, avvolgimento, "intimate", "distant") restano parole del diffusore. Gli autori ammettono che sono difficili da descrivere e da automatizzare (p. 249). La tesi prova a scriverle come regole.
- Il testo ha 16 anni: la parte sui formati (SpatDIF agli inizi) va aggiornata con ADM e gli standard attuali.

## Problemi di metadati e di testo
- Secondo autore: nell'articolo è "Jonty Harrison" (p. 239). La scheda di copertina del deposito di Birmingham riporta "Harrison, Douglas" (errore del deposito, o nome anagrafico: in bibliografia Harrison firma "Harrison, J."). `tesi.bib` ha "Scott J. Wilson and Jonty Harrison": va bene.
- Volume, numero e pagine coincidono con `tesi.bib`: 15(3), pp. 239–250, pubblicato online il 25 ottobre 2010.
- L'estrazione del testo rovina alcuni simboli: "801 speakers" (p. 247) e "601 channels" (p. 248) sono quasi certamente "80+" e "60+"; "608 stereo standard" (p. 246) è quasi certamente 60°. Non li cito alla lettera.
- Le pagine 242 e 244 sono solo figure (piante del sistema in tre sale di Birmingham).

## Bibliografia utile da inseguire
Harrison 1998, *Sound, Space, Sculpture: Some Thoughts on the ‘What’, ‘How’ and ‘Why’ of Sound Diffusion*, Organised Sound 3(2); Harrison 2000, *Diffusion: Theories and Practices, with Particular Reference to the BEAST System*, eContact 2.4; Kendall 1995, *The Decorrelation of Audio Signals and its Impact on Spatial Imagery*, Computer Music Journal 19(4); Kendall, Peters et al. 2008, *Towards an Interchange Format for Spatial Audio Scenes* (ICMC, origine di SpatDIF); Wilson 2008, *Spatial Swarm Granulation* (ICMC); Verfaille e Arfib 2001, *A-DAFx: Adaptive Digital Audio Effects* (DAFX-01); Ramakrishnan, Goßmann e Brümmer 2006, *The ZKM Klangdom* (NIME).
