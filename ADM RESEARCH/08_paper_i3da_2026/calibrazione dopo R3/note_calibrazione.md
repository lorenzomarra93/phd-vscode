# Calibrazione dopo R1, R2, R3 (5 nov 2026)

Dati: `03_parameter_space_mapping_pipeline/outputs/i3da_final_raw.csv`, rigenerato oggi byte per byte. Codice: `cal_lib.py`. Figura: `confronto_calibrazioni.png`.

## Il vincolo

R2 e R3 non toccano l'azimut, quindi una calibrazione sulla direzione commuta con loro: farla dopo R3 o dentro R1 dà lo stesso risultato.

Una mappa globale rigida che tiene fermo l'ascoltatore è una rotazione o uno specchio. Se deve anche conservare il fronte/retro restano solo l'identità e lo specchio sinistra–destra, e nessuna delle due porta la media a zero. Quindi una calibrazione dopo le regole che conserva distanze e fronte/retro deve deformare gli angoli oppure cambiare nel tempo.

## Confronto sul quartetto (52 posizioni)

| Calibrazione | media x | distanza–R2 | dietro (consonanti) | azimut mediano | forma dell'accordo (corr. scarti) |
|---|---|---|---|---|---|
| Nessuna | −0,41 | 0,95 | 5 (0) | 0° | 1,00 |
| Sposta e comprime (paper) | 0,00 | 0,21 | 5 (0) | 17° | 0,85 |
| Rotazione −41,6° | 0,00 | 0,95 | 7 (6) | 42° | 1,00 |
| Mappa dell'angolo, β = 0,754 | 0,00 | 0,95 | 5 (0) | 30° | 0,68 |
| Specchio da b. 17 | +0,02 | 0,95 | 5 (0) | 0° o ~180° | 1,00 |

La metrica distanza–R2 del paper è la distanza orizzontale dopo il taglio al cubo. Senza taglio vale 1,00, e 1,00 anche con una scala uniforme di x e y (0,93).

Potenza (γ = 2,48) e sposta + riproietta danno lo stesso tipo di risultato della mappa dell'angolo (corr. 0,76 e 0,64): la famiglia è una sola, cambia la formula.

## Formula proposta

Per ogni posizione, r e θ da (x, y):

cos θ' = (cos θ + β) / (1 + β cos θ)
sin θ' = sin θ √(1 − β²) / (1 + β cos θ)

equivalente a tan(θ'/2) = k tan(θ/2), k = √((1 − β)/(1 + β)). Nuova posizione: (r cos θ', r sin θ'). z non cambia. β si ricava imponendo media di x pesata = 0: la media cresce con β, quindi la soluzione è unica. β = 0 lascia tutto com'è.

Cosa conserva: distanza di R2, altezza, fronte/retro, ordine sinistra–destra in ogni accordo, e la direzione resta funzione solo di pc e t. Con sposta e comprime la direzione dipende anche dalla dinamica.

Cosa cede: gli scarti angolari dentro l'accordo (mediana 27°, massimo 83°) e il movimento medio fra accordi (0,69 → 0,95).

Direzioni a t = 0,108 (gradi da destra, 90° = davanti): D 36→14, Eb 54→21, F 89→41, F# 107→54, G 125→71, A 161→131, Bb 178→176.

## Correzione parziale

| media x | β | azimut mediano | forma dell'accordo |
|---|---|---|---|
| −0,30 | 0,26 | 8° | 0,97 |
| −0,20 | 0,47 | 14° | 0,90 |
| −0,10 | 0,63 | 21° | 0,80 |
| 0 | 0,75 | 30° | 0,68 |

## Altri brani (stessa pipeline)

| Brano | eventi | media x | β | distanza–R2 sposta / mappa |
|---|---|---|---|---|
| quartetto archi i3da | 13 | −0,41 | 0,75 | 0,21 / 0,95 |
| Quartetto archi | 24 | −0,36 | 0,71 | 0,23 / 0,99 |
| quartet | 16 | −0,17 | 0,52 | 0,37 / 0,98 |
| quartet2 | 16 | −0,17 | 0,52 | 0,39 / 0,98 |

Tutti dello stesso autore e con armonia affine: non è una prova di generalità.

## Specchio

Media x con la cucitura a b. 13: +0,14; b. 15: +0,07; b. 17: +0,02. Il baricentro per accordo resta sbilanciato in ogni metà (−0,3, poi +0,5): bilancia solo il totale, quindi è una scelta di forma più che una calibrazione.

## Altezza (asse separato)

z va da −0,97 a +0,57; 36 posizioni su 52 sono sotto il piano e il dispatcher le taglia a 0; in 6 accordi due oggetti coincidono. Una mappa lineare di z su [0, 1] dopo R3 li separa tutti (0 accordi coincidenti). Non ancora valutata per il resto.

## Ragionamento generale (5 nov, proposta, non decisa)

Ogni regola ha un riferimento: uno zero e una scala. R1 lo prende da una convenzione arbitraria (Do a destra), R2 da una convenzione (mp neutro), R3 dal brano (p_mid, p_range). Il dispatcher lo prende dal renderer (z in [0, 1]). Lo sbilanciamento nasce qui: R3 si riferisce al brano e R1 no.

Sotto lo stesso nome ci sono tre cose diverse:
- correzione di un riferimento arbitrario: va prima delle regole;
- vincolo globale dichiarato dal compositore: va dopo, o in un ciclo sui parametri;
- adattamento all'impianto: va dopo, ed è l'unico vero senso di "calibrazione".

Fra le regole non serve: ogni regola possiede una proprietà, quindi una correzione lì equivale a farla dopo.

La media x = 0 è un obiettivo debole: lo specchio da b. 17 lo soddisfa con due metà sbilanciate, e non ha una ragione musicale. Vincoli con una ragione: dietro solo al picco, separazione minima fra oggetti (uno o molti), apertura massima al culmine.

### Prima e dopo insieme (`prima_e_dopo.py`)

| Origine di R1 | media x prima | voci dietro | β dopo | forma dell'accordo | azimut mediano (dopo) |
|---|---|---|---|---|---|
| Do (o = 0) | −0,41 | 5: bb. 1, 19, 21 | 0,75 | 0,68 | 30° |
| o = 1 | −0,24 | 2: bb. 19, 21 | 0,50 | 0,88 | 15° |
| o = 1,5 (Sol davanti) | −0,15 | 1: b. 19 | 0,30 | 0,96 | 10° |
| o = 2 | −0,05 | 0 | 0,10 | 1,00 | 4° |

Media finale 0 in tutti i casi, distanze di R2 conservate, nessuna voce dietro in accordi consonanti. Il costo dell'origine è il retro: l'abstract ("three of its four voices behind") andrebbe riscritto.
