---
title: "TenseMusic: An automatic prediction model for musical tension"
authors: "Barchet, Alice Vivien; Rimmele, Johanna M.; Pelofi, Claire"
year: 2024
venue: "PLoS ONE 19(1), e0296385, pp. 1-18, doi:10.1371/journal.pone.0296385"
citekey: barchet2024tensemusic
strand: [analitico, percettivo]
tags: [spectral-descriptors, perceptual-eval, python-tool, emotion]
status: letta
pdf: "https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0296385&type=printable (PDF dell'editore ad accesso aperto, CC BY; scaricato il 24 dic 2026). Letta per intero il 24 dic 2026, bibliografia compresa; le tabelle e figure supplementari (S1-S3, S1-S2 Fig) non sono nel PDF e non le ho viste. Pagine: quelle stampate ('N / 18')."
related: ["[[navarrocaceres2020computational]]", "[[herremans2016tension]]", "[[librosa]]", "[[pressnitzer2011]]", "[[MOC_filone_analitico]]", "[[MOC_percettivo]]"]
---

# Barchet, Rimmele e Pelofi 2024, la tensione sentita dipende soprattutto dall'intensità

*Nota dell'agente (24 dic 2026). Voce `da-leggere` del cap. 4 dal 10 dic, come termine di confronto per la $t$ della R1 e per le medie di dinamica e registro. Serve al §4.3, al §4.4 (il peso relativo di R1, R2, R3), al §4.5 (le finestre lunghe) e al §4.8.*

## Riferimento completo
Barchet, A. V., Rimmele, J. M. e Pelofi, C. (2024). TenseMusic: An automatic prediction model for musical tension. *PLoS ONE*, 19(1), e0296385. https://doi.org/10.1371/journal.pone.0296385. Max Planck Institute for Empirical Aesthetics (Francoforte) e New York University (p. 1). Codice: https://github.com/vivienbarchet/TenseMusic; dati e brani: osf.io/zspuw (pp. 1, 3).

**Discrepanze con i metadati.** In `tesi.bib` il campo era `pages = {e0296385--e0296385}`: corretto in `e0296385` (è il numero d'articolo; l'articolo ha 18 pagine). Autori, titolo, rivista, volume, numero e DOI coincidono. Nel testo lo stesso compositore è scritto "Deprez" (p. 10) e "Desprez" (p. 13).

## In una frase
Un modello in Python ricava da un file audio sei descrittori (intensità, altezza media, tensione tonale, ruvidità, tempo, frequenza degli attacchi), ne calcola le pendenze in finestre di qualche secondo e le somma con pesi stimati sulle curve di tensione continue di 24 ascoltatori in rete su 38 brani di musica occidentale colta.

## Tesi / risultato centrale
- **La definizione.** Si parte dal modello di Farbood 2012: "Tension was defined as the combined directional change of these musical features over time." (p. 3). Conta la direzione del cambiamento, non il valore.
- **La pipeline.** Intensità di Zwicker e ruvidità di Daniel e Weber con MoSQITo; attacchi, tempo e croma con librosa; altezze polifoniche con basic-pitch; tensione tonale con il modello di Herremans e Chew, ma solo la "tensile strain", la distanza dalla tonalità del brano (pp. 4-5). Pendenze in finestre di attenzione; se la pendenza ha la stessa direzione della finestra di memoria precedente, viene moltiplicata per 5 (pp. 4, 6).
- **L'esperimento.** 30 studenti, 6 esclusi; in rete, in cuffia, con un cursore; brani di 60-90 s normalizzati a -23 LUFS, "spanning from baroque to modern atonal music" (pp. 6-8). Accordo fra ascoltatori alto (ICC medio .80, p. 9).
- **Prestazioni.** In validazione incrociata la correlazione media con le curve è .59 (modello a pesi) e .61 (modello a scale temporali) (p. 9). Fallisce su Mozart, Dvořák, Desprez, e diverge fra le due varianti su Rossini, Glass, Xunfa, Pärt (p. 10).
- **Chi pesa di più.** "Loudness provides the highest contribution to the tension prediction across all pieces and both model variants, consistently with previous findings [1, 2]." (p. 13). Altezza, ruvidità e tensione tonale hanno pesi medi positivi; il tempo piccolo positivo; la frequenza degli attacchi piccola negativa (pp. 11-12). E: "Surprisingly, we found that the predictive power of tonal tension was small, given its arguably high relevance for perceived tension in a Western context [3]." (p. 13).
- **Le scale del tempo.** Nel modello a scale temporali l'intensità usa finestre di 3 s e memoria di 3 s; la tensione tonale finestre di 7 s e memoria di 12 s (p. 12). "Tonal tension in particular may rely on the temporal unfolding of harmonic progression over a long time span [19]." (p. 14).

