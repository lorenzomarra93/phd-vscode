# Prototipo: vicinanza temporale degli eventi (14 dic 2026)

Domanda di Lorenzo: sostituire la *rhythmic coincidence* (correlazione degli inviluppi, modulo 3 v3e) con una misura che porti la vicinanza/lontananza dei colpi nel tempo nella vicinanza/lontananza nello spazio, valida anche per il repertorio elettroacustico senza ritmi ciclici.

Lo strumento non è stato toccato. `vicinanza_temporale.py` usa il rilevatore di eventi dello strumento (`pipeline/timbro_spazio.py`) e la correlazione del modulo 3 (`pipeline/timbro_spazio3.py`), così il confronto è alla pari. Si lancia con la .venv di ADM RESEARCH e scrive in `risultati/` audio, figure e `riassunto.md`.

## Le tre misure confrontate

1. **Attuale**: correlazione degli inviluppi K a 5 ms sull'ultimo mezzo secondo, (r + 1)/2.
2. **Assoluta (proposta)**: per ogni evento, la distanza in ms dall'evento più vicino dell'altra traccia, nei due versi, media sugli eventi dell'ultimo 1,5 s. Scala logaritmica: ≤ 35 ms vale 1, ≥ 1 s vale 0.
3. **Relativa (variante)**: la stessa distanza divisa per metà dell'intervallo tipico fra gli eventi *dentro* ciascuna traccia (mediana locale). Sotto 35 ms vale comunque 1. Non presuppone un ciclo: si rapporta alla densità locale degli eventi.

Per le misure 2 e 3 un evento conta 35 ms dopo il suo inizio: il compagno simultaneo ha il tempo di arrivare, e la curva non ha cali spuri. Se una traccia tace si tiene l'ultimo valore.

## Casi costruiti

- **A, ciclico a 4 tracce (20 s, 120 bpm):** T1 e T2 all'unisono (±8 ms), T3 in controtempo di un ottavo, T4 libera.
- **B, acusmatico libero (60 s):** eventi di tre tipi (impulso, risonanza, crescendo). B risponde ad A dopo 40–80 ms (0–20 s), poi dopo 350–500 ms (20–40 s), poi è indipendente (40–60 s).
- **C, miniatura R2 (30 s):** tick a 8,0 e 8,1 al secondo; insieme a 0, 10, 20 s, alternati a 5, 15, 25 s.

## Risultati (medie per tratto)

| caso | coppia / tratto | attuale | assoluta | relativa |
|---|---|---|---|---|
| A | T1–T2 unisono | 0.90 | 1.00 | 1.00 |
| A | T1–T3 controtempo | 0.36 | 0.41 | 0.00 |
| A | T1–T4 libera | 0.48 | 0.58 | 0.44 |
| B | risposta a 40–80 ms | 0.79 | 0.84 | 0.92 |
| B | risposta a 350–500 ms | 0.48 | 0.26 | 0.40 |
| B | indipendente | 0.60 | 0.28 | 0.37 |
| C | alternati (≈ 5 s) | 0.42 | 0.88 | 0.35 |
| C | insieme (≈ 10 s) | 0.86 | 1.00 | 1.00 |

## Cosa si vede

- **L'attuale sbaglia l'ordine nel caso libero:** B indipendente (0,60) risulta più vicino di B che risponde (0,48), per le code delle risonanze che si sovrappongono. In R2 resta piatta a 0,42 per gran parte del ciclo: distingue solo "insieme" da "non insieme".
- **L'assoluta funziona sul materiale libero e lento, ma non sui ritmi veloci.** In R2 due tick alternati a 8 al secondo distano 62 ms, quindi per la scala assoluta sono quasi insieme (0,88). Il problema non è il ciclo ma la velocità: a 8 eventi al secondo 62 ms sono metà dell'intervallo.
- **La relativa è la sola che ordina bene tutti e tre i casi:** segue la deriva di fase di R2 (da 1 a circa 0,2 e ritorno), distingue i tre tratti di B, mette l'unisono a 1 e il controtempo a 0. Non ha bisogno di un ciclo: si rapporta alla densità locale.
- **Nessuna delle tre distingue un rapporto stabile dall'indipendenza.** Una risposta costante a 400 ms (0,40) e un ritmo indipendente (0,37) hanno valori simili; il controtempo regolare (0) e la traccia libera (0,44) pure, con l'ordine opposto. Per questo servirebbe il secondo numero, la regolarità del ritardo (idea annotata, non costruita).
- **Limite del rilevatore:** sopra le code lunghe delle risonanze alcuni eventi non vengono trovati (nel caso B, tratto 1, A 13 eventi e B 10). Vale per tutte le misure a eventi.

## Decisioni aperte

1. Assoluta, relativa, oppure relativa con un tetto assoluto (oltre ~1 s mai "vicino", anche in un brano rarefatto).
2. Densità diverse: media nei due versi (attuale scelta) oppure dal punto di vista della traccia più rada.
3. Nome: *temporal proximity* al posto di *rhythmic coincidence*.
4. Se cambiare il modulo 3 prima del congelamento e del pilota (entro il 23 dic): vanno aggiornati nota per Hanna, paper v4 e documento di metodologia.
