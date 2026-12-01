# Il modulo di somiglianza: è il modo migliore? (16 novembre 2026)

Analisi di `pipeline/somiglianza.py` dopo le prime prove in Reaper. **Proposta, niente è stato cambiato nel codice.**

## Risposta breve

No. La misura di oggi è un buon primo passo perché è semplice e leggibile, ma ha un difetto dimostrato e quattro limiti di principio. E la domanda "qual è la misura migliore" ha due risposte diverse, perché la regola 1 chiede alla somiglianza due cose diverse:

1. **quanto due suoni si somigliano nel colore** (per decidere chi sta vicino a chi);
2. **quanto due suoni tendono a fondersi in uno** (per decidere se lo spazio può aprirli).

Sono due misure diverse. Oggi ne calcoliamo una sola, e in modo grezzo.

## Che cosa fa oggi

Per ogni istante (25 al secondo): baricentro dello spettro su scala Bark (brillantezza) e piattezza dello spettro in dB (rumorosità) dei due suoni; distanza fra i due valori, con soglie fisse (1 Bark, 15 dB); somiglianza = exp(−d²); media su un secondo.

## Il difetto dimostrato

Prova del 16 novembre sui suoni in `suoni_prova/`, triangolo contro triangolo con rumore rosa che entra:

| Rumore rispetto al suono | Misura di oggi | Colore in comune (alternativa) |
|---|---|---|
| −42 dB (1 s) | 0,95 | 0,96 |
| −27 dB (3 s) | **0,24** | 0,90 |
| −20 dB (5 s) | **0,00** | 0,83 |
| −11 dB (10 s) | 0,00 | 0,73 |

Con un rumore 27 dB più debole del suono i due suoni all'ascolto sono quasi uguali, e la misura li dà già per diversi. Causa: il baricentro è calcolato sui bin dello spettro, che sono molto più fitti in alto; un rumore debole ma largo sposta il baricentro di molto. La sharpness di Zwicker, o qualunque misura che sommi prima per bande uditive, non ha questo problema.

Sul filtro che si chiude, invece, le due misure vanno nella stessa direzione (oggi da 1,00 a 0,16; alternativa da 0,98 a 0,53): la differenza è solo di scala.

## I limiti di principio

1. **Due sole qualità.** Due suoni con lo stesso baricentro e la stessa piattezza possono avere spettri molto diversi (un clarinetto e una sega, un suono con due formanti e uno con una). Mancano la forma dello spettro, l'attacco (prima dimensione degli spazi timbrici, McAdams 1995), la variabilità nel tempo, l'altezza.
2. **Istante per istante.** Si confronta A(t) con B(t). La somiglianza fra due suoni come oggetti riguarda anche la loro forma nel tempo: lo stesso suono spostato di 200 ms risulta diverso durante l'attacco.
3. **Soglie arbitrarie.** 1 Bark e 15 dB li ho scelti perché la curva di prova avesse un bell'andamento. Non sono tarati sull'ascolto.
4. **Somiglianza non è fusione.** Per i suoni simultanei contano sincronia degli attacchi, armonicità e modulazione comune più del colore (lezione, modulo 5). Due suoni di colore uguale ma con attacchi sfasati si separano; due di colore diverso ma sincroni e armonici possono fondersi.
5. **Identità della sorgente.** Nessun descrittore vede che due suoni "sono lo stesso strumento" (lezione, modulo 1).

## È il modo migliore per applicarla allo spazio?

Tre cose in più, che riguardano lo spazio e non il timbro:

- **Sovrapposizione spettrale.** La separazione nello spazio aiuta soprattutto quando i due suoni occupano bande diverse (Bremen e Middlebrooks 2013). Quindi allo spazio serve sapere *quanta parte dello spettro i due suoni hanno in comune*, più che la differenza fra due baricentri.
- **Efficacia spaziale.** Lo stesso angolo si sente in modo diverso secondo lo spettro: i suoni con energia sotto 1,5 kHz e con transitori si separano con meno gradi. La distanza andrebbe scalata su questo.
- **Scala dei tempi.** Lo spazio deve seguire la forma lenta del suono, non le fluttuazioni. Oltre alla media serve un'isteresi: una volta aperto, il suono non si richiude al primo ritorno della somiglianza.

## Le alternative

| Misura | Che cosa confronta | Pro | Contro |
|---|---|---|---|
| **A. Oggi** | baricentro + piattezza | semplice, leggibile, veloce | il difetto e i limiti sopra |
| **B. Colore in comune** | il profilo di intensità sulle 24 bande uditive dei due suoni: quanta parte coincide | vede la forma dello spettro; robusta al rumore; è già la sovrapposizione che serve allo spazio; resta leggibile (si vede in quali bande i suoni differiscono) | compressione e soglia di udibilità da tarare |
| **C. Profilo a più descrittori** | sharpness, attacco, variabilità, armonicità, uno per gruppo | il più leggibile; segue la letteratura (Timbre Toolbox) | l'attacco vale per eventi, non per istanti; pesi da scegliere |
| **D. MFCC** | la forma dello spettro in 12 numeri | standard, veloce | poco leggibile; nella prova non ordina bene il rumore |
| **E. Modulazioni spettro-temporali** (Thoret 2021) | spettro e tempo insieme | la più vicina ai giudizi umani pubblicati | pesante, opaca |
| **F. Reti neurali (CLAP)** | "suona come" | vede anche l'identità della sorgente | scatola nera; finestre lunghe, non segue il tempo |

## Che cosa propongo

1. **Sostituire A con B per il colore**, tenendo brillantezza e rumorosità come *spiegazione* mostrata in console e nel registro (perché due suoni risultano diversi).
2. **Aggiungere la sincronia come seconda curva** (attacchi coincidenti, correlazione degli inviluppi). La regola 1 la prevede già: è ciò che dice se lo spazio può aprire.
3. **Una sola soglia, sul pannello**: un cursore "Sensibilità" al posto delle due soglie fisse, da tarare in studio sui suoni di prova graduati.
4. **Isteresi** dopo la media.
5. **Tre controlli, in ordine di costo**: i suoni di prova (la somiglianza deve scendere in modo monotòno quando cresce la differenza); il mio giudizio a orecchio su 8–10 coppie del brano; CLAP come secondo parere, solo se i primi due non bastano.

Non cercherei la misura più accurata in assoluto. In una ricerca guidata dalla pratica serve una misura che il compositore capisce, che può tarare, e di cui può dire dove sbaglia: gli errori dell'analisi sono un dato (domanda D2 del paper).

## Da decidere

- Passare a B (colore in comune) come misura della somiglianza?
- Sincronia subito, o dopo l'ascolto in studio?
- Tenere una sola curva di somiglianza, o due curve separate (colore e sincronia) che il compositore pesa?
