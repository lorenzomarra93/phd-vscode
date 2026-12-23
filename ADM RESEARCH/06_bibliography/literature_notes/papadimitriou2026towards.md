---
title: "Towards Characterizing Irregular Loudspeaker Arrays in Diverse Acoustic Environments"
authors: "Papadimitriou, Georgios; Edvaldsson, Gardar; Meyer-Kahlen, Nils; Kohler, Matthias; Gottfried, Rama"
year: 2026
venue: "Forum Acusticum 2026, 12th Convention of the European Acoustics Association (Graz, 8-12 settembre 2026), pp. 1-6, doi:10.61782/fa.2026.0134"
citekey: papadimitriou2026towards
strand: [standard, percettivo]
tags: [renderer-agnostic, phantom-imaging, spatialization-tools]
status: letta
pdf: "https://dael.euracoustics.org/confs/fa2026/pdf/000134.pdf (PDF degli atti ad accesso aperto, CC BY 3.0; scaricato il 23 dic 2026). Letto per intero il 23 dic 2026, bibliografia compresa. Le figure non sono state viste, solo le didascalie e il testo che le descrive. Pagine: quelle stampate negli atti (pp. 1-6)."
related: ["[[zotter2019ambisonics]]", "[[pulkki1997vbap]]", "[[riionheimo2021movieb]]", "[[kendall2010]]", "[[gille2025insights]]", "[[gottfried2015]]", "[[itu_bs2051]]", "[[MOC_standard_tecnici]]", "[[MOC_percettivo]]"]
---

# Papadimitriou et al. 2026, sei sale svizzere (tre della ZHdK) e lo stesso decoder

*Nota dell'agente (23 dic 2026, pomeriggio). Voce `da-leggere` del cap. 5 entrata oggi (digest del 23 dic, modulo A, n. 2). Serve al §5.8, soprattutto alla D3: è una misura fisica di che cosa cambia quando lo stesso contenuto Ambisonics passa da un impianto all'altro, e tre delle sei sale sono della ZHdK, fra cui lo studio di composizione dell'ICST. Di lato serve al §5.6 (le sale dello studio) e al §5.9 (limiti).*

## Riferimento completo
Papadimitriou, G., Edvaldsson, G., Meyer-Kahlen, N., Kohler, M. e Gottfried, R. (2026). Towards Characterizing Irregular Loudspeaker Arrays in Diverse Acoustic Environments. In *Forum Acusticum 2026, 12th Convention of the European Acoustics Association*, Graz, 8-12 settembre 2026, pp. 1-6. https://doi.org/10.61782/fa.2026.0134. Affiliazioni: ICST, Zurich University of the Arts (Papadimitriou, Gottfried); Gramazio Kohler Research, ETH Zurich (Papadimitriou, Edvaldsson, Kohler); Aalto University e Imperial College London (Meyer-Kahlen) (p. 1). Finanziato dal Fondo nazionale svizzero, grant 10000803 (p. 6).

**Sale dell'ICST e della ZHdK.** Sì. Fra le sei sale ci sono l'"ICST Kompositionsstudio [ICST Studio] (ZHdK)", 17.1, 130,5 m³; l'"Immersive Arts Space [IA Space] (ZHdK)", 32.1, 2354 m³; il "Dolby Studio (ZHdK)", 44.1, 591 m³ (p. 3). Le altre tre: Immersive Design Lab (ETH, 75.4, 460 m³), LVML (ETH, 20.1, 306,6 m³), SE Musiclab (26.4, 170 m³) (p. 3). Primo e ultimo autore sono dell'ICST.

**Discrepanze con `tesi.bib`.** (1) Tipo di voce: `tesi.bib` ha `@misc` senza nome del convegno; è un contributo agli atti di Forum Acusticum 2026 (meglio `@inproceedings` con `booktitle`). (2) Nomi: `tesi.bib` scrive "Garðar Eðvaldsson" e "Matthias Köhler"; il PDF stampa "Gardar Edvaldsson" e "Matthias Kohler", e così anche i metadati del file. "Kohler" coincide con il nome del gruppo ETH "Gramazio Kohler Research" (p. 1). Le grafie di `tesi.bib` vengono da OpenAlex; da controllare quale sia quella giusta prima di citare. (3) L'abstract del digest (da OpenAlex) parla di "extended reality facilities"; il PDF dice "concert halls, music studios, and cinemas" e aggiunge una frase sui decoder per impianti irregolari (p. 1). Vale il PDF. Titolo, anno, pagine e DOI coincidono.

