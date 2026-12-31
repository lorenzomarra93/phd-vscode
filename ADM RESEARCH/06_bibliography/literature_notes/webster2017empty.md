---
title: "Empty Room, how to compose and spatialize electroacoustic music in VR in ambisonic and binaural"
authors: "Webster, C.; Garnier, F.; Sédes, A."
year: 2017
venue: "The International Journal of Virtual Reality 17(2): 30-39 (2017); doi:10.20870/ijvr.2017.17.2.2889. Paris 8 (CICM/Musidanse), EnsadLab Spatial Media."
citekey: webster2017empty
strand: [compositivo]
tags: [binaural, spatialization-tools, narrative-space]
status: letta
pdf: "https://ijvr.eu/article/download/2889/8962 ; scaricato il 31 dic 2026 (18 MB, 10 pagine con testo più 2 pagine vuote). Testo estratto con pdftotext (con e senza -layout, perché è a due colonne). Letto per intero, biografie e bibliografia comprese; le figure sono immagini e ho letto solo le didascalie. Il brano non l'ho visto né ascoltato. Pagine: quelle stampate in fondo (pp. 30-39), cioè pagina del PDF + 29."
related: ["[[gillies2020frames]]", "[[knighthill2020]]", "[[rothe2019guidance]]", "[[chion_schaeffer]]", "[[MOC_filone_compositivo]]", "[[MOC_film_music]]"]
---

# Webster, Garnier e Sédes 2017, *Empty Room*: comporre musica elettroacustica dentro una scena VR

*Nota dell'agente (31 dic 2026, per §6.4 e §6.3; di lato §2.4). Terzo testo della serie: sostituisce Schütz, Fraisse e Misdariis 2026 (Érudit, pagina protetta contro i programmi automatici). Prima di questo ho provato Burdon 2025 (Wiley, stessa protezione). Voce `da-leggere` dei cap. 6 e 2 dal 30 dic.*

**Metadati.** Titolo, rivista, volume, numero, pagine (30-39) e anno coincidono con `tesi.bib`. Il PDF scrive "François Garnier" e "Anne Sedes" (in testa) ma "Anne Sédes" nelle biografie; `tesi.bib` ha "François Joseph Garnier" e "Anne Sédes". Nessun DOI stampato nel PDF; il DOI è quello di `tesi.bib`.

## In una frase
Il racconto di un progetto artistico: una composizione elettroacustica di 10 minuti messa dentro una scena 3D (prima Second Life e OpenSim, poi Unity con Oculus Rift), dove chi ascolta cammina fra i suoni e la musica è legata ai colori e alle forme dell'ambiente visivo.

## Tesi / risultato centrale
L'idea di partenza è un rovesciamento del rapporto fra immagine e suono nei giochi e nel cinema. Gli autori chiedono che cosa succede se si considera la scena 3D non come un gioco "where sound only deserves the visual like it does with cinema but rather as a new blank page, a new space for musical composition and spatialization." (p. 30).

Prima di *Empty Room* ci sono tre brani in Second Life (2008-2011): suoni mono di 9 secondi al massimo, attaccati a oggetti 3D e guidati da script, che "didn't follow stereophonic or multi channel conventions." (p. 31). *Empty Room* (dal 2013) passa a Unity. La forma è in tre parti, ciascuna legata a un ambiente visivo: Parte 1, 4', "Large and aerial", blu; Parte 2, 4', chiusa, prospettiva spostata, rosso; Parte 3, 2', "generative panic room", grigio-bianco (p. 33). C'è una mappa di spazializzazione di 64 canali virtuali più 10 mobili, e "The whole spatial device acts like an acousmonium does" (p. 33). Il rapporto fra i due strati è detto così: "The sonic layer in Empty Room plays a counterpoint with the 3D visual." (p. 33).

La versione Alpha (2015) usa lo spazializzatore di Unity: un campo ambisonico 2D con uscita binaurale (p. 33). La Beta (2016-2017) porta stem registrati in binaurale e transaurale (con J.-C. Messonnier, CNSMDP) dentro la scena, poi un ambisonico 3D con la quota (pp. 36-37). Il riscontro del pubblico è aneddotico: più di 4000 persone, quattro rifiuti (p. 34); nessun protocollo d'ascolto.

