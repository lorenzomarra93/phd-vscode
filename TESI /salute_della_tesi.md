# Salute della tesi

Aggiornato ogni domenica dall'agente. La parte fra i commenti è automatica (`controlli.py`); sotto, il valutatore esterno.

<!-- CONTROLLI AUTOMATICI: INIZIO -->
## Controlli automatici (2026-12-04)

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

**Bibliografia** (`bibliografia/tesi.bib`): 200 voci; citata 78, da-leggere 104, letta 17, scartata 1.

**Citazioni nel testo senza voce in tesi.bib** (da controllare: il riconoscimento è approssimativo):

- cap. 3: Cook 2021
- cap. 3: Idrovo 2019
- cap. 3: Mason 2026
- cap. 3: Moore 2024
- cap. 5: Bregman 2004
- cap. 5: Cheveigné 2007
- cap. 5: Chowning 1971
- cap. 5: Ghisi 2017
- cap. 5: McAdams 1989
- cap. 5: McAdams 2021
- cap. 5: Middlebrooks 2012
- cap. 5: Schubert 2006
- cap. 5: Schütz 2024
- cap. 5: Zacharakis 2014
- cap. 6: Fraisse 2022
- cap. 7: Brookes 2017
- cap. 7: Frieler 2026
- cap. 7: Lartillot 2017
- cap. 7: Moore 2024

**Segni di stile da rivedere** (KISS, niente anticipazioni, niente trattini lunghi):

- nessuno

<!-- CONTROLLI AUTOMATICI: FINE -->

## Valutatore esterno

*Lettura del 4 dicembre 2026, §4.4 e §4.5 del capitolo 4 (le tre regole in serie e la calibrazione). Lettura dell'agente nel ruolo di valutatore esterno di dottorato in composizione e ricerca artistica. Fino al 31 dicembre la lettura è quotidiana e ruota sui paragrafi del capitolo 4, l'unico con testo (1 dic: tutto il capitolo; 3 dic: §4.2–4.3).*

**Obiezioni precedenti risolte.** Nessuna: il testo del capitolo 4 non è cambiato dal 1 dicembre. Le obiezioni del 1 e del 3 dicembre restano aperte; non le ripeto (in particolare non torno sulle costanti come scelte di L1 né sull'assenza di ascolto).

**Le obiezioni più serie**

1. **La calibrazione si giustifica con la percezione e poi dice di non adattarsi alla percezione (§4.5).** Il paragrafo apre con Mills 1958, Ratliff 1974 e Blauert 1997: l'udito distingue meglio davanti, le immagini fantasma sono stabili fra i frontali. Sono ragioni percettive. Il paragrafo chiude: "Non adatta le regole alla percezione; le adatta all'impianto e al tipo di sala." Un valutatore leggerà una contraddizione. Se la ragione è l'impianto (il ±30° di ITU-R BS.2051), va detto senza le fonti percettive; se la ragione è percettiva, la frase finale va cambiata. Kendall 2010 (p. 233) dà un appoggio chiaro alla seconda via: "Phantom images are extremely fragile on the sides."
2. **"Davanti" vuol dire due cose diverse (§4.4, §4.5, §4.6).** In R1, con $t = 0$, "tutte le voci stanno davanti" perché stanno nel semicerchio $y \ge 0$, cioè fino a ±90°: il Do sta esattamente a destra. Nel §4.5 "davanti" è il palcoscenico frontale di ±30°. Così una triade di Do maggiore è "davanti" nel §4.4 e ha una voce di lato, nella zona più instabile, per il §4.5. Il dato "dal 19 % al 38 % entro 30°" del §4.6 mostra che la maggior parte delle posizioni "davanti" non è frontale. Serve una sola definizione, o due parole diverse.
3. **"Ogni regola cambia una sola proprietà" non è vero nelle formule (§4.4).** Il registro entra due volte: nel secondo termine di $z_i$ in R1 ($\lambda(p_i - \bar p)/12$) e in R3 ($\Delta z$). R2 scala $(x, y, z)$, quindi cambia anche l'altezza prodotta da R1. E poiché R2 scala prima che R3 sposti, l'ordine conta: le regole in serie non commutano. Niente di grave, ma il testo promette una separazione pulita (forma, grandezza, altezza) che le formule non danno. Basta dirlo, o mostrare che cosa cambia invertendo R2 e R3.
4. **L'altezza degli accordi tesi non ha un motivo musicale (§4.4).** Il termine $t\,\sin(2\theta_i + \phi k_i)$ fa salire o scendere le voci secondo il doppio dell'angolo e un indice di strumento. Perché il seno del doppio dell'angolo? Perché la fase dipende dall'ordine in partitura? Il testo dice cosa fa, non perché. In più il renderer taglia $z$ sotto zero (§4.6: 24 posizioni su 48 sollevate), quindi metà di questa dispersione sparisce prima di arrivare all'orecchio. E l'udito lega già altezza percepita e spettro: "bright events appear more elevated than dark ones" (Kendall 2010, p. 231). R3 lavora a favore di questo effetto o lo raddoppia? Cross 2023 (p. 232) sostiene il contrario, che la frequenza non dice nulla della posizione: il capitolo può scegliere, ma deve sapere che la questione esiste.
5. **Le code viaggiano fra un accordo e l'altro, ma restano ferme nelle pause (§4.4).** Per le pause il testo motiva la memoria della posizione: lasciare la coda dove la nota ha suonato "invece di spostarla mentre si spegne". Ma fra due accordi gli oggetti si muovono nei 250 ms prima dell'attacco successivo, cioè proprio mentre la coda dell'accordo precedente si spegne. Lo stesso argomento vale nei due casi e porta a due scelte opposte. Va motivata la differenza, oppure va detto che nel quartetto omoritmico il problema non si sente perché gli attacchi coincidono (Kendall 2010, p. 237: è l'attacco che fissa il luogo, "first impressions tend to persist").
6. **L'eccezione su $k$ è scritta per salvare il risultato (§4.5).** "Il motore abbassa $k$ solo se una voce del picco di tensione uscisse dal retro, perché R1 riserva il retro alla tensione." È una regola che protegge un'altra regola, decisa dopo aver visto l'uscita. Si può difendere (è L1, e la calibrazione è "un'altra regola"), ma il lettore deve sapere se nel caso di studio l'eccezione è scattata, con quale $k$, e se è stata aggiunta prima o dopo aver visto le dodici battute.

**Che cosa regge.** Le formule sono complete e rifattibili: un lettore con la tabella 4.2 ricostruisce ogni posizione. Il racconto delle calibrazioni fallite, con i numeri (la correlazione dinamica-distanza da 0,95 a 0,21, la rotazione di 42°), è il passo più forte dei due paragrafi: mostra che la calibrazione è una scelta fra rapporti e dichiara che cosa sacrifica. La distinzione fra regole locali e vincoli globali è chiara e prepara bene il capitolo 7. Le scelte pratiche (posizione ripetuta per Nuendo, taglio di $z$ per Atmos) sono dette senza nasconderle.

**Una domanda per la discussione.** La calibrazione si chiama "un'altra regola che appartiene al compositore": se il brano andasse in una sala con il pubblico intorno, senza un davanti, quale parte del capitolo resterebbe vera, e quale regola scriverebbe al posto dell'attrazione verso il fronte?
