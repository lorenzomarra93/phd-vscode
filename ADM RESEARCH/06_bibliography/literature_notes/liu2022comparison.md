---
title: "Comparison and Analysis of Timbre Fusion for Chinese and Western Musical Instruments"
authors: "Liu, Jingyu; Wang, Shuang; Xiang, Yanyin; Jiang, Jian; Jiang, Yujian; Lan, Jing"
year: 2022
venue: "Frontiers in Psychology 13: 878581, pubblicato il 7 luglio 2022 (sezione Human-Media Interaction); doi:10.3389/fpsyg.2022.878581. Communication University of China, Pechino. Revisori: Sven-Amin Lembke e Sushen Rameshpant Gulhane."
citekey: liu2022comparison
strand: [percettivo]
tags: [spectral-descriptors, perceptual-eval]
status: letto
pdf: "https://www.frontiersin.org/articles/10.3389/fpsyg.2022.878581/pdf (Frontiers, versione editoriale, CC BY); scaricato il 2 gen 2027. 26 pagine PDF. L'articolo ha solo il numero 878581: le pagine citate sono quelle del PDF, che coincidono con i numeri stampati in fondo a ogni pagina (1-26). Testo estratto con pdftotext. Letto per intero, bibliografia compresa; formule e figure solo nel testo che le commenta. Le tabelle dell'appendice (Tabelle 1-32 e Figure 1-9 dell'Appendix) sono nel materiale supplementare, che non ho scaricato."
related: ["[[tardieu2012]]", "[[lembke2017acoustical]]", "[[peeters2011]]", "[[kazazis2022interval]]", "[[MOC_percettivo]]"]
---

# Liu et al. 2022: la fusione dipende dall'inviluppo, non dalla tradizione dello strumento

*Nota dell'agente (2 gen 2027, giro del mattino). Per §5.2 e §5.3. Voce `da-leggere` del cap. 5, aggiunta il 13 dic 2026 dai citanti di Tardieu 2012.*

**Metadati.** Autori, titolo, rivista, volume, anno e DOI corrispondono a `tesi.bib`. Il campo `pages` ha la forma `878581--878581`: basta il numero d'articolo `878581` (26 pagine).

## In una frase
Trentadue ascoltatori cinesi giudicano 518 coppie di strumenti (259 cinesi, 259 occidentali, da librerie di campioni) su quattro scale: fusione, segregazione, ruvidezza e gradevolezza; gli autori ne cercano i fattori con l'analisi della varianza e poi predicono la fusione da 45 descrittori con regressione, random forest e percettrone multistrato.

## Tesi / risultato centrale
Il fattore che conta è l'inviluppo temporale, non il tipo di strumento. Due strumenti sostenuti (S + S) fondono di più; uno sostenuto e uno non sostenuto (S + N) fondono di meno; due non sostenuti (N + N) stanno in mezzo (pp. 10-12). L'ordine è lo stesso per strumenti cinesi e occidentali. La segregazione segue l'ordine opposto (pp. 12-14). La fusione e la segregazione sono quasi lo stesso giudizio rovesciato (r = −0,945; tabella 2, p. 18).

Sui descrittori il risultato si divide. Per le coppie occidentali la brillantezza nuoce alla fusione, come in Sandell 1995. Per le coppie cinesi la aiuta (p. 22). In entrambi i gruppi l'energia armonica aiuta la fusione e l'energia di rumore la danneggia (p. 22). Gli autori spiegano così la fusione debole delle corde pizzicate cinesi: l'attacco dell'unghia o del plettro porta molto rumore (p. 22).

I modelli predicono poco. Il migliore (percettrone) spiega il 46,4% della varianza su tutte le coppie, il 57,3% sulle cinesi, il 44,3% sulle occidentali (tabella 5, p. 22; p. 23). Il tempo d'attacco non entra nel modello lineare, contro gli studi precedenti; gli autori lo attribuiscono agli stimoli melodici (p. 24).

## Cosa citare (e dove nella mia tesi)
Citazioni copiate dal testo estratto e ricontrollate con una ricerca esatta, pagina per pagina; pagine del PDF (uguali a quelle stampate).
- "the higher the similarity of timbre, the higher the fusion, and the lower the segregation, and vice versa" (p. 23) → §5.2 e §5.3: la premessa della regola "timbri vicini, posti vicini". È detto per sintesi di tre studi (Tardieu e McAdams 2012, Lembke et al. 2019, Fischer et al. 2021) e della loro analisi delle preferenze; non è una misura di distanza fra i due suoni.
- "The brighter timbre of the dyad, the better the degree of fusion is. This is opposite to the experimental results of Sandell (1995)." (p. 22) → §5.2 e §5.8: la stessa grandezza (la brillantezza) può spingere la fusione in direzioni opposte secondo il repertorio. Un avviso per la regola di §5.3: il verso del rapporto fra descrittore e fusione non è universale.
- "The fusion mentioned in this manuscript does not refer to the composer’s orchestration." (p. 2) → §5.9: gli autori stessi separano la loro misura dalla scrittura.
- "there is no parameter, such as the attack time, in the regression model of the fusion degree, which was different from previous studies" (p. 24) → §5.2 (sincronia): il peso dell'attacco dipende dal materiale. Con frasi melodiche l'attacco del singolo suono pesa meno.
- Parafrasi, non citazione: l'inviluppo (S + S, S + N, N + N) spiega la fusione; il tipo di strumento no (pp. 12, 23). → §5.2: la sincronia e la forma temporale contano più della famiglia.

