# Salute della tesi

Aggiornato ogni domenica dall'agente. La parte fra i commenti è automatica (`controlli.py`); sotto, il valutatore esterno.

<!-- CONTROLLI AUTOMATICI: INIZIO -->
## Controlli automatici (2026-12-05)

| Cap. | Parole di testo | Obiettivo | % |
|---|---|---|---|
| 1 | 0 | 5000 | 0 % |
| 2 | 0 | 8000 | 0 % |
| 3 | 0 | 8000 | 0 % |
| 4 | 4830 | 8000 | 60 % |
| 5 | 0 | 10000 | 0 % |
| 6 | 0 | 8000 | 0 % |
| 7 | 0 | 7000 | 0 % |
| 8 | 0 | 3000 | 0 % |
| tot. | 4830 | 57000 | 8 % |

**Bibliografia** (`bibliografia/tesi.bib`): 269 voci; citata 78, da-leggere 162, letta 27, scartata 2.

**Citazioni nel testo senza voce in tesi.bib** (da controllare: il riconoscimento è approssimativo):

- cap. 2: Bresson 2015
- cap. 2: Goodchild 2022
- cap. 2: Skains 2002
- cap. 3: Cook 2021
- cap. 3: Greene 2016
- cap. 3: Mason 2026
- cap. 3: Moore 2024
- cap. 5: Barrett 2016
- cap. 5: Bernard 1987
- cap. 5: Bregman 2004
- cap. 5: Burtner 2002
- cap. 5: Cheveigné 2007
- cap. 5: Chowning 1971
- cap. 5: Eno 1976
- cap. 5: Goodchild 2022
- cap. 5: Hagan 2017
- cap. 5: James 2015
- cap. 5: Lavandier 2014
- cap. 5: McAdams 2021
- cap. 5: Mesík 2025
- cap. 5: Nyström 2017
- cap. 5: Pastiadis 2014
- cap. 5: Romero 2025
- cap. 5: Schubert 2006
- cap. 5: Schütz 2024
- cap. 5: Swain 1991
- cap. 5: Truax 1998
- cap. 5: Valkenburg 2001
- cap. 6: Fraisse 2022
- cap. 6: Lavandier 2014
- cap. 6: Waterschoot 2025
- cap. 7: Brookes 2017
- cap. 7: Frieler 2026
- cap. 7: Goodchild 2022
- cap. 7: Lartillot 2017
- cap. 7: Moore 2024
- cap. 7: Sandler 2017
- cap. 7: Touizrar 2026
- cap. 7: Witek 2021

**Segni di stile da rivedere** (KISS, niente anticipazioni, niente trattini lunghi):

- nessuno

<!-- CONTROLLI AUTOMATICI: FINE -->

## Valutatore esterno

*Lettura del 5 dicembre 2026, §4.6 e §4.7 del capitolo 4 (il banco di prova e il passaggio dalla posizione al rapporto). Lettura dell'agente nel ruolo di valutatore esterno di dottorato in composizione e ricerca artistica. Fino al 31 dicembre la lettura è quotidiana e ruota sui paragrafi del capitolo 4, l'unico con testo (1 dic: tutto il capitolo; 3 dic: §4.2–4.3; 4 dic: §4.4–4.5). Domani: §4.8–4.9.*

**Obiezioni precedenti risolte.** Nessuna: il testo del capitolo 4 non è cambiato dal 1 dicembre (le modifiche di Lorenzo del 4 dic riguardano il cap. 6 e le decisioni aperte). Restano aperte le 18 obiezioni del 1, 3 e 4 dicembre. Non le ripeto: in particolare non torno sul "davanti" con due significati, sul taglio di $z$ come perdita della dispersione di R1, sulla motivazione di calendario per tenere R1, sull'assenza di ascolto e sulla partitura scritta per le regole.

**Le obiezioni più serie**

