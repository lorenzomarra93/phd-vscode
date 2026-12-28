---
title: "Coordinate conversions in audio metadata for next-generation audio"
authors: "Iwasaki, Taishi; Kubo, Hiroki; Oode, Satoshi"
year: 2024
venue: "Acoustical Science and Technology 46(1), pp. 38-42 (Acoustical Society of Japan), nota tecnica di NHK. DOI 10.1250/ast.e24.77. Sul PDF il fascicolo è \"46, 1 (2025)\"; tesi.bib e OpenAlex danno 2024 (pubblicazione anticipata su J-STAGE il 14 settembre 2024)"
citekey: iwasaki2024coordinate
doi: "10.1250/ast.e24.77"
strand: [standard]
tags: [ADM, object-based, renderer-agnostic, perceptual-eval]
status: letto
pdf: "PDF dell'editore, accesso aperto (CC BY-ND 4.0): https://www.jstage.jst.go.jp/article/ast/46/1/46_e24.77/_pdf (scaricato il 28 dic 2026, 5 pp.). Letto per intero, bibliografia compresa. Le pagine citate sono quelle stampate, 38-42 (pagina stampata = pagina del PDF + 37). Nel testo estratto i segni meno delle coordinate si perdono: i valori numerici con segno vanno controllati sul PDF prima di citarli."
related: ["[[itu_bs2076]]", "[[itu_bs2051]]", "[[zbyszynski2023admosc]]", "[[herre2015mpegh]]", "[[MOC_standard_tecnici]]"]
---

# Iwasaki, Kubo e Oode 2024, passare da coordinate polari a cartesiane nei metadati ADM

*Nota dell'agente (28 dic 2026, pomeriggio). Serve al §2.2 (l'audio a oggetti e i metadati ADM) e al §2.6 (strumenti e dati: ADM e ADM-OSC); di lato al §4.8.*

## In una frase
Tre ricercatori di NHK propongono un modo nuovo di convertire le posizioni degli oggetti fra coordinate polari e cartesiane nei metadati ADM, valido per ogni disposizione di altoparlanti, e lo provano con 14 tecnici del mix.

## Tesi / risultato centrale
Un oggetto ADM ha una posizione scritta in due modi possibili. In polare (azimut, elevazione, distanza) il renderer "egocentrico" tiene la direzione rispetto a chi ascolta. In cartesiano (x, y, z in un cubo da -1 a 1) il renderer "allocentrico" tiene il posto rispetto agli altoparlanti della sala (p. 38). Il passaggio fra i due non è geometria semplice: "the general geometrical conversion between polar and Cartesian coordinates is not applicable for NGA." (p. 38). Il metodo della norma ha un limite: "The existing coordinate conversion specified in Rec. ITU-R BS.2127 depends on the specific loudspeaker layout." (p. 38). Gli autori dividono le pareti del cubo in settori a partire dagli altoparlanti che esistono davvero (pp. 38-39). Così un altoparlante in polare finisce nel suo posto atteso in cartesiano anche in 22.2 e in 7.1.4 (Fig. 1-2, p. 40). Nella prova d'ascolto il nuovo metodo vince o pareggia quasi sempre: "the scores for the proposed method were higher than or nearly the same as those for the existing method except for position 13 in the 7.1.4 layout." (p. 41).

## Cosa citare (e dove nella mia tesi)
- **La norma presuppone un impianto.** "This existing method assumes a 5.1.4 loudspeaker layout" (p. 38); per altre disposizioni "the method may result in unexpected conversions for other loudspeaker layouts such as 22.2 and 7.1.4." (p. 38). → §2.2: l'ADM si presenta come formato indipendente dall'impianto, ma una parte della resa dipende ancora da un impianto preciso. È un limite concreto della promessa "scrivi una volta, rendi ovunque".
- **Due modi di dire dove sta un suono.** Il renderer allocentrico "requires mapping loudspeakers to the surface of a normalized Cartesian cube representing a listening room." (p. 38). → §2.2 e §2.6: una posizione cartesiana parla della sala, una polare parla di chi ascolta. Per una regola che scrive posizioni nell'ADM, la scelta del sistema di coordinate è già una scelta di senso. Domanda per il §4.8: le regole della pipeline scrivono in polare o in cartesiano, e perché?
- **Anche la pratica si discosta dalla norma.** Nella prova la mappa del 22.2 è "different from that specified in Rec. ITU-R BS.2127", "in accordance with the actual 22.2 multi-channel audio productions" (p. 40; "ITU-R" va a capo nel PDF, controllato con `pdftotext -layout`). → §2.2: le produzioni reali di NHK non seguono la norma alla lettera. Dato utile per dire che lo standard e l'uso non coincidono.
- **Il prossimo passo è la produzione.** "Future work should consider practical applications in production workflows, including coordinate conversions in audio metadata for multi-site live production and international program exchange." (p. 41). → §2.6: lo scambio dei metadati fra studi resta un problema aperto anche per un broadcaster.

