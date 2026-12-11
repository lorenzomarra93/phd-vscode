# INDEX — Biblioteca di ricerca (PhD Lorenzo Marra)

> Punto d'ingresso della bibliografia ragionata. Stesso schema della memoria di progetto: questo file è l'indice, i MOC sono i "macro testi" per filone, le note di lettura stanno una per paper in `literature_notes/`.
>
> **Come funziona il sistema** (vedi anche [come_usare_il_sistema.md](come_usare_il_sistema.md)):
> 1. **Zotero** archivia PDF + metadati, esporta `library.bib` (Better BibTeX, "keep updated") in questa cartella.
> 2. In VS Code cito con `@citekey` (estensione Pandoc Citer legge il `.bib`).
> 3. Ogni paper rilevante ha una **nota di lettura** in `literature_notes/<citekey>.md`.
> 4. I **MOC** in `MOC/` collegano i paper tra loro rispetto agli obiettivi della tesi.
> 5. Claude Code legge questi `.md` + il `.bib`: chiedere "cosa ho su X", "quali paper supportano il gap Y", "trova la citekey per Z".

---

## Tema della tesi
**Lo spazio come parametro compositivo nella musica per film**: dall'analisi dei metadati ADM di produzioni reali alla creazione musicale immersiva basata su regole.

## Il gap che la ricerca colma
La pratica immersiva corrente è **descrittiva ed element-driven**: gli ingegneri distribuiscono elementi nello spazio partendo dal mix stereo, non *raccontano* con lo spazio. Manca un approccio **narrativo/compositivo basato su regole** che colleghi partitura → spazio. → tag `gap-narrative-vs-element`.

---

## I cinque filoni (MOC)
- [[MOC_filone_compositivo]] — spazio come parametro compositivo, regole-come-composizione (CRE), tradizione della diffusione.
- [[MOC_filone_analitico]] — analisi quantitativa dell'uso dello spazio in mix immersivi e metadati ADM.
- [[MOC_film_music]] — spazio e narrazione nella musica/sound design per film.
- [[MOC_percettivo]] — psicoacustica e valutazione percettiva; renderer-agnostic vs salienza layout-dependent.
- [[MOC_standard_tecnici]] — ADM, Atmos, object-based, formati, tool e rendering.

> La notazione spaziale (SSMN/SNA) è trattata dentro [[MOC_filone_compositivo]].

---

## Note di lettura (per citekey)

> Stato aggiornato 2026-06-17: compilato l'intero **filone compositivo** (24 note dai PDF di `06.1`). Le altre note restano stub `da-leggere`. ⚠️ Durante la compilazione corretti vari metadati errati negli stub: vedi [§ correzioni](#correzioni-citekeymetadati-2026-06-17).

### Già letti — filone compositivo
| citekey | titolo breve | filone | status |
|---|---|---|---|
| [[smalley1997]] | Spectromorphology | compositivo, percettivo | letto |
| [[smalley2007]] | Space-form and the acousmatic image | compositivo, percettivo | letto |
| [[normandeau2009]] (timbre_spatialisation) | Timbre Spatialisation: medium is the space | compositivo, film | letto |
| [[normandeau2009_annotazioni]] | Normandeau 2009: le sottolineature di Lorenzo | compositivo, film | letto |
| [[carpentier2016_annotazioni]] | Carpentier et al. 2016: le sottolineature di Lorenzo | compositivo, percettivo | letto |
| [[barrett2002_annotazioni]] | Barrett 2002: le sottolineature di Lorenzo (p. 314, intrinseco / estrinseco) | compositivo | letto |
| [[otondo2008]] | Contemporary trends in use of space | compositivo, analitico | letto |
| [[vandegorne2024]] | Space, Sound, and Acousmatic Music | compositivo, percettivo, film | letto |
| [[bruemmer_compperc]] (bruemmer2017) | Composition and Perception in Spatial Audio | compositivo, percettivo, standard | letto |
| [[dobos_spatialcomp]] (dobos2024) | Spatial Composition (🔑 quasi-gemello) | compositivo, standard, film | letto |
| [[catena2024]] | A Speaker Agnostic Approach | compositivo, percettivo, standard | letto |
| [[organised_space]] (catena2025) | Understanding & Analysing Organised Space | compositivo, percettivo, analitico | letto |
| [[abbott2015]] (space_as_parameter) | Space as a Parameter (analisi di Smalley) | compositivo, percettivo | letto |
| [[diba_spaceastimbre]] (diba2024) | Space as Timbre | compositivo, percettivo | letto |
| [[reid_project]] (reid2013) | Composing Timbre Spaces / in Space | compositivo | letto |
| [[roads2001]] | Microsound | compositivo | letto |
| [[wishart1996]] | On Sonic Art (landscape, spatial motion) | compositivo, film, percettivo | letto |
| [[truax_soundscape]] (truax2008) | Soundscape Composition as Global Music | compositivo, percettivo | letto |
| [[xenakis_terretektorh]] (Santana) | Terretektorh: l'espace et le timbre | compositivo | letto |
| [[hofmann_boris]] (hofmann2005) | Spatial Aspects in Xenakis' Works | compositivo, percettivo | letto |
| [[bauer_ligeti]] (bauer2011) | Ligeti's Lontano (forma come spazio) | compositivo | letto |
| [[sciarrino_figure]] (sciarrino1998) | Le figure della musica | compositivo | letto |
| [[chion_schaeffer]] (chion1983) | Guide to Sound Objects (Schaeffer) | compositivo, percettivo | letto |
| [[thiebaut2010]] | Sketching Music: Representation & Composition | compositivo, notazione | letto |
| [[thibault2025]] | Navigating Abstract Timbre Spaces (Mosaïque), AIMC 2025 | compositivo | letto |
| [[basanta2015]] (extending_form_space) | Extending Musical Form Outwards in Space | compositivo | letto |
| [[tanzi2022]] (laboratori_spaz) | Laboratorio di spazializzazione (intro) | compositivo | letto |
| [[jupolli_autoreferat]] (jupolli2020) | Microtonal/spatial hybrid instrument "Octo" | compositivo, notazione | letto |
| [[simurra_borges]] (simurra) | Analysis of Ligeti's Atmosphères (comp.+symb.) | analitico, compositivo | letto |
| [[ellberger2016]] | Taxonomy and Notation of Spatialization (SSMN) | notazione, compositivo, standard | letto |

### Già letti — altri filoni (AES 2026)
| citekey | titolo breve | filone | status |
|---|---|---|---|
| [[skov2026]] | Who Controls the Space? | compositivo, percettivo | letto |
| [[garcia2026]] | EMORSION (audio params & emotion in film) | film, percettivo | letto |
| [[fraisse2022]] | Soundscape simulation per Niches Acoustiques (Inter-Noise) | percettivo, compositivo | letto |
| [[peters2012]] | SpatDIF: principi, specifica (SMC 2012 + spec V0.3) | standard, compositivo | letto |
| [[chowning2011]] | Turenas: the realization of a dream (JIM 2011) | compositivo, percettivo | letto |
| [[guo2025]] | Sabelithe letto con le UST (affidabilità bassa, usare solo il metodo) | compositivo, analitico | letto |
| [[bourbon2023]] | Investigation into Immersive Pop Mixing | analitico | letto |
| [[murtezaoglu2026]] | Quantitative Analysis of Immersive Mixing Practices | analitico | letto |
| [[barry2026]] | Binaspect (binaural analysis Python) | analitico, percettivo, standard | letto |
| [[williams2022]] | (nota piena, da ricollocare in INDEX) | da verificare | letto |

