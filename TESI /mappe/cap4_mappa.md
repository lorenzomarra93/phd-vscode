# Mappa della letteratura: capitolo 4, Suono e scrittura

**Aggiornata il 19 dicembre 2026** (giro della sera). Prima stesura: 10 dicembre 2026.

## Che cosa cambia il 19 dicembre

Stasera la mappa segue le obiezioni del valutatore esterno del 19 dicembre (`salute_della_tesi.md`, il capitolo 4 letto davanti al capitolo 5). Le obiezioni chiedono al grafo tre cose che il 10 dicembre non c'erano: un precedente per la regola con il segno, la letteratura sul raggruppamento dei suoni simultanei nello spazio, e una base percettiva (o la sua assenza) per le corrispondenze fra altezza e spazio di R1 e R3.

- **Le mancanze del 10 dicembre sono quasi tutte colmate.** Nel frattempo sono entrate le voci sul mapping (`hunt2003importance`, `hunt2002mapping`, `mcpherson2024mapping`), Stockhausen sullo spazio (`decroupet2015finden`) e i testi di Organised Sound 31(2) (`madaghiele2026personalising`, `mcpherson2026notes`, `pelinski2026when`). `tesi.bib` ha ora 192 voci con il capitolo 4 (citata 55, letta 18, letta in parte 1, da-leggere 118), contro 143 il 10 dicembre.
- **Otto voci nuove stasera**, tutte con `aggiungi`: Doornbusch 2002, Turgeon et al. 2002, Pratt 1930, Butler 1973, Rusconi et al. 2005, Spence 2011, Huron 2006, Coler et al. 2020. Sono nei filoni 1, 3, 5 e 6 e nell'elenco delle voci mancanti.
- **Il filone 6 si allarga.** Prima era solo la percezione della direzione. Ora tiene anche il raggruppamento dei suoni simultanei (obiezione 4: l'omoritmia) e le corrispondenze fra altezza e spazio (R1 e R3).
- **Il filone 3 ha un vicino nuovo, senza spazio.** Madaghiele, Fasciani ed Erdem 2026 (`madaghiele2026personalising`) è il precedente più vicino della regola con il segno (log ICST §131, §149). Oggi in `tesi.bib` ha solo il capitolo 5: per l'obiezione 5 andrebbe segnato anche il capitolo 4 (da fare a mano o in un altro giro: `aggiungi` non tocca le voci che esistono).
- **La lacuna resta, con due conferme nuove dal grafo** (sezione "La lacuna"): chi cita i testi sulla tensione non parla di spazio, e la ricerca "harmonic tension spatialization" trova solo lavori che vanno nella direzione opposta (dati → tensione).
- **Grafo di stasera.** `citanti` su Madaghiele et al. 2026, Pachet e Delerue 1998, Schumacher e Bresson 2010, Herremans e Chew 2016, Granot ed Eitan 2011, Normandeau 2009, Doornbusch 2002 e Catena 2025 (`catena2025understanding`, Organised Sound); `simili` su Madaghiele et al. 2026, Pachet e Delerue 1998, Catena 2025 e Turgeon et al. 2002. `simili` (Semantic Scholar) ha dato liste vuote o fuori tema: i dati utili vengono da `citanti` e `cerca`. La tabella degli archi qui sotto è quella del 10 dicembre e non è stata ricalcolata.

---

*Prima stesura, giro della sera del 10 dicembre 2026. Prima mappa del cap. 4: con questa la rotazione (2, 3, 5, 6, 7, 1, 4) è completa; dalla prossima sera si ricomincia dal cap. 2, aggiornando le mappe esistenti. Lavoro dell'agente, non testo della tesi. Le chiavi sono quelle di `TESI /bibliografia/tesi.bib`. "Chi cita chi" viene dalle liste di riferimenti di OpenAlex per tutte le voci di `tesi.bib` con DOI (466 su 538 stasera, tutte risolte), più i comandi `citanti` e `cerca`. I filoni sono gruppi di chiavi scelti a mano: i conteggi sono indicativi. Le liste di OpenAlex sono incomplete per libri e capitoli, e molti testi classici del cap. 4 (Fux, Xenakis, Maconie, Hillier, Forte, Blauert, le norme ITU) non hanno DOI o non hanno riferimenti: per loro il grafo non dice nulla.*

**Il capitolo in una riga.** Il cap. 4 ricava le posizioni delle voci dalla partitura con tre regole esplicite (tensione → forma, dinamica → distanza, registro → altezza) e una calibrazione globale. Mette quindi insieme tre letterature che di solito stanno separate: la composizione per formule, la scrittura e il controllo dello spazio, la misura della tensione armonica. Prima di stasera `tesi.bib` aveva 128 voci con il capitolo 4 (citata 55, letta 12, da-leggere 61); ora 143.

## Il dato principale: la tensione e lo spazio non si citano mai

Archi di citazione fra i sei filoni del capitolo (righe: chi cita; colonne: chi è citato), con le 15 voci entrate stasera.

| | F1 formule | F2 scrivere lo spazio | F3 spazio generato | F4 oggetti e renderer | F5 tensione | F6 percezione |
|---|---|---|---|---|---|---|
| **F1** comporre per formule | 2 | 0 | 0 | 0 | 10 | 0 |
| **F2** scrivere lo spazio (notazione, interfacce) | 0 | 9 | 11 | 6 | 0 | 2 |
| **F3** spazio generato (algoritmi, descrittori, CAC) | 0 | 12 | 28 | 24 | 0 | 8 |
| **F4** oggetti, ADM, renderer | 0 | 1 | 2 | 18 | 0 | 5 |
| **F5** tensione e descrittori della partitura | 0 | 0 | 0 | 0 | 107 | 1 |
| **F6** percezione della direzione | 0 | 0 | 2 | 1 | 0 | 5 |

Tre cose si leggono subito.

1. **La colonna e la riga di F5 sono vuote verso lo spazio.** Nessun testo sulla tensione cita un testo sullo spazio (F2, F3, F4: 0), e nessun testo sullo spazio cita un testo sulla tensione (0). L'unico arco esce verso la percezione (McAdams et al. 2017 → Rumsey et al. 2005) e non riguarda la posizione. Prima delle voci di stasera era lo stesso (48 archi interni a F5, 0 verso lo spazio): le sette voci nuove sulla tensione hanno raddoppiato gli archi interni (107) e non ne hanno aperto nessuno verso fuori.
2. **La composizione per formule tocca la tensione, non lo spazio.** I 10 archi di F1 verso F5 vengono tutti da Braga et al. 2025 e 2026 (`braga2025algorithmic`, `braga2026narrative`): composizione algoritmica guidata da una curva di tensione, anche per il film. Nessuno di questi testi parla di spazio.
3. **Lo spazio è un blocco unico.** F2, F3 e F4 si citano molto fra loro (oltre 100 archi), soprattutto attraverso Carpentier 2024 (`carpentier2024orchestrating`, 17 archi in uscita), Garcia et al. 2016, Schacher 2018 e Peters 2011. Le loro regole leggono gesti, traiettorie disegnate, descrittori dell'audio o comportamenti (stormi, campi vettoriali), mai l'armonia scritta.

È la lacuna del capitolo detta con i dati: c'è una letteratura che calcola la tensione dalla partitura e una che genera lo spazio per regole, e le due non si incontrano. Il cap. 4 sta esattamente nella casella vuota F5 × F3.

## Filone 1. Comporre per formule (§4.1, §4.2)

**Testi chiave.** Fux 1971 (`fux_gradus`, citata), Xenakis 1992 (`xenakis_formalized`, citata), Maconie 2005 (`maconie_stockhausen`, citata), Grisey 2000 (`grisey_spectral`, citata), Murail 2005 (`murail_complex`, citata), Hillier 1997 (`hillier_part`, citata), Tymoczko 2011 (`tymoczko_geometry`, citata), Risset 1985 (`risset_milestones`), Magnusson 2014 (`magnusson2014scoring`), Utz 2023 (`utz2023reimagining`, letta), Menezes 2026 (`menezes2026gruppen`); nuova stasera: Bresson, Agon e Assayag 2011, OpenMusic (`bresson2011openmusic`).

**Chi cita chi.** Il filone è fatto di libri e saggi senza DOI: nel grafo ha solo 8 voci su 14 con riferimenti, e 2 archi interni. Il suo legame con il resto passa da Braga et al. (tensione → composizione), non dallo spazio. OpenMusic è il nodo che manca fra F1 e F3: lo citano Garcia et al. 2016 e Favory et al. 2015, ed è l'ambiente in cui lavorano Schumacher e Bresson 2010 (`schumacher_bresson_cac`, a cui stasera ho aggiunto il DOI 10.1017/s1355771810000300).

**Che cosa ne viene per il §4.1.** La genealogia "una dimensione nasce da un'altra" (Fux, Stockhausen, spettrali, Pärt) regge sui testi, ma resta una genealogia di altezze e ritmi. Nessun testo del filone porta la formula allo spazio. Per il §4.2 (L1 come decisione compositiva) Magnusson 2014 e OpenMusic danno l'idea che scrivere una regola o un programma sia scrivere musica.

**Aggiornamento del 19 dicembre: la formula come mappatura.** Nuova stasera: Doornbusch 2002, *Composers' views on mapping in algorithmic composition* (`doornbusch2002composers`). L'abstract tratta il mapping nella composizione algoritmica dal punto di vista dei compositori, e chiede se la struttura pensata resti percepibile nel risultato. È la domanda del §4.2 detta con il lessico del mapping, e si lega alle voci entrate dopo il 10 dicembre: Hunt e Wanderley 2002, Hunt et al. 2003 (`hunt2002mapping`, `hunt2003importance`) e McPherson 2024 (`mcpherson2024mapping`). Chi cita Doornbusch (12 testi nuovi visti con `citanti`) parla di sonificazione, audiovisivo e composizione algoritmica, mai di spazio. Huron 2006 (`huron2006sweet`) entra qui e nel filone 5: la tensione come aspettativa dà una via per l'obiezione 5 (seguire o contraddire la regola) che il capitolo oggi non ha.

## Filone 2. Scrivere lo spazio: notazione e interfacce (§4.1, §4.2, §4.8)

**Testi chiave.** Ellberger et al. 2014 e 2015 (`ellberger_ssmn_2014`, `ellberger_ssmn_2015`, citate), Merlier 2018 (`merlier_space_notation`, citata), Hope 2017 (`hope_animated`, citata) e 2025 (`hope2025drawing`), Kim-Boyle 2025 (`kimboyle2025scores`), Xenakis 1966 (`xenakis_terretektorh`, citata) e Abay 2026 (`abay2026compositional`), Harley 2010 (`harley2010musique`), Gottfried (`gottfriedSVGOSCTRANSCODING`, `gottfriedSYMBOLISTREIMAGINEDBIDIRECTIONAL`, lette), Garcia et al. 2016 (`garcia2016interactive`), Mathew et al. 2017 e 2019, Engeln et al. 2025, Lecomte 2022 (`lecomte2022spatbox`), Vysotskaya 2022, Donin 2010; nuove stasera: Favory et al. 2015, *Trajectoires* (`favory2015trajectoires`), Wagner et al. 2014, *Zirkonium Mk2* (`wagner2014introducing`), Stroppa 2007 (`stroppa2007accorder`).

**Chi cita chi.** Il filone guarda soprattutto verso F3 e F4 (11 e 6 archi): le interfacce citano gli strumenti. Garcia et al. 2016 è il nodo (cita Normandeau, Kendall, Peters, Jot, OpenMusic, ViMiC e gli strumenti ICST). La SSMN non è nel grafo (nessun DOI), ma i testi che la discutono (Kim-Boyle 2025, Hope 2025) non citano la tensione né l'analisi della partitura.

**Che cosa ne viene per il §4.1.** Conferma la lettura del capitolo: tutti questi strumenti chiedono al compositore di disegnare o annotare (iscrizione). *Trajectoires* e *Zirkonium* sono esempi concreti della "via manuale" e possono sostituire le frasi generali del §4.1 con due casi. Stroppa 2007 e Vysotskaya 2022 danno la voce di un compositore che scrive lo spazio in partitura; Kim-Boyle 2025 è la rassegna più recente sulla profondità nella notazione.

## Filone 3. Spazio generato: algoritmi, descrittori, composizione assistita (§4.1, §4.7)

**Testi chiave.** Schacher 2018 (`schacher2018algorithmic`, letta), Fan 2019 (`fan2019algorithmic`), Pachet e Delerue 1998 (`pachet1998midispace`), Schumacher e Bresson 2010 (`schumacher_bresson_cac`, citata), Kim-Boyle 2008 (`kimboyle_spectral`, citata), Normandeau 2009 (`normandeau_timbre`, citata), Yang 2023 (`yang_autogenous`, citata), Einbond et al. 2022 (`einbond2022embodying`), Carpentier 2024 (`carpentier2024orchestrating`), Bouillot et al. 2017 (`bouillot2017satie`), Peters et al. 2011 (`peters2011current`, letta) e Peters 2011 (`peters2011sweet`, letta), Goutmann 2024, Barrett 2002 e Smalley 2007 (citate); nuova stasera: Schumacher e Wanderley 2016 (`schumacher2016integrating`).

**Chi cita chi.** È il centro del capitolo dal lato dello spazio: 28 archi interni, 24 verso F4, 12 verso F2. Carpentier 2024 cita quasi tutto il blocco (17 archi). Ma nessuna voce del filone cita la tensione o la teoria degli insiemi (0 archi verso F5). Le regole del filone leggono: lo spettro del suono (Kim-Boyle, Normandeau), la presenza acustica dello strumento (Einbond), i descrittori dei grani (Schumacher e Bresson), vincoli posti dall'ascoltatore (Pachet e Delerue), la posizione fisica di chi ascolta (Fan), comportamenti autonomi (Schacher; Carpentier e Gerzso 2019, letto ieri ma senza DOI).

**I vicini più stretti del cap. 4.** Pachet e Delerue 1998 (regole esplicite sulle posizioni, ma decise dall'ascoltatore e non dall'armonia) e Schumacher e Bresson 2010 (dati musicali che guidano la spazializzazione dentro la composizione assistita, ma su grani e descrittori del suono). Il cap. 4 dovrebbe nominarli entrambi nel §4.1, alla "via per regole": oggi la via per regole del §4.1 non ha nessun precedente citato.

**Aggiornamento del 19 dicembre: chi cita i due vicini.**
- *Pachet e Delerue 1998* (21 citazioni in OpenAlex). I citanti sono quasi tutti dello stesso gruppo (Pachet e Delerue 2000 e 2002, Delerue e Warusfel 2006, *Mixage mobile*, DOI 10.1145/1132736.1132746) o fuori dalla musica (animazione, documenti multimediali). La linea dei vincoli per lo spazio si ferma nel 2006 e non arriva alla composizione.
- *Schumacher e Bresson 2010* (42 citazioni). I citanti nuovi sono gli strumenti dell'IRCAM (Carpentier e Gerzso 2019; Agger, Bresson e Carpentier 2017, *Landschaften*; Bresson 2017, tesi di abilitazione, senza DOI) e Coler, Lepa e Weinzierl 2020, entrato stasera (`coler2020user`). In Coler et al. gli utenti costruiscono il proprio mapping fra un'interfaccia e la spazializzazione delle componenti spettrali: è il precedente più vicino per "esporre L1 al compositore", che il §4.2 chiama lavoro futuro.
- *La regola con il segno.* Madaghiele, Fasciani ed Erdem 2026 (`madaghiele2026personalising`, Organised Sound 31(2)): ogni regola unisce una misura, una soglia e un coefficiente che premia la somiglianza o la dissomiglianza (log ICST §131). La regola decide in quale loop entra un suono, non dove sta; lo spazio è solo un panning stereo fisso. Per il capitolo 4 conta per l'obiezione 5: il segno, cioè seguire o contraddire, è un parametro di L1 che ha un precedente pubblicato. Il testo non ha ancora citanti in OpenAlex, e `simili` dà solo lavori generici su IA e creatività.

## Filone 4. Oggetti, ADM e renderer (§4.1, §4.4, §4.5)

**Testi chiave.** ITU-R BS.2076 e BS.2051 (`itu_bs2076`, `itu_bs2051`, citate, con nota da ieri), EBU 3364 e i documenti ADM (`ebu_3364`, `ebu_audio_types`, `ebu_ear`), ADM-OSC (`adm_osc`, `zbyszynski_admosc`, citate), Catena e Frisk 2024 (`catena2024`, citata), Geier et al. 2010 (`geier2010object`), Peters et al. 2013, SpatDIF (`peters2013spatial`), Herre et al. 2014 e Quackenbush e Herre 2021 (MPEG-H), Tsingos 2017, Jot 1999, 2021, 2023, 2026, Carpentier 2015 (Spat), Pulkki 1997, Lossius 2009, Zotter e Frank 2019 (citata), Gerzon e Barton 1992, Kronlachner 2014, Berkhout et al. 1993, Baalman 2010; nuove stasera: Schacher 2010, strumenti Ambisonics dell'ICST (`schacher2010seven`), Braasch et al. 2008, ViMiC (`braasch2008loudspeaker`).

**Chi cita chi.** Filone tecnico, ben collegato a F3 (riceve 24 archi) e quasi muto verso il resto (1 arco verso F2, 2 verso F3). Le norme ITU ed EBU non hanno riferimenti in OpenAlex. Schacher 2010 è citato da Peters 2011 e da Garcia et al. 2016: è il legame diretto fra la SSMN del §4.1 e gli strumenti della casa che il cap. 5 usa.

**Che cosa ne viene per il §4.4.** Il filone tratta la scena come insieme di oggetti con coordinate e lascia aperto chi le scrive. Jot et al. 2023 (`jot2023perceptually`) propone di descrivere la scena in termini percettivi e non geometrici: è l'obiezione più vicina all'ultima frase del §4.1 ("quello che il compositore progetta è un insieme di rapporti").

## Filone 5. Tensione e descrittori dalla partitura (§4.3, §4.6, §4.7)

**Testi chiave.** Forte 1973 (`forte_atonal`, citata), Cuthbert e Ariza 2010 (`cuthbert_music21`, citata), Plomp e Levelt 1965 (`plomp1965tonal`), Sethares 1993 (`sethares_consonance`, citata), Parncutt 1989 e 2023, Lerdahl 2007 (`lerdahl2007modeling`), Bigand et al. 1996 (`bigand1996perception`), Farbood 2012 e Farbood e Upham 2013, Herremans e Chew 2016 (`herremans2016tension`, letta), Navarro-Cáceres et al. 2020, Barchet et al. 2024, Naik e Chew 2024, Eerola e Lahdelma 2021 (due), Huron 2001, Wright e Bregman 1987, Pardo e Birmingham 2002, TIV.lib (`tiv_lib`, citata), Krumhansl 1996, McAdams et al. 2017, Kendall e Carterette 1991 e 1993; nuove stasera: Hutchinson e Knopoff 1978 (`hutchinson1978acoustic`), Bigand e Parncutt 1999 (`bigand1999perceiving`), Lerdahl 1996 (`lerdahl1996calculating`), Chew 2002 (`chew2002spiral`), Granot e Eitan 2011 (`granot2011musical`), Pressnitzer et al. 2000 (`pressnitzer2000perception`), Teo 2020 (`teo2020measuring`).

**Chi cita chi.** È il filone più compatto di tutta la tesi: 107 archi interni. I nodi sono Plomp e Levelt 1965 (9 voci di `tesi.bib` lo citano), Bigand et al. 1996 (8), Parncutt 1989 (7), Lerdahl 2007 e Farbood 2012 (6). Le sette voci di stasera erano i testi più citati dal filone e ancora assenti (Hutchinson e Knopoff da 7 voci, Bigand e Parncutt da 6, Granot ed Eitan e Pressnitzer da 5). Nessuna voce del filone cita lo spazio.

**Che cosa ne viene per il §4.3.** Tre punti utili alle obiezioni già aperte in `salute_della_tesi.md`.
- La tabella 4.1 è una scelta di L1, ma un valutatore chiederà il confronto con le misure note: Hutchinson e Knopoff 1978 e Plomp e Levelt 1965 (rugosità) e Parncutt 1989 danno l'ordine delle classi d'intervallo con cui la tabella si può confrontare.
- Granot ed Eitan 2011 trovano che la tensione percepita cresce con l'intensità e con il registro basso. R2 e R3 trattano dinamica e registro come canali separati dalla tensione: il capitolo può dirlo, e può dire che la separazione è una scelta di scrittura, non un dato percettivo.
- Teo 2020 e Bigand e Parncutt 1999 misurano la tensione anche dal moto delle voci e dal contesto: *t* guarda l'accordo isolato. È già nel §4.8 ("melodia e condotta delle voci entrano solo attraverso il glissando"); ora ha le fonti.

**Aggiornamento del 19 dicembre: chi cita i testi sulla tensione.** `citanti` su Herremans e Chew 2016 (74 citazioni) e su Granot ed Eitan 2011 (83) dà 27 testi nuovi dal 2024 al 2026: generazione di musica guidata dalla tensione, neuroscienze, emozione, montaggio video. Nessuno porta la tensione nello spazio. I due casi più vicini restano fuori tema: Wadley, Tenbrink e Wallington 2024 studiano le figure spaziali nel *linguaggio* con cui si descrive la musica (DOI 10.1515/cog-2022-0065); Nikolsky 2026 lega l'organizzazione tonale alla topografia del paesaggio, come corrispondenza culturale. Nuovo stasera: Huron 2006 (`huron2006sweet`), la tensione come aspettativa. Il capitolo la misura come proprietà dell'accordo; un valutatore del settore chiederà almeno un cenno alla tensione come attesa, e serve anche alla "disattesa" del log ICST (§151, con Catena 2025).

## Filone 6. Percezione: direzione, raggruppamento, altezza e spazio (§4.4, §4.5, §4.6, §4.8)

*Titolo allargato il 19 dicembre. La prima parte qui sotto è quella del 10 dicembre; le due parti nuove sono in fondo al filone.*

**Testi chiave.** Mills 1958 (`mills_maa`, citata), Ratliff 1974 (`ratliff_quadraphonic`, citata), Blauert 1997 (`blauert_spatialhearing`, citata), Middlebrooks e Green 1991 (`middlebrooks1991sound`), Kendall 2010 (`kendallSpatialPerceptionCognition2010`, letta) e 1995 (`kendall_decorrelation`, citata), Stitt et al. 2014, Zeljko et al. 2019 (letta), Rumsey 2002 e 2005, Brümmer 2017 (citata); nuova stasera: Wallach, Newman e Rosenzweig 1949, effetto di precedenza (`wallach1949precedence`).

**Chi cita chi.** Filone piccolo nel grafo (molti testi senza DOI) e citato soprattutto dagli strumenti (F3 → F6: 8 archi). La verifica delle citazioni del cap. 4 ha già mostrato il punto debole: le frasi del §4.5 e del §4.8 sulle immagini fantasma poggiano su fonti secondarie (Blauert, Ratliff). Wallach et al. 1949 è citato da 4 voci di `tesi.bib` e serve al §4.8 per i lati e il retro.

**Nuovo il 19 dicembre: il raggruppamento dei suoni simultanei (obiezione 4, l'omoritmia).** Il caso di studio fa attaccare insieme le quattro voci, e la diagnosi del §4.7 presuppone che allontanare due voci simultanee le faccia sentire separate. La prova P1 dell'ICST (2 dicembre, §106) dice il contrario. La letteratura dà ragione alla prova. Turgeon, Bregman e Ahad 2002 (`turgeon2002rhythmic`, entrato stasera) trovano che la sincronia fonde i suoni brevi anche fra orecchie e altoparlanti diversi; la separazione spaziale e quella di frequenza riducono la fusione ma non la tolgono, e un'asincronia di 20–40 ms basta a separarli (dall'abstract). In `tesi.bib` ci sono già Bregman 1990 (`bregman1990`) e Darwin e Hukin 1999 (`darwin1999auditory`), tutti e due segnati solo per il capitolo 5. Il grafo non collega questo blocco al filone 5: nessun testo sulla tensione cita il raggruppamento nello spazio.

**Nuovo il 19 dicembre: altezza e spazio (R1 e R3).** R3 alza la scena con il registro; R1 lega ogni classe di altezza a una direzione orizzontale. Il capitolo non dice se queste corrispondenze hanno una base percettiva. Entrate stasera: Pratt 1930, *The spatial character of high and low tones* (`pratt1930spatial`); Butler 1973, sull'influenza di altezza e timbro sulla posizione apparente nel piano mediano (`butler1973relative`); Rusconi et al. 2005, *Spatial representation of pitch height: the SMARC effect* (`rusconi2005spatial`); Spence 2011, rassegna sulle corrispondenze crossmodali (`spence2011crossmodal`). Per Pratt e Rusconi OpenAlex non dà l'abstract: quello che dicono qui viene dai titoli, e va controllato sul testo prima di citarli. In `tesi.bib` c'erano già Parise et al. 2014 (`parise2014natural`), Zeljko et al. 2019 (`zeljko2019lightness`) e Vainio et al. 2024 (`vainio2024highpitched`), ma solo Zeljko ha il capitolo 4. Per il capitolo vuol dire due cose, da verificare sui testi. R3 (registro → altezza) sembra seguire una corrispondenza studiata da quasi un secolo, e il §4.8 potrebbe dirlo. R1 (classe di altezza → direzione orizzontale) va confrontata con la rappresentazione orizzontale dell'altezza che l'effetto SMARC descrive: se il verso è opposto a quello di R1 (Do a destra), il capitolo deve dirlo come scelta di L1. Con `cerca` non ho trovato nessun lavoro che leghi la classe di altezza (il croma) all'azimut.

## Le voci che mancano a un valutatore del settore

Entrate stasera (15, tutte con `aggiungi`, verificate su OpenAlex, con capitoli e motivo): le sette della tensione (filone 5), *Trajectoires*, *Zirkonium Mk2*, Stroppa 2007 (filone 2), OpenMusic e Schumacher e Wanderley 2016 (filoni 1 e 3), Schacher 2010 e ViMiC (filone 4), Wallach et al. 1949 (filone 6). Per Granot ed Eitan, Teo e Stroppa ho riscritto il motivo dopo aver letto l'abstract con `aperto`.

Mancano ancora, trovate con `cerca` ma non aggiunte (tetto di 15 per sera):
- **La letteratura sul mapping.** Hunt, Wanderley e Paradis 2003, *The Importance of Parameter Mapping in Electronic Instrument Design* (DOI 10.1076/jnmr.32.4.429.18853) e Hunt e Wanderley 2002, *Mapping performer parameters to synthesis engines* (DOI 10.1017/s1355771802002030). Un valutatore di computer music leggerà L1 come una *mappatura* e chiederà perché il capitolo non usa quel lessico (uno-a-uno, uno-a-molti, molti-a-uno). R1 è una mappatura molti-a-uno (tutte le note → una tensione → la forma). È la mancanza più seria.
- **Stockhausen sullo spazio.** Decroupet 2015, sulla teoria della *Musik im Raum* attraverso *Gesang der Jünglinge*, *Gruppen*, *Kontakte* e *Carré* (DOI 10.14361/9783839430767-015, capitolo chiuso). Il §4.1 cita Stockhausen per la *Formelkomposition* e per le piante della sala, ma non il suo testo sullo spazio.
- **Senza DOI**, da segnalare: Nierhaus 2010, *Algorithmic Composition* (libro Springer, per la "via generativa" del §4.1); Brant 1967, *Space as an essential aspect of musical composition* (citato nel §4.1 solo per nome); Lerdahl e Jackendoff 1983 (DOI di recensioni, non del libro).

**Aggiornamento del 19 dicembre.** Delle mancanze qui sopra, Hunt e Wanderley 2002, Hunt et al. 2003 e Decroupet 2015 sono entrate dopo il 10 dicembre (`hunt2002mapping`, `hunt2003importance`, `decroupet2015finden`, tutte da-leggere). Restano senza voce Nierhaus 2010, Brant 1967 e Lerdahl e Jackendoff 1983.

Entrate stasera (8, tutte con `aggiungi`, verificate su OpenAlex):

| Chiave | Riferimento breve | Capitoli | Perché, in breve |
|---|---|---|---|
| `doornbusch2002composers` | Doornbusch 2002, *Composers' views on mapping in algorithmic composition*, Organised Sound | 4, 2 | L1 come mappatura decisa dal compositore |
| `coler2020user` | Coler, Lepa, Weinzierl 2020, *User-Defined Mappings for Spatial Sound Synthesis*, NIME | 4, 5 | L1 messo in mano a chi usa lo strumento |
| `huron2006sweet` | Huron 2006, *Sweet Anticipation* | 4, 7 | tensione come aspettativa; seguire o smentire la regola |
| `turgeon2002rhythmic` | Turgeon, Bregman, Ahad 2002, *Rhythmic masking release*, JASA | 4, 5 | la sincronia fonde anche suoni separati nello spazio (obiezione 4) |
| `pratt1930spatial` | Pratt 1930, *The spatial character of high and low tones* | 4, 5 | registro → altezza (R3) |
| `butler1973relative` | Butler 1973, altezza e timbro nel piano mediano | 4, 5 | registro → altezza (R3) |
| `rusconi2005spatial` | Rusconi et al. 2005, *the SMARC effect*, Cognition | 4 | altezza e direzione orizzontale (R1) |
| `spence2011crossmodal` | Spence 2011, *Crossmodal correspondences: A tutorial review* | 4, 5 | quadro per le corrispondenze di L1 |

Trovate e non aggiunte:
- **Voci già in `tesi.bib` senza il capitolo 4** che un valutatore si aspetta nel capitolo: `madaghiele2026personalising` (solo cap. 5), `bregman1990` e `darwin1999auditory` (solo cap. 5), `parise2014natural` e `vainio2024highpitched` (solo cap. 5). Da segnare a mano: `aggiungi` non modifica voci esistenti.
- **Fuori da `tesi.bib`**, citate nel log ICST e nel paper LaTeX v4 ma senza voce qui: Cadman 2025 (due versioni dello stesso lavoro, spazio composto contro missaggio) e Wendt, Sharma et al. 2017 (miniature del compositore fatte ascoltare). Sono il precedente di metodo per l'obiezione 1 (una versione a mano da confrontare). Non ho il DOI dai risultati di stasera: da cercare in un altro giro.
- **Deboli o fuori tema**, solo da tenere d'occhio: Wang 2026, *Just Spatial: Real-Time Dichotic Roughness Minimization for Stereo Music* (DOI 10.5281/zenodo.20927967, preprint su Zenodo, 0 citazioni): separa nello spazio le note che producono rugosità, cioè fa per il segnale ciò che la R1 relazionale fa per la posizione. Se la fonte regge, è l'unico testo trovato che lega dissonanza e posizione. Frid et al. 2021 (ICAD) mappa dati fisiologici *sulla* tensione armonica, la direzione opposta a quella del capitolo.
- **Metodo practice-led** (obiezione 1): in `tesi.bib` ci sono già Candy 2006 e 2017, Nelson 2013, Pelinski et al. 2026 ("radical transparency", log ICST §131) e Catena 2026 (`catena2026intention`, intenzione e ricezione). Nessuna ha il capitolo 4. Le ricerche di stasera su "processo compositivo" e "registro delle decisioni" non hanno dato nulla di più vicino.

## La lacuna che il capitolo occupa, con le fonti che la mostrano

**Nessuno ricava la posizione dalla tensione armonica scritta in partitura.**
- Dal lato della tensione: Herremans e Chew 2016 disegnano la tensione *sulla* partitura, come nastri; Braga et al. 2025 e 2026 la usano per *generare* musica, anche per il film; Barchet et al. 2024 la predicono dall'audio. Nessuno la porta nello spazio.
- Dal lato dello spazio: Schumacher e Bresson 2010, Kim-Boyle 2008, Normandeau 2009 ed Einbond et al. 2022 ricavano lo spazio da caratteri del *suono*; Pachet e Delerue 1998 da vincoli dell'ascoltatore; Schacher 2018 e Carpentier e Gerzso 2019 da comportamenti autonomi; Ellberger et al. 2014, Hope 2025 e Kim-Boyle 2025 da segni scritti a mano. Nessuno legge l'armonia.
- Il dato del grafo: 0 archi fra F5 e F2–F4 in entrambe le direzioni, su 466 voci con riferimenti.

**Aggiornamento del 19 dicembre.** La lacuna regge, e il grafo di stasera la conferma da tre lati.
- Dal lato della tensione: i 27 citanti recenti di Herremans e Chew 2016 e di Granot ed Eitan 2011 non parlano di spazio. La ricerca "harmonic tension spatialization" trova solo Frid et al. 2021, che va dai dati alla tensione.
- Dal lato della regola: il precedente più vicino della regola con il segno (Madaghiele et al. 2026) sceglie un loop, non una posizione; i citanti di Pachet e Delerue 1998 si fermano al 2006 e restano sul missaggio.
- Dal lato della percezione: la sincronia fonde suoni separati nello spazio (Turgeon et al. 2002). Il vuoto quindi non riguarda solo la letteratura: la regola del capitolo lega la posizione a un rapporto armonico che, in un caso di studio omoritmico, l'ascolto forse non separa. Il capitolo occupa la casella vuota, ma deve dire che la percezione di quella casella non è ancora provata.

La lacuna detta in due frasi: nessun testo trovato ricava la posizione delle voci dalla tensione armonica scritta in partitura, con una regola che il compositore progetta; la tensione si misura, lo spazio si genera, ma le due cose non si toccano. Le fonti che lo mostrano sono Herremans e Chew 2016 e Braga et al. 2025 da un lato, Schumacher e Bresson 2010, Pachet e Delerue 1998 e Madaghiele et al. 2026 dall'altro, e la ricerca vuota sul legame fra croma e azimut.

**Con una cautela.** La casella vuota è vuota anche perché il grafo non vede i libri (Xenakis, Stockhausen, Brant) e i testi di compositori fuori dalle riviste. Prima di scrivere "nessuno" nel §4.1 serve un controllo nei testi di chi ha composto lo spazio dall'armonia senza pubblicarlo come metodo (Stockhausen in *Gruppen*, che Menezes 2026 analizza; Harvey, nell'intervista con Donin 2010). La formula prudente è "nella letteratura consultata".

