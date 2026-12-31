---
title: "Exploring sound installation reactivity: Acoustic niches in public space"
authors: "Fraisse, V.; Schütz, N.; Vincent, C.; Wanderley, M. M.; Guastavino, C.; Misdariis, N."
year: 2025
venue: "Proceedings of Meetings on Acoustics 58, 022002 (2025), International Symposium on Music and Room Acoustics (ISMRA 2025), New Orleans; doi:10.1121/2.0002189"
citekey: fraisse2025exploring
strand: [compositivo, percettivo]
tags: [rules-as-composition, spectral-descriptors, perceptual-eval]
status: letta
pdf: "Versione depositata su HAL (hal-05504062v1, CC BY 4.0, https://hal.science/hal-05504062/document): copertina HAL + 13 pagine dell'articolo POMA. Il link dell'editore (pubs.aip.org) restituiva una pagina HTML e non il PDF. Scaricato e letto per intero il 31 dic 2026, didascalie, tabella e bibliografia comprese; le figure sono immagini e ho letto solo le didascalie. Pagine: quelle stampate in fondo all'articolo ('Page 1-13'), cioè pagina del PDF HAL meno uno."
related: ["[[fraisse2026]]", "[[fraisse2022]]", "[[fraisse2022experiencing]]", "[[MOC_filone_compositivo]]", "[[MOC_percettivo]]"]
---

# Fraisse, Schütz et al. 2025, come si costruisce la reattività di Niches Acoustiques

*Nota dell'agente (31 dic 2026). Voce `da-leggere` del cap. 6 dal 3 dic. È l'articolo di metodo che precede i risultati di [[fraisse2026]] (npj Acoustics 2026): qui ci sono la costruzione degli scenari, le formule dei filtri, i parametri scelti dall'artista e i due studi pilota. I risultati non ci sono: "Results of the study will be presented in a forthcoming publication." (p. 3).*

## Riferimento completo
Fraisse, V., Schütz, N., Vincent, C., Wanderley, M. M., Guastavino, C. e Misdariis, N. (2025). Exploring sound installation reactivity: Acoustic niches in public space. *Proceedings of Meetings on Acoustics*, 58, 022002 (13 pp.). International Symposium on Music and Room Acoustics (ISMRA 2025), New Orleans, 24-28 maggio 2025. https://doi.org/10.1121/2.0002189. McGill (Schulich School of Music, School of Information Studies, CIRMMT); STMS IRCAM-CNRS-SU; ETH Zurigo (p. 1).

**Discrepanze con i metadati.** In `tesi.bib` la voce è `@misc` con `pages = {022002--022002}`, senza rivista. Meglio `@article` (o `@inproceedings`) con `journal = {Proceedings of Meetings on Acoustics}`, volume 58, numero articolo 022002 (13 pagine). Il `number = {1}` non compare nel PDF: da verificare. Autori, titolo, anno e DOI coincidono. Il link `oa` dell'editore non dà il PDF a uno scaricamento diretto; la copia aperta è su HAL (hal-05504062).

## In una frase
Il metodo di laboratorio per provare come la composizione di *Niches Acoustiques* (Nadine Schütz, piazzale del nuovo Tribunale di Parigi) reagisce al suono del luogo: sei scenari d'ascolto montati da registrazioni HOA, tre modi di reazione (seguita, inversa, regolata dall'artista) tradotti in inviluppi e filtri, due studi pilota.

