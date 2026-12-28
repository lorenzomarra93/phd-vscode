---
title: "SHroom: A Python Framework for Ambisonics Room Acoustics Simulation and Binaural Rendering"
authors: "Gayer, Yhonatan; Rafaely, Boaz"
year: 2026
venue: "Preprint arXiv:2603.27342v2 [eess.AS], 25 settembre 2026 (Ben Gurion University of the Negev); articolo breve su un software, con le sezioni tipiche di una rivista di software aperto (Statement of Need, State of the Field, Software Design, Research Impact Statement). DOI 10.48550/arxiv.2603.27342"
citekey: gayer2026shroom
doi: "10.48550/arxiv.2603.27342"
strand: [standard]
tags: [python-tool, binaural, spatialization-tools]
status: letto
pdf: "arXiv, accesso aperto: https://arxiv.org/pdf/2603.27342 (versione v2, scaricata il 28 dic 2026, 4 pp.). Letto per intero, bibliografia compresa. Le pagine citate sono quelle stampate, 1-4, che coincidono con le pagine del PDF. Codice: https://github.com/Yhonatangayer/shroom (non aperto)."
related: ["[[zotter2019ambisonics]]", "[[politis2026generalised]]", "[[qiu2025audiovisual]]", "[[MOC_standard_tecnici]]"]
---

# Gayer e Rafaely 2026, SHroom: dalla stanza simulata all'ascolto in cuffia in un solo pacchetto

*Nota dell'agente (28 dic 2026, pomeriggio). Serve al §2.6 (strumenti e dati: pipeline Python); di lato al §6.2 (il luogo impresso nel suono con le risposte all'impulso).*

## In una frase
Una libreria Python aperta (`pip install pyshroom`) che fa tutta la catena dell'ambisonia per la ricerca: simula una stanza, calcola la risposta all'impulso ambisonica, la rende in binaurale, ruota la testa, simula schiere di microfoni e codifica in ambisonia.

## Tesi / risultato centrale
Il punto di partenza è un flusso tipico: "A typical study simulates a room, renders what a listener or a microphone array would capture in it, and processes those signals in the SH domain." (p. 1). Gli strumenti esistenti coprono solo pezzi di questo flusso, così "researchers bridge them with ad-hoc code that is hard to reproduce and compare." (p. 1). Secondo gli autori "no toolbox is currently available which offers this wide range of computations" (p. 2; la Tabella 1, p. 3, confronta nove strumenti). SHroom mette tutto attorno a un solo tipo di dato: "every step operates on one shared signal type through one processing interface, so a simulated room flows through the complete chain without format conversions." (p. 1). Usa il motore a sorgenti immagine di pyroomacoustics e calcola la risposta ambisonica "about 3× faster for SH orders 4 to 12" (p. 1), con lo stesso risultato a meno di un errore relativo di 6×10⁻⁸ (p. 2).

## Cosa citare (e dove nella mia tesi)
- **Il codice di raccordo è il punto debole.** "researchers bridge them with ad-hoc code that is hard to reproduce and compare." (p. 1). → §2.6: lo stesso argomento vale per la pipeline della tesi. Un formato unico fra i passi (qui il `SpatialSignal`, per la tesi l'ADM) rende il lavoro ripetibile e confrontabile.
- **Un solo tipo di dato, un'interfaccia sola.** Ogni modulo "accepts and returns the same object and checks the domain it needs rather than assuming it." (p. 2). → §2.6: un modello di progetto per gli strumenti Python della tesi, dove ogni regola dovrebbe ricevere e restituire la stessa scena.
- **I limiti dichiarati.** "SHroom supports shoebox rooms and the image-source method only" (p. 2) e il programma "rejects ray_tracing=True instead of silently ignoring it" (p. 2). Le posizioni delle sorgenti immagine sono casuali per default "to reduce the metallic sound of the sparse late field" (p. 2). → §6.2: una stanza simulata così è una scatola rettangolare. Va bene per la ricerca sugli algoritmi, meno per imprimere un luogo vero nel suono; per quello servono risposte misurate, come in [[qiu2025audiovisual]].
- **Uso dichiarato dell'IA generativa.** "Generative AI tools were used to assist with software documentation, code refactoring, and the preparation of this paper" (p. 3). → §2.7 e `dichiarazione_IA.md`: un esempio recente di dichiarazione sull'uso dell'IA in un lavoro tecnico, utile come confronto per la dichiarazione della tesi.

## Metodo riusabile
- Il controllo di correttezza contro un riferimento indipendente (p. 2): stessa sorgente, stesso motore, confronto numerico con pyroomacoustics e con un codice MATLAB per il codificatore BSM. Un modello per verificare uno strumento della tesi contro un risultato noto.
- La catena di test (p. 3): 212 test in integrazione continua, su Python 3.9-3.13. Un livello di cura del software da citare come termine di paragone per il §2.6.
- La `ProcessorChain` (p. 2) che riduce una serie di passi a un solo filtro, facendo passare un impulso unitario nella catena una volta.

## Come si collega al mio lavoro
La tesi usa una pipeline Python che scrive metadati ADM e li manda a renderer diversi (§2.6). SHroom lavora sul lato opposto: non la scena a oggetti, ma il campo sonoro ambisonico e il suo ascolto in cuffia. Il legame è nel modo di costruire lo strumento. Un tipo di dato unico, un'interfaccia sola e limiti dichiarati (pp. 1-2) sono le stesse scelte che rendono controllabile una pipeline di regole. Per il §6.2 è uno strumento possibile per simulare una stanza e ascoltarla in binaurale prima di avere una risposta misurata. Per l'ambisonia di fondo resta [[zotter2019ambisonics]]; per la codifica dalle schiere di microfoni il testo rimanda a lavori del gruppo di Rafaely e a McCormack et al. 2022 (rif. [9]).

## Gap / limiti (spazio che lascio io)
- Testo di quattro pagine su un software. Nessuna prova d'ascolto, nessun dato sulla percezione.
- Solo stanze a scatola e metodo delle sorgenti immagine (p. 2). Niente ray tracing, niente sale vere.
- Niente audio a oggetti, niente metadati, niente ADM. Nessuna parola su musica o composizione.
- Pensato per la ricerca sugli algoritmi (VR, teleconferenze, apparecchi acustici, p. 1), non per la produzione.
- Il dato sui download ("about 1,000 times", pp. 2-3) è una misura d'uso, non di qualità.

## Bibliografia utile da inseguire
- Scheibler, Bezzam e Dokmanić 2018, pyroomacoustics (ICASSP, rif. [1]): il motore su cui SHroom poggia.
- McCormack e Politis 2024, Spatial_Audio_Framework (SAF, rif. [5]): la base dei plug-in SPARTA.
- Hold 2025, spaudiopy (rif. [7]).
- Schörkhuber, Zaunschirm e Höldrich 2018, resa binaurale ambisonica con MagLS (DAGA, rif. [12]).
- McCormack et al. 2022, codifica ambisonica parametrica da schiere qualsiasi (IEEE/ACM TASLP, rif. [9]).
- Lübeck et al. 2020, *JAES*, valutazione percettiva dei rimedi al sottocampionamento spaziale nel binaurale (rif. [14]).

## Note dell'agente (28 dic 2026, pomeriggio)
Letta per intero dal PDF di arXiv, versione v2 (testo estratto con pdftotext). Tutte le citazioni sono state controllate sul testo estratto, con la pagina. Era una voce `da-leggere` di `tesi.bib` del cap. 2 (capitoli 2,6).
