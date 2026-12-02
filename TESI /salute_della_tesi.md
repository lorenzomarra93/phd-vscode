# Salute della tesi

Aggiornato ogni domenica dall'agente. La parte fra i commenti è automatica (`controlli.py`); sotto, il valutatore esterno.

<!-- CONTROLLI AUTOMATICI: INIZIO -->
## Controlli automatici (2026-12-02)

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

**Bibliografia** (`bibliografia/tesi.bib`): 142 voci; citata 78, da-leggere 60, letta 3, scartata 1.

**Citazioni nel testo senza voce in tesi.bib** (da controllare: il riconoscimento è approssimativo):

- cap. 3: Cook 2021
- cap. 3: Idrovo 2019
- cap. 3: Mason 2026
- cap. 5: Caclin 2005
- cap. 5: Cheveigné 2007
- cap. 5: Ghisi 2017
- cap. 5: McAdams 2021
- cap. 5: Schubert 2006
- cap. 5: Schütz 2024
- cap. 5: Zacharakis 2014
- cap. 6: Fraisse 2022

**Segni di stile da rivedere** (KISS, niente anticipazioni, niente trattini lunghi):

- nessuno

<!-- CONTROLLI AUTOMATICI: FINE -->

## Valutatore esterno

*Lettura del capitolo 4, 1 dicembre 2026 (prova della domenica). Lettura dell'agente nel ruolo di valutatore esterno di dottorato in composizione e ricerca artistica.*

**Le obiezioni più serie**

1. **La risposta alla domanda del capitolo vale per costruzione (§4.1, §4.9).** Si chiede se i caratteri musicali possano guidare la posizione delle voci, e si risponde sì perché la regola li collega alle posizioni. Un sistema che produce ciò che gli si è chiesto di produrre non dimostra niente. Che cosa sarebbe un risultato che poteva andare diversamente?
2. **R1 è arbitraria, e il capitolo lo dice da solo (§4.4, §4.7).** Il cerchio cromatico mette vicine le note che si urtano, e le trasposizioni spostano la scena. Il §4.7 diagnostica il difetto e poi lascia R1 com'è "perché il paper era già accettato". Un valutatore legge una motivazione di calendario, non compositiva. Se il cuore del metodo è sbagliato, che cosa regge del capitolo?
3. **Dov'è la pratica artistica? (§4.6, §4.8).** Il banco di prova è una partitura di dodici accordi scritta per la regola, realizzata con campioni e mai eseguita. Per una tesi practice-led il capitolo somiglia a un articolo di ingegneria musicale. Il rapporto fra l'opera e il metodo, e la decisione sul portfolio (*Book of Waters*), restano aperti.
4. **Nessun ascolto (§4.8).** "Il cluster va dietro" è una proprietà dei metadati; non è detto che si senta. Sono ammessi i limiti dichiarati, ma il testo parla di scena e di contrasto come se fossero percepiti (§4.6). Serve almeno un ascolto del compositore, scritto, con la data.
5. **Le costanti sono tutte scelte di L1, quindi nulla si può smentire (§4.4, §4.5).** κ = 0,3, k = 1,5, φ = 0,7, i pesi della tabella 4.1: ogni numero è "una scelta compositiva". Va bene, ma allora serve una ragione musicale per ciascuno, oppure una prova che altre scelte darebbero un'altra drammaturgia. Ora il lettore non sa se la calibrazione di k = 1,5 abbia altri motivi oltre al 38 % di posizioni frontali.
6. **Il confronto con le tre vie è per contrasto, senza prove (§4.1).** "Nel lavoro manuale lo spazio tende a staccarsi dal resto del materiale" è un'ipotesi presentata come fatto, e il rinvio al capitolo 3 per "il ritardo è la regola" punta a un capitolo senza testo.

**Che cosa regge.** L'onestà del racconto: il bug di `chordify` che falsava le tabelle di maggio (§4.3), la calibrazione che passa da tre tentativi falliti (§4.5), la tabella 4.3 che mette in numeri il difetto di R1. Il modello L1/L2/L3 separa bene la libertà del compositore dall'esecuzione del motore, e il paragone con il *tintinnabuli* è convincente. Le pagine sui limiti (§4.8) anticipano buona parte delle obiezioni.

**Una domanda per la discussione.** Se un altro compositore scrivesse un L1 diverso per la stessa partitura e ottenesse una scena opposta, che cosa resterebbe di tuo nel metodo, e che cosa si potrebbe chiamare risultato di ricerca invece di una preferenza?