> Restano **stub `da-leggere`** i filoni: tecnologico (`06.2`), data-analysis (`06.3`), film (`06.4`), e i paper AES non ancora schedati. Da compilare nelle prossime sessioni.

### Correzioni citekey/metadati (2026-06-17)
Gli stub erano stati generati con alcuni metadati sbagliati; durante la lettura sono stati corretti:
- `harrison2008.md` → **rinominato `otondo2008.md`**: il PDF "Harrison, J. (2008)…" è in realtà di **Felipe Otondo** (autore unico). Verificare se esiste un *vero* paper di Jonty Harrison da reperire a parte.
- `gorne_artofsound.md` → **rinominato `vandegorne2024.md`**: titolo reale "Space, Sound, and Acousmatic Music" (2024), non un generico testo sulla diffusione.
- `timbre_spatialisation.md` → citekey **normandeau2009** (autore mancante; titolo corretto "…the medium is the **space**", non "message").
- `xenakis_terretektorh.md` → NON è di Xenakis ma un saggio analitico di **Helena Santana** (anno/rivista **da verificare**).
- `space_as_parameter.md` → **abbott2015** (Nathan Abbott, tesi BMus Adelaide).
- `simurra` (psalles) → **anno da verificare**.
- Possibili **duplicati PDF** in `06.1`: "Composition-and-Perception-in-Spatial-Audio-1.pdf" + copia "(1)"; "Extending_…(1).pdf"; "THIEBAUT…(1).pdf"; "FULL_TEXT(1).pdf" — da deduplicare.

---

## Risorse collegate in questa cartella
- [bibliography.md](bibliography.md) — lista bibliografica tematica generale (11 sezioni, da migrare gradualmente in note + Zotero).
- [TODO_papers_da_recuperare.md](TODO_papers_da_recuperare.md) — paper non ancora reperiti (es. Murtezaoglu, Frigo).
- Sottocartelle PDF: `06.1_musicological_sources/`, `06.2_technological_sources/`, `06.3_data_analysis_sources/`, `06.4_film_music_sources/`, `AES 2026 papers/`.
- Bibliografia specifica del paper I3DA: `../08_paper_i3da_2026/references.bib` (sottoinsieme del master).

## Da fare quando Zotero è installato
- [ ] Better BibTeX → esporta `library.bib` in questa cartella (opzione "keep updated").
- [ ] Ricreare le collezioni in Zotero = i cinque filoni; tag = vocabolario in [tag_glossary.md](tag_glossary.md).
- [ ] Importare i PDF già presenti nelle sottocartelle 06.x.
- [ ] Allineare le citekey delle 4 note esistenti a quelle generate da Better BibTeX.

## Metodologia e scrittura della tesi (26 ott 2026)
- [[dunleavy2003]] — *Authoring a PhD*: domanda/risposta, nucleo ≥ 5/8, modelli di sequenza, abstract, fase finale.
- [[nelson2022]] — *Practice as Research* (2ª ed.): know-how/what/that, practice review, bilancio pratica/scrittura, documentazione.
- [[borgdorff2012]] — *The Conflict of the Faculties*: ricerca sulle/per/nelle arti, definizione, sette criteri di valutazione.
- [[phillips_pugh]] — *How to Get a PhD* (6ª ed.): la tesi come posizione, quattro elementi della forma, 15 modi di essere originali, domande della discussione.

## Note dell'agente (1 dic 2026)
- [[idrovo2022]] — *The "Gravitational Pull" of Cuarón's Gravity*: continuità immersiva, piani sequenza e suono 3D (Atmos vs 5.1), ASL come covariata. Lettura parziale (pp. 126–136).
- [[catena2024_annotazioni]] — Catena e Frisk 2024, nota dalle sottolineature e dai commenti di Lorenzo in Zotero (approccio relativista, prospettiva del video). Coda prioritaria del 1 dic 2026.

## Note dell'agente (3 dic 2026)
- [[barrett2002_annotazioni]] — Barrett 2002, nota dalle sottolineature di Lorenzo (quattro approcci allo spazio; intrinseco ed estrinseco, p. 314). Coda prioritaria.
- [[knighthill2020]] — *Audiovisual spaces*: lo spazio come quadro per il rapporto suono-immagine; zone personale / azione / vista; *VOID* come luogo che entra nel timbro. Per §6.2 e §6.4.
- [[fraisse2026]] — *Composing with acoustic niches*: reattività seguita, inversa e artistica di un'installazione al suono del luogo (Niches Acoustiques, N = 37). Per §6.2.
- [[drever2002]] — *Soundscape composition*: composizione di paesaggio sonoro, acusmatica ed etnografia; i quattro punti di Truax. Per §6.1–6.2.

## Note dell'agente (4 dic 2026)
- [[kendall2010]] — Kendall 2010, *Spatial Perception and Cognition in Multichannel Audio*: dispersione dell'immagine ai lati, precedenza che cambia con la sala, attacco e brillantezza decidono dove sta il suono. Per §7.3, §5.8, §4.8. (Era uno stub da leggere.)
- [[lemouton2020]] — *The electroacoustic repertoire: Is there a librarian?*: chi conserva la parte elettronica; *metapreservation*. Per §7.4.
- [[lewis2025]] — editoriale di *Organised Sound* 30 sulla musica spaziale: lo spazio come atto relazionale e politico, critica dell'autorità del compositore. Per §7.5, §7.3, §2.1.
- [[cross2023]] — *Reframing Sound Shapes*: notare spettro e spazio su pentagrammi paralleli in coordinate cartesiane. Per §2.1, §4.1, §7.4.

## Note dell'agente (5 dic 2026)
- [[bremen2013]] — Bremen e Middlebrooks 2013, *Weighting of Spatial and Spectro-Temporal Cues*: lo spazio pesa più degli attacchi sincroni solo sotto 1,5 kHz (ITD) e con suoni in bande diverse. Per §5.3, §5.8.
- [[mcadams2022]] — McAdams, Goodchild e Soden 2022, tassonomia degli effetti di raggruppamento orchestrale (TOGE): fusione, flussi e strati, contrasti; la posizione è un attributo che viene dopo la fusione. Per §5.3, §7.1, §2.3.
- [[siedenburg2026]] — Siedenburg et al. 2026, rassegna sull'analisi della scena musicale: lo spazio aiuta poco a riconoscere gli strumenti in scene realistiche, la sala cambia la fusione. Per §5.3, §5.8, §7.3.
- [[pilaszanovich2026]] — Pilaszanovich et al. 2026: quante sorgenti si sentono non dipende dalla precisione spaziale ma dalla copertura spettro-temporale. Per §5.3 ("uno o molti"), §5.8.

