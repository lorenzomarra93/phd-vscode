---
title: "Spatial Structures Programming for Music"
authors: "Bresson, J."
year: 2012
venue: "Spatial Computing Workshop (SCW), 2012, Valencia, Spagna (secondo la copertina HAL del PDF). Senza DOI: né la copertina HAL né il testo ne riportano. HAL Id hal-01161314, depositato l'8 giu 2015."
citekey: bresson2012spatial   # provvisoria: la voce non è in tesi.bib (controllo con accademico.py "c'e": NO)
strand: [compositivo, standard]
tags: [spatialization-tools, rules-as-composition, renderer-agnostic]
status: letta
pdf: "https://hal.science/hal-01161314 (PDF: https://hal.science/hal-01161314v1/file/index.pdf, licenza 'HAL Authorization'). PDF di 7 pp.: p. 1 è la copertina HAL, l'articolo occupa le pp. 2–7 senza numeri stampati. Qui 'p. N' = pagina N dell'articolo = pagina N+1 del PDF. Letto per intero il 29 dic 2026, testo estratto con pdftotext."
related: ["[[bresson2011representation]]", "[[schumacher2010spatial]]", "[[baalman2010spatial]]", "[[peters2011current]]", "[[otondo2008]]", "[[merlier2018]]", "[[carpentier2015spat]]", "[[MOC_filone_compositivo]]", "[[MOC_standard_tecnici]]"]
---

# Bresson 2012, programmare strutture spaziali in OpenMusic

*Nota dell'agente (29 dic 2026, modulo B, per il cap. 4). Testo letto per intero.*

*Sulle pagine: l'articolo non ha numeri stampati. Conto le pagine dell'articolo da 1 a 6 (PDF pp. 2–7). Le citazioni sono copiate dal testo estratto e verificate pagina per pagina.*

*Sui tag: `rules-as-composition` perché i parametri spaziali escono da programmi funzionali scritti dal compositore; `renderer-agnostic` perché la scena è descritta per posizioni e traiettorie, ma Bresson stesso dice che l'indipendenza dall'impianto vale "in principle (but rarely in fact)" (p. 2).*

## In una frase
Rassegna breve (un workshop, non una rivista) degli strumenti costruiti all'Ircam per comporre lo spazio dentro OpenMusic: la scena spaziale come matrice nei programmi visivi, le traiettorie con il tempo "pigro", l'esportazione in SDIF e il rendering con lo Spat, lo streaming in SpatDIF verso Max, e la sintesi spaziale (OMChroma e OMPrisma).

## Tesi / risultato centrale
Bresson non si occupa della resa ma del controllo: "Our interest here, however, is not exactly in spatial audio but in its control and integration in compositional frameworks." (p. 1). Il punto di forza dei suoi strumenti è che i parametri spaziali si legano agli altri parametri della composizione (p. 2). Distingue due modi di pensare lo spazio: per altoparlanti, legato alla sala, o per posizioni percepite, in principio indipendente dalla sala; i lavori in OM seguono il secondo (p. 2). Una scena è una matrice sorgenti × parametri generata da un programma funzionale (p. 2); le traiettorie sono punti in 3D con etichette di tempo facoltative, da ricalcolare con regole (velocità costante, intervalli costanti) e da ricampionare al momento del rendering (p. 2). L'idea più lontana è la sintesi spaziale: dare una traiettoria a ogni componente della sintesi, per esempio a ogni parziale (p. 4). Conclude che serve legare meglio il calcolo fuori tempo reale ai sistemi di rendering in tempo reale (p. 5). Nessuna prova d'ascolto, nessun brano analizzato: è la descrizione di un ambiente.

