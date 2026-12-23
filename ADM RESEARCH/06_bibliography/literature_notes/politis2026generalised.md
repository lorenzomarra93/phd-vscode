---
title: "Generalised Transcoding Framework for Arbitrary Spatial Audio Capture and Playback Formats"
authors: "Politis, Archontis; Fernandez, Janani; McCormack, Leo"
year: 2026
venue: "arXiv:2606.18480v1 [eess.AS], 16 giugno 2026, preprint di 13 pp. in revisione per una rivista IEEE, doi:10.48550/arxiv.2606.18480"
citekey: politis2026generalised
strand: [standard, percettivo]
tags: [renderer-agnostic, binaural, perceptual-eval, spatialization-tools]
status: letta
pdf: "https://arxiv.org/pdf/2606.18480 (preprint arXiv, v1; scaricato il 23 dic 2026). Letto per intero il 23 dic 2026, bibliografia compresa; le derivazioni matematiche delle sezioni II-IV sono state lette per la struttura, non rifatte. Le figure non sono state viste, solo le didascalie. Pagine: quelle stampate in testa al preprint (pp. 1-13)."
related: ["[[zotter2019ambisonics]]", "[[pulkki1997vbap]]", "[[papadimitriou2026towards]]", "[[kendall2010]]", "[[pocius2025piano]]", "[[MOC_standard_tecnici]]", "[[MOC_percettivo]]"]
---

# Politis, Fernandez e McCormack 2026, portare una scena da un formato all'altro stimando sorgenti e ambiente

*Nota dell'agente (23 dic 2026, pomeriggio). Voce `da-leggere` del cap. 5 entrata oggi (digest del 23 dic, modulo A, n. 3); letta come riserva al posto di Kim e Howie 2021 e di Riionheimo 2025, bloccati. Serve al §5.8 (D3) per il lato tecnico del passaggio fra impianti, e con meno peso al §3.7 (formati e resa) e al §7.3. È un testo di ingegneria del segnale, non di composizione.*

## Riferimento completo
Politis, A., Fernandez, J. e McCormack, L. (2026). Generalised Transcoding Framework for Arbitrary Spatial Audio Capture and Playback Formats. Preprint arXiv:2606.18480v1 [eess.AS], 16 giugno 2026, 13 pp. https://doi.org/10.48550/arxiv.2606.18480. In testa: "PREPRINT. UNDER REVIEW FOR POSSIBLE PUBLICATION IN AN IEEE JOURNAL." (p. 1). Affiliazioni: Tampere University (Politis, Fernandez), Aalto University (McCormack) (p. 1). Plugin: https://github.com/leomccormack/KOMPASSI-Renderer-Plugin (nota a p. 10).

**Discrepanze con `tesi.bib`.** Autori, titolo, anno e DOI coincidono. In `tesi.bib` mancano il numero di versione (v1), la data (16 giugno 2026) e la categoria (eess.AS); è un preprint non ancora rivisto, da segnare nel campo `note` se si cita. Quando uscirà sulla rivista IEEE, conviene sostituire la voce.

## In una frase
Gli autori propongono nCOMPASS, un metodo parametrico che da una registrazione Ambisonics o da un microfono qualsiasi stima per ogni banda e ogni istante alcune sorgenti (direzione e potenza) e un ambiente con la sua distribuzione nello spazio, e con queste stime costruisce i segnali per un impianto d'arrivo qualsiasi; un test in cuffia con 13 ascoltatori lo trova migliore dei metodi esistenti in quasi tutte le scene.

