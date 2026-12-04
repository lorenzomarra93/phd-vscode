# Salute della tesi

Aggiornato ogni domenica dall'agente. La parte fra i commenti è automatica (`controlli.py`); sotto, il valutatore esterno.

<!-- CONTROLLI AUTOMATICI: INIZIO -->
## Controlli automatici (2026-12-04)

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

**Bibliografia** (`bibliografia/tesi.bib`): 215 voci; citata 78, da-leggere 119, letta 17, scartata 1.

**Citazioni nel testo senza voce in tesi.bib** (da controllare: il riconoscimento è approssimativo):

- cap. 2: Bresson 2015
- cap. 2: Skains 2002
- cap. 3: Cook 2021
- cap. 3: Idrovo 2019
- cap. 3: Mason 2026
- cap. 3: Moore 2024
- cap. 5: Bregman 2004
- cap. 5: Cheveigné 2007
- cap. 5: Chowning 1971
- cap. 5: Ghisi 2017
- cap. 5: McAdams 1989
- cap. 5: McAdams 2021
- cap. 5: Middlebrooks 2012
- cap. 5: Schubert 2006
- cap. 5: Schütz 2024
- cap. 5: Zacharakis 2014
- cap. 6: Fraisse 2022
- cap. 7: Brookes 2017
- cap. 7: Frieler 2026
- cap. 7: Lartillot 2017
- cap. 7: Moore 2024

**Segni di stile da rivedere** (KISS, niente anticipazioni, niente trattini lunghi):

- nessuno

<!-- CONTROLLI AUTOMATICI: FINE -->

## Valutatore esterno

*Lettura del 4 dicembre 2026, §4.4 e §4.5 del capitolo 4 (le tre regole in serie e la calibrazione). Lettura dell'agente nel ruolo di valutatore esterno di dottorato in composizione e ricerca artistica. Fino al 31 dicembre la lettura è quotidiana e ruota sui paragrafi del capitolo 4, l'unico con testo (1 dic: tutto il capitolo; 3 dic: §4.2–4.3).*

