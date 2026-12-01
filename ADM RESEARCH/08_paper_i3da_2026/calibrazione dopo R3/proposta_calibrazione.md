# Proposta di calibrazione (5 nov 2026)

**SUPERATA il 5 nov dall'attrazione verso il fronte (vedi `proposta_attrazione.md`).** Era stata applicata la rotazione con limite ±30° in `I3da_paper_Lorenzo_Marra_DEFINITIVO/main.tex`.** Codice: `rotate_into_stage` in `src/cre/calibration.py`, flag `--calibrate-stage` in `run_paper_pipeline.py`, `plot_calibration_plan` in `plot_paper_figures.py`. Timeline: `outputs/i3da_final_calibrated.csv` è ora la rotazione; la vecchia è `outputs/i3da_final_calibrated_sposta_comprime.csv`. Figura nuova: `figures/fig_calibration_plan.png`. Paper di prima: `main_prima_della_rotazione.tex`. PDF compilato: `paper_con_rotazione.pdf` (9 pagine). Il cerchio temperato resta in una frase delle Limitations.

# Aggiornamento: la rotazione piccola (5 nov, sera)

Domanda di Lorenzo: perché non ruotare semplicemente la scena? La rotazione era stata scartata solo a 42° (media zero). Con la tolleranza ±30° bastano 11,6°, e su questo brano è meglio del cerchio temperato. Codice: `rotazione_piccola.py`. **Questa è ora la proposta per il paper; il cerchio temperato resta come alternativa.** Ancora non applicata.

| Quartetto | Attuale | Rotazione 12° | Cerchio temperato 22° |
|---|---|---|---|
| Baricentro | 0° | 30° a sinistra | 30° a sinistra |
| Media x | 0,00 | −0,31 | −0,26 |
| Posizioni a destra su 52 | 20 | 16 | 20 |
| Distanza–R2 | 0,21 | 0,96 | 0,96 |
| Spostamento di una voce, mediana / massimo | 17° / 29° | 12° / 12° | 13° / 22° |
| Scarti fra le voci, massimo | 48° | 0° | 34° |
| Forma dell'accordo | 0,85 | 1,00 | 0,96 |
| Distanze fra oggetti, massimo | 0,41 | 0 | 0,32 |
| Voci dietro | 5 | 5 | 5 |

Soglie della rotazione: fino a 14,3° restano le stesse 5 voci dietro. A 14,3° esce la viola di b. 1 (194,3°); a 15,3° viola e violoncello di b. 19 (195,3°); fra 15,5° e 35° restano 2 o 1 voci dietro; da 35,5° il Re degli accordi consonanti passa dietro a destra; a 41,6° ci sono 7 voci dietro, 6 consonanti.

Perché qui funziona: l'estratto non usa Do, Do#, Mi, Lab, Si. Fra la destra e il Re ci sono 35° vuoti. Il vincolo stretto è a sinistra.

Limite: il Do sta esattamente sulla linea sinistra–destra per ogni t, quindi un brano che pende a sinistra e usa il Do non ha margine. quartet: servono 24°, margine 5°. Quartetto trasposto di un semitono: servono 30°, margine 0,7°. Quartetto archi: servono 5°, margine 26°.

Regola proposta: ruotare del minimo che porta il baricentro entro ±30° e dichiarare il residuo; per la regola di arresto vedi la correzione più sotto.

Bozza inglese (per discuterla):

Global Calibration, secondo paragrafo: The stage runs on the finished timeline. It computes the means $\bar x$ and $\bar y$ over all positions, each weighted by how long it is held (the last one by the median hold), and reads the direction of the centre of gravity, $\varphi = \operatorname{atan2}(\bar x, \bar y)$. If $|\varphi| \leq 30^\circ$, nothing changes. Otherwise it rotates the whole scene about the vertical axis by the smallest angle that brings $\varphi$ back to the limit, and it stops earlier if a voice would cross between front and rear. A rotation keeps every distance, every height and every angle between voices; only the direction of the scene as a whole changes.

Results: The calibration rotates the scene by 12\textdegree{}. The centre of gravity moves from 42\textdegree{} to 30\textdegree{} left of front, the mean of $x$ rises to $-0.31$, and the positions on the right grow from 13 to 16. Distances, heights and the angles between voices do not change, so the correlation with R2 stays at 0.96 and the five rear positions stay behind. A rotation of 42\textdegree{} would bring the mean to zero, but it would carry six positions of consonant chords behind the listener and bring the tension peak back to the front. Sliding the scene sideways would also reach zero and drop that correlation to 0.21.

Limitations: The rotation has room here because the excerpt never uses C, which R1 places exactly on the line between front and rear. A left-leaning piece that uses C leaves no margin. There a rotation pinned at the far right and far left, $\theta \leftarrow \theta - \beta \sin\theta$, could take its place, at the cost of reshaping the chords.