1. **La stessa proprietà è un pregio nel §4.6 e un prezzo nel §4.7.** Nel §4.6: "anche una nota tenuta può viaggiare: il La che il violino II tiene nelle battute 1–3 scivola dal lato sinistro a dietro l'ascoltatore", presentato come effetto della regola. Nel §4.7, fra i costi della R1 relazionale: "Una nota ferma si muove se cambia l'accordo attorno." Il valutatore chiederà quale dei due giudizi è quello del compositore. Se una nota tenuta che viaggia è un guadagno, la R1 relazionale non paga quel prezzo; se è un difetto, il §4.6 non può presentarlo come risultato. Serve un criterio musicale (per esempio: una nota tenuta può muoversi solo quando la sua funzione cambia) da applicare alle due regole allo stesso modo.
2. **"Il registro sposta la figura senza deformarla" è smentito tre capoversi dopo (§4.6).** Il capoverso sul renderer dice che 24 posizioni su 48, tutte le voci delle battute 1–4, vengono sollevate sul piano orizzontale, e che "i tre Re della battuta 1 diventano un solo punto". La battuta 1 è proprio l'esempio scelto per dire che il registro conserva la figura ("la quinta vuota della battuta 1 torna alla battuta 12 tre ottave sopra e sale di 1,20"). Quel 1,20 è calcolato sulla geometria prima del taglio; nella scena che arriva al renderer la battuta 1 sta a $z = 0$ e appiattita. I risultati vanno detti per la scena resa, oppure vanno chiamati esplicitamente "risultati della geometria" (le didascalie delle figure dicono "prima della calibrazione", ma non "prima del taglio").
3. **La classifica degli effetti non ha una misura comune (§4.6).** "La tensione ha l'effetto più forte", "la dinamica lascia la traccia più debole": ma la tensione cambia angoli, la dinamica un raggio limitato per costruzione al 15 %, il registro un'altezza. Tre grandezze diverse, e le escursioni le fissano le costanti di L1 (κ, $k$, λ). "Più debole" per R2 è quindi una scelta di progetto, non un risultato. Una misura comune basterebbe: lo spostamento medio di ogni voce, in unità della scena, attribuibile a ciascuna regola (rilanciando la pipeline con una regola alla volta spenta), o la quota della varianza delle posizioni spiegata da ciascun descrittore.
4. **La formula della R1 relazionale fa passare le voci dall'altro lato (§4.7).** $\psi_i = \lvert a_i\rvert + \pi \sin^2(\pi d_i/2)$ supera π appena $\sin^2(\pi d_i/2) > 1 - \lvert a_i\rvert/\pi$. Per il violino I e il violoncello ($\lvert a_i\rvert$ = 30°) basta $d_i \gtrsim 0{,}93$; per le voci interne (10°) $d_i \gtrsim 0{,}96$. In un cluster cromatico a quattro voci distinte una voce interna arriva a $d_i = (1 + 1 + 0{,}85)/3 = 0{,}95$ (Do♯ fra Do e Re, con un Sol), quindi $\psi \approx 209°$ per una voce esterna con quella tensione: dietro e oltre, sul lato opposto. "Cambi di lato: 0" nella tabella 4.3 vale perché l'estratto è "quasi sempre consonante", come il testo ammette. Serve un limite ($\psi_i \le \pi$, oppure una scala $(\pi - \lvert a_i\rvert)\sin^2(\cdot)$), detto nel testo.
5. **La tabella 4.3 confronta le regole sul materiale sbagliato (§4.7).** Il confronto usa "un estratto di quartetto usato nelle prime prove (tredici accordi)", non i dodici accordi del §4.6. Poi il testo conclude: "per giudicare la regola serve un caso di studio che attraversi la tensione". Ma il capitolo ne ha uno, scritto apposta "con un ampio arco di [...] tensione", con il cluster della battuta 10. Il lettore si chiederà perché la R1 relazionale non è stata provata lì. Inoltre due righe su otto della tabella (distanza media delle coppie a semitono e delle consonanze) misurano proprio il difetto per cui la nuova regola è stata costruita: lo dice il testo per l'invarianza, va detto anche per queste.

