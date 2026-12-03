# Salute della tesi

Aggiornato ogni domenica dall'agente. La parte fra i commenti è automatica (`controlli.py`); sotto, il valutatore esterno.

<!-- CONTROLLI AUTOMATICI: INIZIO -->
## Controlli automatici (2026-12-03)

| Cap. | Parole di testo | Obiettivo | % |
|---|---|---|---|
| 1 | 0 | 5000 | 0 % |
| 2 | 0 | 8000 | 0 % |
| 3 | 0 | 8000 | 0 % |
| 4 | 4830 | 8000 | 60 % |
| 5 | 0 | 10000 | 0 % |
| 6 | 0 | 8000 | 0 % |
| 7 | 0 | 7000 | 0 % |
| 8 | 0 | 3000 | 0 % |
| tot. | 4830 | 57000 | 8 % |

**Bibliografia** (`bibliografia/tesi.bib`): 172 voci; citata 78, da-leggere 80, letta 13, scartata 1.

**Citazioni nel testo senza voce in tesi.bib** (da controllare: il riconoscimento è approssimativo):

- cap. 3: Cook 2021
- cap. 3: Idrovo 2019
- cap. 3: Mason 2026
- cap. 5: Bregman 2004
- cap. 5: Cheveigné 2007
- cap. 5: Culling 1995
- cap. 5: Darwin 1999
- cap. 5: Ghisi 2017
- cap. 5: McAdams 1989
- cap. 5: McAdams 2021
- cap. 5: Schubert 2006
- cap. 5: Schütz 2024
- cap. 5: Zacharakis 2014
- cap. 6: Fraisse 2022

**Segni di stile da rivedere** (KISS, niente anticipazioni, niente trattini lunghi):

- nessuno

<!-- CONTROLLI AUTOMATICI: FINE -->

## Valutatore esterno

*Lettura del 3 dicembre 2026, §4.2 e §4.3 del capitolo 4 (il modello a tre livelli e i descrittori). Lettura dell'agente nel ruolo di valutatore esterno di dottorato in composizione e ricerca artistica. Fino al 31 dicembre la lettura è quotidiana e ruota sui paragrafi del capitolo 4, l'unico con testo.*

**Obiezioni precedenti risolte.** Nessuna: il capitolo 4 non è cambiato dal 1 dicembre (ultima modifica del testo nella prima stesura). Le sei obiezioni della lettura del 1 dicembre restano aperte; non le ripeto qui.

**Le obiezioni più serie**

1. **"Tensione" è una parola percettiva per una misura che non lo è (§4.3, tabella 4.1).** Il testo dice che i pesi sono "una scelta compositiva, non una misura percettiva", ma poi chiama $t$ tensione e la usa per mandare dietro "gli accordi dissonanti". Un valutatore chiederà perché non si usa una delle misure di dissonanza o di tensione già discusse in letteratura, o almeno perché la tabella non si confronta con esse. Se la scelta è solo compositiva, serve un nome che non prometta una percezione; se il nome resta, serve il confronto.
2. **La classe d'intervallo cancella il registro, e nel quartetto il registro conta (§4.3).** "Trasporre un accordo o spostare le sue voci di ottava non cambia $t$" è presentato come un pregio. Ma per chi ascolta una seconda minore stretta e una nona minore larga non hanno la stessa asprezza, e il caso di studio è scritto per quattro archi con un ampio arco di registro (§4.6). Il motore conserva l'altezza MIDI $p_i$ per R1 e R3, quindi l'informazione c'è: perché la tensione la ignora?
3. **I raddoppi abbassano $t$ per un effetto di calcolo (§4.3).** Ogni unisono o ottava aggiunge uno zero alla media, quindi raddoppiare all'ottava la nota dissonante di un cluster lo rende "meno teso". Il testo lo dichiara, ma non dice se è voluto. Un compositore che scrive per orchestra raddoppia di continuo: la regola cambierebbe la scena per ragioni di orchestrazione, non di armonia.
4. **Il racconto di `chordify` apre una domanda di verifica a cui il capitolo non risponde (§4.3).** Le tabelle di maggio erano sbagliate e l'errore è emerso solo a novembre, "rileggendo i valori battuta per battuta". Bene dirlo. Ma che cosa garantisce oggi che le tabelle siano giuste? Serve una procedura dichiarata: un insieme di accordi con valori attesi calcolati a mano (la triade di Do a 0,13, il cluster a 0,90 già nel testo sono un inizio), eseguita a ogni modifica del codice, con il risultato in appendice B.
5. **La rifinitura a mano è "legittima", ma il capitolo non la misura (§4.2).** L'immagine della macchinetta di punti lascia spazio alla rifinitura nella DAW. Se il compositore può correggere il risultato, quanto della scena finale viene dalle regole? Nel capitolo 5 il protocollo prevede versioni regola / mano / caso; qui no. Anche solo dire che nel caso di studio non c'è stata rifinitura, e mostrarlo, chiuderebbe il punto.
6. **L1 è "fissato", ma non si sa se L2 è stato scritto conoscendo L1 (§4.2, §4.6).** L'apertura del capitolo dice che la regola è stata scritta "prima di scrivere le note", e il banco di prova è "scritto per questo lavoro". Allora la partitura è stata composta per mettere alla prova le regole, e il compositore sapeva dove sarebbe finito ogni accordo. Non è un difetto in sé, ma va dichiarato come scelta di metodo, con le date (regole, partitura, prime uscite), altrimenti la separazione fra i tre livelli resta un'affermazione.

**Che cosa regge.** La spiegazione della tensione è chiara e verificabile: gli esempi numerici (triade e cluster) permettono al lettore di rifare il conto. La scelta di tenere l'identità di ogni voce dentro `chordify` è motivata bene. Il paragone L1/L2/L3 con il *tintinnabuli* resta il passo più convincente del capitolo, perché mette la libertà nel posto giusto. Il racconto dell'errore del motore, onesto e preciso, è un buon esempio di riflessività del ricercatore.

**Una domanda per la discussione.** Se un violoncellista suona la sua nota un'ottava sotto, l'accordo per il motore non cambia tensione, ma la scena cambia altezza: è questo che vuole il compositore, o è un effetto della teoria degli insiemi che ha scelto?