## In una frase
Gli autori misurano sei sale svizzere con impianti di altoparlanti irregolari: prima calcolano che cosa prevede per ciascun impianto un decoder AllRAD (distribuzione dell'energia, errore di panning, larghezza dell'immagine), poi guardano con il metodo SDM dove arriva davvero l'energia nelle risposte all'impulso misurate al centro, e mostrano che le riflessioni riempiono i buchi dell'impianto ma deformano lo spazio previsto.

## Tesi / risultato centrale
- **Il problema.** La taratura normale (ritardi, livelli, equalizzazione) corregge il timbro in un punto, non lo spazio: "Spatial distortions and room effects may hinder translation of artistic intent between venues" (p. 1). I decoder Ambisonics, AllRAD compreso, calcolano i pesi come in campo libero (p. 1).
- **Le misure di vettore.** Il vettore energia stima direzione e nitidezza di una sorgente fantasma: lunghezza vicina a 1 per un'immagine concentrata, vicina a 0 per un evento largo e non localizzabile; la larghezza teorica è 2 arccos(rE) (p. 2). Gli autori la usano come prima approssimazione, sapendo che "purely mathematical measures are not always reliable predictors of human perceptual quality or localization" (p. 2).
- **Misure sul posto.** Sweep esponenziali al centro e in due punti fuori asse (30 % e 60 % del raggio, a 225°), con microfono omnidirezionale, Ambeo VR (primo ordine) e testa artificiale KU100 (p. 3). Nessuna nuova taratura: "No loudspeaker tuning was performed during our measurements, instead we evaluated the reproduction systems as already configured." (p. 2). I risultati riguardano solo il punto centrale (p. 4).
- **Gli altoparlanti.** IDL e LVML sono tarati bene; lo studio dell'ICST mostra invece "large discrepancies" di livello e di risposta in frequenza (p. 4).
- **Il decoder.** Negli impianti densi (IDL) l'errore di panning resta sotto 10° quasi ovunque. Negli impianti con grandi vuoti, LVML e ICST Studio, l'energia ha picchi e buchi, l'errore supera 15° e la larghezza arriva a 60° (p. 4). "Panning a source in these sparse regions distributes energy across distant loudspeakers, reducing the energy vector length, and misaligning its direction even before room acoustics are considered." (p. 5).
- **La sala.** Le prime riflessioni (fino a 100 ms) portano energia proprio nei buchi previsti dal decoder, soprattutto in basso dove mancano altoparlanti (p. 5). Nello studio dell'ICST "scattered reflections emerge from the studio equipment." (p. 5). Nella coda, "the spatial energy distribution becomes uniformly distributed in some venues while retaining directionality in others." (p. 5).
- **Conclusione.** "Consequently, achieving cross-venue reproducibility requires evaluating the array and room as a joint system." (pp. 5-6). Le soglie percettive restano aperte; seguiranno prove d'ascolto binaurali e un dataset aperto (p. 6).

## Cosa citare (e dove nella mia tesi)
Citazioni copiate dal testo estratto; pagine stampate negli atti.
- "Spatial distortions and room effects may hinder translation of artistic intent between venues" (p. 1) → §5.8 D3: la stessa preoccupazione della tesi, detta da chi misura le sale dell'ICST. Utile per dire che il problema è riconosciuto anche sul lato tecnico.
- "Panning a source in these sparse regions distributes energy across distant loudspeakers, reducing the energy vector length, and misaligning its direction even before room acoustics are considered." (p. 5) → §5.8 D3: la posizione assoluta di un oggetto non è garantita già nell'impianto, prima della sala. Nello studio dell'ICST l'errore supera 15° in alcune zone (p. 4). Un argomento per non affidare la D3 alle posizioni.
- "room reflections introduce reverberant energy in geometric spatial holes, particularly at lower elevations lacking loudspeaker coverage, where the decoder predicts large energy dips." (p. 5) → §5.8 D3: la sala cambia la mappa dell'energia in modo diverso da sala a sala. Due suoni posti in zone diverse possono quindi cambiare anche il loro rapporto, non solo la loro posizione (mia inferenza, il testo non misura coppie di suoni).
- "while excessively strong reflections blur the reproduced spatial image, a moderate, uniformly distributed diffuse field can decorrelate the loudspeaker signals, helping mitigate comb-filtering effects at the sweet spot and broadening the usable listening area." (p. 5) → §5.8 D3 accanto a [[kendall2010]]: anche Kendall lega la decorrelazione alla tenuta dell'immagine quando la sala cresce.
- "Consequently, achieving cross-venue reproducibility requires evaluating the array and room as a joint system." (pp. 5-6) → §5.8 D3 e §5.9: la sala va descritta insieme all'impianto; la tesi dovrebbe dichiarare per ogni sala dello studio impianto, decoder e taratura.
- "Factors such as the perceptual thresholds at which reflections shift from localizable artifacts to beneficial decorrelation cannot be definitively determined only by visualization." (p. 6) → §5.8 D2: anche qui l'analisi visiva ha un limite dichiarato, come in [[gille2025insights]].

