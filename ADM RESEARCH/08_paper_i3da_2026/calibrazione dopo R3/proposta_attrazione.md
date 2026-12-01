# Attrazione verso il fronte (5 nov 2026)

**APPLICATA il 5 nov in `I3da_paper_Lorenzo_Marra_DEFINITIVO/main.tex` e `references.bib`.** Codice: `attract_to_front` in `src/cre/calibration.py`, flag `--calibrate-front` in `run_paper_pipeline.py`, `plot_calibration_front` in `plot_paper_figures.py`. Timeline: `outputs/i3da_final_calibrated.csv` è ora l'attrazione; le precedenti sono `i3da_final_calibrated_rotazione.csv` e `i3da_final_calibrated_sposta_comprime.csv`. Figura: `figures/fig_calibration_front.png`. Paper con la rotazione: `main_con_rotazione.tex`; PDF attuale: `paper_con_attrazione.pdf` (9 pagine). Numeri dei Results ricalcolati da `numeri_paper.py`.

Citazioni aggiunte: Mills 1958 (J. Acoust. Soc. Am. 30(4), 237–246); Gerzon e Barton 1992 (92nd AES Convention, paper 3345), attribuzione della forward dominance letta nella tesi di Kronlachner; Kronlachner 2014 (tesi letta, sezione Warping).

Idea di Lorenzo: non avvicinare la media di x a zero, ma prediligere il fronte (±30°), perché l'ascolto risolve meglio la direzione davanti, e conservare l'effetto spaziale. Gli estremi di tutto il brano restano fermi, le altre voci si avvicinano al centro con legge esponenziale. Codice: `attrazione.py`, `attrazione2.py`, `attrazione3.py`. Figura: `anteprima_attrazione.png`.

## Formula

psi = angolo dal fronte, E = angolo massimo di tutto il brano su quel lato (quartetto: sinistra 127°, destra 54,5°):

    psi' = segno(psi) · E · (exp(k · |psi| / E) − 1) / (exp(k) − 1)

Raggio e z non cambiano. k = 0 non cambia nulla. k è una costante di L1 come kappa, phi e lambda. La curva ha pendenza diversa da zero al centro, quindi le voci vicine al fronte non collassano; con una legge di potenza sì. Attrarre verso il fronte non manda mai una voce dietro, quindi serve una sola regola di arresto: k si riduce solo se toglierebbe dal retro una voce del picco di tensione.

## Quartetto

| | Nessuna | Rotazione 12° | Attrazione k = 1,5 |
|---|---|---|---|
| Posizioni entro ±30° | 17 % | 29 % | 38 % |
| Angolo mediano dal fronte | 54° | 59° | 47° |
| Baricentro | 42° a sinistra | 30° a sinistra | 27° a sinistra |
| Media x | −0,41 | −0,31 | −0,32 |
| Angolo medio, consonanti / tesi | 55° / 67° | 51° / 58° | 41° / 55° |
| Estremi | | si spostano di 12° | fermi |
| Voci dietro | 5 (bb. 1, 19, 21) | 5 | 4 (bb. 19, 21) |
| Distanza–R2 | 0,95 | 0,96 | 0,95 |
| Forma dell'accordo | 1,00 | 1,00 | 0,94 |
| Scarti fra le voci, massimo | 0° | 0° | 31° |
| Movimento fra accordi | 0,69 | 0,69 | 0,62 |

Posizioni delle note a t = 0,108 (gradi dal fronte): Re +54 → +54, Mib +36 → +27, Fa +1 → 0, Fa# −17 → −8, Sol −35 → −19, La −71 → −47, Sib −88 → −67.

b. 19: vl II −127 fermo, viola e violoncello −105 → −90 (esattamente sul lato), vl I −19 → −9. b. 1: la viola −104 → −89, esce dal retro.

Forze: k = 1 → 29 %, 5 dietro, forma 0,97. k = 2 → 42 %, 2 dietro, forma 0,89. k = 2,87 (mediana a 30°) → 54 %, 2 dietro, forma 0,78. Una mediana a 30° come obiettivo fisso è troppo forte: su Quartetto archi dà forma 0,72.

## Altri casi (k = 1,5, ridotta dalla regola se serve)

| Brano | k | Entro ±30° | Baricentro | Voci consonanti dietro | Forma |
|---|---|---|---|---|---|
| Quartetto archi | 1,50 | 20 → 39 % | −35° → −23° | 0 → 0 | 0,93 |
| quartet | 1,41 | 8 → 14 % | −54° → −25° | 11 → 0 | 0,90 |
| quartet2 | 1,41 | 8 → 14 % | −53° → −25° | 11 → 0 | 0,90 |
| Quartetto +1 semitono | 1,50 | 17 → 38 % | −60° → −40° | 12 → 0 | 0,91 |
| Quartetto +5 semitoni | 1,50 | 4 → 40 % | +19° → +11° | 4 → 2 | 0,88 |

## Limiti

- La scena non è più rigida: il paper perde la frase "no angle between voices changes".
- Viola e violoncello di b. 19 finiscono a −90°: dietro solo di nome, di fatto di lato.
- Le voci non cambiano lato: 39 posizioni restano a sinistra.
- Un solo punto isolato decide la scala di un lato.
- La giustificazione è una scelta di progetto, non un risultato: il paper non misura l'ascolto.

Sulla risoluzione: migliore davanti, peggiore di lato, intermedia dietro. I valori di Blauert che ricordo (3,6°, 10°, 5,5°) non sono stati confermati da una ricerca rapida: controllarli sul libro prima di citarli. "Attenzione" non va scritto.

## Se si applica

Stessi punti della rotazione: abstract, contributi, Fig. 2, Global Calibration, Results, Fig. 6, Limitations. Codice nuovo accanto a `rotate_into_stage`, che resta. Da rifare timeline e figura.

## Rilevanza scientifica: bilanciare i lati o favorire il fronte (5 nov)

Giudizio: favorire il fronte è più rilevante, ma il contributo vero è la seconda metà della frase, conservare il senso delle regole.

- Equilibrio sinistra–destra: già studiato nel mixaggio automatico (Perez Gonzalez e Reiss 2007, 2010; Mansbridge, Finn e Reiss 2012), dove la bilancia è di energia e spettro. La media di x nel tempo non è una variabile percettiva. Problema poco aperto.
- Fronte: l'acuità è massima davanti e peggiora verso i lati (Mills 1958, da fonti secondarie). Vale per la risoluzione, non per la preferenza: Rumsey et al. 2005 non verificato sui pesi; Marins, Rumsey e Zielinski riportano 0,71 timbro, 0,17 surround, 0,11 fronte in un altro esperimento.
- Spostare verso il fronte non è nuovo: dominance di Gerzon (trasformazione di Lorentz su B-format), FoaDominate, FoaFocus, FoaZoom nell'Ambisonic Toolkit, warping in Kronlachner 2014. Sono trasformazioni del segnale e non conoscono regole né tensione.
- Nessuno dei precedenti trovati dichiara quali relazioni musicali conservare e si ferma quando si romperebbero. Ricerca non esaustiva.
- Limite: il fronte vale se l'ascoltatore ha un davanti (sala, cinema), non in cupole, installazioni, ascolto con tracciamento della testa.

Riferimenti da verificare prima di citarli: Gerzon e Barton 1992; Kronlachner e Zotter 2014; Mills 1958.