## Tesi / risultato centrale
- **Il problema.** Gli impianti d'ascolto sono sempre più vari: cuffie con tracciamento della testa, soundbar, altoparlanti in casa (p. 1). Un tempo, invece, "large-scale spatial audio reproduction has relied on fixed multichannel loudspeaker setups (e.g., 5.1 home cinema systems), delivering handcrafted object-based content or real-world recordings that did not necessarily exhibit the same spatial characteristics as the original scene." (p. 1).
- **L'idea parametrica.** I metodi lineari danno immagini sfocate e ambienti colorati con pochi microfoni (p. 1). I metodi parametrici fanno il contrario: "Directional energy is typically collapsed toward analysed directions to reduce localisation blur, while ambient components are decorrelated to preserve envelopment and avoid comb-filtering." (p. 1).
- **Il modello.** Un numero variabile di sorgenti puntiformi lontane più un ambiente non correlato, la cui potenza varia con la direzione ed è descritta con armoniche sferiche (p. 3). Microfoni d'ingresso e impianto d'arrivo sono trattati nello stesso modo, come funzioni di direzione applicate alla stessa scena (p. 3). "The framework is format-agnostic." (p. 6). Gestisce anche la rotazione di microfono e ascoltatore (pp. 4, 6).
- **Il calcolo.** Dai segnali d'ingresso stima le matrici di covarianza, ne ricava le potenze di sorgenti e ambiente, costruisce la covarianza voluta all'uscita e trova la matrice di miscelazione ottima secondo Vilkamo et al.; dove la sola miscelazione non basta, aggiunge segnale decorrelato (pp. 6-8). Il numero di parametri stimabili dipende dal numero di microfoni (p. 8).
- **Prove oggettive.** Con scene simulate di rumori, nCOMPASS ha quasi sempre l'errore più basso quando il numero di sorgenti stimato è giusto; sbaglia meno degli altri quando le sorgenti stimate sono troppe (pp. 9-10): "Therefore, adopting source number estimators that err on the side of overestimating Kest , may lead to better performance." (p. 10).
- **Test d'ascolto.** Quattro scene simulate con il metodo delle sorgenti immagine: quattro sorgenti in campo libero, quattro voci in una stanza piccola, un'orchestra in una copia della sala del Musikverein (RT60 fino a 2,93 s), una band in una stanza media (p. 10). Tre parti: Ambisonics di primo ordine, di terzo ordine, microfoni sulla testa e sfera a 6 capsule (pp. 10-11). Solo cuffia (Sennheiser HD600), cabine dell'Aalto, scala 0-100 con riferimento nascosto; "Thirteen participants took part." (p. 11).
- **Risultati.** "Despite this, nCOMPASS consistently received ratings near the upper end of the evaluation scale across all test parts." (p. 12), anche nella scena più difficile, le quattro sorgenti in campo libero. Nessuna differenza significativa per le voci in stanza piccola nelle parti 1 e 2 (p. 11). Con la band e l'Ambisonics, nCOMPASS non supera COMPASS (p. 12).

## Cosa citare (e dove nella mia tesi)
Citazioni copiate dal testo estratto; pagine stampate.
- "Historically, large-scale spatial audio reproduction has relied on fixed multichannel loudspeaker setups (e.g., 5.1 home cinema systems), delivering handcrafted object-based content or real-world recordings that did not necessarily exhibit the same spatial characteristics as the original scene." (p. 1) → §3.7: una frase utile sul passaggio dai formati fissi del cinema alla varietà degli impianti di oggi.
- "Directional energy is typically collapsed toward analysed directions to reduce localisation blur, while ambient components are decorrelated to preserve envelopment and avoid comb-filtering." (p. 1) → §5.8 D3: nel passaggio fra impianti il segnale non viene solo trasportato. Il metodo decide che cosa è sorgente e che cosa è ambiente, e tratta le due parti in modo diverso.
- "Generally, sound scenes containing only a few temporally and spectrally overlapping sources in dry or anechoic conditions are known to challenge parametric methods [38]." (p. 12) → §5.8 D3: una scena con pochi suoni sovrapposti e poco riverbero è proprio il caso difficile. Le scene della tesi (pochi suoni sintetici, rapporti stretti di timbro) potrebbero cadere qui. Mia inferenza, non provata dal testo.
- "Low reverberation levels further reduce perceptual masking, making these artefacts more noticeable." (p. 12) → §5.8 D3: la sala asciutta rende più udibili gli errori del passaggio. Da mettere accanto a [[papadimitriou2026towards]], dove la sala riempie i buchi dell'impianto.

