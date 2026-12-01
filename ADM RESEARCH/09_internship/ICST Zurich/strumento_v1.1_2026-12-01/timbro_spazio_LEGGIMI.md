# Timbro e spazio (26 novembre 2026)

Da 2 a 8 suoni. Per ogni attacco, e per ogni cambio di timbro dentro un suono lungo, l'analisi misura quattro qualità. La regola sposta le sorgenti dell'encoder ICST sopra la tua automazione: i suoni che si somigliano si avvicinano (accordo) o si allontanano (contraddizione). La tua automazione resta la base: la regola aggiunge solo uno scarto, e la copia della base non si tocca.

## File

| File | Che cosa fa |
|---|---|
| `timbro_spazio_pannello.jsfx` | il pannello, con la grafica nello stile degli ICST AmbiPlugins. Copia installata in `~/Library/Application Support/REAPER/Effects/ICST_regole/`: se modifichi quello qui, ricopialo là. |
| `timbro_spazio.lua` | il tasto: analizza, applica la regola, scrive nell'encoder, aggiorna il pannello |
| `timbro_spazio_ripristina.lua` | rimette nell'encoder la tua automazione |
| `../pipeline/timbro_spazio.py` | analisi (`analizza`) e regola (`applica`) |
| `../pipeline/genera_eventi_prova.py`, `prova_qualita_eventi.py` | otto tracce di prova con qualità note, e il confronto con l'analisi |
| `prove/finto_reaper_timbro_spazio.py` | prova con un REAPER simulato |

`legame_*` e `spettro_*` scrivono le stesse sorgenti dell'encoder: usa un pannello alla volta.

## Uso

1. Aggiungi **JS: Timbro e spazio (ICST 2026)** a una traccia qualsiasi (se non compare: F5 nel browser degli effetti).
2. Metti i suoni su tracce separate. Nel pannello, **Prima sorgente** (fra i cursori di REAPER, in fondo) dice su quale sorgente dell'encoder va la prima traccia selezionata. Le altre seguono in ordine: con Prima sorgente = 1, la terza traccia selezionata va sulla sorgente 3.
3. Fai una selezione temporale e seleziona le tracce dei suoni, da 2 a 8.
4. Scegli **Mostra** o **Applica** nel pannello.
5. *Actions → Load ReaScript… → `timbro_spazio.lua`* → Run. Conviene metterlo su un pulsante della barra.
6. Il pannello mostra il risultato e segue il cursore. Il riassunto è nella console.
7. Se cambi un controllo, rilancia lo script. La barra in basso del pannello avvisa quando i controlli sono cambiati dopo l'ultimo lancio.

## Il pannello

