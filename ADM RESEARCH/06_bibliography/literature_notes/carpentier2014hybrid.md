---
title: "Hybrid Reverberation Processor With Perceptual Control"
authors: "Carpentier, Thibaut; Noisternig, Markus; Warusfel, Olivier"
year: 2014
venue: "Proc. 17th International Conference on Digital Audio Effects (DAFx-14), Erlangen, 1-5 set 2014, pp. 93-100; HAL hal-01107075; senza DOI (cercato con accademico.py cerca il 26 dic 2026: OpenAlex non dà DOI), quindi non in tesi.bib"
citekey: carpentier2014hybrid
strand: [standard, percettivo]
tags: [spatialization-tools, perceptual-eval]
status: letto
pdf: "https://hal.archives-ouvertes.fr/hal-01107075/file/dafx-hybrid.pdf (HAL, accesso aperto; scaricato il 26 dic 2026). Letto per intero, bibliografia compresa (9 pp.: copertina HAL più le 8 pp. DAFX-1...DAFX-8). Le pagine citate sono quelle degli atti: DAFX-1 = p. 93, DAFX-8 = p. 100."
related: ["[[carpentier2015spat]]", "[[carpentier2024orchestrating]]", "[[jot2021]]", "[[kuusinen2011perception]]", "[[garcia2015tools]]"]
---

# Carpentier, Noisternig e Warusfel 2014, il riverbero ibrido di Spat con controllo percettivo

*Nota dell'agente (26 dic 2026, pomeriggio). Serve al §5.4 (i nomi dei cursori del pannello, domanda del log ICST §152.7) e al cap. 6 (§6.2, la risposta all'impulso di un luogo come materiale).*

## In una frase
Un riverbero che usa la convoluzione con una risposta all'impulso misurata per le prime riflessioni e una rete di ritardi con retroazione (FDN) per la coda, tarata da sola sulla risposta misurata; poi le parti della risposta si controllano con i fattori percettivi di Spat.

## Tesi / risultato centrale
La convoluzione suona naturale ma si controlla poco: "A survey on available convolution-based reverberation rendering software and hardware devices shows that the control over the reverberation effect is, in general, limited to only a few low-level parameters." (p. 93). La FDN invece è flessibile ma poco credibile all'inizio della risposta. L'ibrido taglia la risposta al tempo di mescolamento (circa 200 ms nel caso di studio), stima il tempo di riverbero per frequenza e adatta la FDN, con un filtro di correzione spettrale nel punto di passaggio (pp. 94-96). Nel caso di studio (una grande sala industriale, RT medio circa 4,5 s) le curve di decadimento coincidono bene, con un errore di circa ±10% sotto 1,5 kHz (p. 96). Il risparmio di calcolo è "about 35% of cpu load compared to an optimized real-time convolution algorithm" (p. 97). Poi (§4, p. 97) la risposta convolta viene divisa in tre parti (diretto, prime riflessioni, cluster) più la coda, ognuna con un filtro a tre bande guidato dal modello percettivo.

## Cosa citare (e dove nella mia tesi)
- **Il controllo per assi percettivi.** "When the user manipulates the perceptual factors, the parameters of the filters are updated accordingly. This allows to smoothly modulate the acoustical quality of the IR by navigating along the different perceptual axes." (p. 97) → §5.4 e domanda §152.7: in Spat un cursore porta il nome di un effetto sentito e muove insieme molti parametri bassi.
- **Un nome, molti parametri.** "the so-called “source presence” factor controls “DirE” and creates a convincing effect of proximity or remoteness of the sound source by simultaneously adjusting the direct/early/cluster/late levels" (p. 97). → §5.4 (§152.7): è l'unico esempio di nome che il testo spiega. Vicinanza e lontananza vengono dal peso delle parti della risposta, non da un raggio.
- **Da dove vengono i nomi.** Gli assi vengono dalle prove d'ascolto IRCAM in sale europee: l'analisi INDSCAL "revealed a set of nine mutually independent perceptive descriptors for describing the room acoustic quality." (p. 97). → §5.4: un nome percettivo regge se dietro c'è una prova d'ascolto; il pannello di *timbro e spazio* non ce l'ha.
- **Il testo non dà l'elenco.** "An in-depth discussion of the set of descriptors is beyond the scope of this paper." (p. 97). → §5.4: per i nove nomi bisogna andare a Jullien 1995 e Kahle 1995 (rif. [37]-[40]) o a [[carpentier2015spat]], che li nomina.
- **I descrittori non sono semplici.** "most of the proposed descriptors require both a temporal and spatial weighting; some of them do also require a spectral weighting in order to obtain satisfactory results." (p. 97). → §5.4: un fattore percettivo non coincide con un parametro. Lo stesso vale per i cursori del pannello.
- **Il limite della prova d'ascolto.** "preliminary results indicate that listeners cannot distinguish sounds processed with the hybrid reverberator from those that have been convolved with the original IR. Anyway, more detailed listening experiments are needed to verify these early results." (p. 96). → §5.8 e cap. 6: l'affermazione percettiva poggia solo su ascolti informali (anche p. 97).
- **Tre bande bastano (secondo Kahle).** "Kahle [37] showed that controlling the reverberation time in three frequency bands covers the full range of perceptual attributes for a large set of room acoustic qualities." (p. 96). → §5.7: lega questo testo alla tesi di Kahle sulle sale, riassunta in [[kuusinen2011perception]] (pp. 16-18).
- **Da una risposta mono a un campo diffuso.** Le N uscite della FDN si possono sommare o distribuire "over several loudspeakers creating a convincing spatial diffuse field out of a mono IR." (p. 96). → §6.2: una risposta all'impulso presa in un luogo diventa una coda che si può spargere sugli altoparlanti di una sala d'ascolto.

