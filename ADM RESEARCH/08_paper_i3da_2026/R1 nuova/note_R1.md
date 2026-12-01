# Una R1 che dipende dalle relazioni fra le voci (5 nov 2026)

Prototipo, non applicato: `paper_rules.py` e `main.tex` restano come sono.
Codice: `r1_lib.py`, prove `prova1.py`–`prova3.py`, figure `figure_r1.py`.

## Perché la R1 attuale non può funzionare

- La tensione è una relazione fra note. R1 assegna un posto a ogni nota presa da sola, quindi non può rappresentarla.
- Il cerchio cromatico è al contrario rispetto all'idea iniziale: i semitoni sono vicini. Sul quartetto le coppie a semitono o settima distano in media 22°, le consonanze 87° (correlazione distanza angolare–dissonanza −0,63). A b. 19 La e Sib distano 22°.
- Togliere il Do a destra non basta: ricentrando ogni accordo sul cerchio cromatico si hanno 13 voci dietro, 10 in accordi consonanti, e la correlazione tensione–apertura diventa −0,81.
- Lo stesso brano trasposto nelle 12 tonalità dà media x da −0,53 a +0,16 e da 0 a 17 voci dietro.

## La regola proposta

Posti in ordine di partitura: a = −30°, −10°, +10°, +30° (vl I, vl II, vla, vc). ±30° è la coppia frontale L/R.

    d_i = media dei pesi fra la voce i e le altre voci   (la media dei d_i è t)
    psi_i = |a_i| + pi · sin²(pi · d_i / 2)              (angolo dal fronte, sul lato della voce)
    z_i = (d_i − t) + 0,3 · (p_i − p̄) / 12               (somma zero: l'altezza dell'accordo resta a R3)

R2 e R3 non cambiano. La curva a S (d = 0,5 → 90°, d = 1 → 180°) lascia ordinate le triadi. La legge lineare mette due voci a 2° in 6 accordi.

Riferimenti, gradi dal fronte [vl I, vl II, vla, vc]: Do maggiore −32, −14, +22, +32; Sol7 (Fa, Si, Re, Sol) −143, −72, +20, +67; dim7 −97, −77, +77, +97; cluster cromatico tutte dietro.

## Confronto sul quartetto

| | attuale | proposta |
|---|---|---|
| Semitono o settima, distanza media | 22° | 133° |
| Consonanze, distanza media | 87° | 47° |
| Media x, senza calibrazione | −0,41 | +0,01 |
| Media x nelle 12 trasposizioni | da −0,53 a +0,16 | sempre +0,01 |
| Voci dietro nelle 12 trasposizioni | da 0 a 17 | sempre 2 |
| Voci dietro | 5 (bb. 1, 19, 21) | 2 (bb. 19, 21) |
| Accordi con due voci a meno di 5° | 12 | 0 |
| Cambi di lato | 12 | 0 |
| Movimento medio fra accordi | 0,69 | 0,29 |
| Forme diverse su 13 accordi | 13 | 9 |

Invarianza alla trasposizione e zero cambi di lato sono per costruzione. Il legame fra movimento e variazione di tensione (0,04 → 0,83) in gran parte anche.

Altri brani, media x: Quartetto archi −0,36 → 0,00; quartet −0,17 → −0,03; quartet2 −0,17 → −0,03. Voci dietro in accordi consonanti in quartet: 11 → 0. Le 24 assegnazioni dei posti danno media x fra −0,02 e +0,02. La media vicina a zero non è garantita: se le voci di un lato sono più dissonanti la scena pende, e allora la pendenza ha un significato.

Con i pesi di Huron 1994 (riscalati su 0–1: 1, 0,68, 0,24, 0,32, 0, 0,63): media x 0,00, 3 voci dietro, solo bb. 19 e 21. Possibile risposta al Minor 1. Valori presi dal pacchetto R `incon`: verificarli sull'articolo prima di citarli.

## Costi

1. L'armonia non si vede più: si vede solo la tensione. Sol minore e Re minore hanno la stessa forma, bb. 11, 13 e 15 hanno gli stessi angoli.
2. Scena calma: 10 accordi su 13 stanno entro ±45°, tutto accade alle bb. 1, 19, 21. Il limite è dell'estratto (t ≈ 0,1 quasi ovunque): il caso di studio dovrebbe attraversare la tensione.
3. Una nota ferma si muove se cambia l'accordo attorno: il Fa del vl I va da −36° (b. 19) a −115° (b. 21).
4. Un urto spinge entrambe le voci: la regola non sa quale è la dissonanza.
5. L'altezza resta irrisolta: 35 posizioni su 52 sotto il piano (36 oggi). Dipende da R3.

## Alternative scartate

- Cerchio cromatico ricentrato: vedi sopra.
- Cerchio delle quinte ricentrato: triade in 120°, semitono a 150°, media x 0 per accordo. Ma il picco non va dietro (Fa, La, Sib sta in una scala diatonica), voci sovrapposte in 12 accordi, 23 cambi di lato.