## Metodo riusabile
Tre cose per lo studio nelle sale dell'ICST (§5.6, §5.8). (1) Per ogni sala usata, calcolare con l'AllRADecoder della suite IEM le tre mappe teoriche (energia, errore di panning, larghezza) sulle coordinate degli altoparlanti (p. 2). Dove l'errore è grande, le posizioni dello studio sono poco affidabili già in partenza. (2) Le risposte all'impulso misurate al centro e fuori asse con la KU100 (p. 3) sono il materiale giusto per confrontare la stessa scena in due sale in cuffia. Se il dataset esce davvero aperto (p. 6), si possono usare per una versione binaurale della D3 senza tornare in sala. (3) Dividere la risposta in prime riflessioni (fino a 100 ms) e coda (p. 5): permette di dire quale parte della sala cambia il rapporto fra due suoni. Da chiedere a Gottfried o a Papadimitriou se le misure dello studio dell'ICST e dell'IA Space sono già disponibili.

## Come si collega al mio lavoro
È il testo più vicino al luogo reale della D3: misura proprio lo studio di composizione dell'ICST e l'Immersive Arts Space, con il decoder che la tesi userebbe per l'Ambisonics. Dice che la posizione di un oggetto cambia già fra impianti, prima ancora della sala. Questo rende più interessante l'ipotesi della tesi: se le posizioni non reggono, la domanda è se i rapporti reggano meglio. Il testo però non lo verifica. Si mette accanto a [[riionheimo2021movieb]] (sei sale di cinema giudicate dagli ascoltatori; gli autori citano il seguito Riionheimo e Lokki 2024 come rif. [2]), a [[zotter2019ambisonics]] e [[pulkki1997vbap]] per il vettore energia e VBAP, a [[itu_bs2051]] per gli impianti normati. Gottfried è anche l'autore di [[gottfried2015]].

## Gap / limiti (spazio che lascio io)
- **Nessun suono musicale, nessun rapporto.** Misura impianti e sale con sweep. Non mette mai due suoni in rapporto, né il timbro. La domanda della D3 (i rapporti reggono meglio delle posizioni?) non è toccata.
- **Nessun ascolto.** Solo misure e immagini; le prove d'ascolto sono annunciate (p. 6).
- **Un solo punto.** I risultati presentati sono al centro (p. 4); i punti fuori asse sono misurati ma non discussi.
- **Solo AllRAD, solo vettore energia.** Il Dolby Studio non è pensato per l'Ambisonics (p. 3); nessun renderer a oggetti è provato.
- **Impianti non tarati.** Gli autori misurano le sale come sono (p. 2). È realistico, ma vuol dire che le differenze mescolano impianto, taratura e sala.
- **Contributo breve.** Sei pagine, analisi visiva; i numeri vengono letti dalle figure, che non ho visto.

## Bibliografia utile da inseguire
- Riionheimo, J. e Lokki, T. 2024, "Spatial Sound, Part 1: Exploring the Impact of Listening Room on Perceptual Immersion", *JAES* 72(12): 913-929, doi:10.17743/jaes.2022.0179 (rif. [2]; non è in `tesi.bib`, molto vicino alla D3).
- Gerken, M., Hohmann, V. e Grimm, G. 2024, "Comparison of 2D and 3D multichannel audio rendering methods for hearing research applications using technical and perceptual measures", *Acta Acustica* 8: 17, doi:10.1051/aacus/2024009 (rif. [6]: le misure matematiche non predicono bene la percezione).
- Francombe, J., Brookes, T. e Mason, R. 2017, "Evaluation of Spatial Audio Reproduction Methods (Part 1): Elicitation of Perceptual Differences", *JAES* 65(3): 198-211, doi:10.17743/jaes.2016.0070 (rif. [7]).
- Tervo, S., Pätynen, J. e Kuusinen, A. 2013, "Spatial Decomposition Method for Room Impulse Responses", *JAES* 61(1/2) (rif. [11]).
- Meyer-Kahlen, N., Garí, S. V. A. e Lokki, T. 2022, "What the spatial decomposition method can and cannot do", ICA 2022 (rif. [13]).
- Zotter, F. e Frank, M. 2012, "All-Round Ambisonic Panning and Decoding", *JAES* 60(10): 807-820 (rif. [9]).