## Cosa citare (e dove nella mia tesi)
Citazioni copiate dal testo estratto; pagine stampate.
- "Loudness provides the highest contribution to the tension prediction across all pieces and both model variants, consistently with previous findings [1, 2]." (p. 13) → §4.4 e §4.6: nella tesi la tensione (R1) "ha l'effetto più forte" e la dinamica (R2) "lascia la traccia più debole". Nell'ascolto della tensione il rapporto è rovesciato: domina l'intensità. È una scelta di L1 legittima, ma da dichiarare.
- "Surprisingly, we found that the predictive power of tonal tension was small, given its arguably high relevance for perceived tension in a Western context [3]." (p. 13) → §4.3 e §4.8: la $t$ della tesi è un indice armonico, non la tensione sentita. Questa frase aiuta a non sovraccaricare il nome "tensione".
- "Tension was defined as the combined directional change of these musical features over time." (p. 3) → §4.7: anche qui la tensione è un rapporto, nel tempo invece che fra le note. Una regola che dà un posto al valore di un accordo preso da solo non vede la direzione.
- "Tonal tension in particular may rely on the temporal unfolding of harmonic progression over a long time span [19]." (p. 14) → §4.5 e §4.9: un appoggio percettivo per regole che guardano oltre l'accordo presente. Con [[navarrocaceres2020computational]], due studi indipendenti che dicono la stessa cosa.
- "The model provides an informative window into a possible quantitative definition of musical tension in Western classical music, but it is far from being comprehensive or universally applicable." (p. 15) → §4.8: la cautela degli autori, utile per non presentare un descrittore di tensione come oggettivo.

## Metodo riusabile
(1) **Il codice** è aperto, in Python, e prende solo audio: si può far girare sulle realizzazioni con campioni di *Dodici accordi* e confrontare la curva prevista con $t$, $\bar v$ e $\bar p$ battuta per battuta. Senza ascoltatori, è un primo controllo esterno della domanda "la $t$ segue la tensione?". (2) **Le pendenze al posto dei valori**, con finestra di attenzione e finestra di memoria (pp. 4-6): un modello per una regola con stato (§4.4, "Le pause"; capitolo 7) che reagisce alla direzione della musica. (3) **Lo sfasamento di 4,5 s** fra musica e risposta (p. 8): da ricordare in qualunque prova d'ascolto con cursore.

## Come si collega al mio lavoro
La tesi ricava lo spazio da tre descrittori della partitura; questo modello ricava la tensione da sei descrittori dell'audio. Tre sono vicini: tensione armonica ($t$ contro tensile strain e ruvidità), dinamica ($\bar v$ contro intensità), registro ($\bar p$ contro altezza media). I pesi trovati qui suggeriscono che, se lo scopo fosse seguire la tensione sentita, la dinamica dovrebbe pesare più dell'armonia. La tesi non ha questo scopo: le regole sono scelte compositive (§4.2). Ma il confronto serve a dire che cosa le regole non fanno. Con [[navarrocaceres2020computational]] e [[herremans2016tension]] si forma un filone sulla tensione come descrittore; con [[librosa]] condivide gli strumenti. Una mia inferenza: la ruvidità di Daniel e Weber è anche un ponte verso il capitolo 5, dove il timbro prende il posto della partitura.

## Gap / limiti (spazio che lascio io)
- **Nessuno spazio.** Cuffie, stereo; la posizione dei suoni non è una variabile.
- **Dall'audio, non dalla partitura.** Il modello rinuncia alla notazione (p. 3); la tesi parte dalla notazione. Un estrattore audio sbaglia con le percussioni (Rossini, p. 14) e stima la tensione tonale passando per una trascrizione automatica.
- **Solo musica occidentale colta, solo in rete.** 24 ascoltatori, studenti, nessun controllo dell'impianto d'ascolto (pp. 6-7, 14).
- **La tensione tonale è ridotta a un solo indice** (la distanza dalla tonalità, p. 5): il risultato "tensione tonale debole" vale per questo indice, non per l'armonia in generale.
- **Pesi non stampati.** Pesi e finestre esatti sono solo nelle tabelle supplementari (S2 Table), che non ho visto.

## Bibliografia utile da inseguire
- Farbood, M. M. 2012, "A Parametric, Temporal Model of Musical Tension", *Music Perception* 29(4): 387-428, doi:10.1525/mp.2012.29.4.387.
- Granot, R. Y. e Eitan, Z. 2011, "Musical Tension and the Interaction of Dynamic Auditory Parameters", *Music Perception* 28(3): 219-246, doi:10.1525/mp.2011.28.3.219.
- Farbood, M. M. e Price, K. C. 2017, "The contribution of timbre attributes to musical tension", *JASA* 141(1): 419-427, doi:10.1121/1.4973568.
- Lerdahl, F. e Krumhansl, C. L. 2007, "Modeling Tonal Tension", *Music Perception* 24(4): 329-366, doi:10.1525/mp.2007.24.4.329.
- Lehne, M. e Koelsch, S. 2015, "Toward a general psychological model of tension and suspense", *Frontiers in Psychology* 6, doi:10.3389/fpsyg.2015.00079.
- Pressnitzer, D., McAdams, S., Winsberg, S. e Fineberg, J. 2000, *Perception & Psychophysics* 62(1): 66-80, doi:10.3758/BF03212061.