## Note dell'agente (5 dic 2026, pomeriggio)
- [[topper2002]] — Topper, Burtner e Serafin 2002, *S.O.S. synthesis* (DAFx-02, senza DOI): le parziali di un suono su otto altoparlanti, fra unità e molteplicità; da ferme si fondono, il moto non coerente le separa. Per §5.3, §5.6, §2.3.
- [[einbond2017]] — Einbond 2017, *Mapping the Klangdom Live: Cartographies*: spazializzazione per corpus (altezza e brillantezza → posizione) sulla cupola dello ZKM; timbro e spazio che cambiano insieme si rinforzano. Per §2.1, §2.3, §5.4, §5.6.
- [[kronlachner2014]] — Kronlachner 2014, trasformazioni spaziali in Ambisonics (tesi IEM): *warping* e dominanza per adattare la scena alla sala; il *warping* in elevazione come alternativa al taglio di $z$. Per §4.5, §4.6, §4.8.
- [[cuthbert2010]] — Cuthbert e Ariza 2010, *music21*: la libreria che legge la partitura; `chordify` non compare nell'articolo. Per §4.3, §2.6.

## Note dell'agente (5 dic 2026, sera)
- [[penner2017]] — Penner 2017, *Rethinking the Diegetic/Nondiegetic Distinction in the Film Musical* (*Music and the Moving Image* 10(3)): "diegetico" è diventato "realistico"; al suo posto due scale (realismo-fantasia, formalità) lungo cui un numero si muove; lo "spatial anchoring" di Metz e Neumeyer come grado di diegesi. Per §3.5 (D1, D4), §3.7.

## Note dell'agente (6 dic 2026)
- [[olsen2016]] — Olsen, Dean e Leung 2016, *What Constitutes a Phrase in Sound-Based Music?* (*PLoS ONE* 11(12)): con 20 ascoltatori e modelli di Cox, i confini di frase nella musica sound-based dipendono da intensità e timbro, non da ritmo; nessuna variabile spaziale. Per §7.1, §5.
- [[matthews2017]] — Matthews 2017, *The architectural instrumentalist* (*Design Ecologies* 6(1), da verificare): in un brano site-specific il riverbero della sala fonde in accordo voci separate, e la partitura spazializzata si corregge nel luogo a ogni esecuzione. Per §6.2, §6.1.
- [[nystrom2017]] — Nyström 2017, *Morphology of the Amorphous* (*Organised Sound* 22(3)): la tessitura spaziale come proprietà relazionale ed emergente; la sincronia fonde suoni distribuiti, la deviazione locale li allarga nello spazio. Per §5.1, §5.3, §2.1.
- [[truax1998]] — Truax 1998, *Composition and Diffusion: Space in Sound in Space* (*Organised Sound* 3(2)): segnali decorrelati su canali separati aumentano il volume del suono se c'è base per la fusione; liste di altoparlanti etichettate senza presupporre il layout. Per §5.3, §2.1, §6.1.