## Cosa citare (e dove nella mia tesi)
Citazioni copiate dal testo estratto e ricontrollate con grep; pagine stampate.
- "The sonic layer in Empty Room plays a counterpoint with the 3D visual." (p. 33) → §6.4: un caso dichiarato di contrappunto fra suono e immagine nello spazio. La frase però non spiega in che cosa consiste il contrappunto; il resto del testo descrive piuttosto un accordo (suoni attaccati agli oggetti, Monoliti che si seguono con la testa, p. 35). Utile come esempio di parola usata senza metodo, che la tesi deve definire.
- "what if we consider this 3d scene no more like a "game thing" where sound only deserves the visual like it does with cinema but rather as a new blank page, a new space for musical composition and spatialization." (p. 30) → §6.1 e §6.4: la stessa critica che la tesi fa al cinema (il suono al servizio dell'immagine), detta da una compositrice in VR.
- La forma legata all'ambiente: tre parti con durata, carattere spaziale e colore (p. 33, parafrasi della lista) → §6.3: un modello di come la forma musicale e lo spazio visivo si scrivono insieme. Nel caso di Greenwich il video è dato da altri; qui la compositrice disegna anche l'immagine.
- "The spatialization takes the visual 3D environment into consideration - playing, if necessary with the topology." (p. 31); e nella conclusione "spatialization structures closely set to the virtual 3D topology" (p. 37) → §6.2 di lato: il luogo (qui virtuale) decide lo spazio dei suoni.
- Sull'ascolto in movimento: la scena con 32 stem permette di muoversi in sei gradi di libertà, e gli autori scrivono che "we entirely get rid off any sweet spot" (p. 36) → §7.3 con cautela: vale per il binaurale con il tracciamento della testa, non per una sala di altoparlanti.
- La Parte 3, dove lo spazio sparisce di proposito: "In the end we loose completely the sense of space and distance." (p. 37) → §6.4 e §3.5: la perdita dello spazio usata come scelta drammaturgica.
- "where sound contributes at 99% to shape the sensation of space and the emotions going along with it." (p. 33) → solo come esempio di affermazione non misurata. Non va citato come dato.

## Metodo riusabile
- La "mappa di spazializzazione" disegnata prima e poi tradotta in posizioni di trasduttori virtuali in Unity (figg. 5 e 6, p. 34). È una forma di partitura spaziale, vicina alla scheda di posizioni degli schizzi del §5.6.
- La catena di oggetti contenuti uno nell'altro (file audio → oggetto virtuale → parametri del plugin → scena 3D → camera virtuale con uscita binaurale, pp. 35-36), letta con il concetto di oggetto sonoro digitale di Vaggione. Può servire al §2.6 per descrivere i livelli di un sistema a oggetti.
- La miscela di formati nella stessa scena (mono, stereo, stem binaurali e transaurali, ambisonico; p. 37).

## Come si collega al mio lavoro
*Empty Room* è un caso del filone compositivo ([[MOC_filone_compositivo]]) che tocca il problema del cap. 6: che cosa succede allo spazio del suono quando c'è un'immagine. Ma l'immagine qui non ha un fronte. In VR chi ascolta gira la testa e cammina, quindi manca il vincolo principale del §6.4 (lo schermo davanti, il fuori campo). È un contrasto utile: il cap. 6 lavora proprio sul fronte privilegiato. Rispetto all'opera di Greenwich (§6.3) cambia anche il rapporto di autorità. Webster compone suono e immagine insieme, mentre a Greenwich il video è di un altro. La parola "counterpoint" (p. 33) collega il testo al §6.4, ma il contrappunto non è definito né analizzato. Va letto con [[gillies2020frames]] (cinematic VR come pratica audiovisiva, tesi practice-led), [[rothe2019guidance]] (il suono che guida lo sguardo nel 360°) e [[knighthill2020]] (spazi audiovisivi). Il richiamo a Schaeffer e Chion (pp. 35-36) va con [[chion_schaeffer]] ([[MOC_film_music]]).

## Gap / limiti (spazio che lascio io)
- Nessuna analisi del brano: la forma è descritta in tre righe, il "contrappunto" non è spiegato.
- Nessuna prova d'ascolto: il riscontro di 4000 persone è raccontato, non misurato (pp. 34-35).
- Nessun fronte privilegiato: in VR lo spazio è tutto attorno e segue chi ascolta, quindi il problema del cinema non si pone.
- Lo spazio non nasce dal timbro: i suoni sono messi a mano sulla mappa e sugli oggetti. Il timbro come fonte dello spazio (cap. 5) non c'è.
- Testo scritto in fretta, con molti refusi e alcuni passaggi poco chiari (per esempio la descrizione del "sound object", pp. 35-36).

## Bibliografia utile da inseguire
- Vaggione, H. 1995, "Objets, représentations, opérations", *Ars Sonora* (p. 38, rif. 3): l'oggetto sonoro digitale come oggetto informatico (incapsulamento, ereditarietà, polimorfismo).
- Chion, M. 1993, *Le promeneur écoutant. Essai d'acoulogie*, Plume/Sacem (p. 38, rif. 6): la figura di chi ascolta camminando.
- Daniel, J. 2002 (tesi Paris 6 sulla rappresentazione dei campi acustici) (p. 38, rif. 4).
- La tesi di dottorato di Christine Webster a Paris 8 (CICM), in corso nel 2017 (p. 39): se esiste ora, è il seguito naturale.

## Note dell'agente (31 dic 2026)
Letto per intero. Tutte le citazioni testuali sono state cercate con grep sul testo estratto (senza -layout, righe riunite) e trovate alla pagina indicata; refusi dell'originale ("off", "loose") lasciati come sono. Unica avvertenza: la frase di p. 30 ("what if we consider this 3d scene...") nel PDF è spezzata fra le due colonne dalla nota 1 dopo "a new"; ho trovato le due parti separatamente sulla stessa pagina e le ho riunite. La lista delle tre parti (p. 33) e il riscontro del pubblico (p. 34) sono parafrasati.