- **Mostra / Applica.** Con Mostra lo script misura e non scrive niente. Con Applica scrive X e Y delle sorgenti, solo dentro la selezione.
- **Timbro** (mappa 3D a sinistra), come le mappe della sintesi concatenativa su corpus (Mosaïque, CataRT), ma con assi che hanno un nome: tre delle cinque qualità, scelte con i pulsanti **X**, **Y** e **Z** (Z può essere "nessuno"). I punti piccoli sono tutti gli eventi e i cambi di timbro delle tracce, cioè il corpus (casella *Corpus*). I punti grandi con il numero sono lo stato attuale di ogni sorgente, con una linea fino al pavimento per leggere la profondità. I gruppi sono disegnati come nell'encoder: stella e linee tratteggiate. Trascina per ruotare; i pulsanti 3D, Fronte, Alto e Lato riportano alle viste fisse. Un clic su un punto seleziona la sorgente. La mappa risponde subito ad assi e Sensibilità. Gli assi decidono anche la distanza di timbro che usa la regola: quello che vedi è quello che conta. Un cerchio vuoto vuol dire che una qualità non si può misurare, per esempio la forma fine di un rumore.
- **Spazio** (radar al centro, vista dall'alto, X destra, Y fronte). Il cerchio vuoto è la tua automazione, il punto pieno è il punto dopo la regola, il segmento è lo scarto. Mostra l'ultimo lancio dello script.
- **Regola** (−1…+1). Con + (accordo) i suoni simili si avvicinano e i diversi si allontanano. Con − (contraddizione) succede il contrario. Con 0 resta la tua automazione.
- **Forza** (0…100 %). Quanto spazio dai alla regola: 0 lascia la tua automazione, 100 % porta i suoni alla soluzione della regola, 50 % a metà strada.
- **Transizione** (ms). Il tempo di passaggio quando lo stato cambia, cioè a ogni attacco.
- **Sensibilità** (0,5…1). È la soglia della regola. Le coppie più simili della soglia (somiglianza = 1 − distanza di timbro) fanno gruppo e, con l'accordo, si avvicinano; quelle meno simili si allontanano. I gruppi che vedi sono quindi le coppie che la regola avvicina. Va tarata sul materiale: con 1,00 nessuna coppia supera la soglia e la regola allontana tutto, sempre nello stesso modo. Un buon punto di partenza è la somiglianza tipica delle tue tracce: sulle due tracce del 26 novembre, circa 0,75.
- **Tenuta minima** (ms). Uno stato dura almeno tanto. I cambiamenti più vicini si rimandano alla fine della tenuta, e lì vale lo stato più recente: nessuno va perso. Decide il ritmo dei movimenti; la Transizione decide solo quanto è morbido il passaggio.
- **Solo l'angolo.** La regola cambia solo la direzione: la distanza dall'ascoltatore resta quella della base.
- **Brillantezza riferita / assoluta.** *Riferita* (il default) misura solo il timbro: per i suoni armonici prende la ricetta delle armoniche riportata a 220 Hz, così la stessa ricetta a 110 o a 440 Hz vale uguale. *Assoluta* misura la brillantezza come si sente, che sale con l'altezza.
- **Accordo**, prima e dopo la regola. +1 vuol dire che i simili sono vicini e i diversi lontani, −1 il contrario. È la media sulle coppie di (2w − 1) × (1 − distanza nello spazio), con w la somiglianza della coppia.
- **Sorgenti** (tabella sotto lo spazio). Mostra X e Y dopo la regola, lo scarto Δ e il gruppo. Clic su una riga per selezionare.
- **Sorgente selezionata** (a destra). Le cinque qualità della sorgente nello stato attuale, con l'asse su cui stanno, il gruppo e l'istante da cui vale lo stato.
- In alto a destra: il tempo, lo stato corrente e il lancio. La striscia degli Stati non c'è più.

## La tua automazione

- **Al primo lancio** lo script copia le curve X/Y/Z delle sorgenti in `timbro_spazio_analisi/base_automazione.txt`. Se una sorgente non ha una curva, copia il suo valore fisso.
- **Ai lanci successivi** parte sempre da quella copia, anche se nell'encoder c'è già il risultato. La regola quindi non si accumula.
- **Se modifichi l'automazione a mano** dopo un'applicazione, lo script se ne accorge e chiede:
  - *Sì*: la nuova automazione diventa la base.
  - *No*: tiene la base salvata, e le tue modifiche dentro la selezione vengono sovrascritte.
  - *Annulla*: esce senza fare niente.
- **Per tornare alla tua automazione:** `timbro_spazio_ripristina.lua`. Da quel momento l'encoder contiene di nuovo la base. Puoi modificarla, e al prossimo Applica diventa la nuova base.
- **Z non cambia mai.** La regola lavora sul piano orizzontale.

## Come funziona

1. **Analisi** (`timbro_spazio.py analizza`). Su ogni traccia un attacco è una salita di livello di almeno 9 dB in 30 ms. Per ogni evento si misurano cinque qualità, fra 0 e 1:
   - *attacco*: tempo d'attacco 10–90 % in scala logaritmica (500 ms → 0 morbido, 3 ms → 1 secco);
   - *brillantezza*: baricentro del profilo sulle 24 bande critiche;
   - *rumorosità*: rapporto armonico/rumore (HNR, 30 dB → 0, −5 dB → 1);
   - *forma fine*: quota delle armoniche pari (1 = dente di sega, 0 = onda quadra);
   - *altezza* (dalla v1.1): la fondamentale f0, in ottave fra 50 Hz (0, grave) e 1500 Hz (1, acuto); un semitono vale 0,017, un'ottava 0,20. È vuota per i suoni non armonici (rumori). La f0 è quella che lo script misurava già per la rumorosità (autocorrelazione), e che prima finiva solo nel file degli eventi.

   Le misure spettrali si fanno sulla parte tenuta dell'evento.

   Un suono che suona già all'inizio della selezione conta come evento d'*inizio*; il suo attacco resta sconosciuto. Dentro un suono lungo le qualità si rimisurano ogni 0,25 s. Se brillantezza, rumorosità o forma si spostano di almeno 0,15, o l'altezza di almeno un semitono (`--soglia-altezza`), e restano spostate nella finestra dopo, si apre uno stato nuovo (*cambio di timbro*). Così funzionano anche i suoni continui che cambiano colore senza attacchi.

   Se audio e selezione non cambiano, lo script riusa l'analisi.
2. **Stati.** Ogni sorgente tiene le qualità del suo ultimo attacco o cambio di timbro. La distanza di timbro fra due sorgenti si calcola sulle qualità degli assi X, Y e Z della mappa e va da 0 a 1.
3. **Regola** (`timbro_spazio.py applica`). Per ogni coppia la somiglianza è 1 − d. Il peso w vale 0,5 sulla soglia (la Sensibilità), 1 quando la coppia è più simile della soglia di 0,15 o più, 0 quando è meno simile di 0,15 o più. La distanza obiettivo è la distanza della base × (1 − Regola × (2w − 1)). Con Regola +1 una coppia ben sopra la soglia va nello stesso punto, una ben sotto raddoppia la distanza, una sulla soglia non cambia. Vale da 2 suoni in su. Gli stati si aprono agli attacchi e ai cambi di timbro, ma non più spesso della Tenuta minima.

   Poi la regola sposta le sorgenti il meno possibile: parte dalla base e cerca la disposizione più vicina che rispetta le distanze obiettivo. Il risultato è base + Forza × (soluzione − base). Lo scarto entra ed esce in 0,1 s ai bordi della selezione, così non ci sono salti.
4. **Scrittura.** In modo Applica X e Y vengono scritti nell'encoder, con le curve diradate.
5. **Registro.** Ogni lancio aggiunge una riga a `timbro_spazio_analisi/registro/registro.csv`: modo, controlli, accordo prima e dopo, scarto. Salva anche il file completo del risultato. È il materiale per il registro delle correzioni del paper.

## Prove fatte

- **Analisi, su otto tracce di prova** (`suoni_prova/eventi_2026-11-26/`, 91 eventi):
  - eventi trovati tutti (12/12, 11/11…), attacchi a 11 ms in media da quelli veri;
  - attacco: secco 1,00, attacchi da 200–250 ms 0,24–0,28;
  - forma fine: dente di sega 1,00, onda quadra 0,00, sinusoide vuota;
  - rumorosità: rumore bianco 1,00, rumore passa-banda 0,89, dente di sega con rumore a −12 dB 0,45, suoni armonici 0,00;
  - brillantezza riferita: lo stesso dente di sega vale 0,54 da 110 a 440 Hz (con la brillantezza assoluta andava da 0,40 a 0,78).
- **REAPER simulato** (Lua 5.4 vero, Python vero, audio vero), 8 sorgenti, 24 s:
  - Mostra non scrive niente;
  - Applica scrive solo dentro la selezione, e ai bordi il valore coincide con la base;
  - accordo +0,8 porta la correlazione da −0,04 a +0,69, contraddizione −0,8 a −0,46;
  - con Regola 0 lo scarto massimo dalla base è 0,0007;
  - il secondo lancio parte dalla base salvata e riusa l'analisi;
  - la modifica a mano viene riconosciuta e la base aggiornata;
  - il ripristino rimette la base;
  - il calcolo della regola dura meno di un secondo.

## Correzioni dopo la prima prova in REAPER (26 novembre)

- **Il pannello non compilava:** EEL2 non accetta `1e-6`. Corretto.
- **Le tracce S01 e S02 (suoni continui, già in corso a 0 s) non davano nessun evento**, e quindi nessuna regola. Aggiunti gli eventi d'inizio e i cambi di timbro; sulle due tracce ora ci sono 1 + 4 e 1 + 8 stati.
- **Con 2 soli suoni la regola non spostava niente:** le distanze obiettivo erano scalate sulla media della base, e con una sola coppia la scala la annullava. Riscritta coppia per coppia. Con S01/S02 e accordo +1: suoni uguali da 0,90 a 0,17 di distanza, diversi da 0,90 a 1,63; accordo da +0,01 a +0,54 (con la contraddizione −0,53).

- **Dal video (26 novembre, sera).** Con la Sensibilità a 1,00 non si formavano mai gruppi e la regola, con la soglia fissa a 0,5, spostava poco: la distanza di timbro fra le due tracce è quasi sempre intorno a 0,26. Gli stati cambiavano ogni 0,3 s. Ora la Sensibilità è la soglia della regola, e c'è la Tenuta minima (500 ms di default). Sulle due tracce, con Sensibilità 0,75 e tenuta 500 ms: 100 stati invece di 149, scarto medio 0,11 (massimo 0,27), accordo da −0,01 a +0,14.

## v1.1 (1 dicembre 2026): l'altezza come quinta qualità

Richiesta di Lorenzo: gli strumenti in Max (*Otto archi*, *Otto nastri*, *Otto armonici*) mandano 8 tracce ad altezze diverse, e l'altezza deve poter fare da descrittore.

- **Il centroide c'era già**: è la *brillantezza* (baricentro sulle 24 bande Bark). Con *Riferita* è il colore senza l'altezza; con *Assoluta* è il colore come si sente, che sale con l'altezza.
- **L'altezza è nuova come asse.** Si sceglie con i pulsanti X, Y o Z come le altre. La combinazione più pulita è *altezza* + *brillantezza riferita*: due assi separati, uno per la nota e uno per il colore. Con *altezza* + *brillantezza assoluta* i due assi in parte dicono la stessa cosa.
- **Un cambio di nota apre uno stato nuovo** anche senza attacco (un semitono di default), come fanno le voci di *Otto archi* con lo Slop o un glissando a gradini. Nella v1 un cambio di nota senza attacco non si vedeva.
- **Asse Z "nessuno"** ora è la sesta voce (prima la quinta): in un progetto salvato con Z = nessuno, Z diventa *altezza*. Basta ricliccare il pulsante Z.
- **Memoria condivisa**: le qualità degli stati sono passate a 300000 (ora 5 per sorgente). Serve rilanciare lo script dopo l'aggiornamento; l'analisi vecchia non si riusa (versione cambiata).

Prove (1 dicembre, fuori da REAPER e in REAPER simulato):
- 7 denti di sega da C2 a B5: f0 misurata 65,41 / 110,0 / 196,0 / 261,6 / 440,0 / 659,2 / 987,4 Hz; brillantezza riferita ferma fra 0,36 e 0,37 (stessa ricetta). Un La3 tenuto che sale a Si3 a 2 s senza attacco: stato nuovo a 2,11 s, che la v1 non vedeva.
- REAPER simulato, 8 tracce del 26 novembre: i valori di altezza e brillantezza nella memoria del pannello coincidono con il file degli eventi; i due rumori hanno altezza vuota. Con X = altezza, Y = brillantezza, regola +0,8 e forza 60 %: accordo da +0,13 a +0,39, scarto medio 0,32. Con gli assi della v1: da +0,14 a +0,48. Le prove precedenti (Mostra, Applica, contraddizione, base cambiata a mano, Ripristina) passano ancora.
- Una "falsa" variazione su una nota molto grave (C2) c'era già nella v1: la rumorosità misurata subito dopo l'attacco (HNR 18 dB, poi 60 dB). Non dipende dall'altezza.

## Limiti

- **Il pannello JSFX non è mai stato caricato in REAPER.** Gli script sono stati provati solo nel REAPER simulato. Alla prima apertura, se il pannello resta vuoto o REAPER segnala un errore di compilazione, il messaggio è nell'editor del JSFX (*Edit…*).
- **La memoria condivisa (gmem) si perde chiudendo REAPER.** Dopo una riapertura il pannello è vuoto finché non rilanci lo script, in Mostra se non vuoi scrivere niente.
- **A trasporto fermo** il pannello segue la posizione dell'ultima elaborazione. Se non si aggiorna, clicca sulla striscia degli Stati.
- **Coordinate dell'encoder.** Lo script assume che il parametro 0…1 dell'encoder corrisponda alle coordinate −1…+1, come negli script precedenti, e che lo scarto resti dentro questo quadrato.
- **Etichette in italiano**, mentre gli ICST AmbiPlugins sono in inglese.
- **L'altezza vale per suoni a una voce per traccia.** Su una traccia con un accordo l'autocorrelazione dà una nota sola (spesso la più grave, o nessuna se il suono non è abbastanza periodico). Fuori da 50–1500 Hz l'altezza resta sul bordo.
- **I descrittori sono tarati su suoni sintetici.** Su materiale vero vanno ricontrollati, con la verifica prevista nel paper (§4.3).

## Ripetere le prove

```sh
python3 -m venv /tmp/lupa_env && /tmp/lupa_env/bin/pip install lupa soundfile numpy
cd "ICST Zurich"
PY=".../ADM RESEARCH/.venv/bin/python"
$PY pipeline/genera_eventi_prova.py suoni_prova/eventi_2026-11-26
$PY pipeline/timbro_spazio.py analizza suoni_prova/eventi_2026-11-26/analisi_eventi.csv suoni_prova/eventi_2026-11-26/[1-8]_*.wav
$PY pipeline/prova_qualita_eventi.py suoni_prova/eventi_2026-11-26
/tmp/lupa_env/bin/python reaper/prove/finto_reaper_timbro_spazio.py
```
