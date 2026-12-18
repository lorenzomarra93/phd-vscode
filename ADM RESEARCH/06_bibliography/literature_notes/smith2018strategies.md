---
title: "Strategies for the Creation of Spatial Audio in Electroacoustic Music"
authors: "Smith, Michael S."
year: 2018
venue: "Tesi di dottorato (PhD in Music, composizione), University of North Texas, dicembre 2018, 86 pp. DOI 10.12794/metadc1404593"
citekey: smith2018strategies
strand: [compositivo, standard]
tags: [spatialization-tools, diffusion, binaural, renderer-agnostic]
status: letto
pdf: "accesso aperto, UNT Digital Library (https://digital.library.unt.edu/ark:/67531/metadc1404593/m2/1/high_res_d/SMITH-DISSERTATION-2018.pdf). Letti per intero il 16 dic 2026 l'abstract e i capp. 1-6 (pp. 1-70) e la bibliografia (pp. 84-86). Appendici A e B (codice C#, pp. 71-83) solo sfogliate. Le pagine citate sono quelle stampate; pagina del PDF = pagina stampata + 9."
related: ["[[barrett2002]]", "[[smalley1997]]", "[[bates2009composition]]", "[[baalman2010spatial]]", "[[peters2011current]]", "[[bargum2022spatial]]", "[[MOC_filone_compositivo]]", "[[MOC_standard_tecnici]]"]
---

# Smith 2018, una tesi di composizione con un software proprio per lo spazio 3D

*Nota dell'agente (16 dic 2026, sera, modulo B). Serve al §1.4 e al §2.4 come modello di tesi con opera e software, e in parte al §4.1 e al cap. 5. Non è un testo di metodo: la mappa del cap. 1 lo aveva messo per errore nel filone del metodo. Attenzione: esiste anche `smith2018.md` (Smith e Little 2018), un altro testo.*

## Riferimento completo
Smith, M. S. (2018). *Strategies for the Creation of Spatial Audio in Electroacoustic Music*. Tesi di dottorato, University of North Texas, Denton. Relatore Panayiotis Kokoras; commissione David Stout e Jon C. Nelson. 86 pp., 1 tabella, 23 figure, 2 appendici, 45 titoli in bibliografia (abstract). DOI 10.12794/metadc1404593.

**Discrepanze con i metadati.** In `tesi.bib` l'autore è "Michael Sterling Smith"; il frontespizio stampa "Michael S. Smith". La voce `perche` dice "movimento 3D" e "VRSoMa": corretto. Il campo `stato` era `da-leggere`.

## In una frase
Smith documenta tre cose fatte nel dottorato: un riepilogo dell'udito spaziale e dell'Ambisonics, un software in realtà virtuale (VRSoMa, in Unity con HTC Vive) per afferrare e muovere oggetti sonori in 3D, e un brano acusmatico, *Discords* (2018), che usa quel software insieme a registrazioni Ambisonics e plugin.