## Metodo riusabile
Due idee. (1) Il nome del cursore segue l'effetto sentito e il cursore muove insieme più parametri bassi secondo un modello (qui: le energie ER0-ER3 della risposta, p. 97). (2) Per confrontare a orecchio, l'oggetto `spat.hybrid~` permette di passare fra convoluzione e FDN per la coda (p. 96). Per lo studio d'ascolto del §5.7 è lo stesso schema dell'A/B: stessa scena, un solo elemento cambiato.

## Come si collega al mio lavoro
La domanda del §152.7 è se i cursori del pannello si debbano chiamare *Rotation / Distance / Height* al posto di *Sx/Dx / Dietro/Davanti / Elevazione*. Questo testo mostra la via di Spat: nomi di effetti sentiti ("source presence"), ricavati da prove d'ascolto e collegati a molti parametri. Il pannello è diverso. I suoi nomi descrivono operazioni geometriche, non effetti misurati con ascoltatori. In più il log (§152.1, punto 5, e §152.4) dice che nel pannello la distanza agisce come guadagno dell'encoder (6-13 dB), mentre in Spat la presenza della sorgente pesa diretto, prime riflessioni, cluster e coda insieme. Quindi chiamare *Distance* il cursore è onesto come nome di operazione; chiamarlo "presenza" o "vicinanza" prometterebbe un effetto che nessuno ha misurato. Proposta da discutere con Lorenzo, non decisa: nomi geometrici nel pannello, e il nome percettivo solo dopo lo studio d'ascolto. Per il cap. 6 il testo dà un precedente tecnico per portare una risposta misurata dentro una sala con più altoparlanti, con un controllo che non rompe la naturalezza della convoluzione. Va accanto a [[carpentier2015spat]] (i nove fattori nominati), [[carpentier2024orchestrating]] e [[jot2021]].

## Gap / limiti (spazio che lascio io)
- Solo ascolti informali: nessuna prova formale, nessun numero di ascoltatori (pp. 96-97).
- Un solo caso di studio con una risposta commerciale (p. 96); nessuna sala da concerto, nessuna musica analizzata.
- Il modello statistico esclude decadimenti non esponenziali, eco a sfarfallio e riverberi a molla (p. 98).
- Risposta mono, uscita mono o multicanale; l'estensione alle risposte direzionali (DRIR) e all'Ambisonics è solo annunciata (pp. 98-99).
- Il controllo percettivo riguarda la sala e la presenza della sorgente, non la posizione della sorgente né il timbro del suono. Nessun legame con il materiale musicale.

## Bibliografia utile da inseguire
- Kahle 1995, tesi di dottorato (Le Mans), rif. [37]; Jullien 1995, "Structured model for the representation and the control of room acoustic quality" (ICA, Trondheim), rif. [38]; Kahle e Jullien 1994 e 1995, rif. [39]-[40]: l'origine dei nove fattori.
- Jot e Chaigne 1991, "Digital delay networks for designing artificial reverberators" (AES 90), rif. [4].
- Välimäki et al. 2012, "Fifty years of artificial reverberation" (IEEE TASLP 20(5)), rif. [1].
- Lindau et al. sul tempo di mescolamento percettivo, rif. [33] (titolo nella bibliografia del PDF).
- Carpentier, Szpruch, Noisternig e Warusfel 2013, "Parametric control of convolution-based room simulators" (ISRA, Toronto), rif. [43].

## Note dell'agente (26 dic 2026, pomeriggio)
Letto per intero dal PDF HAL (testo estratto con pdftotext): introduzione, metodo (§2), risultati (§3), controllo percettivo (§4), conclusioni (§5) e bibliografia. Tutte le citazioni sono state controllate sul testo estratto. Nessun DOI trovato (`accademico.py cerca`), quindi il testo non entra in `tesi.bib`. Il testo non elenca i nove fattori percettivi: dice solo "source presence" e "DirE". I nomi degli altri vanno presi da [[carpentier2015spat]] o dalle fonti di Jullien e Kahle.