Correzione della regola di arresto (domanda: e se il baricentro fosse 60°?). "Fermarsi prima che una voce attraversi" è sbagliato: nel quartetto trasposto di un semitono (baricentro 60° a sinistra, 12 voci consonanti dietro) fermerebbe la rotazione a 0,7°, mentre 30° riportano il baricentro a 30° e le voci dietro da 17 a 5, nessuna consonante, alle stesse bb. 1, 19, 21. Regola nuova: si guarda solo la rotazione applicata; la si riduce solo se porta dietro più voci di accordi consonanti di prima o toglie il retro al picco (`regola_arresto.py`, `baricentro_60.py`). Nella bozza inglese sostituire "it stops earlier if a voice would cross between front and rear" con "it stops earlier if it would carry more consonant chords behind the listener or bring the tension peak to the front". In quel caso il cerchio temperato si ferma a 43° e lascia dietro le 12 voci consonanti.

Figure (anteprime, la cartella del paper non è toccata): `anteprima_fig_calibration_balance.png` è il grafico attuale rifatto con lo stesso codice: la curva calibrata resta vicina a quella grezza e il limite di ±30° non si vede. `anteprima_fig_calibration_pianta.png` è la pianta prima e dopo con settore frontale e baricentro: è quella consigliata per il paper, con caratteri più grandi per la larghezza di colonna.

---


Decisione di Lorenzo: R1 resta com'è, il paper è accettato. Si sistema solo la calibrazione. Proposta, non applicata: `main.tex`, `calibration.py` e i CSV non sono toccati. Codice: `temperamento.py`, `temperamento2.py`, `figura_temperamento.py`. Figura: `calibrazione_proposta.png`.

## Il senso

La calibrazione serve al paper per mostrare un livello globale che le regole locali non vedono. Il suo scopo dichiarato è impedire che la scena si fermi in una sola regione. Lo zero della media non serve a questo scopo e contraddice R1: il paper stesso dice che un brano che insiste su certe classi di altezza pende dal loro lato. Se il Do a destra è una scelta compositiva, la pendenza è una sua conseguenza. In 10 trasposizioni su 12 il baricentro del quartetto sta già entro ±30°.

Nessuna mappa rigida può azzerare la media conservando distanze e fronte/retro. L'errore si può solo distribuire, come il comma in un temperamento. La formula attuale lo mette tutto su distanza ed elevazione.

## La proposta

1. Obiettivo: il baricentro della scena, phi = atan2(media x, media y), resta entro ±30° dal fronte (coppia L/R). Se è dentro, la calibrazione non fa nulla.
2. Operazione: theta ← theta − beta · sin theta, con il valore di beta più piccolo che riporta phi al limite. Raggio orizzontale e z non cambiano.
3. Invarianti: distanza dall'ascoltatore, altezza, elevazione, fronte/retro, ordine sinistra–destra, ordine delle direzioni. La direzione resta funzione solo di pc e t.

Destra e sinistra sono punti fissi: Do resta a destra. beta è lo spostamento massimo di una voce (a ±90°). I passi di R1 a t = 0 passano da 16,4° uguali a 10°–23°: più larghi dove il brano insiste. Per piccoli spostamenti è la correzione di norma minima, a meno del raggio di R2 (±7,5 % sul quartetto).

## Numeri sul quartetto

| | Nessuna | Attuale | ±30° |
|---|---|---|---|
| Baricentro | 42° a sinistra | 0° | 30° a sinistra |
| Media x | −0,41 | 0,00 | −0,26 |
| Posizioni a destra su 52 | 13 | 20 | 20 |
| Accordi con baricentro a destra su 13 | 0 | 7 | 1 |
| Distanza–R2 | 0,95 | 0,21 | 0,96 |
| Distanza dall'ascoltatore, variazione massima | 0 | 0,53 | 0 |
| Elevazione, variazione massima | 0° | 23° | 0° |
| Voci dietro (in accordi consonanti) | 5 (0) | 5 (0) | 5 (0) |
| Azimut, mediana / massimo | 0° | 17° / 29° | 13° / 22° |
| Scarti fra le voci, mediana / massimo | 0° | 15° / 48° | 14° / 34° |
| Forma dell'accordo (correlazione degli scarti) | 1,00 | 0,85 | 0,96 |
| Distanze fra oggetti, mediana / massimo | 0 | 0,13 / 0,41 | 0,11 / 0,32 |

Altre tolleranze: ±35° → beta 13°, media −0,32, forma 0,99. ±25° → 30°, −0,20, 0,93. ±20° → 38°, −0,15, 0,89. ±15° → 46°, −0,10, 0,86, scarti fino a 71°.

