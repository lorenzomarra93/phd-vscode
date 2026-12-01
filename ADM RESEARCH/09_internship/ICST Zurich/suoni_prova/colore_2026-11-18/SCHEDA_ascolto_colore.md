# Scheda d'ascolto: il colore spettrale (18 novembre 2026, sala test 18–21)

**Domanda della sessione.** Quando due suoni continui differiscono **solo nel colore**, quello che sento segue la *sovrapposizione* (quanto stanno nelle stesse bande) o lo *spostamento medio* (quanto sono lontani i profili)? E lo spazio cambia il giudizio?

Tutti i suoni sono sintesi additiva continua: stessa entrata e uscita (0,5 s), niente attacchi, niente modulazioni, stessa loudness (−23 LUFS), mono e asciutti. **La sincronia è sempre 1: cambia solo il colore.** Ogni suono ha fasi casuali e una lievissima deriva propria (±1,5 cent), quindi due suoni con lo stesso spettro non sono la stessa forma d'onda e non formano un'immagine fantasma.

## Preparazione in Reaper (10 minuti)

1. Due tracce mono, **A** e **B**, ciascuna su una sorgente diversa dell'encoder ICST. Stessa distanza, elevazione 0.
2. Tre posizioni da provare per ogni coppia:
   - **0°**: tutte e due davanti, nello stesso punto;
   - **30°**: A a −15°, B a +15°;
   - **90°**: A a −45°, B a +45°.
3. Item in loop, 10 s. Livello d'ascolto comodo e sempre uguale. Niente riverbero.
4. Per la regola (facoltativo, alla fine): pannello **Differenza di spettro** e script `spettro_regola.lua`. Istruzioni in `reaper/spettro_LEGGIMI.md`.

## Come rispondere

Per ogni coppia e ogni posizione, due giudizi separati:
- **Quanti?** **1** = un suono solo; **1+** = uno domina, l'altro lo colora (uno con un alone); **2** = due suoni.
- **Colore?** Da **1** = stesso colore a **5** = colore molto diverso. Va dato indipendentemente da quanti ne senti.

Il primo giudizio è la fusione, il secondo la somiglianza di colore: le due misure potrebbero seguire l'uno o l'altro. Ascolta prima la C1 come riferimento dell'"uno".

## Coppie statiche (10 s)

Le colonne Sovr. e Spost. contengono i valori calcolati: la sovrapposizione va da 0 a 1, lo spostamento è in bande. Sovr. alta e Spost. basso vogliono dire "simili".

| Coppia | Suono A | Suono B | Sovr. | Spost. | Quanti 0° | Quanti 30° | Quanti 90° | Colore 1–5 | Note |
|---|---|---|---|---|---|---|---|---|---|
| C1 | A_dente220 | C1_dente220_copia | 1,00 | 0,0 | | | | | |
| C2a | A_dente220 | C2a_dente220_lp3000 | 0,82 | 2,4 | | | | | |
| C2b | A_dente220 | C2b_dente220_lp1200 | 0,64 | 4,8 | | | | | |
| C2c | A_dente220 | C2c_dente220_lp500 | 0,45 | 7,2 | | | | | |
| C3a | A_dente220 | C3a_dente233 (semitono) | 0,93 | 0,3 | | | | | |
| C3b | A_dente220 | C3b_dente330 (quinta) | 0,67 | 1,5 | | | | | |
| C3c | A_dente220 | C3c_dente440 (ottava) | 0,68 | 2,3 | | | | | |
| C4 | C4_A_dente220_formante500 | C4_B_dente220_formante1500 | 0,81 | 1,2 | | | | | |
| C5 | C5_A_sinusoide1000 | C5_B_rumore_stretto1000 | 0,87 | 0,1 | | | | | |

**Che cosa prevedono le due misure (dal più simile al meno simile):**
- sovrapposizione: C1 > C3a > C5 > C2a ≈ C4 > C3c ≈ C3b > C2b > C2c;
- spostamento: C1 > C5 > C3a > C4 > C3b > C3c ≈ C2a > C2b > C2c.

**Dove le misure possono sbagliare (da controllare a orecchio):**
- **C5.** Per tutte e due le misure tono e rumore nella stessa banda sono quasi uguali. All'ascolto?
- **C3b e C3c.** Quinta e ottava hanno un rapporto armonico: possono fondersi per armonicità, anche se le misure le danno lontane. Il semitono (C3a) è vicinissimo per le misure ma batte.
- **C2a.** Le due misure non sono d'accordo: la sovrapposizione la dà vicina (0,82), lo spostamento lontana (2,4 bande), come l'ottava.

## Coppie che cambiano (40 s): dove cambia lo stato?

Posizione fissa a **30°**. Ascolta dall'inizio alla fine e annota il secondo in cui passi da 1 a 1+ e da 1+ a 2. Poi confronta con le curve in `curve_S1_S2.png`.

| Coppia | Suono A | Suono B | 1 → 1+ (s) | 1+ → 2 (s) | Note |
|---|---|---|---|---|---|
| S1 | SA_dente220_40s | S1_dente220_filtro_scende (12 kHz → 300 Hz) | | | |
| S2 | SA_dente220_40s | S2_dente220_rumore_sale (−40 → 0 dB) | | | |

Valori calcolati lungo il tempo:

| t (s) | 0 | 8 | 16 | 24 | 32 | 40 |
|---|---|---|---|---|---|---|
| S1 sovrapposizione | 0,98 | 0,92 | 0,81 | 0,66 | 0,50 | 0,39 |
| S1 spostamento (bande) | 0,2 | 1,1 | 2,6 | 4,5 | 6,6 | 7,9 |
| S2 sovrapposizione | 1,00 | 0,98 | 0,95 | 0,93 | 0,87 | 0,87 |
| S2 spostamento (bande) | 0,0 | 0,2 | 0,4 | 0,5 | 0,7 | 0,6 |

Nota su S2: per le misure il rumore cambia poco il colore anche quando arriva a 0 dB, perché lo spettro del rumore rosa assomiglia a quello del dente di sega. Se all'ascolto il rumore apre il suono molto prima, è la differenza fra **tono e rumore**, che il colore spettrale non vede.

## Se resta tempo (facoltativo)

S1 con la regola minimale: A = `SA_dente220_40s`, B = `S1_dente220_filtro_scende`, Regola +60, prima con Misura Sovrapposizione (apertura fino a circa 38°), poi con Spostamento (fino a 60°). Lancia `spettro_regola.lua` e ascolta quale delle due apre il suono dove l'hai sentito aprirsi tu.

## Dopo la sessione

Tieni questa tabella compilata e qualche frase su che cosa ti ha sorpreso. Domani la confrontiamo con le due misure: è il primo dato della ricerca sul colore.