## Che cosa cambierebbe nel capitolo (descritto, non riscritto)

1. §4.1, la "via per regole": oggi non ha precedenti citati. Pachet e Delerue 1998 e Schumacher e Bresson 2010 sono i due più vicini; il paragrafo può dire in che cosa il cap. 4 si distingue (legge la partitura, non il suono o l'ascoltatore).
2. §4.1, la "via manuale": due esempi concreti (*Trajectoires*, *Zirkonium*) invece della frase generale.
3. §4.2 o §4.4: una frase sul mapping (Hunt e Wanderley), quando le voci saranno entrate.
4. §4.3: confronto della tabella 4.1 con un ordine di dissonanza della letteratura (Hutchinson e Knopoff 1978; Parncutt 1989).
5. §4.8: Granot ed Eitan 2011 per dire che dinamica e registro, separati dalla tensione in R2 e R3, nella percezione non lo sono.

Aggiunte del 19 dicembre, legate alle obiezioni dello stesso giorno:

6. §4.6 e §4.7 (obiezione 4): Turgeon et al. 2002 e Bregman 1990 per dire che con attacchi sincroni la separazione spaziale da sola può non bastare. È un limite del disegno omoritmico, non solo della verifica.
7. §4.2 (obiezione 5): Madaghiele et al. 2026 e Coler et al. 2020 come precedenti di una regola che il compositore o l'utente sceglie, con il suo segno; Huron 2006 per il seguire o smentire un'attesa.
8. §4.4 e §4.8: Pratt 1930, Rusconi et al. 2005 e Spence 2011 per dire quali corrispondenze di L1 seguono una corrispondenza nota (registro → altezza) e quali sono scelte (classe di altezza → direzione), dopo averle controllate sul testo.
9. §4.2 (L1): Doornbusch 2002 per il lessico del mapping nella composizione algoritmica.

## Chiavi usate in questa mappa

`abay2026compositional`, `adm_osc`, `baalman_wfs`, `barchet2024tensemusic`, `barrett_spatiomusical`, `berkhout1993acoustic`, `bigand1996perception`, `bigand1999perceiving`, `blauert_spatialhearing`, `bouillot2017satie`, `braasch2008loudspeaker`, `braga2025algorithmic`, `braga2026narrative`, `bresson2011openmusic`, `bruemmer_composition`, `carpentier2024orchestrating`, `carpentier_spat`, `catena2024`, `chew2002spiral`, `cuthbert_music21`, `donin2010spatialization`, `ebu_3364`, `ebu_audio_types`, `ebu_ear`, `eerola2021anatomy`, `eerola2021register`, `einbond2022embodying`, `ellberger_ssmn_2014`, `ellberger_ssmn_2015`, `engeln2025spatial`, `fan2019algorithmic`, `farbood2012parametric`, `farbood2013interpreting`, `favory2015trajectoires`, `forte_atonal`, `fux_gradus`, `garcia2016interactive`, `geier2010object`, `gerzon_hdtv`, `goutmann2024representations`, `gottfriedSVGOSCTRANSCODING`, `gottfriedSYMBOLISTREIMAGINEDBIDIRECTIONAL`, `granot2011musical`, `grisey_spectral`, `harley2010musique`, `herre_mpegh`, `herremans2016tension`, `hillier_part`, `hope2025drawing`, `hope_animated`, `huron2001tone`, `hutchinson1978acoustic`, `itu_bs2051`, `itu_bs2076`, `jot1999real`, `jot2021rendering`, `jot2023perceptually`, `jot2026spatial`, `kendall1991perceptual`, `kendall1993identification`, `kendallSpatialPerceptionCognition2010`, `kendall_decorrelation`, `kimboyle2025scores`, `kimboyle_spectral`, `krumhansl1996perceptual`, `kronlachner_warping`, `lecomte2022spatbox`, `lerdahl1996calculating`, `lerdahl2007modeling`, `lossius_dbap`, `maconie_stockhausen`, `magnusson2014scoring`, `mathew2017survey`, `mathew2019comparison`, `mcadams2017perception`, `menezes2026gruppen`, `merlier_space_notation`, `middlebrooks1991sound`, `mills_maa`, `murail_complex`, `naik2024tipping`, `navarrocaceres2020computational`, `normandeau_timbre`, `pachet1998midispace`, `pardo2002algorithms`, `parncutt1989harmony`, `parncutt2023consonance`, `peters2011current`, `peters2011sweet`, `peters2013spatial`, `plomp1965tonal`, `pressnitzer2000perception`, `pulkki_vbap`, `quackenbush2021mpeg`, `ratliff_quadraphonic`, `risset_milestones`, `rumsey2005relative`, `rumsey_scenebased`, `schacher2010seven`, `schacher2018algorithmic`, `schumacher2016integrating`, `schumacher_bresson_cac`, `sethares_consonance`, `smalley_spaceform`, `stitt2014centre`, `stroppa2007accorder`, `teo2020measuring`, `tiv_lib`, `tsingos_object_based`, `tymoczko_geometry`, `utz2023reimagining`, `vysotskaya2022problem`, `wagner2014introducing`, `wallach1949precedence`, `wright1987auditory`, `xenakis_formalized`, `xenakis_terretektorh`, `yang_autogenous`, `zbyszynski_admosc`, `zeljko2019lightness`, `zotter_frank_ambisonics`.

Aggiunte il 19 dicembre: `bregman1990`, `butler1973relative`, `candy2006`, `candy2017practice`, `catena2025understanding`, `catena2026intention`, `coler2020user`, `darwin1999auditory`, `decroupet2015finden`, `doornbusch2002composers`, `hunt2002mapping`, `hunt2003importance`, `huron2006sweet`, `madaghiele2026personalising`, `mcpherson2024mapping`, `mcpherson2026notes`, `nelson2013`, `parise2014natural`, `pelinski2026when`, `pratt1930spatial`, `rusconi2005spatial`, `spence2011crossmodal`, `turgeon2002rhythmic`, `vainio2024highpitched`.