## Note dell'agente (6 dic 2026, pomeriggio)
- [[kniaz2019]] — Kniaź 2019, *Sound design as narrative device in contemporary film* (*Crossroads* 26(3)): tre sequenze di *Sicario*; partitura processata ed effetti fusi, livelli narrativi verticali (sotto, superficie, cielo), punto d'ascolto che cambia ai confini. Per §3.4, §3.5.
- [[jot2021]] — Jot, Audfray, Hertensteiner e Schmidt 2021, *Rendering Spatial Sound for Interoperable Experiences in the Audio Metaverse* (I3DA 2021, arXiv): l'oggetto 3DoF come altoparlante virtuale su una sfera; il riverbero non viaggia con l'oggetto; due livelli di interfaccia. Per §2.2, §2.6, §4.8, §7.3.
- [[langkjaer2010]] — Langkjær 2010, *Making fictions sound real* (*MedieKultur* 26(48)): realismo percettivo; la colonna continua, che non segue la scala dei piani, è più vicina alla percezione; *The Matrix*, lo spazio che allunga il tempo. Per §3.1, §3.5 (D4), §2.2.
- [[garcia2015]] — Garcia, Bresson e Carpentier 2015, *Towards Interactive Authoring Tools for Composing Spatialization* (IEEE 3DUI): quattro compositori indicano il tempo dei processi spaziali come problema principale; oggetti 3DC e SPATSCENE in OpenMusic. Per §2.1, §2.6, §4.1.
- [[vismara2024]] — Vismara 2024, *The aesthetic implications of 3D technologies* (*Musica/Tecnologia*): massa, densità e timbro dei grani decidono velocità e distribuzione nello spazio (*Dust Variations I*, ZKM); critica dello spazio quantificato e del punto d'ascolto unico. Per §2.1, §2.4, §6.2.
- [[mathew2017]] — Mathew, Huot e Katz 2017, *Survey and Implications for the Design of New 3D Audio Authoring Tools* (*Journal on Multimodal User Interfaces* 11(3)): 48 professionisti; traiettorie con figure fisse (cerchio in azimut 64,6 %), lavoro a mano lento, flussi spezzati fra strumenti. Per §4.1, §2.6.
- [[turner2021]] — Turner, Murphy, Pike e Baume 2021, *Spatial audio production for immersive media experiences* (*The Soundtrack* 13(1)): otto professionisti; distanza difficile, flussi stereo adattati, compromesso dichiarato fra precisione della posizione e timbro (p. 79). Per §4.1, §5.1, §7.3.
- [[tardieu2012]] — Tardieu e McAdams 2012, *Perception of Dyads of Impulsive and Sustained Instrument Sounds* (*Music Perception* 30(2)): attacchi lenti e centroidi bassi aumentano la fusione; la distanza nello spazio del timbro predice la fusione (p. 119, su Kendall e Carterette 1993); lo spazio non è variabile. Per §5.2, §5.3, §5.6.
- [[smith2018]] — Smith e Little 2018, *Small is beautiful: In defense of the small-N design* (*Psychonomic Bulletin & Review* 25(6)): con molte prove su pochi soggetti esperti ogni soggetto è una replica indipendente (p. 2089); limiti: non stima parametri di popolazione (p. 2097). Per §2.5, §5.5, §5.7.
- [[sousa2024]] — Sousa 2024, *Space in Music: what we call ‘space’ in music and what it really is* (*Vórtex* 12): quattro spazi (interno, esterno, intrinseco, estrinseco); "estrinseco" come posizione fisica, non come allusione (Barrett 2002); la *timbre spatialisation* di Normandeau come incrocio intrinseco/estrinseco (p. 17). Per §2.1, §2.3, §5.3.
- [[skains2018]] — Skains 2018, *Creative Practice as Research: Discourse on Methodology* (*Media Practice and Education* 19(1), manoscritto accettato): la riflessione a memoria è fallibile (p. 5); registro tenuto durante il lavoro, letto a distanza, più analisi delle opere (pp. 5–6); Practitioner Model of Creative Cognition (p. 10). Per §2.4, §2.5.
- [[green2018]] — Green e Williams 2018, *On reflection: The role, mode and medium of the reflective component in practice as research* (*TEXT* 22(1)): prova del processo distinta da prova dei risultati (p. 6); l'articolo accademico non è neutro, ogni forma distorce la pratica (p. 8); modo documentario; dibattito Croft, Pace, Reeves. Per §2.5, §2.4.
- [[schacher2018]] — Schacher 2018, *Algorithmic Spatialization* (*The Oxford Handbook of Algorithmic Music*, preprint 2015): due sensi di "algoritmo", resa e "rule-based operations" su una scena simbolica (p. 9); *Turenas* come moto da funzioni matematiche (p. 15) contro stormi auto-organizzati (p. 17); le scene geometriche di sorgenti puntiformi "rarely produce a coherent or convincing spatial scene" (p. 25). Per §2.1, §4.1.
- [[frisk2025]] — Frisk e Schacher 2025, *Experience of Space in Sound: Perceptions, concepts and methods* (*Organised Sound* 30): lo spazio come "parameter added to the sound after" la composizione (p. 98); registrazione Ambisonics rifiutata da tutto il gruppo (p. 103); metodo a tre fasi senza procedure di valutazione (p. 103). Per §5, §2.1.
- [[robinson2025]] — Robinson e Cooper 2025, *Towards a Shared Spatial Audio Design Space* (DIS '25, ACM), solo abstract: lo spazio deciso "in a later step of the design process"; interviste e sintetizzatore spaziale a oggetti. Pagine da verificare sul PDF. Per §2.2, §2.6, §4.1.
- [[tremblay2021]] — Tremblay, Roma e Green 2021, *Enabling Programmatic Data Mining as Musicking: The Fluid Corpus Manipulation Toolkit* (*Computer Music Journal* 45(2)), solo abstract: un toolkit per esplorare banche di suoni con il codice "for musicking and musicking-driven research"; tre ambienti di programmazione creativa; sviluppo con i primi utenti. PDF non trovato in accesso aperto; pagine da verificare. Per §2.6, §5.2.
- [[bernardes_tivlib]] — Ramires, Bernardes, Davies e Serra 2020, *TIV.lib: An Open-Source Library for the Tonal Description of Musical Audio* (DAFx-20; in `tesi.bib` con gli autori sbagliati): pesi del TIV da valutazioni empiriche della consonanza (p. 2); modulo invariante per trasposizione e inversione (p. 3); TIV.diss come dissonanza del contenuto intervallare (p. 4). Il §4.3 non usa TIV.lib: è un'alternativa percettiva alla tabella 4.1. Per §4.3, §2.6.
- [[peeters2011]] — Peeters, Giordano, Susini, Misdariis e McAdams 2011, *The Timbre Toolbox: Extracting audio descriptors from musical signals* (*JASA* 130(5), manoscritto accettato): il timbro definito escludendo la posizione nello spazio (p. 4); mediana e scarto interquartile contro i valori anomali (p. 21); conta più la statistica che la rappresentazione (p. 29); circa dieci gruppi di descrittori indipendenti (pp. 31, 33). Per §5.2, §2.6.
- [[alais2004]] — Alais e Burr 2004, *The Ventriloquist Effect Results from Near-Optimal Bimodal Integration* (*Current Biology* 14): la vista domina solo quando localizza bene; con immagini molto sfocate il suono cattura la vista (p. 257); ogni indizio pesato "by an inverse estimate of noisiness" (p. 260). Per §6.4.
- [[saladin2017]] — Saladin 2017, *Electroacoustic Feedback and the Emergence of Sound Installation* (*Organised Sound* 22(2)): con il feedback "The room itself would generate the sound" (Neuhaus, pp. 271–272); *I Am Sitting in a Room* come feedback differito (p. 272); il "triple relationship to space" di *Bird and Person Dyning* (pp. 272–273). Per §6.1, §6.2.
- [[robson2022]] — Robson, Bryan-Kinns e McPherson 2022, *On Mediating Space, Sound and Experience* (*Organised Sound* 28(1)), preprint: dieci artisti del suono situato; lo spettrogramma della sala guida la scelta degli strumenti (p. 5); impulsi come "question and answer game with the building" (p. 5); il riscontro del pubblico dice poco (p. 8). Per §6.2, §2.5.

## Note dell'agente (8 dic 2026)
- [[manolas_pauletto]] — Manolas e Pauletto 2009, *Enlarging the Diegetic Space* (*The Soundtrack* 2(1)): il 5.1 usato come stereo allargato; la regola fissa dei canali (dialogo al centro, musica in L/R, surround agli effetti, p. 42); un corto di prova con la voce interiore dietro e il mondo davanti (pp. 45, 50). Per §3.5 (D1, D4), §3.6. ([[enlarging_diegetic]] è un rinvio: stesso articolo in un secondo PDF.)
- [[carreiro_filmsound]] — Carreiro 2023, *Notes on the role of immersive sound in contemporary cinema* (*MATRIZes* 17(1)): immersione sonora come fuori campo, punto d'ascolto soggettivo e iperrealismo (p. 133); musica ed effetti si fondono (p. 124). Per §3.3, §3.5 (D1, D4, D5), §3.6.
- [[role_audio_storytelling]] — Privitera, Fontana e Geronazzo 2025, *The Role of Audio in Immersive Storytelling* (*Multimedia Tools and Applications* 84): rassegna PRISMA sull'audio in VR/AR per i beni culturali; frattura fra discorso tecnico e contenuto narrativo; spesso manca il sistema d'ascolto. Per §3.1, §3.6, §3.7.
- [[utz2023]] — Utz 2023, *Reimagining Formal Functions in Post-Tonal Music* (*Music Theory Online* 29(4)): Sciarrino mescola processi continui (accumulazione, moltiplicazione, trasformazione) e rotture (little bang, forma a finestra) [1.5]; il little bang avvia catene di causa ed effetto [4.4]; la finestra inibisce gli sviluppi attesi. Per §5.3, §5.4, §4.7 e le funzioni di forma (ICST §122, proposta).

## Note dell'agente (8 dic 2026, pomeriggio)
- [[saario2025]] — Saario 2025, *From Production Format to Research Methodology: Spatial Audio Composition as a 'New Beginning'* (Innovation in Music 2025, slide, senza DOI): l'audio spaziale "not as a production format but as a research methodology" (slide 4); lo spazio porta presenza, contesto e comunità (slide 7); quattro livelli di risonanza (slide 16); nessun formato né metodo verificabile. Per §2.4 (anche §2.1, cap. 6).
- [[melvin2024]] — Melvin 2024, *More Beautiful Areas: Performativity and Presence in the Integrated Soundtrack* (Alphaville 27): la vicinanza nel mix come libertà spaziale della musica ("audio wormhole", p. 138); lo stato diegetico del drone di *Loveless* si chiarisce solo a fine scena (p. 142); "depth is established by space and texture as well as volume" (p. 142). Per §3.5 (D3, D4, D5).
- [[lee2025]] — Lee 2025, *Voicing the Memoryscape of the Messiah* (Music and the Moving Image 18(3)): solo abstract, da leggere (testo bloccato); la musica di Zimmer come entità "quasi-diegetic". Per §3.2 e §3.5 (D1).
- [[redfern2023]] — Redfern 2023, *Acoustic Startle Events in Trailers for US Horror Films* (Art & Perception 11): solo abstract, testo non accessibile; 173 sussulti in 50 trailer, funzione legata al rapporto figura/sfondo. Per §3.3 e §3.5.
- [[pavia2026]] — Pavia 2026, *From Spatialization to Spatial Structure: A Spatial Grammar for Electroacoustic Composition* (SMC 2026): una scelta spaziale conta quando cambia gesto, funzione o sintassi (p. 123); la distanza è un parametro, il rapporto primo piano/sfondo una funzione (p. 124); nella traduzione da WFS a 8 canali si conserva la struttura, senza prova d'ascolto (p. 125). Per §5.3, §5.4, §2.1.
- [[stober2026]] — Stober e Dornis 2026, *Generative AI Training and Copyright Law* (TISMIR): definizione larga di TDM (p. 608); distinzione per scopo, i compiti di analisi MIR restano TDM (p. 610); posizione "contested" (p. 612); dataset riusati per addestrare (p. 613). Per §2.7.
- [[boutard2020]] — Boutard 2020, *Preservation strategies for mixed music: the long tail and the short tail* (Array): tre livelli ripresi da Boutard 2019 (p. 36); coda corta e coda lunga (pp. 39–40); il livello concettuale documenta il sapere creativo (p. 41) e l'esperienza d'ascolto (p. 42). Per §7.4 e §2.7.
- [[merlier2018]] — Merlier 2018, *Space Notation in Electroacoustic Music: From Gestures to Signs* (TENOR'18, pp. 157–164): le curve dei DAW sono gesto, non notazione (p. 157); "liberate space from any hardware contingencies" (p. 158); pentagramma con un rigo per altoparlante e "space chord" (p. 159); lo spazio come quinto parametro (p. 163); nessuna prova d'ascolto. Per §4.1, §2.1, §7.4.
- [[agrawal2020]] — Agrawal et al. 2020, *Defining Immersion* (JAES 68(6): 404–417): l'immersione è un concetto psicologico, non una proprietà del sistema (p. 404); definizione come coinvolgimento mentale profondo con uno spostamento dell'attenzione (p. 407); l'idea che più canali diano più immersione è minoritaria (p. 406); il potenziale immersivo cambia solo con una differenza percepibile (p. 407); l'avvolgimento è percettivo, l'immersione cognitiva (p. 409). Per §7.3, §2.5, §3.7 e l'abstract di Critical Immersion Studies.
- [[slater2009]] — Slater 2009, *Place illusion and plausibility* (Phil. Trans. R. Soc. B 364(1535): 3549–3557): immersione come insieme delle azioni sensomotorie valide del sistema (sez. 2); illusione di luogo nei limiti dell'immersione (sez. 3); illusione di plausibilità senza bisogno di realismo fisico (sez. 5); i resoconti di presenza non si confrontano fra sistemi diversi (sez. 4, 8); l'illusione di luogo può essere solo uditiva (sez. 7). Per §7.3, §2.5, §7.2 e l'abstract di Critical Immersion Studies.
- [[lee2017]] — Lee 2017, *Sound Source and Loudspeaker Base Angle Dependency of Phantom Image Elevation Effect* (JAES 65(9): 733–748): l'immagine fantasma di una coppia orizzontale sale da davanti a sopra fra 0° e 180° (p. 738); a 180° il 72,4% delle risposte è "sopra" (p. 741); sale di più per suoni a impulsi e spettro piatto, meno per suoni tenuti e pesanti in basso (pp. 733, 740, 746); con ICCC 0,8 l'effetto sparisce (p. 745); indizio alto 4/8 kHz e indizio sotto 3 kHz (pp. 742–744). Per §5.3, §5.4, §5.8 e ICST §122.
- [[gribben2020]] — Gribben e Lee 2020, *The Perception of Band-Limited Decorrelation Between Vertically Oriented Loudspeakers* (IEEE/ACM TASLP 28: 876–888), solo abstract: decorrelare fra basso e alto dalla banda dei 500 Hz in su allarga in verticale come a banda intera, con poco danno al timbro; le bande più alte da sole dipendono dalla sorgente. Contenuti dal cap. 6 della tesi di Gribben 2018 (pp. 257–258). Da leggere sull'articolo. Per §5.4, §5.3 e ICST §122.

## Note dell'agente (9 dic 2026)
- [[li2023]] — Li 2023, *Reimagining Organicism: An Ecological Aesthetics of Music and Self-Organizing Structures in the Works of Salvatore Sciarrino* (*Music Theory Online* 29(4)): auto-organizzazione come forme globali che nascono da molte interazioni locali [1.5]; in *Lohengrin* nessuna figura domina [3.4], fondo a bassa informazione ed eventi che lo rompono [3.5]; sasso nello stagno come modello di innesco e scia [3.6]; *Il cerchio tagliato dei suoni* scrive la forma nello spazio della sala [4.4]–[4.7]; la finestra come anticipazione di materiale futuro [4.11]. Per §5.3, §5.4 e le funzioni di forma (ICST §122, proposta).
- [[vainio2024]] — Vainio et al. 2024, *High-Pitched Sound is Open and Low-Pitched Sound is Closed* (*Cognitive Science* 48(8), e13486): acuto/ascendente = aperto, grave/discendente = chiuso, in tre esperimenti (pp. 3, 21); salita con l'inizio, discesa con la fine (p. 11); effetto più netto con aperture verticali e forse non distinto da acuto = alto (pp. 23, 25); solo associazioni concettuali, nessuno spazio sonoro. Per §5.3 e l'uso dell'altezza (quota e apertura) nelle funzioni di forma (ICST §122, proposta).
- [[sethares1993]] — Sethares 1993, *Local consonance and the relationship between timbre and scale* (JASA 94(3): 1218–1228): la dissonanza di un timbro è la SOMMA sulle coppie di parziali (eq. 5, p. 1220), anche per intervalli e accordi (eq. 6, p. 1220); peso = prodotto delle ampiezze (eq. 4, p. 1220); la curva si scala con il registro (eq. 3, p. 1219); gli intervalli consonanti dipendono dal timbro (pp. 1220, 1223); solo prove informali (p. 1227). Per §4.3 (obiezione 9/12-1), §4.6, §4.8.
- [[lossius2009]] — Lossius, Baltazar e de la Hogue 2009, *DBAP – Distance-Based Amplitude Panning* (ICMC 2009; versione rivista 2011): panning senza ipotesi su impianto e ascoltatore (p. 1); v_i = k/d_i^a con intensità costante (eq. 2–5, p. 2); decadimento 3–5 dB in sala (p. 2); spatial blur e limite dell'effetto di precedenza (p. 2); pesi per scrivere prima e adattare alla sala (p. 3); nessuna prova d'ascolto. Per §4.4, §4.5, §2.6.
- [[yang2023]] — Yang e von Coler 2023, *Autogenous Spatialization for Arbitrary Loudspeaker Setups* (I3DA 2023), solo abstract, da leggere (nessuna versione aperta): descrittori del segnale come controllo della distribuzione sugli altoparlanti, mappati su posizione e orientamento; libreria C++ con oggetti Pure Data. Per §4.1 e §4.5.
- [[perezgonzalez2010]] — Perez Gonzalez e Reiss 2010, *A Real-Time Semiautonomous Audio Panning System for Music Mixing* (EURASIP J. Adv. Signal Process. 2010: 436895): sette prassi di panning, fra cui sorgenti con spettro simile messe lontane contro il mascheramento e priorità al centro (p. 2); banda dominante accumulata con un banco di K filtri (p. 3); sotto 200 Hz al centro, passi uguali nella stessa banda, ordine dato dalla priorità dell'utente (pp. 3–4); in doppio cieco con 20 fonici il metodo passa-basso non si distingue da un esperto (pp. 6–7, 9); l'equilibrio fra sinistra e destra separa esperti e non esperti (p. 7). Per §5.3, §5.4, §5.5 e §2.3.
- [[verfaille2006]] — Verfaille, Zölzer e Arfib 2006, *Adaptive Digital Audio Effects (A-DAFx)* (IEEE TASLP 14(5): 1817–1831): effetti con controllo nel tempo derivato da descrittori del suono (p. 1821); forme auto-, esterno- e cross-adattive (p. 1821); mappatura in due stadi (pp. 1821–1822); azimut guidato dalla brillantezza e separazione per moto veloce (p. 1826); panoramica spettrale fra inviluppo e sorgenti virtuali, punto negli attacchi e larghezza nelle parti tenute (p. 1827); traiettorie VBAP con velocità guidata dalla voiciness (pp. 1827–1828); nessuna prova d'ascolto. Per §2.3, §5.4 e §5.3.
- [[peters2011current]] — Peters, Marentakis e McAdams 2011, *Current Technologies and Compositional Practices for Spatialization* (Computer Music Journal 35(1): 10–27): questionario a 52 compositori (2008); in studio soprattutto stereo (35 % sempre) e cuffia (20 %) (p. 14); per il 76 % la sala è diversa dallo studio, si adatta il pezzo in sala (pp. 14, 16); strategie contro l'impianto che cambia, "the more the number of tracks, the less the adaptability" (p. 16); lo spazio come paradigma per il 44 % (p. 12); l'immersività è l'aspetto più importante (p. 21) ma non legato a nessun altro (p. 22); sottoutilizzo delle funzioni spaziali (p. 25). Per §1.1, §4.1, §2.1, §7.3.
- [[winters2010diegetic]] — Winters 2010, *The Non-diegetic Fallacy: Film, Music, and Narrative Space* (Music and Letters 91(2): 224–244), solo abstract, da leggere (copia aperta su ORO bloccata da Cloudflare il 9 dic): la musica di commento costruisce lo spazio narrativo e va pensata come "intra-diegetic"; ritorno all'idea cinematografica di diegesi; modello con il "filmind" di Frampton e lettura di *Saving Private Ryan*. Per §3.5 (D1 stato), §1.1, §2.2.
- [[michael2026immersive]] — Michael 2026, *Immersive music performance: insights from practice and audience experience* (Music Performance Research 13: 130–151): tre progetti di concerto con questionari al pubblico; "immersive" è un termine vago (p. 131); il formato frontale ha suono e visibilità migliori ma l'immersività più bassa (p. 137); ascolto non uniforme nella sala (p. 141); spazializzazione finita nella sala, non in studio (p. 142); la sala sembra un laboratorio, nascondere gli altoparlanti (p. 147); la chiarezza come condizione dell'immersione (p. 148). Per §7.3, §1.1 e l'abstract di Critical Immersion Studies.

## Note dell'agente (10 dic 2026)
- [[zeljko2019lightness]] — Zeljko, Kritikos e Grove 2019, *Lightness/pitch and elevation/pitch crossmodal correspondences are low-level sensory effects* (*Attention, Perception, & Psychophysics* 81(5): 1609–1623): un tono acuto (1800 Hz) migliora la sensibilità per un disco visivo in alto, uno grave (600 Hz) in basso; cambia d′, non il criterio (pp. 1616–1617); c'è già a 50 ms, quindi non è attenzione (p. 1621); specifico del tratto anche nel doppio compito (p. 1620); "alto" vale solo rispetto ai toni recenti (p. 1622); quota visiva, non uditiva. Per R3 del §4.4 (direzione e normalizzazione relativa), §5.3 e ICST §122 (proposta).
- [[herremans2016tension]] — Herremans e Chew 2016, *Tension Ribbons: Quantifying and Visualising Tonal Tension* (TENOR 2016): tre misure della tensione tonale nello spiral array, mostrate come nastri sulla partitura; nessun tratto da solo predice la tensione (p. 1); il diametro della nuvola è il MASSIMO fra le coppie di note (p. 2); normalizzazione sul brano, pause escluse (p. 3); registro e rivolti persi, raddoppi senza effetto (p. 5); solo confronto qualitativo con Farbood 2012 (pp. 4–5, 10). Per §4.3 (obiezioni 3/12-1 e 9/12-1), §4.8.
- [[peters_thesis]] (peters2011sweet) — Peters 2010/2011, *Sweet [re]production: Developing sound spatialization tools for musical applications with emphasis on sweet spot and off-center perception* (tesi di dottorato, McGill; frontespizio ottobre 2010, deposito 2011): modello a sei strati, con un'authoring separata dalla resa e una descrizione della scena "abstract and independent" (pp. 67–69); l'authoring comprende "symbolic authoring tools, generative algorithms" (p. 69); automazioni DAW a una dimensione contro una scena multidimensionale (p. 76); trasformazioni di tutta la scena in Jamoma (p. 74); compositori che dispongono i suoni per "timbre, texture, musical function" e "hierarchical sound layers" (p. 34); quota, distanza e sorgenti nel pubblico i più importanti e i meno soddisfatti (p. 216); IMAX con posizioni da Maya via OSC (p. 109). Per §2.1, §2.6, §4.1, §4.4; domanda ICST §122.
- [[burson_thesis]] — Burson 2015, *The Audible Future: Dolby Atmos and the Immersive Sound of Contemporary Science Fiction* (tesi di master in English, Georgetown; senza DOI, non in `tesi.bib`): Atmos "forecloses possibilities for sonic experimentation" (p. iii); con Dolby Stereo i surround per ambienti e musica non diegetica (p. 19); in *Guardians of the Galaxy* il suono senza luogo diegetico va "to all channels" (p. 51), la canzone che diventa non diegetica si espande a tutta la sala, sentita come "disorienting" (p. 51); il mix Atmos come 5.1 più ricco (p. 48); ogni proiezione Atmos diversa (p. 41); l'alto usato per lo spettacolo (pp. 49, 56). Ascolto soggettivo, nessuna misura. Per §3.5 (D1, D4), §3.6, §3.7, §2.2.

## Note dell'agente (10 dic 2026, pomeriggio)
- [[zotter2019ambisonics]] (zotter_frank_ambisonics) — Zotter e Frank 2019, *Ambisonics: A Practical 3D Audio Theory* (Springer, accesso aperto): con E, r_E e ‖r_E‖ si stimano sonorità, direzione e larghezza (pp. 23–24, eq. 2.7 p. 32, eq. 2.11 p. 35); coppia frontale e laterale di 60° danno "pretty much the same tendency" (p. 28); il movimento fra altoparlanti colora il suono, le sorgenti ferme no (p. 37); localizzazione più stabile con ordini alti (p. 62); AllRAD al 5° ordine "resolves the frontal loudspeaker triplet much better" sul 4+5+0 ITU (p. 80), ma attenua il fronte troppo fitto (p. 81); più canali danno mappe più lisce (p. 82); dominanza di Gerzon e warping (pp. 109–110). Per §4.8, §4.5, §4.4.
- [[itu_bs2051]] — ITU-R 2022, *Advanced sound system for programme production* (Rec. ITU-R BS.2051-3): audio a canali, a oggetti e a scena, con metadati che cambiano la posizione nel tempo (p. 3); azimut positivo a sinistra (p. 4); M±030 in tutte le dieci disposizioni (tab. 1, pp. 5–7); posizioni reali salvate nei metadati (p. 9); 4+7+0 (= 7.1.4) con L/R a "+30 .. +45", laterali ±85..±110, posteriori ±120..±150, nessun altoparlante a 180° (tab. 12, p. 14); schermi più stretti di ±30° (p. 20). Per §4.5, §4.6, §4.8.
- [[itu_bs2076]] — ITU-R 2025, *Recommendation ITU-R BS.2076-3: Audio definition model* (02/2025): descrive l'audio, il rendering spetta al renderer (p. 4); audioBlockFormat divide il canale nel tempo (p. 7); per gli Objects il sistema principale è il polare, il cartesiano è un'alternativa con il flag `cartesian` (p. 21; tab. A1-19, p. 24); in polare la distanza 1 è sulla sfera, in cartesiano ±1 è sulla superficie del cubo (tab. A1-17/18, pp. 22–23); x positivo a destra, y davanti, z in alto (§8, p. 57); nessuna regola per i valori oltre ±1; jumpPosition e interpolationLength (p. 59). Per §2.6, §4.1, §4.4.
- [[zbyszynski2023admosc]] (zbyszynski_admosc) — Zbyszyński, Le Nost, Déjardin e Marston 2023, *ADM-OSC: an industry initiative for communicating object-based audio data* (I3DA 2023, Bologna; preprint dell'autore nel repository): sottoinsieme di messaggi di posizione parallelo all'ADM, solo per oggetti (p. 1); posizioni "speaker-agnostic" (p. 2); tab. I v0.4 con x, y, z da −1 a 1, `/xyz` e il flag `cartesian` (p. 3); Nuendo fra le implementazioni (p. 3); "dimensionless ADM cube" (p. 4); messaggi touch/release solo proposti (p. 4); UDP, pacchetti persi ignorati (p. 5). Il verso di x è nella specifica su GitHub, non nel paper. Per §2.6, §4.1, §4.4.
- [[baalman2008wfs]] (baalman_wfs) — Baalman 2008, *On Wave Field Synthesis and Electro-Acoustic Music* (dissertazione TU Berlin, DOI 10.14279/depositonce-1883; libro VDM 2010): la WFS localizza con chiarezza su un'area ampia, senza sweet spot (pp. iii, 11, 185); nei formati surround del cinema mettere suoni ai lati è "hard, if not impossible" (p. 9); la WFS non ha la dimensione verticale (pp. 12, 81); per Snoei la chiarezza può essere "a bit dull" (p. 71); approccio a oggetti con metadati indipendenti dalla riproduzione (pp. 13–14, 72); in *Pollock's Sprechwunsch* il moto dipende dai suoni e le pause fanno saltare la sorgente (p. 86). Per §4.8, §4.5, §4.1, §4.4.
- [[carpentier2019steering]] — Carpentier e Gerzso 2019, *Steering Behaviors for Spatial Sound Authoring* (ICMC 2019, New York; HAL hal-03127947; senza DOI, non in `tesi.bib`): simone, oggetto Max in Spat~, muove punti su un campo vettoriale 2D con operatori di cella, inerzia e passo da metronomo; tre famiglie di strumenti (editor di curve, algoritmici, simbolici, p. 1); regole locali senza "long-term planning" (p. 2); il campo viene da equazioni, disegno o dati esterni, mai dalla partitura (p. 3). Porta a Pachet e Delerue 1998 (`pachet1998midispace`). Per §4.1, §4.4, §2.6.

## Note dell'agente (10 dic 2026, sera)
- [[dienstfrey2016myth]] — Dienstfrey 2016, *The Myth of the Speakers: A Critical Reexamination of Dolby History* (*Film History* 28(1): 167–193): il Dolby Stereo a 70mm riprende formati e stili degli anni '40–'60 (p. 170); la musica nei surround viene da *Fantasia* (p. 178) e la regola resta il fronte, per l'"exit sign effect" (p. 185). Per §3.1, §3.5 (D1) e §7.3.
- [[wierzbicki2021rapt]] — Wierzbicki 2021, *Rapt/Wrapped Listening: The Aesthetics of “Surround Sound”* (*Sound Stage Screen* 1(2): 101–124): saggio storico ed estetico sul surround, da Fantasound al 5.1 in casa; lo stereo nel film è artificio (p. 118), il mix è "composto" (p. 119), la parola sta davanti (p. 109). Contesto per §3.1, §2.2 e §7.3.
- [[schrimshaw2015exit]] — Schrimshaw 2015, *Exit immersion* (*Sound Studies* 1(1)): l'immersione come "new orthodoxy" dell'arte sonora, con effetti omogeneizzanti; propone di separare immersivo e immanente. **Solo abstract** (testo non raggiungibile il 10 dic), resta `da-leggere`. Per §7.3, §6 e l'abstract di Copenaghen.

## Note dell'agente (11 dic 2026)
- [[mason2016requirements]] — Mason, Meier, Füg e Silzle 2016, *D4.1: Requirements for Representation, Archiving and Provision of Object-based Audio* (progetto ORPHEUS, Zenodo, DOI 10.5281/zenodo.845333; curatore principale Silzle): ADM in BW64 come base anche per l'archivio; "The transport of metadata therefore is crucial for representation, archiving and provision of object-based audio" (p. 11); audio e metadati nello stesso pacchetto di conservazione (p. 16), con controllo di versione; "The reproduction system itself should not be specified in the scene description" (p. 15). I metadati richiesti sono solo tecnici: nessuna voce per le intenzioni o le regole del compositore, nessuna opera nominata. Per §7.4 (la lacuna dal lato dell'audio a oggetti), §5.5, §2.6, §7.3.
- [[hartmann2017musical]] — Hartmann, Lartillot e Toiviainen 2017, *Musical Feature and Novelty Curve Characterizations as Predictors of Segmentation Accuracy* (SMC 2017, pp. 365–372; versione accettata, Jyväskylä): 18 musicisti segnano i confini su 6 brani; curve di novità di Foote su 5 descrittori; "no single novelty feature successfully predicted perceptual boundary density for all stimuli" (sez. 3.1); "listeners may tend to focus on musical dimensions that do not change often" (sez. 4.4). Nella nota, un adattamento ai metadati ADM (proposta dell'agente) e il rischio di circolarità. Per §7.1, §7.2, §3.3.
- [[velotti2023immersivity]] — Velotti 2023, *Immersivity as An-immersivity* (*AN-ICON* 2(1): 139–157): siamo sempre immersi, ma saperlo ci tiene anche fuori; l'an-immersività come "unstable threshold" (p. 140); "Used loosely, however, “immersive” risks being meaningless since its negation does not seem to change anything" (p. 142); in VR la cornice persiste, "I am wearing a headset" (p. 148). Per §7.3 (tema D), l'abstract di Copenaghen e, come cornice, §7.5.
- [[dewey2024practitioners]] — Dewey, Moore e Lee 2024, *Practitioners' Perspectives on Spatial Audio* (*JAES* 72(7/8)): focus group con 8 produttori e questionario a 140 professionisti; nei mix Atmos e binaurali restano le abitudini dello stereo; il centro del brano riceve meno trattamento binaurale. **Solo abstract** (PDF AES e Pure di Huddersfield: 403), resta `da-leggere`. Per §3.7, §7.3.
- [[danieli2021space]] — Danieli, Witek e Haworth 2021, *Space, sonic trajectories and the perception of cadence in electroacoustic music* (*JNMR*): una "cadenza" spaziale? Chi conosce la musica spaziale sente più complete le traiettorie i cui ultimi due impulsi stanno in direzioni opposte. **Solo abstract** (Pure di Birmingham dietro verifica anti-robot), resta `da-leggere`. Per §7.1, §5.5, §5.3.

## Note dell'agente (11 dic 2026, pomeriggio)
- [[ellberger2014ssmn]] (ellberger_ssmn_2014) — Ellberger, Toro Pérez, Schuett, Zoia e Cavaliero 2014, *Spatialization Symbolic Music Notation at ICST* (ICMC|SMC 2014, pp. 1120–1125; versione degli atti nel repository): tassonomia e simboli in MuseScoreSSMN, parametri via OSC a un motore Ambisonics; SSMN vuole "integrate spatialization in musical notation from the onset of the creation process" (p. 1120) contro una pratica che "marginalizes spatialization to an ornamental aspect" (p. 1120); il simbolo si trascina "to the appropriate note or rest in the score" (p. 1122); un caso per film, *Urwerk* (pp. 1123–1124). Niente ADM, niente regole che ricavano lo spazio dalla musica. Conferma il §4.1 (via per iscrizione), con due precisazioni nella nota. Per §4.1, §2.6, §7.4.
- [[ellberger2015ssmn]] (ellberger_ssmn_2015) — Ellberger et al. 2015, *A Paradigm for Scoring Spatialization Notation* (TENOR 2015; senza pagine stampate, si cita per pagina del PDF): versione ridotta del 2014, dichiarata dagli autori (p. 1); i compositori "have full control over spatialization characteristics" (p. 1); i dati vanno a un "audio renderer-engine" (p. 3); il tema dell'archivio ("perennity", p. 4). Per §4.1, §7.4.
- [[ratliff1974]] (ratliff_quadraphonic) — Ratliff 1974, *Properties of hearing related to quadraphonic reproduction* (BBC RD 1974/38, scansione letta per intero, pp. 1–19): quadrato con frontali a ±45°, camera anecoica, 7 soggetti. Con sorgenti reali circa 5° davanti (p. 18); con immagini fantasma "front and rear quadrants are well defined", ai lati "very diffuse or jumping" (p. 12); ai lati domina l'altoparlante frontale (circa 10 dB, p. 12). Per §4.5 il ±30° è un'estensione; per §4.8 regge "ambigue ai lati", non "ambigue dietro".
- [[hope2017animated]] (hope_animated) — Hope 2017, *Electronic Scores for Music: The Possibilities of Animated Notation* (*CMJ* 41(3)): la notazione animata "features movement as its foundation" (abstract). **Solo abstract** (nessuna copia aperta), resta da leggere. L'abstract non parla di spazio: la citazione del §4.1 va controllata sul testo.
- [[bresson2011representation]] — Bresson e Schumacher 2011, *Representation and Interchange of Sound Spatialization Data for Compositional Applications* (ICMC 2011; HAL hal-01169015; **senza DOI, non in `tesi.bib`**): scena come matrice in OpenMusic (OM-Spat), salvata in SDIF e inviata in OSC secondo SpatDIF; "two complementary constraints", simbolica e con "high-resolution control data" (p. 1); formato "denotativo", dati eseguiti "without further interpretation or processing" (p. 2): come l'ADM salva il risultato, non la regola. Per §7.4, §2.6.
- [[rada2026immersive]] — Rada, Mason e De Sena 2026, *Immersive Music Production in Commercial Contexts: A Qualitative Analysis of Dolby Atmos Workflows* (*JAES*; manoscritto accettato, Surrey Open Research, pagine del manoscritto): 30 intervistati (18 fonici, 1 solo compositore) e 3 osservazioni, solo musica discografica; tre fasi del lavoro e tassonomia letti/oggetti/LFE (pp. 10–11); "many productions begin by adapting the stereo master rather than treating space as a primary musical parameter" (p. 2); "The Dolby Atmos Renderer and Apple's Spatial Audio renderer apply different interpretations of these metadata" (p. 2); nessuna misura d'ascolto (p. 6). Per §3.7, §4.1, §7.3, §7.4.

## Note dell'agente (11 dic 2026, sera)
- [[tuite2025antiphonal]] — Tuite 2025, *Antiphonal to Ambisonics* (*Arts* 14(6): 135): quattro brani corali registrati a secco e rimessi in sei edifici, ripresi in Ambisonics con un microfono fermo ("stop-motion stem playback", p. 13); lo stesso materiale permette il confronto fra luoghi "without performance variability" (p. 16); il marmo "fundamentally recompose[s] harmonic structures" (p. 16); resta aperto se una risposta all'impulso basti (p. 17). Ascolti VR senza protocollo. Per §6.2 (precedente della proposta Klavierautomat) e §6.1.
- [[brandtsegg2018live]] — Brandtsegg, Saue e Lazzarini 2018, *Live Convolution with Time-Varying Filters* (*Applied Sciences* 8(1): 103): due metodi per cambiare la risposta all'impulso senza artefatti, opcode Csound `liveconv` e `tvconv`; l'IR presa dal vivo diventa "the acoustic environment in which the other musician can perform" (p. 3); la lunghezza dell'IR crea sezioni e forma (p. 23); in concerto la sala "is convolved with itself" e aumenta l'innesco (p. 24). Nessuna IR di sala negli esperimenti. Per §6.2 (tecnica) e §6.5.
- [[pinheiro2022acousmatic]] — Pinheiro 2022, *Acousmatic Foley: Son-en-Scène* (*IJFMA* 7(2): 125–148): Foley e musica concreta uniti dall'ascolto acusmatico; tre gradi del suono di scena (sound-prop, sound-actor, sound-motif, fig. 3, p. 143); "a sound “off-screen” is not necessarily an acousmatic sound" (p. 128, nota 1); il motivo sonoro "proposes to compose the soundtrack of the film with the sounds of the film" (p. 141). Nessuna dimensione spaziale. Per §6.4 (fuori campo) e §3.5 (D5).
