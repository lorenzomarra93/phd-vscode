# Differenza di spettro: la regola minimale (18 novembre 2026)

Tre controlli, un tasto solo. Solo la differenza di spettro: niente sincronia, niente portante e seguace. I due suoni si aprono **simmetricamente attorno al fronte**: A a sinistra, B a destra.

## File
- `spettro_pannello.jsfx`: il pannello. Copia installata in `~/Library/Application Support/REAPER/Effects/ICST_regole/`; se lo modifichi qui, ricopialo là.
- `spettro_regola.lua`: analisi e applicazione in un colpo solo.
- `../pipeline/differenza_spettro.py`: l'analisi (Python di `ADM RESEARCH/.venv`).

## Il pannello
| Controllo | Che cosa fa |
|---|---|
| **Regola** (−90…+90°) | + accordo: più gli spettri sono diversi, più i suoni si separano, fino a quei gradi. − contraddizione: più sono simili, più si separano. 0 = spenta. |
| **Misura** | *Sovrapposizione* (quanto stanno nelle stesse bande) oppure *Spostamento* (quanto sono lontani i profili; 8 bande = differenza 1). |
| **Correzione** (±45°) | a orecchio, si somma all'apertura. È il registro delle tue scelte. |

Tre curve nascoste, scritte dallo script: le due differenze e l'apertura applicata. Le vedi fra le automazioni del pannello.

## Uso
1. Aggiungi l'effetto **JS: Differenza di spettro - regola minimale (ICST 2026)** su una traccia qualsiasi (se non compare: F5 nella finestra degli effetti).
2. Metti i due suoni sulle tracce delle **sorgenti 1 e 2** dell'encoder. La traccia più in alto è A (sorgente 1).
3. Selezione temporale sulla durata dei suoni; seleziona **le due tracce**.
4. *Actions → Load ReaScript… → `spettro_regola.lua`* → Run (assegnagli un tasto).
5. La console dice differenza minima e massima, apertura, punti scritti. Il radar dell'encoder mostra A e B che si aprono.
6. Cambi Regola, Misura o Correzione → rilanci lo script.

Prova consigliata: `SA_dente220_40s` (A) + `S1_dente220_filtro_scende` (B), Regola +60.
- con Sovrapposizione l'apertura va da circa 1° a circa 38°;
- con Spostamento va da circa 2° a 60°.

Valori calcolati con un Reaper simulato.

## Che cosa cambia rispetto a Regola 1
Le sorgenti, il raggio (1) e il piano orizzontale sono costanti in testa allo script (`SORGENTE_A`, `SORGENTE_B`, `RAGGIO`). Le costanti dell'analisi (soglia −60 dB, esponente 0,23, lisciatura 1 s, scala 8 bande) sono scritte nel CSV e nella console. Il vecchio pannello Regola 1 e i suoi script restano: non toccano le stesse curve, ma scrivono sulle stesse sorgenti dell'encoder, quindi usane uno alla volta.

## Limiti
- Si analizza l'audio degli item, prima degli effetti.
- Provato solo con un Reaper simulato (Lua vero, Python vero, audio vero): manca la prova in Reaper, e il JSFX non è mai stato caricato.