**Che cosa regge.** Il §4.7 è il passo più convincente del capitolo per un valutatore di ricerca artistica: il compositore riascolta, misura, trova un difetto nella regola già pubblicata e lo racconta con i numeri (22° contro 87°, da 0 a 17 voci dietro nelle trasposizioni). La tabella 4.3 dichiara il prezzo della proposta invece di nasconderlo (Sol minore e Re minore con la stessa forma, l'urto che spinge entrambe le voci), e distingue ciò che viene dalla costruzione da ciò che sarebbe una scoperta. Il flusso di lavoro del §4.6 è rifattibile e deterministico ("rilanciare la pipeline sulla stessa partitura dà la stessa linea del tempo"), e il dettaglio sul MIDI Time Code mostra un lavoro vero sulla catena di produzione. Il passaggio finale al capitolo 5 (dalle posizioni ai rapporti) è motivato dal difetto, non annunciato.

**Una domanda per la discussione.** Se applicasse la R1 relazionale ai dodici accordi del §4.6, il cluster della battuta 10 resterebbe la figura più aperta del brano, distinta da tutti gli altri accordi tesi, o diventerebbe una delle nove forme che la regola sa produrre? E in quel caso, che cosa perderebbe il brano?

## Verifica delle citazioni

*Lista cumulativa, aggiornata dal giro della sera (dal 4 dicembre 2026). Ogni sera 8–10 citazioni autore-anno dei capitoli con testo (oggi solo il 4), controllate sul testo: PDF nel repository o nota di lettura. Esiti: `confermata`, `da precisare`, `non trovata nel testo`. Le pagine sono quelle stampate, quando ci sono.*

| Data | Citazione | § | Che cosa le fa dire il capitolo | Esito | Pagina o motivo |
|---|---|---|---|---|---|
| 2026-12-04 | Dobos 2024 | 4.1 | Lo spazio entra nel mix, spesso senza un'idea musicale dello spazio | confermata | p. 1 (abstract): "spatial decisions typically made during the mixing process, often in absence of a spatial-musical concept". PDF: `06_bibliography/06.1_musicological_sources/Spatial Composition - Julius Dobos.pdf`. È un preprint (nov 2024, rev. set 2025): in bibliografia va detto. |
| 2026-12-04 | Ellberger et al. 2014 | 4.1 | SSMN: libreria di simboli per traiettorie, posizioni e caratteri della sala, inviati via OSC a un renderer | confermata | pp. 1120–1122 (atti ICMC/SMC 2014): simboli nella partitura con "instant audio rendering" (p. 1120), Rendering Engine via OSC (p. 1120), "room descriptors and descriptors of sound sources" (p. 1121), versioni per "room, trajectories, position" (p. 1122). Da notare: SSMN vuole integrare lo spazio "from the onset of the creation process" (p. 1120); "iscrizione" regge, ma non è un'aggiunta tardiva. |
| 2026-12-04 | Ellberger et al. 2015 | 4.1 | Come sopra | confermata | p. 1 (TENOR 2015, versione breve del 2014): OSC e Rendering Engine permettono di ascoltare la partitura in vari formati surround; i compositori "have full control over spatialization characteristics". Conferma anche "il compositore colloca o parametrizza a mano". |
| 2026-12-04 | Catena e Frisk 2024 | 4.1 | Premessa *speaker agnostic*: le posizioni si scrivono come metadati ADM, indipendenti dall'impianto, e la decodifica resta al renderer | da precisare | Il testo realizza l'agnosticismo con Ambisonics, cioè con il B-format senza decoder (pp. 5–6), non con metadati ADM; l'MPEG-H e l'audio a oggetti compaiono solo come uso precedente della parola "agnostic" (p. 2). In più Catena e Frisk criticano proprio le coordinate geometriche: anche Atmos obbliga a "specify geometrical coordinates" (p. 4). La premessa condivisa è l'indipendenza dall'impianto; l'ADM è un passo della tesi, non loro. La frase successiva del §4.1 (rapporti, non posizioni) risponde già alla loro critica: si può dirlo. |
| 2026-12-04 | Zbyszyński et al. 2023 | 4.4 | Posizione inviata come `/adm/obj/n/xyz` nello spazio di nomi cartesiano di ADM-OSC | confermata | Tabella dei messaggi (p. 3 del preprint): `/adm/obj/k/xyz`, coordinate normalizzate da −1 a 1, flag `/adm/config/obj/k/cartesian`. Due precisazioni: il testo non definisce in parole il verso di $x$ e $y$ (dice solo l'azimut, "−90.0 degrees is on the right, 0.0 is in front"); e ADM-OSC prevede messaggi espliciti *touch* e *release* (sez. "Touch messages"), che potrebbero sostituire la ripetizione della posizione dieci volte al secondo per Nuendo descritta nel §4.4. PDF: `08_paper_i3da_2026/bibliography PAPER I3DA/ADM_OSC_I3DA_Final.pdf`. |
| 2026-12-04 | Forte 1973 | 4.3 | Classe di altezza (modulo 12, 0 = Do) e classe d'intervallo, con gli intervalli rivolti nella stessa categoria | confermata | p. 2: per equivalenza d'ottava ed enarmonica ogni nota appartiene a una di 12 classi, scritte 0, 1, …, 11; p. 14: "The 12 intervals reduce to 6 interval classes", con gli intervalli inversi (mod 12) equivalenti, più la classe 0. Corrisponde alla tabella 4.1 (sei classi, unisono e ottava a zero). |
| 2026-12-04 | Xenakis 1992 | 4.1 | Xenakis ha riscritto la composizione come operazione matematica | confermata | pp. 4–5: le "fundamental operational laws of logic", formalizzate dal pensiero matematico come algebra generale, valgono anche per la composizione; il capitolo I racconta "my introduction of mathematics in music". La formula del §4.1 è una parafrasi forte ma fedele. Scansione OCR: le pagine vanno ricontrollate sul libro. |
| 2026-12-04 | Ratliff 1974 | 4.5 | Le immagini fantasma sono più stabili fra i due altoparlanti frontali | confermata, con una precisazione | p. 18: localizzazione accurata a circa 5° nel semicerchio frontale, incertezza maggiore dietro; la capacità di formare un'immagine "at the sides of the head was found to be questionable", con forte "front-source dominance". Ma l'impianto è un quadrato a quattro altoparlanti (frontali a ±45°), non il ±30° di ITU-R BS.2051: nel §4.5 va detto, o la fonte copre solo il principio. Rapporto BBC RD 1974/38, scansione letta sulle immagini. |
| 2026-12-04 | Ratliff 1974 | 4.8 | Su un impianto 7.1.4 le immagini sono stabili fra i frontali e ambigue ai lati e dietro | da precisare | Stessa p. 18: il risultato vale per il quadrifonico, in condizioni non riverberanti; per il 7.1.4 è un'estensione. Kendall 2010 (p. 233, "Phantom images are extremely fragile on the sides") è una fonte più vicina e già letta. |
| 2026-12-05 | Cuthbert e Ariza 2010 | 4.3 | Il motore legge la partitura con music21 | confermata | p. 637 (abstract): "an object-oriented toolkit for analyzing, searching, and transforming music in symbolic (score-based) forms"; p. 638: gli accordi calcolano da sé "their Forte prime forms" e gli *Stream* servono a "find simultaneous events, follow a voice". La funzione `chordify`, che il §4.3 usa, non compare nell'articolo: per quella serve la documentazione di music21. Nota `literature_notes/cuthbert2010.md`. |
| 2026-12-05 | Kronlachner 2014 | 4.5 | Il *warping* angolare estende agli ordini alti la *forward dominance* | da precisare | p. 35: il *warping* per gli ordini alti è di Zotter e Pomberger 2011; Kronlachner lo deriva "only for the elevation angle" e lo applica alle altre direzioni con una rotazione prima e dopo. Proposta: citare Zotter e Pomberger 2011 (non in `tesi.bib`, `cerca` non lo trova) o dire "lo rende disponibile negli strumenti dell'IEM (Kronlachner 2014)". p. 34 appoggia anche lo scopo "compensare impianti con copertura ridotta della sfera". Nota `literature_notes/kronlachner2014.md`. |
| 2026-12-05 | Gerzon e Barton 1992 | 4.5 | La *forward dominance* di Gerzon regola l'equilibrio fra davanti e dietro | confermata, su fonte secondaria | Kronlachner 2014, p. 35 (formula 3.27): la dominanza è una "azimuthal warping operation [...] for first-order Ambisonics in order to adjust the frontal-back balance", con il parametro λ, da Gerzon e Barton 1992. Il paper AES 3345 non è nel repository e non è aperto: prima della consegna va letto. |
| 2026-12-05 | Xenakis 1966 | 4.1 | Xenakis allegava istruzioni di esecuzione a *Terretektorh* (spazio per iscrizione) | confermata, su fonte secondaria | Santana, *Terretektorh: l'espace et le timbre, le timbre de l'espace*, p. 141: "Avec l'étude de la partition, on constate que Xenakis précise dans cette œuvre, et pour la toute première fois, la disposition de l'orchestre et du public dans le lieu du concert", con la pianta orchestrale (fig. 1). La partitura (Salabert) non è nel repository. In `tesi.bib` la voce `xenakis_terretektorh` è una partitura messa come `inproceedings`: va corretta in `@misc` o `@book`. PDF: `06.1_musicological_sources/terretektorh paris.pdf` (rivista e anno del saggio ancora da trovare). |
| 2026-12-05 | Zotter e Frank 2019 | 4.8 | Impianti con più altoparlanti (cupole ambisoniche) rendono la direzione molto meglio del 7.1.4 | confermata, con una precisazione | Cap. 4, §4.6 (accesso aperto, Springer): p. 62, gli esperimenti sull'IEM CUBE "indicate a more stable localization with high orders"; p. 63, gli esperimenti di Stitt "imply that localization with higher orders is more stable", anche fuori dal centro. Il libro confronta ordini e numero di altoparlanti, non le cupole con il 7.1.4: la frase regge come principio, il confronto diretto è un'inferenza del capitolo. DOI del libro 10.1007/978-3-030-17207-7. |
| 2026-12-05 | Baalman 2010 | 4.8 | La Wave Field Synthesis rende la direzione molto meglio del 7.1.4 | confermata, da precisare l'edizione | Abstract della tesi di dottorato (TU Berlin, DepositOnce, DOI 10.14279/depositonce-1883): la WFS "eine klare Lokalisation von virtuellen Klangquellen für einen großen Hörraum kreiert". Solo abstract, testo non letto. La versione aperta è la dissertazione del **2008** (DataCite); `tesi.bib` cita il libro VDM con anno 2010: conviene citare la dissertazione 2008, che ha DOI e testo aperto. |
| 2026-12-05 | Hope 2017 | 4.1 | Le partiture animate come tappa della scrittura dello spazio in partitura | da precisare | Abstract (Crossref, CMJ 41(3): 21–35, DOI 10.1162/COMJ_a_00427): la notazione animata "features movement as its foundation" e porta vantaggi "for scoring music featuring electronics and aleatoric elements". Lo spazio della sala non è nominato: il movimento è quello della partitura, non del suono. Il testo è chiuso; senza leggerlo, la citazione regge per "partiture elettroniche", non per "scrivere lo spazio". |
| 2026-12-05 | Mills 1958 | 4.5 | L'udito distingue meglio le direzioni davanti a sé | da precisare | Abstract (JASA 30(4): 237–246, DOI 10.1121/1.1909553): il minimo angolo udibile è misurato "as a function of the frequency of the tone and the direction of the source", su tre soggetti in camera anecoica. Il risultato "più fine davanti" non è nell'abstract e il testo non è aperto. È un risultato noto, ma la pagina va presa dal testo prima della consegna. |

**Ancora da verificare (aggiornato il 5 dic sera):** Blauert 1997 (§4.5, §4.8; scansione di oltre 600 pagine senza testo, nota vuota), Hillier 1997 e Fux 1971 (scansioni senza testo), Maconie 2005 (libro, non aperto), Merlier 2018 (PDF degli atti TENOR non trovato, né con gli strumenti né con la ricerca web), Grisey 2000 e Murail 2005 (testi chiusi; metadati di `tesi.bib` confermati da Crossref: CMR 19(3): 1–3, DOI 10.1080/07494460000640311, e CMR 24(2–3): 121–135, DOI 10.1080/07494460500154780; Grisey 2000 ha come secondo autore il traduttore, Fineberg). Restano da leggere sul testo anche Gerzon e Barton 1992 e Mills 1958, controllati stasera solo in modo indiretto. Marra 2026 è il paper di Lorenzo: non lo controllo.
