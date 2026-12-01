# Otto grani

Strumento granulare in Max 9: 8 voci leggono grani da un massimo di 4 campioni con altezza. Il Morph passa da un campione all'altro, lo Slop porta le voci dall'unisono ai gradi di una scala microtonale. Ogni voce ha la sua uscita: 8 voci = 8 sorgenti dell'AmbiEncoder per lo studio ICST. Altezza, Slop, scala, inviluppo, registrazione e uscite separate funzionano come in *Otto archi* (`../otto_archi/LEGGIMI.md`, anche per BlackHole e l'ascolto in cuffia).

**File:** `otto_grani.maxpat` (Presentation Mode), `otto_grani.genexpr` (il suono, incorporato nel `gen~`), `otto_grani.js` (campioni, nota e livello dei campioni, scala, registro dei parametri, registrazione), `make_patch.py` (rigenera la patch), `prototipo.py` (stesso motore in Python, per le verifiche), `prove/` (esempio e anteprima).

## Campioni

Il pulsante accanto ad A, B, C, D apre un file audio; si legge il canale 1. Al caricamento lo script:
- rileva la nota con YIN su 9 finestre fra il 20 % e l'80 % del file (mediana) e la mostra in Hz; se è sbagliata, scrivi quella giusta nella casella a destra;
- porta il campione a −12 dBFS efficaci, così il Morph non pende verso il file più forte (il guadagno è scritto accanto al nome);
- con A, imposta la Fondamentale sulla nota di A.

Il Morph attraversa i campioni caricati, nell'ordine A, B, C, D.

## Controlli dei grani

| Controllo | Che cosa fa |
|---|---|
| Posizione | punto di lettura nel file (0 inizio, 1 fine); conviene la parte tenuta della nota |
| Scorrimento | la posizione avanza da sola (1 = un file intero in 10 s; negativo all'indietro) |
| Dispersione | oscillazione casuale della posizione, 0–2000 ms |
| Grano | durata del grano, 10–1000 ms |
| Densità | grani sovrapposti per voce, 1–6 |
| Irregolarità | quanto è irregolare il ritmo dei grani |
| Spread | ogni voce prende un punto diverso del Morph, della Posizione e della Brillantezza |

Ogni grano legge il campione alla velocità che porta la sua nota all'altezza della voce, istante per istante: Slop, vibrato e Vita agiscono anche dentro il grano.

## Stato

Verificato fuori da Max (30 novembre 2026), con `cello.wav` e `flute.wav` di `ICST Pipeline/Audio exemples`:
- nota rilevata: violoncello 110,0 Hz (pYIN 110,3), flauto 523,1 Hz (pYIN 524,8), in 0,2–0,3 s;
- trasposizione esatta: con campioni sintetici di altezza nota l'uscita sta a −0,35 cent da 110 Hz dentro il grano (con grani brevi lo spettro è una banda larga circa 1/grano: misurarne il picco inganna);
- Slop a 1: voci sui gradi entro 10 cent (misura pYIN sulle voci granulari);
- Morph con la normalizzazione: baricentro 911 → 676 → 350 Hz da violoncello a flauto (senza, il flauto a +29 dB copriva il violoncello);
- nessun valore non numerico con densità 6, grano 1 s, dispersione 2 s.

Esempio di 40 s (violoncello → flauto, Slop 0 → 1, scala di Archytas): `prove/demo_otto_grani_mix.wav` e `_voci.wav`.

**Mai aperta in Max.** Da controllare: che il `gen~` compili (errori nella finestra del `gen~` e nella Max Console); che dopo il caricamento compaiano nome e nota (se il `buffer~` non avvisa a lettura finita, lo script analizza comunque dopo 1,5 s).

**30 novembre 2026, sera.** Il ripiego a 1,5 s non rilancia più l'analisi quando `buffer~` ha già avvisato (prima poteva partire due volte); cambia solo `otto_grani.js`, la patch è la stessa.