**Obiezioni precedenti risolte.** Nessuna: il testo del capitolo 4 non è cambiato dal 1 dicembre. Le obiezioni del 1 e del 3 dicembre restano aperte; non le ripeto (in particolare non torno sulle costanti come scelte di L1 né sull'assenza di ascolto).

**Le obiezioni più serie**

1. **La calibrazione si giustifica con la percezione e poi dice di non adattarsi alla percezione (§4.5).** Il paragrafo apre con Mills 1958, Ratliff 1974 e Blauert 1997: l'udito distingue meglio davanti, le immagini fantasma sono stabili fra i frontali. Sono ragioni percettive. Il paragrafo chiude: "Non adatta le regole alla percezione; le adatta all'impianto e al tipo di sala." Un valutatore leggerà una contraddizione. Se la ragione è l'impianto (il ±30° di ITU-R BS.2051), va detto senza le fonti percettive; se la ragione è percettiva, la frase finale va cambiata. Kendall 2010 (p. 233) dà un appoggio chiaro alla seconda via: "Phantom images are extremely fragile on the sides."
2. **"Davanti" vuol dire due cose diverse (§4.4, §4.5, §4.6).** In R1, con $t = 0$, "tutte le voci stanno davanti" perché stanno nel semicerchio $y \ge 0$, cioè fino a ±90°: il Do sta esattamente a destra. Nel §4.5 "davanti" è il palcoscenico frontale di ±30°. Così una triade di Do maggiore è "davanti" nel §4.4 e ha una voce di lato, nella zona più instabile, per il §4.5. Il dato "dal 19 % al 38 % entro 30°" del §4.6 mostra che la maggior parte delle posizioni "davanti" non è frontale. Serve una sola definizione, o due parole diverse.
3. **"Ogni regola cambia una sola proprietà" non è vero nelle formule (§4.4).** Il registro entra due volte: nel secondo termine di $z_i$ in R1 ($\lambda(p_i - \bar p)/12$) e in R3 ($\Delta z$). R2 scala $(x, y, z)$, quindi cambia anche l'altezza prodotta da R1. E poiché R2 scala prima che R3 sposti, l'ordine conta: le regole in serie non commutano. Niente di grave, ma il testo promette una separazione pulita (forma, grandezza, altezza) che le formule non danno. Basta dirlo, o mostrare che cosa cambia invertendo R2 e R3.
4. **L'altezza degli accordi tesi non ha un motivo musicale (§4.4).** Il termine $t\,\sin(2\theta_i + \phi k_i)$ fa salire o scendere le voci secondo il doppio dell'angolo e un indice di strumento. Perché il seno del doppio dell'angolo? Perché la fase dipende dall'ordine in partitura? Il testo dice cosa fa, non perché. In più il renderer taglia $z$ sotto zero (§4.6: 24 posizioni su 48 sollevate), quindi metà di questa dispersione sparisce prima di arrivare all'orecchio. E l'udito lega già altezza percepita e spettro: "bright events appear more elevated than dark ones" (Kendall 2010, p. 231). R3 lavora a favore di questo effetto o lo raddoppia? Cross 2023 (p. 232) sostiene il contrario, che la frequenza non dice nulla della posizione: il capitolo può scegliere, ma deve sapere che la questione esiste.
5. **Le code viaggiano fra un accordo e l'altro, ma restano ferme nelle pause (§4.4).** Per le pause il testo motiva la memoria della posizione: lasciare la coda dove la nota ha suonato "invece di spostarla mentre si spegne". Ma fra due accordi gli oggetti si muovono nei 250 ms prima dell'attacco successivo, cioè proprio mentre la coda dell'accordo precedente si spegne. Lo stesso argomento vale nei due casi e porta a due scelte opposte. Va motivata la differenza, oppure va detto che nel quartetto omoritmico il problema non si sente perché gli attacchi coincidono (Kendall 2010, p. 237: è l'attacco che fissa il luogo, "first impressions tend to persist").
6. **L'eccezione su $k$ è scritta per salvare il risultato (§4.5).** "Il motore abbassa $k$ solo se una voce del picco di tensione uscisse dal retro, perché R1 riserva il retro alla tensione." È una regola che protegge un'altra regola, decisa dopo aver visto l'uscita. Si può difendere (è L1, e la calibrazione è "un'altra regola"), ma il lettore deve sapere se nel caso di studio l'eccezione è scattata, con quale $k$, e se è stata aggiunta prima o dopo aver visto le dodici battute.

**Che cosa regge.** Le formule sono complete e rifattibili: un lettore con la tabella 4.2 ricostruisce ogni posizione. Il racconto delle calibrazioni fallite, con i numeri (la correlazione dinamica-distanza da 0,95 a 0,21, la rotazione di 42°), è il passo più forte dei due paragrafi: mostra che la calibrazione è una scelta fra rapporti e dichiara che cosa sacrifica. La distinzione fra regole locali e vincoli globali è chiara e prepara bene il capitolo 7. Le scelte pratiche (posizione ripetuta per Nuendo, taglio di $z$ per Atmos) sono dette senza nasconderle.

**Una domanda per la discussione.** La calibrazione si chiama "un'altra regola che appartiene al compositore": se il brano andasse in una sala con il pubblico intorno, senza un davanti, quale parte del capitolo resterebbe vera, e quale regola scriverebbe al posto dell'attrazione verso il fronte?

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

**Non verificabili stasera:** Blauert 1997 (§4.5, §4.8; il PDF nel repository è una scansione di oltre 600 pagine senza testo, la nota `blauert_spatialhearing.md` è vuota), Hillier 1997 e Fux 1971 (scansioni senza testo), Mills 1958, Gerzon e Barton 1992, Kronlachner 2014, Hope 2017, Merlier 2018, Baalman 2010, Zotter e Frank 2019, Maconie 2005, Grisey 2000, Murail 2005, Cuthbert e Ariza 2010 (nessun PDF nel repository). Da controllare nelle prossime sere, a partire da quelli con versione aperta (Cuthbert e Ariza su ISMIR, Zotter e Frank su Springer Open, Kronlachner sul sito IEM).