## Metodo riusabile
- La prova d'ascolto (pp. 40-41): doppio cieco, quattro stimoli con riferimento nascosto, scala di danno a cinque gradi da 0 a 100, 14 tecnici del mix, sala conforme a BS.1116 (tempo di riverbero 0,38 s a 500 Hz), altoparlanti a 3 m, tre suoni mono (rumore bianco, voce femminile inglese, taiko), 13 posizioni, metadati ADM resi con il renderer ITU (pp. 40-41). È un modello pulito per chiedere "si sente una differenza di posizione?" fra due versioni della stessa scena. Si può adattare al §5.7 quando si confronta la stessa scena scritta in due modi.
- L'idea di costruire la mappa a partire dagli altoparlanti presenti (pp. 38-39) è un esempio di regola che legge l'impianto prima di scrivere la posizione.

## Come si collega al mio lavoro
La tesi scrive lo spazio come metadati ADM ([[itu_bs2076]]) e lo manda a renderer diversi. Questa nota tecnica mostra che anche un dato semplice come una posizione cambia senso a seconda del sistema di coordinate e dell'impianto. Per il §2.2 è un punto in più contro l'idea che l'audio a oggetti sia neutro rispetto alla sala: la stessa scena dà posizioni diverse in 5.1.4, 7.1.4 e 22.2 se la conversione segue la norma (p. 38). Per il §2.6 lega l'ADM al lavoro di [[zbyszynski2023admosc]] (posizioni spedite in tempo reale) e alle disposizioni di [[itu_bs2051]], che il testo usa per i due impianti della prova (p. 40). Vicino anche a [[herre2015mpegh]] per l'audio di nuova generazione nella televisione.

## Gap / limiti (spazio che lascio io)
- Solo posizioni statiche di suoni mono. Nessun movimento, nessuna estensione, nessuna musica.
- Solo il piano tecnico della localizzazione e della chiarezza (p. 40). Nessuna domanda su che cosa la posizione fa al senso o alla forma.
- Il testo non riporta medie numeriche, solo boxplot e valori p (Fig. 3, p. 41). Pochi dati per citare un effetto preciso.
- Le posizioni alte (09, 12, 13) vanno peggio: gli autori lo legano a "the reduced accuracy of sound image localization" (p. 41), senza provarlo.
- Nota breve, cinque pagine. Niente sul cinema né sulla composizione.

## Bibliografia utile da inseguire
- Rec. ITU-R BS.2127, il renderer ADM (rif. [5] e [10]); manca una nota propria, la norma compare in [[itu_bs2076]] e [[zbyszynski2023admosc]].
- Report ITU-R BS.2466-1, guida all'uso del renderer ADM (rif. [4]): da cercare, distingue renderer egocentrico e allocentrico.
- Rec. ITU-R BS.2051-3, i sistemi di altoparlanti (rif. [8]): nota [[itu_bs2051]].
- Sugimoto, Ono e Kitajima 2021, *IEEE Trans. Broadcast.*, altoparlante di controllo per il multicanale (rif. [7]).

## Note dell'agente (28 dic 2026, pomeriggio)
Letta per intero dal PDF di J-STAGE (testo estratto con pdftotext). Tutte le citazioni sono state controllate sul testo estratto, con la pagina stampata. Era una voce `da-leggere` di `tesi.bib` del cap. 2 (capitoli 2,4). Presa al posto di Geier, Carpentier e Noisternig 2017, Lee 2026 e Seddon 2026, che hanno già una nota (`geier2017software`, `lee2026`, `seddon2026adventures`).
