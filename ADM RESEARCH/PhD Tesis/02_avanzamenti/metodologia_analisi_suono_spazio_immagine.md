# Metodologia di analisi: suono e spazio insieme, in rapporto all'immagine (proposta del 21 ottobre 2026)

## Il principio

Lorenzo, 21 ottobre: la tesi non è sullo spazio immersivo ma sul rapporto fra suono e spazio, che non si possono separare. Quindi l'unità di analisi non è "dove sta la musica", ma **un suono che occupa uno spazio e lo trasforma nel tempo**, letto in rapporto all'immagine. Metodo misto: l'analisi quantitativa (strumento Python) descrive suono e spazio *insieme*; l'analisi qualitativa (Lorenzo) descrive il rapporto con le immagini; le due si incontrano sulla stessa linea del tempo.

## 1. Unità di analisi

La **scena con il suo cue** (dall'entrata all'uscita della musica, più qualche secondo prima e dopo). Per ogni scena: lo stem della musica, se separabile (Bandit, canale per canale), altrimenti il mix intero con dichiarazione del limite.

## 2. Strato quantitativo: suono e spazio nella stessa misura

Oggi lo strumento ha due metà separate:
- `02_analysis_pipeline/scripts/01_multichannel_analysis/multichannel_motion_analysis.py`: **solo spazio** (direzione del baricentro d'energia, larghezza, velocità, zona, per finestra, su 5.1 / 7.1 / 7.1.2);
- `09_internship/ICST Zurich/pipeline/analizza.py`: **solo suono** (brillantezza, ruvidità, percussività, rumorosità, intensità, novità; su un segnale mono).

Le misure da aggiungere sono quelle che tengono insieme le due cose:
1. **Mappa spettro-spaziale:** energia per banda di frequenza e per direzione, nel tempo. Risponde a "dove stanno i gravi, dove gli acuti", cioè a dove va il colore. È l'oggetto più vicino al rapporto suono–spazio.
2. **Timbro per regione:** il profilo morfologico calcolato separatamente sul fronte, sui lati e sul retro. Il suono che avvolge è lo stesso che sta davanti, o è un altro colore?
3. **Larghezza contro rumorosità e densità:** la musica si allarga quando diventa tessitura e si stringe quando diventa nota? Correlazione fra le due curve.
4. **Doppia curva di novità:** novità timbrica e novità spaziale, calcolate con lo stesso metodo (Foote). Picchi comuni = suono e spazio cambiano insieme; picchi solo spaziali o solo timbrici = cambiano separatamente. È lo stesso strumento previsto per l'étude (paper ICST §4.7).
5. **Coerenza fra canali e numero di strati:** decorrelazione e separazione come indizi di "uno o molti" (Kendall 2010: la decorrelazione crea un continuo fra immagine fusa e immagine distribuita).

Uscita: un file per scena con le serie a 25 Hz e un pannello di grafici allineati al timecode.

## 3. Strato qualitativo: il rapporto con le immagini

Fatto da Lorenzo, **prima di guardare i grafici**, per non leggere nell'immagine ciò che i numeri suggeriscono. Annotazione su più livelli allineati al timecode (ELAN o una tabella):
- **immagine:** stacchi, scala dell'inquadratura, movimenti di camera, campo e fuori campo, presenza di dialogo;
- **racconto:** diegetico, extradiegetico, passaggi fra i due, punto d'ascolto;
- **suono e spazio come si sentono:** descrizione con il lessico di Schaeffer e Smalley (massa, grana, gesto, tessitura) e, se utile, la notazione di Thoresen e Hedman; uno, bordo, molti; campo o oggetto;
- **funzione** (Chion): valore aggiunto, sincresi, rapporto empatico o anempatico, mascherature.

Ascolto in un impianto 5.1 o 7.1, con le stesse condizioni per tutte le scene, e note datate.

## 4. Integrazione

Disegno convergente: le due analisi si fanno separatamente e poi si confrontano.
1. Si sovrappongono le annotazioni ai grafici, sulla stessa linea del tempo.
2. Per ogni evento dell'immagine (stacco, movimento, entrata del dialogo) si guarda che cosa fanno suono e spazio: cambiano insieme, cambiano solo uno dei due, non cambiano.
3. Le divergenze fra ciò che si sente e ciò che si misura si registrano: sono dati, non errori (i descrittori sono ipotesi su ciò che si sente).
4. **Mascheratura alla Chion estesa:** con gli stem separati si rimonta la scena con la musica ridotta al fronte o al mono e la si confronta con il mix vero; ciò che si perde è il contributo dello spazio.

## 5. Uscite

- **Una scheda per scena:** dati del film e del cue, fotogrammi chiave, pannello dei grafici, annotazione, sintesi in poche righe (che cosa fa il suono nello spazio e perché, rispetto all'immagine).
- **Una tipologia trasversale:** strategie suono–spazio–immagine ricavate dalle schede, con 1–2 scene esemplari per strategia.
- **Un ponte verso la composizione:** le strategie diventano i modi contestuali della parte 4 della tesi (Greenwich).

## 6. Validità e limiti

- **Caso di confronto:** *Gravity*, già descritto a parole da Idrovo e Pauletto (2019). Se le misure ritrovano ciò che descrivono, il metodo è credibile sul resto.
- **Limiti da dichiarare:** il mix del Blu-ray non è il mix di sala; la separazione degli stem lascia residui; le misure descrivono il risultato, non l'intenzione (per l'intenzione: interviste, quando possibili); posizione d'ascolto centrale.
- **Vincolo legale:** la parte quantitativa parte solo con il parere dell'ufficio legale o con copie autorizzate (vedi `arco_analisi_teoria_composizione.md`, 21 ottobre). La parte qualitativa può partire subito.

## 7. Perché tiene insieme la tesi

Il profilo che descrive suono e spazio nei film è lo stesso che, all'ICST, decide lo spazio dal suono. Analisi e composizione usano lo stesso strumento, puntato in due direzioni: è la frase che chiude il cerchio della tesi (`struttura_tesi_e_difesa.md`).