## Cosa citare (e dove nella mia tesi)
- "Our interest here, however, is not exactly in spatial audio but in its control and integration in compositional frameworks." (p. 1) → §4.1: la distinzione fra resa e controllo compositivo che regge anche la pipeline del cap. 4.
- Lo spazio come "the inclusion of space as a musical parameter in a compositional context" (p. 1, dentro la definizione di spazializzazione, che Bresson riprende da Baalman) → §2.1, come esempio della posizione "spazio come parametro".
- I parametri spaziali (soprattutto posizione e movimento) "can be precisely controlled and set in accordance and relation to the other parameters of a compositional process" (p. 2) → §4.1 e §4.3: il precedente più diretto dell'idea di ricavare la posizione da altri caratteri del brano. Bresson però lo dice come possibilità dell'ambiente, non come regola precisa; la tesi propone regole esplicite (tensione → posizione).
- Le due vie: nella prima "the composer “thinks” in terms of these speakers and devises how sound sources are allocated, and possibly move among them" (p. 2); la seconda "rather focuses on perception, that is, on positions where sound sources shall be located" (p. 2). E subito: "In principle (but rarely in fact) this approach in the compositional domain can be independent of the room and set-up." (p. 2) → §4.1, §7.3 (tema D): la stessa premessa di indipendenza dall'impianto, con la stessa riserva. Utile accanto a [[merlier2018]], che la dichiara e poi scrive per altoparlanti.
- Nota 4: "This “stratified” vision [29] is not always completely realistic in fact, since elements of the rendering techniques often need to be specified and incorporated at the control level." (p. 2) → §4.8 e §7.3: anche chi separa controllo e rendering ammette che la separazione perde. Appoggio per dire che la calibrazione del §4.5 guarda l'impianto.
- Le scene sono matrici, e "These matrices are included and instantiated in functional programs" (p. 2) → §4.3: la tabella dei descrittori per voce e per accordo è una matrice dello stesso tipo, sorgenti × parametri.
- Sul tempo reale: "In the latter case a lower degree of abstraction and complexity is affordable for the description, control and rendering of spatial sounds." (p. 3) → §4.2 (L3, l'esecuzione deterministica fuori tempo reale) e §7.3.
- Sintesi spaziale: "the concept of spatial sound synthesis consists in addressing spatial issues at the very same level as the sound synthesis itself." (p. 4); per esempio "one could imagine to assign a specific trajectory to every single “partial” of the sound" (p. 4); così "Unique and innovative sound textures can therefore be designed establishing strong relations between the sound synthesis parameters and corresponding spatial morphologies." (p. 5) → cap. 5 (§5.1, §5.3) e §2.3: un legame fra timbro e spazio costruito dentro la sintesi, non letto dal suono come fa la regola del cap. 5.
- Conclusione: "the spatialization processes can now be thought and carried out inside or in a close relation to the compositional processes" (p. 5) → §4.1 e §7.5 (progettare le regole è comporre).

## Metodo riusabile
Due idee tecniche. Prima: la traiettoria come pochi punti di controllo, con il tempo calcolato da una regola (velocità costante o intervalli costanti) e ricampionata solo al rendering (p. 2). È un modo pulito di scrivere le uscite di R1–R3 prima di convertirle in automazioni ADM. Seconda: la scena come matrice sorgenti × parametri (p. 2), esportata in un formato a flussi temporizzati (SDIF) che separa sorgenti e stanze (note 7–8, p. 3). Utile come modello per il registro delle decisioni (§2.5) e per il §7.4.

## Come si collega al mio lavoro
È il quadro "di casa Ircam" in cui il cap. 4 si colloca. Condivide con la tesi tre premesse: lo spazio nasce nella composizione e non nel mix; le posizioni si scrivono in modo astratto e il renderer le porta sull'impianto; i parametri spaziali possono dipendere da altri parametri. La differenza è nel punto di partenza: in OpenMusic il compositore programma lo spazio, nella tesi le regole leggono una partitura già scritta (MusicXML) e ne ricavano lo spazio. In più Bresson non parla di ADM, di oggetti né di musica applicata: l'esito è un file multicanale o un flusso OSC. Per i dettagli su SDIF e matrici vedi [[bresson2011representation]]; per la sintesi spaziale [[schumacher2010spatial]]; per i formati [[peters2011current]].

## Gap / limiti (spazio che lascio io)
- Nessuna valutazione: non ci sono ascolti, misure o casi analizzati, solo la descrizione degli strumenti e due figure.
- Le relazioni fra spazio e altri parametri sono possibili, ma il testo non ne propone nessuna precisa: chi le progetta e con quale criterio resta fuori. È lo spazio del §4.3–4.4.
- L'indipendenza dall'impianto è ammessa come rara in pratica (p. 2, nota 4), ma non è discussa: nessuna parola sulla percezione nelle sale diverse.
- Il cinema, l'immagine e i formati a oggetti per la distribuzione non compaiono.
- Testo breve, con qualche refuso ("an long-lasting concern", p. 1; "can be can be", p. 3): una sede minore, da citare accanto ai testi su rivista ([[schumacher2010spatial]], Organised Sound 2010).

## Bibliografia utile da inseguire
- Nouno, "Some Considerations on Brian Ferneyhough's Musical Language through His Use of CAC. Part II – Spatialization as a Musical Parameter", in *The OM Composers Book 2* (2008), rif. [25]: *Stellæ for failed times* come primo lavoro in OM dove lo spazio segue il processo compositivo (p. 2).
- Nouno e Agon 2002, "Contrôle de la spatialisation comme paramètre musical", JIM (rif. [26], OMSpat).
- Delerue e Agon 1999, "OpenMusic + MusicSpace = OpenSpace", JIM (rif. [17]): spazializzazione per vincoli.
- Stefani e Lauke 2010, "Music, Space and Theatre", *Organised Sound* 15(3) (rif. [40]): il pensiero per altoparlanti.
- Peters et al. 2009, "A Stratified Approach for Sound Spatialization", SMC (rif. [29]).
- Cohn e Renz 2007, "Qualitative Spatial Reasoning" (rif. [13]): proposta per il futuro (p. 5), forse utile per il §4.7 (dalla posizione al rapporto).

## Note dell'agente (29 dic 2026)
Letto per intero (6 pp. di articolo), testo estratto con pdftotext. Tutte le citazioni sono state controllate con una ricerca esatta sul testo estratto pagina per pagina (14 su 14 trovate). La voce non è in `tesi.bib`: se si aggiunge, `@inproceedings`, autore Jean Bresson, booktitle Spatial Computing Workshop (SCW), Valencia, 2012, senza DOI, url HAL hal-01161314; pagine non stampate. La sede è data solo dalla copertina HAL. In [[babouri2020trajectory]] la stessa fonte è citata come "Spatial Computing Workshops (SCW), Valencia".