## Metodo riusabile
- Le quattro scale (fusione, segregazione, ruvidezza, gradevolezza) a nove gradi, con una fase d'introduzione, una di prova e una di addestramento prima della prova vera (p. 6). La coppia fusione/segregazione è ridondante (r = −0,945): per §5.7 basta chiederne una.
- Classificazione delle coppie per inviluppo (S + S, S + N, N + N): semplice e utile per il registro delle decisioni di §5.5.
- Il gruppo di 45 descrittori estratti con Timbre Toolbox e MIRtoolbox, con media e scarto interquartile nel tempo (tabella 4, pp. 19-21).

## Come si collega al mio lavoro
Il §5.2 passa dai descrittori ai rapporti: colore in comune e sincronia. Liu et al. danno un dato forte sulla sincronia. La forma temporale delle due parti decide la fusione più della tradizione dello strumento. Danno anche un dato scomodo sul colore in comune. La brillantezza cambia verso fra i due repertori. La regola di §5.3 (distanza di timbro → distanza nello spazio) non può quindi fissare un solo verso per ogni descrittore. Deve misurare il rapporto fra i due suoni, non il valore di uno solo.

Qui il testo si ferma prima della tesi. I modelli usano i descrittori del suono misto, non la differenza fra i due componenti (pp. 19-21; mia lettura delle formule 6-8). Non c'è una distanza di timbro fra le due parti. È proprio la grandezza che lo strumento di §5.4 calcola. I modelli spiegano meno della metà della varianza per le coppie occidentali (p. 22). Anche questo è un limite da dire in §5.8: l'analisi dei descrittori sbaglia spesso sulla fusione.

Va con [[tardieu2012]] (attacco e fusione in coppie impulsive e sostenute), [[lembke2017acoustical]] (correlati della fusione in coppie e terne), [[peeters2011]] (Timbre Toolbox) e [[kazazis2022interval]] (scale percettive dei descrittori) in [[MOC_percettivo]].

## Gap / limiti (spazio che lascio io)
- Nessuno spazio. Un solo altoparlante (Genelec 1038B) in una sala d'ascolto con RT 0,3 s; ascolto in gruppi di otto, in file a triangolo (pp. 5-6). La fusione è misurata a suoni sovrapposti nello stesso punto. La tesi chiede che cosa succede quando le due parti si separano nello spazio, e in sale diverse (§5.6, §5.8).
- Il testo non ricava lo spazio dai rapporti di timbro e non parla di scrittura. Gli autori lo dicono (p. 2).
- Stimoli da librerie di campioni (Vienna Symphonic Library, Kong Audio) su una sola frase del *Preludio della Festa di Primavera* di Li Huanzhi (pp. 5, 24). Niente timbri elettroacustici.
- Solo coppie di strumenti; le terne e più sono lasciate al futuro (p. 24).
- Tre incoerenze nel testo. (1) A p. 22 si legge "a timbre combination with the same temporal envelope has a higher degree of fusion and a higher degree of segregation", ma i dati dicono il contrario per la segregazione (S + S ha la segregazione più bassa, p. 22). (2) A p. 16 l'ordine della ruvidezza è dato come S + S > N + N > S + N; altrove è S + S > S + N > N + N (pp. 14, 16, 22). (3) A p. 18 la correlazione ruvidezza/gradevolezza è scritta "R = −0.0.94"; la tabella 2 dà −0,892. Da non citare senza controllo.
- Partecipanti giovani, tutti cresciuti in Cina (p. 5). Il ribaltamento della brillantezza potrebbe venire dagli ascoltatori e non dagli strumenti; gli autori lasciano aperte le due strade (p. 22).

## Bibliografia utile da inseguire
- Sandell 1995, "Roles for spectral centroid and other factors in determining 'blended' instrument pairings in orchestration", *Music Perception* 13: 209-246 (in `tesi.bib` come `sandellRolesSpectralCentroid1995a`).
- Fischer, Soden, Thoret, Montrey e McAdams 2021, "Instrument timbre enhances perceptual segregation in orchestral music", *Music Perception* 38: 473-498 (in `tesi.bib` come `fischerInstrumentTimbreEnhances2021`).
- Lembke e McAdams 2015, "The role of spectral-envelope characteristics in perceptual blending of wind-instrument sounds", *Acta Acustica united with Acustica* 101: 1039-1051 (in `tesi.bib` come `lembkeRoleSpectralEnvelopeCharacteristics2015`).
- Fales e McAdams 1994, "The fusion and layering of noise and tone: implications for timbre in African instruments", *Leonardo Music Journal* 4: 69-77: fusione fra rumore e suono, fuori dal repertorio occidentale.
- Jiang, Liu, Zhang, Wang e Jiang 2020, "Analysis and modeling of timbre perception features in musical sounds", *Applied Sciences* 10: 789: lo spazio timbrico degli strumenti cinesi, più disperso di quello occidentale (p. 2).
- Wang, Wei, Heng e McAdams 2021, *Frontiers in Psychology* 12: 732865: cultura e timbro nell'affetto (p. 22).

## Note dell'agente (2 gen 2027)
Letto per intero. Otto stringhe cercate con una ricerca esatta sul testo estratto, pagina per pagina, con a capo e trattini normalizzati: tutte trovate alla pagina indicata. Le citazioni della nota sono fra queste. I numeri (partecipanti, p, F, R²) sono parafrasati dalle pp. 5-23. La lettura sui descrittori del suono misto, e non della differenza fra i componenti, è mia e viene dalle formule 6-8 (p. 22).
