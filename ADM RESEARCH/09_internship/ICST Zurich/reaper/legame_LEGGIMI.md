# Legame variabile: regola 1, modello (c) (23 novembre 2026)

Ogni suono ha il suo percorso. La somiglianza di spettro decide quanto movimento condividono: più gli spettri sono simili, più i due suoni si raggruppano (in accordo). Con il Legame negativo vale il contrario (contraddizione): i suoni simili prendono strade diverse.

L'analisi è la stessa del pannello del 18 novembre (`../pipeline/differenza_spettro.py`): sovrapposizione o spostamento sulle 24 bande Bark.

## File
- `legame_pannello.jsfx`: il pannello. Copia installata in `~/Library/Application Support/REAPER/Effects/ICST_regole/`; se lo modifichi qui, ricopialo là.
- `legame_regola.lua`: analisi e applicazione in un colpo solo.
- `prove/finto_reaper_legame.py`: la prova con un Reaper simulato (serve `lupa`; vedi in fondo).

## Il pannello
| Controllo | Che cosa fa |
|---|---|
| **Legame** (−1…+1) | + accordo: spettri simili → movimento condiviso. − contraddizione: spettri simili → movimenti indipendenti. 0 = regola spenta, ognuno segue il proprio percorso. |
| **Misura** | *Sovrapposizione* oppure *Spostamento*, come il 18 novembre. |
| **Che cosa condividono** | *Movimento e posizione*: legati, i due suoni vanno nello stesso punto (un gruppo solo). *Solo movimento*: legati, si muovono in parallelo alla distanza che avevano all'inizio della selezione. |
| **Correzione del legame** (±1) | a orecchio, si somma al legame. È il registro delle tue scelte. |
| **Percorso proprio di A / di B** (azimut, −180…+180°) | il movimento di ciascun suono. Disegnalo come curva di automazione del pannello. 0 = davanti, positivo = destra. |

Curve nascoste, scritte dallo script: le due differenze, il legame applicato, gli azimut applicati di A e B. La finestra del pannello disegna un piccolo radar: cerchi vuoti = percorsi propri, cerchi pieni = posizioni applicate, la linea fra i due è più chiara quanto più forte è il legame. Il radar si muove durante la riproduzione.

## Come funziona
Per ogni istante:
- somiglianza s = 1 − differenza;
- legame L = Legame × s (accordo) oppure |Legame| × (1 − s) (contraddizione), più la correzione, fra 0 e 1;
- centro = media dei due percorsi propri; D = distanza fra i percorsi;
- separazione = (1 − L) × D, oppure, con *Solo movimento*, (1 − L) × D + L × D₀;
- A = centro − separazione/2, B = centro + separazione/2, sul piano orizzontale, raggio 1.

Con L = 0 i suoni seguono esattamente i loro percorsi. Con L = 1 sono un gruppo: nello stesso punto, oppure in moto parallelo.

## Uso
1. Aggiungi l'effetto **JS: Legame variabile - regola 1c (ICST 2026)** su una traccia qualsiasi (se non compare: F5 nella finestra degli effetti).
2. Metti i due suoni sulle tracce delle **sorgenti 1 e 2** dell'encoder. La traccia più in alto è A (sorgente 1).
3. Disegna le curve **Percorso proprio di A** e **di B**. Se non ci sono, lo script chiede se crearne due di prova (A da −30° a −150°, B da +30° a +150°). Rispondendo No i suoni restano fermi a −30° e +30°: con *Movimento e posizione* il legame cambia solo la loro distanza; con *Solo movimento* non cambia nulla, e lo script lo avvisa con un secondo messaggio.
4. Selezione temporale sulla durata dei suoni; seleziona **le due tracce**.
5. *Actions → Load ReaScript… → `legame_regola.lua`* → Run.
6. La console dice somiglianza, legame, distanza fra i percorsi e distanza applicata. Il radar dell'encoder mostra A e B.
7. Cambi un controllo o una curva → rilanci lo script.

## Prove consigliate
Coppia `SA_dente220_40s` (A) + `S1_dente220_filtro_scende` (B), 40 s, Legame +1, Sovrapposizione. Il legame scende da 0,98 a 0,37 mentre il filtro si chiude.

1. **Percorsi che si aprono:** A da −30° a −150°, B da +30° a +150°. *Movimento e posizione:* all'inizio i due suoni sono quasi nello stesso punto davanti (1°); poi si aprono, e alla fine sono a ±95° invece che a ±150°.
2. **Stessa direzione, velocità diverse:** A da −30° a +90°, B da +30° a +60°.
   - *Solo movimento:* all'inizio si muovono insieme a 60° di distanza; poi ognuno va per la sua strada (alla fine 73° e 77°).
   - *Movimento e posizione:* restano vicini (fra 1° e 19°) e seguono la media dei due percorsi.
3. **Contraddizione** (Legame −1), percorsi della prova 1: all'inizio ognuno segue il suo percorso; quando gli spettri si allontanano i suoni si legano. Alla fine sono a ±55°.

Valori calcolati con il Reaper simulato.

## Limiti
- Si analizza l'audio degli item, prima degli effetti.
- Piano orizzontale, raggio fisso: i percorsi sono solo azimut.
- *Solo movimento* prende la distanza iniziale all'inizio della selezione: cambiando la selezione cambia il riferimento.
- Con *Movimento e posizione* e legame alto i due suoni vanno nello stesso punto: è voluto (un gruppo solo), ma l'encoder li somma.
- Provato solo con un Reaper simulato (Lua 5.4 vero, Python vero, audio vero). Manca la prova in Reaper, e il JSFX non è mai stato caricato.
- Il pannello del 18 novembre e Regola 1 scrivono sulle stesse sorgenti: usane uno alla volta.

## Ripetere la prova simulata
```sh
python3 -m venv /tmp/lupa_env && /tmp/lupa_env/bin/pip install lupa soundfile numpy
/tmp/lupa_env/bin/python prove/finto_reaper_legame.py
```
