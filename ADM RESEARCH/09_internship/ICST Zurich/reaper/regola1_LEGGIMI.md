# Regola 1, somiglianza → distanza: passo 1 (16 novembre 2026)

Pipeline A, "portante e seguace". In questo passo la somiglianza si imposta a mano; Python arriva al passo 2.

## File
- `regola1_pannello.jsfx`: il pannello con le curve. Copia installata in `~/Library/Application Support/REAPER/Effects/ICST_regole/`. Se modifichi il file qui, ricopialo là.
- `regola1_applica.lua`: legge il pannello e l'automazione della portante, scrive l'automazione della seguace.

## Prima prova in Reaper
1. Apri `prova ICST.RPP` (Source_1 e Source_2 vanno alle sorgenti 1 e 2 dell'AmbiEncoder_64). Metti sulle due tracce due onde triangolari simili, per esempio con ReaSynth.
2. Sulla traccia dell'encoder (o su una qualsiasi) aggiungi l'effetto **JS: Regola 1 - somiglianza e distanza**. Se non compare nell'elenco: *Options → Preferences → Plug-ins → Re-scan*, oppure F5 nella finestra degli effetti.
3. Dai un movimento alla sorgente 1 (la portante): automazione di *X 1* e *Y 1* nell'encoder, a mano o in scrittura dal radar. Può anche stare ferma.
4. Nel pannello: Somiglianza 0,9; Apertura −1 (contraddizione: i suoni simili si aprono); Distanza massima 90; Lato destra.
5. Crea una selezione temporale.
6. *Actions → Show action list → New action → Load ReaScript…* → `regola1_applica.lua` → Run. Conviene assegnargli un tasto.
7. Guarda la console di Reaper: dice quanti punti ha scritto e la distanza minima e massima. Guarda il radar dell'encoder: la sorgente 2 deve seguire la 1, spostata di 81° a destra.
8. Disegna una curva di **Apertura** (per esempio da 0 a −1 in dieci secondi), rilancia lo script, ascolta.
9. Correggi a orecchio sulla curva **Correzione**, rilancia. Le curve X/Y/Z della sorgente 2 non si toccano a mano: lo script le riscrive.

## Che cosa controllare la prima volta
- Il pannello si carica senza errori (il JSFX non è stato provato in Reaper).
- La sorgente 2 va dal lato giusto: con Lato = destra deve stare in senso orario rispetto alla 1.
- Con Apertura = +1 e Somiglianza alta la 2 resta sulla 1; con Somiglianza bassa si stacca.
- La curva *Distanza proposta* compare sul pannello e segue l'apertura.
- Nella cartella del progetto c'è `regola1_ultima_applicazione.csv`.

## Limiti noti
- 16 novembre, seconda prova: la causa vera del primo errore era un **secondo encoder ICST** su una traccia sorgente (parametri X 1…X 9, Y 1…, Z 1…, cioè 0/9/18). Lo script cercava l'encoder prima sulla traccia selezionata e scriveva lì. Ora sceglie, fra tutti gli AmbiEncoder del progetto, quello con più parametri (il Multi_64) e lo nomina nella console.
- 16 novembre, prima prova: con l'encoder installato la formula `10 + (s-1)*5` non trova i parametri (errore "Parametro inatteso per la portante: 'Y 2'"). Lo script ora cerca X/Y/Z per nome e, se non li trova, scrive nella console l'elenco dei primi 30 parametri. Anche `cerchio_prova.lua` e `scrivi_automazioni.lua` usano la vecchia formula: da correggere prima di usarli.
- Lo script scrive solo dentro la selezione temporale; fuori, le curve tengono il valore del primo e dell'ultimo punto.
- Gli automation item non vengono letti.
- Vale con Distance Scaler = 1 nell'encoder (predefinito), non con *Infinite*.
- Con la portante esattamente al centro la direzione non è definita: la seguace coincide con lei.
- Provato solo con un Reaper simulato (dieci controlli di geometria e di errore, tutti passati): la prova vera è quella in Reaper.

## Passo 2: la somiglianza dall'audio (16 novembre 2026)
File: `regola1_somiglianza.lua` (Reaper) e `../pipeline/somiglianza.py` (Python, ambiente `ADM RESEARCH/.venv`). Suoni di prova in `../suoni_prova/` (generati da `../pipeline/genera_suoni_prova.py`): 01 triangolo; 02 con filtro che si chiude; 03 con rumore che entra; 04 copia identica.

1. Metti `01_triangolo.wav` sulla traccia della portante (S01) e `02_triangolo_filtro_chiude.wav` sulla seguace (S02), allo stesso punto.
2. Selezione temporale sulla durata dei suoni.
3. Seleziona **le due tracce** (clic sulla prima, Cmd+clic sulla seconda). La più in alto è la portante.
4. Lancia `regola1_somiglianza.lua`. La console riporta somiglianza minima, mediana e massima e i descrittori; sul pannello compare la curva Somiglianza.
5. Lancia `regola1_applica.lua`.

Che cosa aspettarsi con 01 + 02: somiglianza da 1,00 a 0,16 mentre il filtro si chiude. Con Apertura +1 (accordo) la seguace parte sulla portante e se ne stacca fino a circa 76°; con Apertura −1 (contraddizione) parte a 90° e si richiude fino a circa 14°. Con 01 + 03 la somiglianza crolla a 0 nei primi sei secondi: anche poco rumore rosa alza molto la brillantezza.

Descrittori: brillantezza = centroide su scala Bark (veloce, al posto della sharpness); rumorosità = piattezza in dB limitata a −60…0 (sotto −60 dB un suono è comunque tonale; senza limite i suoni sintetici danno −120 dB e la somiglianza oscilla). Somiglianza = exp(−d²) con sigma 1 Bark e 15 dB, levigata su 1 s. Le sigma si cambiano in testa a `somiglianza.py` (argomenti `--sigma-bark`, `--sigma-flat`).

Limiti: si analizza l'audio degli item, **prima degli effetti**: un filtro messo come plugin non entra nell'analisi. Provato in simulazione con Python vero (curva da 1,00 a 0,16, 9 punti); in Reaper resta da verificare che `ExecProcess` accetti i percorsi con spazi.

## Versione 2: colore in comune e sincronia (16 novembre 2026, sera)
L'analisi scrive ora **due curve**: *Colore in comune* (cursore 2) e *Sincronia* (cursore 10). La regola usa la loro combinazione, l'**affinità** = colore^sensibilità × (1 − peso × (1 − sincronia)).

**Prima cosa: ricaricare il pannello.** Il file è già ricopiato nella cartella di Reaper, ma l'istanza aperta nel progetto è ancora quella vecchia. Apri il pannello, clicca *Edit…*, poi Cmd+S e chiudi l'editor (oppure salva, chiudi e riapri il progetto). Devono comparire tre cursori nuovi in fondo: Sincronia, Peso della sincronia, Sensibilità del colore. Le automazioni già scritte restano valide. Se non lo ricarichi gli script funzionano come prima e la console avvisa.

**Prove consigliate** (selezione sui suoni, due tracce selezionate, `regola1_somiglianza.lua`, poi `regola1_applica.lua`):

| Portante + seguace | Colore | Sincronia | Che cosa aspettarsi |
|---|---|---|---|
| 01 + 02 (filtro) | 0,98 → 0,50 | 1,00 | in accordo la seguace si stacca fino a circa 45°; con Sensibilità 2 fino a circa 67° |
| 05 + 06 (note sfasate di 80 ms) | 0,97 | 0,10 | affinità bassa: in accordo si separano (circa 80°), in contraddizione restano insieme |
| 05 + 05 (le stesse note) | 1,00 | 1,00 | affinità 1: in contraddizione si aprono a 90° |
| 01 + 07 (tremolo) | 0,95 | 0,07 | come le note sfasate |

**Comandi nuovi**
- *Peso della sincronia*: 1 = conta per intero; 0 = conta solo il colore.
- *Sensibilità del colore*: 1 = neutra; più alta = basta una piccola differenza di colore per abbassare l'affinità.
- In `somiglianza.py`: `--soglia-moto` (dB al secondo, predefinita 60) decide quali variazioni contano per la sincronia; `--recupero` (2 s) quanto dura l'effetto di un attacco sfasato.

**Limiti**: con un rumore forte la sincronia scende a tratti; il colore non vede attacco e altezza; si analizzano gli item, non l'uscita dei plugin. Provato in simulazione; in Reaper da provare.