## Tesi / risultato centrale
- **Struttura.** Cap. 1 introduzione (pp. 1-6); cap. 2 udito spaziale (pp. 7-11); cap. 3 Ambisonics e realtà virtuale (pp. 12-19); cap. 4 spazializzazione col gesto e VRSoMa (pp. 20-48); cap. 5 lo spazio come parametro in *Discords* (pp. 49-67); cap. 6 sviluppi futuri (pp. 68-70). Il software occupa più spazio dell'opera.
- **VRSoMa.** L'utente afferra una sfera sonora con un raggio laser e la sposta; può registrare il percorso come animazione, piazzare fino a diciotto punti di passaggio, attivare un oggetto composto ("bloom": otto sfere che si aprono e si chiudono attorno a una centrale) e simulazioni di gravità (sciami, inversione, orbite, "buco nero") (pp. 35-44; tabella 4.1, pp. 36-38). L'audio passa per Google Resonance e si registra in Ambisonics del primo ordine, da un ascoltatore fisso al centro della scena (pp. 29-31).
- **Perché la realtà virtuale.** Gli strumenti esistenti (Spat, Facebook 360 Spatial Workstation, Sound Trajectory, Rondo360) lavorano sullo schermo: "nearly all are restricted to the surface of a 2D computer screen" (p. 28). L'unico precedente in VR che conosce è Spatial Connect di Dear Reality (p. 45).
- **Modi di controllo.** Riprende Schacher 2007: "top-down" (controllo diretto) e "bottom-up" (gli oggetti hanno regole proprie e l'utente influisce meno) (pp. 21-22). Gli algoritmi (LFO, Boids, gravità) servono a tessiture spaziali "not exactly predictable" (p. 22).
- **Concetti compositivi.** Illusione e allusione spaziale da Barrett 2002 (pp. 3, 50-51); gesto spaziale semplice e complesso (pp. 51-56); tessiture spaziali con le sei categorie di Smalley 1997 (pp. 56-57); spazio virtuale e spazio reale (pp. 57-58).
- ***Discords*.** Circa 9'30", supporto fisso in Ambisonics del terzo ordine (16 canali), più un amplificatore per chitarra e gli altoparlanti di un portatile in sala, a sinistra e a destra del palco (pp. 58-60). Sessione in Reaper con plugin IEM e Blue Ripple (pp. 59-60). La forma è governata da tessiture e passaggi spaziali, materiale sonoro, coreografia fra spazio reale e virtuale (pp. 63-64; figura 5.4, p. 65).

## Cosa citare (e dove nella mia tesi)
- Il gesto spaziale non è solo movimento: "spatial movement alone is not enough to perceive a gestural quality." (p. 52); la definizione: "A spatial gesture in the current context will be defined as a spatial motion(s) with a close connection to the sound(s) itself." (p. 52) → §1.1 e §5.1: un compositore che fa software per muovere i suoni arriva a dire che il movimento conta solo se è legato al suono. È la premessa della tesi detta dal lato degli strumenti, ma senza una regola che la scriva.
- Il limite di quanti suoni si sentono: "However, there is a limit to the number of individual sounds a person can perceive and accurately locate. At a certain point the sounds blend together into a cacophony of sound." (p. 52) → cap. 5 (§5.3): la domanda "quanti suoni si sentono" compare, ma solo come osservazione. Con la gravità, scrive, le traiettorie singole non si sentono più e si sente uno sciame unico (p. 42, parafrasi).
- Il timbro cambia la localizzazione, detto di passaggio: "the spectral content can impact spatial perception, as humans more easily locate higher frequencies with clear attacks." (p. 50) → §5.8, solo come esempio di un'idea diffusa fra i compositori; nessuna misura.
- Lo strumento come gesto della mano: VRSoMa permette di "control the spatial movement of sound objects by manual positioning, a waypoint system, animation triggering, or through gravity simulations" (abstract) → §1.1 e §4.1: anche l'alternativa più avanzata allo schermo resta collocazione a mano o simulazione fisica; nessuna posizione è ricavata dal suono.
- Accettare l'impianto imperfetto: "Writing a work for 3D sound warrants the acceptance of an imperfect spatial illusion." (p. 67) → §7.3: la sala reale entra nella forma del pezzo (amplificatore e portatile in sala).
- Spazio reale e virtuale come materiale: "The transfer of sound between these various sound sources focuses the audiences’ attention on space, encouraging the recognition of both real and virtual sound worlds." (p. 64) → §6.1 e §7.3.
- L'Ambisonics come formato che sopravvive all'impianto: "Composing for Ambisonics allows the composition to grow with the technology, never growing old, but coming closer to the idealized virtual space." (p. 69) → §4.1 e §7.4: la stessa promessa dei formati a oggetti; utile per confronto con Baalman 2010 ("a transfer to another system is a different interpretation", p. 216).

## Metodo riusabile
- **Il formato della tesi.** Tre parti in un volume: contesto tecnico e percettivo, uno strumento software descritto per funzioni (con il codice in appendice), un'opera analizzata con la sessione di lavoro e lo schema della forma (figure 5.3 e 5.4). Per il §1.4 e il §2.4 è un modello semplice di come presentare opere e strumenti insieme. Manca però una domanda di ricerca esplicita e una valutazione dello strumento: è descritto, non provato con utenti né confrontato.
- **Tabella degli oggetti e delle traiettorie** (tabella 4.1, pp. 36-38): un modo compatto per elencare che cosa uno strumento sa fare. Si può imitare per le regole del cap. 4.

## Come si collega al mio lavoro
- **§1.1 (il paradosso).** Smith conferma il paradosso dal lato della musica elettroacustica: lo spazio si scrive collocando i suoni uno a uno, con la mano o con una fisica simulata. Lo dice lui stesso: il controllo "top-down" è il più comune perché "allows for precise and predictable control over objects" (p. 21). Il suo passo avanti è cambiare l'interfaccia (dalla schermata alla VR), non la fonte della posizione. Va con [[bargum2022spatial]] (il mixer in VR, posizione decisa traccia per traccia) e con [[peters2011current]].
- **§1.3 e la lacuna della mappa.** Smith cita la tradizione spaziale (Smalley 1997, Barrett 2002, Kendall 2010, Harrison 1998; nomina Wishart a p. 49) e gli strumenti (Baalman 2010, Schacher, Schumacher e Bresson 2010). Non cita mai il film né la ricerca sul timbro, anche se nomina il cinema e i videogiochi come usi della VR (pp. 5, 13). Conferma quindi due archi vuoti della mappa: strumenti senza film, spazio senza psicologia del timbro. Il caso è utile perché è una tesi di composizione con un software proprio: il tipo di lavoro più vicino al mio, e non tocca nessuno dei due ponti.
- **§1.4 e §2.4.** Modello di tesi con opera e software proprio sullo spazio. Differenze da dire: io ricavo lo spazio dal suono con regole esplicite, lui lo disegna col gesto; io scrivo per l'immagine, lui per la sala da concerto; io misuro gli esiti (cap. 5), lui li descrive.
- **Cap. 5.** La frase sul limite dei suoni localizzabili (p. 52) e lo sciame (p. 42) sono osservazioni d'ascolto di un compositore sullo stesso fenomeno che il cap. 5 misura: oltre un certo numero, i suoni spazializzati si fondono.

## Gap / limiti (spazio che lascio io)
- La posizione non viene mai dal suono. Il colore delle sfere reagisce all'ampiezza, e lui propone come sviluppo che reagisca "to frequency or spectral quality" (p. 33): è la visualizzazione, non lo spazio, a seguire il descrittore.
- Nessuna valutazione: né test d'ascolto, né utenti, né confronto misurato con altri strumenti. Il cap. 2 sull'udito è un riepilogo da manuale (Blauert, Begault).
- Ambisonics del primo ordine nel software (pp. 30, 46): risoluzione bassa, come ammette.
- Musica da concerto e cuffia; niente immagine, niente film, niente scrittura su partitura.
- L'opera è descritta, ma il rapporto fra forma e spazio resta generico ("spatial textures and passages", p. 63).

## Bibliografia utile da inseguire
Schacher 2007, *Gesture Control of Sounds in 3D Space* (NIME, pp. 358-362: modi top-down e bottom-up); Schacher, Bisig e Kocher 2014, *The Map and the Flock* (CMJ 38(3): 49-63, algoritmi di sciame); Schumacher e Bresson 2010, *Spatial Sound Synthesis in Computer-Aided Composition* (Organised Sound 15(3): 271-289, vicino alle regole del cap. 4); Arfib et al. 2002, mapping fra gesto e sintesi con spazi percettivi (Organised Sound 7(2): 127-144); Eckel et al. 2012, *A Framework for the Choreography of Sound* (ICMC); Otondo 2008 (Organised Sound 13(1): 77-81); Blackburn 2011 (forme visive della spettromorfologia, Organised Sound 16(1)); Bates 2009 (già nota: [[bates2009composition]]).