## Metodo riusabile
Per la tesi servono due idee, non il calcolo. (1) Descrivere una scena come "poche sorgenti con direzione e potenza, più un ambiente con una forma nello spazio" è un modo di leggere la scena che separa la parte che si sposta (sorgenti) da quella che avvolge (ambiente). Per la D3 si potrebbe chiedere se il rapporto fra due suoni regge meglio quando entrambi sono "sorgenti" che quando uno dei due finisce nell'"ambiente" (proposta, NON decisa). (2) Il plugin KOMPASSI (nota a p. 10) potrebbe servire, se lo studio parte da una registrazione Ambisonics, a portare la stessa scena su impianti diversi in modo controllato. Per lo studio dell'ICST, che parte da oggetti, è probabilmente inutile.

## Come si collega al mio lavoro
La D3 chiede che cosa resta dei rapporti fra suoni quando la scena cambia sala o impianto. Questo testo risponde a una domanda vicina ma diversa: come fare in modo che la scena d'arrivo somigli a un riferimento. Il criterio è la somiglianza percepita globale con il riferimento, non i rapporti fra suoni. Utile per dire che nel lato tecnico il passaggio fra impianti è un problema di stima e di ricostruzione, non di semplice copia. Si mette accanto a [[papadimitriou2026towards]] (lo stesso decoder in sale diverse, misure fisiche), a [[zotter2019ambisonics]] e [[pulkki1997vbap]] (decoder lineari e VBAP, che qui fanno da confronto), a [[kendall2010]] (la decorrelazione e la tenuta dell'immagine) e a [[pocius2025piano]] (un brano composto in cuffia con SPARTA e portato su impianti diversi; SPARTA è anche qui lo strumento dei confronti).

## Gap / limiti (spazio che lascio io)
- **Solo cuffia.** Il metodo si dice valido per qualsiasi impianto, altoparlanti compresi, ma il test d'ascolto è solo binaurale (p. 11). Nessuna prova su altoparlanti, nessuna sala vera: le sale sono simulate (p. 10).
- **Registrazioni, non oggetti.** Il punto di partenza è un microfono o un segnale Ambisonics. Il caso della tesi (oggetti con metadati, resi da un renderer in sale diverse) resta fuori.
- **Somiglianza globale, non rapporti.** Gli ascoltatori giudicano la somiglianza con un riferimento su una scala 0-100 (p. 11). Nessun attributo separato, nessun giudizio sui rapporti fra due suoni.
- **Pochi ascoltatori esperti.** Tredici persone abituate ai test (p. 11).
- **Preprint.** Non ancora rivisto; numeri e conclusioni possono cambiare nella versione pubblicata.
- **Autori e confronti.** Molti metodi di confronto sono degli stessi autori (COMPASS, DirAC di ordine alto, SPARTA); gli autori dichiarano di aver incluso solo metodi con implementazioni pubbliche mature (p. 10).

## Bibliografia utile da inseguire
- Politis, A., Tervo, S. e Pulkki, V. 2018, "COMPASS: Coding and multidirectional parameterization of ambisonic sound scenes", IEEE ICASSP (rif. [18]).
- Vilkamo, J., Bäckström, T. e Kuntz, A. 2013, "Optimized covariance domain framework for time-frequency processing of spatial audio", *JAES* 61(6): 403-411 (rif. [54], la base della miscelazione ottima).
- Bertet, S., Daniel, J., Parizet, E. e Warusfel, O., "Investigation on localisation accuracy for first and higher order ambisonics reproduced sound sources", *Acta Acustica united with Acustica* 99(4): 642-657, 2013 (rif. [11]: la sfocatura del primo ordine).
- McCormack, L. e Politis, A. 2019, "SPARTA & COMPASS: Real-time implementations of linear and parametric spatial audio reproduction and processing methods", AES Int. Conf. on Immersive and Interactive Audio (rif. [39]), già usato in [[pocius2025piano]].