## Tesi / risultato centrale
- **La nicchia acustica come idea di composizione.** Dalla bioacustica (Krause) e dagli studi urbani (Augoyard e Torgue) viene la definizione: "an occurrence of a sound emission at the moment that is the most favorable and that offers a particularly [well-adapted place for its expression]" (p. 2, citazione di Augoyard e Torgue 2006). L'installazione vuole rendere operativa questa idea reagendo all'ambiente.
- **Reattività, non interattività.** La reattività risponde alle condizioni esterne; l'interattività implica un'azione reciproca con chi usa l'opera (p. 2, parafrasi). L'intenzione: "The integration of reactivity into the sound installation stems from the artistic intention to compose with and within the existing environment, taking into account not only spatial features but also the acoustic and semantic characteristics of all surrounding sonic phenomena." (p. 2).
- **Due scale di tempo.** Composizioni diverse per scenari diversi (ora del giorno, giorno della settimana, uso del luogo) e, dentro ogni composizione, reazione in tempo reale allo spettro e al livello del fondo (p. 2).
- **Molti fondi, non uno solo.** "the concept of acoustic niches calls for considering compositions as reacting temporally and spectrally to the pre-existing soundscape, therefore requiring different baseline soundscapes to fully explore this reactivity." (p. 4). Due campagne di registrazione (primavera 2021, 18 punti; primavera 2022, 8 punti) con Eigenmike 32 e fonometro a 1,3 m (p. 5). Da qui sei anelli di 3'10" con una breve narrazione ciascuno: ora di punta, pausa pranzo, dopo il lavoro, mattina tranquilla del fine settimana, assembramento, cantiere (tab. 1, p. 7). Gli anelli sono montati a orecchio dal primo e dal secondo autore insieme, togliendo per esempio la voce intelligibile (pp. 5-6).
- **Il luogo nel suono simulato.** La composizione (mono) è auralizzata con EVERTims: "The auralization involves a combination of image source beamforming with the aid of a 3D model of the space and reverberation using a Feedback Delay Network" (p. 3). Riproduzione su cupola di 24 altoparlanti nello Studio 4 dell'IRCAM, fondo abbassato di 4 dB rispetto ai livelli misurati sul posto (p. 3).
- **Due strati di composizione.** Dopo lo studio precedente l'artista aggiunge un fondo continuo: "a stable, cohesive middleground layer—composed from recorded natural sound textures such as rustling foliage—acts as a perceptual ‘glue’, while a foreground layer features emergent, salient sound events" (p. 7).
- **Tre reattività.** Seguita (la musica segue l'andamento del fondo), inversa (occupa le nicchie, cioè fa il contrario), artistica (regolata per scenario e per strato) (p. 8). Temporale: media mobile RMS su finestre di 2 s trasformata in inviluppi di volume in Reaper via Python, con un ritardo Δt (pp. 8-9, eq. 1-5). Spettrale: equalizzatore statico a 12 bande calcolato dai livelli per bande del fondo, guadagni positivi (seguita) o negativi (inversa) (pp. 9-10, eq. 6-7). Nella reattività artistica "the reactivity is curated to the nuances of the scenarios and the compositions, considering not only spectrotemporal parameters but also semantic features." (p. 8).
- **Le scelte dell'artista.** Intensità più alte per la reattività seguita (nt = 3, nf = 3) che per l'inversa (nt = 2, nf = 4). L'artistica combina i versi in modo incrociato: primo piano con filtri temporali inversi e spettrali seguiti, strato intermedio con filtri temporali seguiti e spettrali inversi (p. 10). Ritardo di 2 s per le reattività automatiche, di 4 s per l'artistica, "following an intention from the artist to make reactivity less seamless in this second case." (p. 11).
- **Studi pilota.** Il primo (6 persone, un solo scenario) "revealed minimal differences across conditions" (p. 11): le condizioni spettrali e temporali vengono fuse. Il secondo (3 persone, 5 scenari) mostra stanchezza d'ascolto; si arriva a 3 scenari × 5 condizioni = 15 prove (p. 11).
- **Contributo dichiarato.** "Overall, the contributions from this paper are chiefly methodological" (p. 12).

## Cosa citare (e dove nella mia tesi)
Citazioni copiate dal testo estratto e ricontrollate con grep pagina per pagina; pagine stampate dell'articolo.
- "The integration of reactivity into the sound installation stems from the artistic intention to compose with and within the existing environment, taking into account not only spatial features but also the acoustic and semantic characteristics of all surrounding sonic phenomena." (p. 2) → §6.1 e §6.2: un'artista che dichiara di comporre "con e dentro" il luogo. È la freccia inversa detta da chi compone, non da chi misura.
- "the concept of acoustic niches calls for considering compositions as reacting temporally and spectrally to the pre-existing soundscape, therefore requiring different baseline soundscapes to fully explore this reactivity." (p. 4) → §6.2: il luogo non è un fondo fisso ma una serie di stati. Vale anche per l'opera di Greenwich (§6.3): il "luogo" di un video cambia di scena in scena.
- "following an intention from the artist to make reactivity less seamless in this second case." (p. 11) → §6.2 e §7.5: anche dentro una regola automatica l'artista sceglie di far sentire la regola. È il corrispettivo, sul piano del tempo, del "segno" (contraddizione voluta) della regola timbro → spazio del cap. 5.
- La combinazione incrociata della reattività artistica (primo piano: temporale inversa e spettrale seguita; strato intermedio: il contrario; p. 10) → §5.3 e §6.2: accordo e contraddizione non sono una scelta unica per tutto il brano, ma una scelta per strato e per parametro.
- "each composition was designed for a scenario reflecting specific time periods and activities on-site and is not relevant for others." (p. 12) → §2.5 e §6.5: perché un disegno fattoriale pulito non è possibile quando le composizioni sono vere. Un limite che vale anche per il cap. 6.

## Metodo riusabile
- **Scenari con narrazione.** Montare pochi anelli rappresentativi del luogo e dare a ciascuno due righe di contesto d'ascolto (tab. 1, p. 7). Riprendibile per un ascolto delle versioni dell'opera di Greenwich (§6.3), dove la "narrazione" è già la scena del video.
- **Dal fondo ai filtri.** RMS mobile → inviluppo, livelli per bande → equalizzatore, con un segno + o − per seguire o contraddire (pp. 8-10). Lo schema è semplice e si può rifare in Python. È un modo concreto di trasformare il luogo (o la colonna del film) in una regola che agisce sul suono composto.
- **Parametri scelti dall'artista a orecchio e annotati.** Intensità e ritardi provati su una griglia piccola (nt ∈ {1, 2, 3}, nf ∈ {2, 3, 4, 6}, Δt ∈ {2, 4, 6} s) e poi fissati (pp. 10-11). Un buon modello per il registro delle decisioni (§5.5).

## Come si collega al mio lavoro
**È un precedente e un appoggio per il §6.2.** Il luogo entra nel suono composto in due modi: come acustica (auralizzazione con modello 3D del piazzale) e come regola (lo spettro e il livello del fondo filtrano la composizione). Il secondo modo è quello che interessa di più: è una regola come quelle dei capitoli 4 e 5, con un ingresso diverso (il luogo invece del timbro). La coppia seguita / inversa corrisponde alla coppia accordo / contraddizione della tesi, già notata in [[fraisse2026]]. Questo articolo aggiunge due cose rispetto alla nota del 2026. Primo, mostra nel dettaglio *come* la regola è costruita, con formule e parametri, e quindi come si potrebbe rifare. Secondo, mostra che la versione "artistica" non è il contrario della regola ma una regola più fine: versi diversi per strato e per parametro, ritardo scelto perché la reazione si senta (p. 11). Questo sostiene l'idea che progettare la regola è comporre (§7.5, [[MOC_filone_compositivo]]).

Il limite rispetto alla tesi resta lo stesso di [[fraisse2022]] e [[fraisse2026]]: il luogo entra nello spettro e nel livello, non nella posizione. I quattro pali dell'installazione sono fissi; la direzione dei suoni composti non reagisce al luogo. E non c'è nessuna immagine.

## Gap / limiti (spazio che lascio io)
- Nessun risultato: solo metodo e piloti con 6 e 3 persone (p. 11).
- Filtri spettrali statici per scenario: si assume che lo spettro medio del fondo cambi poco (p. 9).
- La reattività è simulata offline in Reaper, non in tempo reale (pp. 8-9).
- Lo spazio non è una variabile: la posizione dei suoni non dipende dal luogo.
- Nessuna immagine, nessuna musica applicata.
- Composizioni mono auralizzate: la parte spaziale della composizione è decisa dal modello del luogo, non dall'artista.

## Bibliografia utile da inseguire
- Fraisse, V., Schütz, N., Wanderley, M. M., Guastavino, C. e Misdariis, N. 2024, "Using Soundscape Simulation to Evaluate Compositions for a Public Space Sound Installation", *JASA* 156: 1183-1201, doi:10.1121/10.0028184 (p. 12, rif. 3). Lo studio precedente con gli schizzi non reattivi.
- Fraisse, V., Wanderley, M. M., Misdariis, N. e Guastavino, C. 2024, "Designing Sound for Public Spaces Through a Research-Creation Collaboration Framework", DRS 2024, doi:10.21606/drs.2024.1083 (p. 13, rif. 11).
- Krause, B. 1993, "The niche hypothesis", *Soundscape Newsletter* 06: 1-5 (p. 13, rif. 8).
- Augoyard, J.-F. e Torgue, H. 2006, *Sonic Experience: A Guide to Everyday Sounds* (p. 13, rif. 9).
- Poirier-Quinot, D., Katz, B. F. G. e Noisternig, M. 2017, "EVERTims: Open source framework for real-time auralization in architectural acoustics and virtual reality", DAFx-17 (p. 13, rif. 16).
- Fraisse, V., Montambault, C., Wanderley, M. M. e Guastavino, C., "Bringing the coastline to the city: Laboratory evaluation of urban soundscapes in the presence of ambient sound art", *Music & Science* (inviato; p. 13, rif. 18).