Altri brani (±30°): Quartetto archi −35° → −30°, media −0,36 → −0,29; quartet −54° → −30°, media −0,17 → −0,03; quartet2 uguale.

## Limiti

- La scena continua a pendere: baricentro a sinistra in 12 accordi su 13.
- Se le voci circondano l'ascoltatore il baricentro è vicino al centro e la direzione conta poco: quartet ha media x −0,17 ma direzione −54°, e riceve una correzione di 29° forse inutile.
- La mappa ha un limite (|beta| < 1 rad, circa 57°, perché resti monotona). Il quartetto trasposto di un semitono parte da −60° e si ferma a −43°.
- Misure geometriche, senza ascolto.
- Una ricerca rapida non ha trovato "spatial temperament" come termine in uso; non è una prova di novità.

## Modifiche al paper (righe di main.tex del 4 nov)

Abstract 40–47; contributo 130–133; Fig. 2 riga 384; Global Calibration 625–654; didascalia Fig. scatter 818–819; Results 823–844; didascalia Fig. calibrazione 851–854; Limitations 906–918. Controllare la frase sulla rampa 697–699. Da rigenerare: `i3da_final_calibrated.csv`, `fig_calibration_balance.png`, passaggio Nuendo, slide e video. R1–R3, Fig. 1–5, Tabella I e il risultato centrale dell'abstract non cambiano.

## Bozza inglese (per discuterla, non testo finale)

**Abstract.** Finally, a global calibration stage keeps the centre of gravity of the scene inside the frontal stage: it retunes the directions of the voices and leaves their distance and height alone. [...] Calibration brings the centre of gravity from 42 to 30 degrees left of front, moves no voice by more than 22 degrees, and keeps the link between dynamics and distance.

**Global Calibration.** R1--R3 are \emph{local}: each acts on one chord. Some compositional constraints are \emph{global} and can only be checked over the whole piece. Because R1 binds each pitch class to a direction, a piece that dwells on some pitch classes leans toward their side. That lean belongs to the music, since it records where the harmony stays, so the calibration does not erase it. It only stops the scene from settling outside a region that the composer declares at L1, here the frontal stage between the two front channels of standard layouts ($\pm 30^\circ$).

The stage runs on the finished timeline. It computes the means $\bar x$ and $\bar y$ over all positions, each weighted by how long it is held (the last one by the median hold), and reads the direction of the centre of gravity, $\varphi = \operatorname{atan2}(\bar x, \bar y)$. If $|\varphi| \leq 30^\circ$, nothing changes. Otherwise every voice turns by
\begin{equation}
\theta \leftarrow \theta - \beta \sin\theta,
\label{eq:cal}
\end{equation}
with the smallest $|\beta|$ that brings $\varphi$ back to the limit. We keep $|\beta| < 1$\,rad so that the map stays monotonic. Each voice keeps its horizontal radius and its $z$.

Eq.~\eqref{eq:cal} moves a voice by $\beta$ at most, at $\theta = \pm\pi/2$, and leaves the far right and the far left in place. Those two points divide front from rear, so no voice crosses between them, and the order of the directions survives. The circle of R1 keeps C on the right, but its steps become unequal: wider where the scene dwells, narrower where it rarely goes. Like a temperament, the calibration spreads an error that cannot vanish, so that no single relation carries all of it.

**Results.** The scene leans left: 39 of the 52 positions have $x < 0$, the mean of $x$ is $-0.41$, and the centre of gravity lies 42\textdegree{} left of front, outside the frontal stage. [...] The calibration needs $\beta = 22^\circ$ to bring it back to the limit. The mean of $x$ rises to $-0.26$, and the positions on the right grow from 13 to 20. The median voice turns by 13\textdegree{}. Distance from the listener, height, front/rear position and the left--right order within every chord do not change, so distance still follows the radius set by R2 (correlation 0.96). The angular gaps between the voices of a chord change by 14\textdegree{} in median (34\textdegree{} at most). A tighter limit costs more: $\pm 15^\circ$ brings the mean to $-0.10$ but changes those gaps by up to 71\textdegree{}. Sliding the scene sideways would reach zero and drop that correlation to 0.21, and a rotation would carry consonant chords behind the listener. Ten of the twelve transpositions of the excerpt already sit inside the stage, and there the calibration does nothing.

**Limitations.** The calibration limits the lean and leaves most of it in place: the centroid of 12 of the 13 chords stays on the left. The limit also assumes a mostly frontal scene; when the voices surround the listener, the centre of gravity falls near the origin and its direction means little. Treating the origin of R1's map as an L1 parameter, or searching L1 parameters under constraints the composer declares, could reach balance with no correction after the rules.
