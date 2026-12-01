# Cacciatore & Schwarz 2013, Tools for the Writing of Tamonontamo

**Riferimento:** Cacciatore, M., & Schwarz, D. (2013). Tools for the writing of *Tamonontamo* (2012): A new way to relate concatenative synthesis and spatialization. *Emille, Journal of the Korean Electro-Acoustic Music Society*, 11, 19–26.
**Zotero:** PDF in `storage/QNHA7VUS`, aggiunto il 23 nov 2026. **Metadati sbagliati** (copiati da Schwarz 2007: autore, DOI, rivista, chiave `…2007a`): da correggere a mano.
**Chiave nei paper:** `cacciatore2013`. Letto per intero il 23 nov 2026 (8 pagine).

## Che cosa dice

*Tamonontamo* (2012) di Maurilio Cacciatore: quartetto vocale amplificato, coro di 24 voci ed elettronica, IRCAM, programmazione di Augustin Muller. Materiale: suoni quotidiani registrati da ragazzi (progetto con ARTE Radio). L'articolo descrive come CataRT è stato collegato a Spat~ per spazializzare i grani.

1. **Prima versione:** lo spazio di CataRT (piano di due descrittori, per esempio centroide × periodicità) coincide con la sala. Ogni grano suona nel punto che i suoi descrittori indicano. Risultato giudicato "lineare": il movimento del cursore sullo schermo e il movimento in sala sono la stessa cosa.
2. **Seconda versione: due spazi separati.** Un display è lo "spazio di analisi e lettura" (dove si naviga il corpus), un secondo display è lo "spazio di diffusione" (la sala). Sul secondo il compositore disegna una forma (cerchio, triangolo, forma libera) e l'algoritmo **Unispring** (Lallemand & Schwarz 2011, oggetto `mnm.distribute`) ridistribuisce i grani dentro la forma.
3. **Unispring:** sostituisce ogni coordinata con il suo rango (conserva l'ordine dei valori, non le distanze), normalizza nella regione, poi una triangolazione di Delaunay fa da rete di molle **solo repulsive** con lunghezza desiderata h(x, y); i punti che escono tornano sul bordo. Risultato: densità uniforme (o quella voluta) dentro la forma, con l'ordine dei descrittori conservato.
4. **Uso compositivo:** scegliere i descrittori, disegnare la forma, navigare e registrare file multicanale; cambiare nel tempo i descrittori o interpolare fra due forme; più corpora con forme diverse nella stessa sala; disattivare o cancellare le unità non adatte. Spat~ con una sola sorgente (il grano corrente), in 2D; elevazione dal colore e ambisonics come passi futuri, per "a genuine work of 3D-sound-sculpting".
5. **Tesi (abstract e conclusione):** "the aesthetic ideas of the composer refer not locally to each sound but on the choosing of the audio descriptors used for the x, y axis"; la spazializzazione "does not refer to an instinctive sound spacing just supported by the will of the composer but keeps the logic of the audio descriptors that rule the distribution".

Limiti: articolo di strumento, nessun ascolto né valutazione; 2D; la "logica" che lo spazio conserverebbe è un'affermazione, non una verifica percettiva; risultato fissato in file multicanale.

## Perché conta per me

1. **È il precedente più vicino** alla ricerca ICST, più ancora di Einbond & Schwarz 2010, perché nasce da un'esigenza compositiva dichiarata. Va citato in §2.1 del paper e nella mini-lezione.
2. **La differenza resta netta.** Qui la posizione di un grano viene dai *suoi* descrittori (posizione = timbro, poi deformata dalla forma). Non c'è rapporto fra due suoni distinti, né fusione o separazione, né contraddizione fra timbro e spazio. Nel mio lavoro la distanza fra due suoni viene dal loro *rapporto*.
3. **Due spazi separati per progetto:** spazio di analisi contro spazio di diffusione. È la distinzione che uso per spiegare la ricerca (spazio timbrico ≠ sala); loro la rendono un'architettura del software.
4. **L'estetica sta nella scelta, non nel singolo suono.** È l'argomento di I3DA (progettare la regola = comporre, livello L1), detto da un compositore nel 2013 per la scelta dei descrittori e della forma. Utile per la tesi e per il paper ICST.
5. **Molle e forze.** Unispring è una rete di molle con lunghezza desiderata, solo repulsiva e solo geometrica. Ricorda la proposta di ottobre (§17 di space-sound_research: relazioni come forze). Spunto, non deciso: una rete di molle in cui la lunghezza a riposo viene dalla somiglianza fra suoni (corta = vicini e fusi, lunga = separati; invertita per la contraddizione) generalizzerebbe la regola 1 da due suoni a molti.
6. **Forme e interpolazioni nel tempo** = i "modi" e le regioni di ottobre: una forma disegnata è un vincolo globale, come la calibrazione di I3DA.
7. **Rango invece di valori:** conservare solo l'ordine dei descrittori rende la mappa indipendente dalla scala dei numeri. Rilevante per il problema della normalizzazione (colore in comune dipendente dall'altezza), ma perde le distanze: per una regola di somiglianza non basta.
8. **Correzione a mano** come cancellazione di unità: anche qui il compositore interviene, ma la correzione non diventa dato.

Nota di contesto: Cacciatore è un compositore italiano (la partecipazione a KEAMS 2013 è stata in parte finanziata dal Conservatorio "A. Steffani" di Castelfranco Veneto).
