# Timbro e spazio 3 · singolo suono e gruppo (8 dicembre 2026, sera)

Nasce dallo schizzo di Lorenzo dell'8 dicembre e dalle sue risposte alle sette domande (`../proposta_timbro_spazio3_2026-12-08.md`). Sta accanto alla v1.2, congelata per lo studio di dicembre e gennaio, e alla v2, e non le sostituisce.

Due moduli in catena sopra la tua automazione:

```
automazione  →  SINGOLO SUONO (sinistra)  →  GRUPPO (centro)  →  encoder
```

- **Singolo suono.** Ogni suono si sposta attorno al posto che gli dà la sua automazione, secondo i suoi descrittori, istante per istante. La mappa è comune a tutti i suoni.
- **Gruppo.** È la regola 1 del *Legame variabile* v2.1, estesa fino a 8 suoni. In accordo (+) chi si somiglia si unisce. In contraddizione (−) chi si somiglia resta lontano, cioè si uniscono i diversi.
- **Spazio** (destra): il panner 3D. **Sorgenti** (sotto): la tabella.

**15 dicembre 2026, pannello N1.** Il pannello è in inglese (*Timbre and Space 3*), nero e grigio chiaro (stile scelto fra le proposte in `../gui_timbre_space3_2026-12-15/`). Al centro le due misure di gruppo, *Spectral overlap* e *Temporal proximity*, ciascuna con la sua casella *active*; il *Carrier* è nella fascia sotto e funziona con Spectral overlap; la vista *Single sound* è un cubo vero (proiezione ortogonale). Cursori, memoria condivisa e comandi sono gli stessi: lo script e i progetti salvati non cambiano. Nomi dei file invariati. Copia del pannello precedente in `../archivio/timbro_spazio3_pannello_v3f_2026-12-15_prima_gui_N1.jsfx`.

Tenuta minima e Transizione non ci sono più. I descrittori sono continui, quindi non ci sono stati da tenere né passaggi fra uno stato e l'altro.

## File

| File | Che cosa fa |
|---|---|
| `timbro_spazio3_pannello.jsfx` | il pannello. Copia installata in `~/Library/Application Support/REAPER/Effects/ICST_regole/`: se modifichi quello qui, ricopialo là. |
| `timbro_spazio3.lua` | il calcolo: esporta l'audio, chiama Python, scrive X/Y/Z nell'encoder, aggiorna il pannello. Azione: **Custom: timbro_spazio3.lua** |
| `timbro_spazio3_ascolta.lua` | l'ascoltatore: lancia `timbro_spazio3.lua` quando premi Preview o WRITE nel pannello |
| `../pipeline/timbro_spazio3.py` | `analizza` (descrittori continui, 20 fotogrammi al secondo) e `applica` (i due moduli) |
| `prove/finto_reaper_timbro_spazio3.py` | prova con un REAPER simulato (Lua vero, Python vero, audio vero) |

**Non tenere nello stesso progetto il pannello della v1**: lo script v1 cerca un effetto che si chiami "timbro e spazio" e troverebbe anche questo. La v2 e la v3 non si confondono fra loro, ma scrivono le stesse sorgenti dell'encoder: usane una alla volta. La v3 scrive in `timbro_spazio3_analisi/`, accanto al progetto.

## Uso

1. Aggiungi **JS: Timbro e spazio 3 (ICST 2026)** a una traccia qualsiasi (F5 nel browser degli effetti se non compare).
2. Una volta per sessione: *Actions → Load ReaScript… → `timbro_spazio3_ascolta.lua`* → Run. Caricarlo non basta: va lanciato. Nella console compare «ascoltatore acceso» e i due tasti in alto diventano chiari. Senza ascoltatore puoi lanciare **Custom: timbro_spazio3.lua** da Actions, che vale come WRITE.
3. Fai una selezione temporale e seleziona le tracce dei suoni (da 2 a 8). La prima traccia va sulla *prima sorgente* dell'encoder (in basso a destra della tabella, di default 1).
4. Premi **Preview** (in alto a sinistra) per calcolare e vedere il risultato nel pannello senza scrivere niente, oppure **WRITE** (in alto a destra) per calcolare e scrivere X/Y/Z dentro la selezione.
5. Se cambi un controllo, ripremi uno dei due: la barra in basso avvisa.

Senza selezione temporale o senza tracce selezionate, Preview e WRITE usano quelle dell'ultimo calcolo. L'analisi si rifà solo se cambiano l'audio, la selezione o le tracce.

**L'automazione resta tua.** Al primo calcolo lo script copia le curve X/Y/Z delle sorgenti in `base_automazione.txt` e calcola sempre a partire da quella copia, quindi un secondo WRITE non si somma al primo. Se dopo un WRITE modifichi a mano una curva, lo script se ne accorge e chiede:
- Sì = la curva di adesso diventa la nuova base;
- No = tiene la copia;
- Annulla = esce.

Cambiare il numero di tracce selezionate non conta come modifica.

## Sinistra: singolo suono

Una riga per asse dello spazio: **Sx/Dx**, **Dietro/Davanti**, **Elevazione**. Ogni riga ha tre controlli:
- **descrittore**: ◀ ▶ lo cambiano (attacco, brillantezza, rumorosità, densità, dinamica, f0 (altezza), inviluppo); **un clic sul nome lo accende o lo spegne** (spento = nome grigio su fondo scuro, l'asse resta sull'automazione e il descrittore scelto si ricorda);
- **verso** (+ / –): con + il valore alto va a destra, davanti e in alto; con – al contrario;
- **calibrazione** (0…1): il valore del descrittore per cui il suono sta esattamente sull'**Asse Centrale**, cioè sulla sua automazione. Di default 0,5 su Sx/Dx e Dietro/Davanti, **0 sull'Elevazione** (vedi sotto).

Formula, per ogni asse e ogni suono:

  posizione = automazione + Forza × forza del suono × 2 × (descrittore − calibrazione) × verso

- Il **posto** del suono è la sua automazione: è il punto 0 della mappa. Con brillantezza → Elevazione, un suono più scuro della calibrazione scende sotto il suo posto, uno più brillante sale.
- **Mai sotto l'ascoltatore.** Come nei plugin ICST, l'elevazione in uscita non scende sotto il piano dell'ascoltatore (Z ≥ 0): quello che andrebbe più in basso resta sul piano. Per questo la calibrazione dell'Elevazione parte da 0: con i suoni all'altezza delle orecchie, il descrittore li può solo alzare e tutto lo spostamento resta utile. Con calibrazione 0,5 e i suoni sul piano, la metà più scura (o grave) resterebbe schiacciata sul piano.
- **Forza del suono** (nella tabella, una per suono, 0…1, di default 0,5; fino alla v3c si chiamava *escursione*): quanto il timbro sposta quel suono dal suo Asse Centrale quando il descrittore va dalla calibrazione a 0 o a 1. Con 0 il suono resta fermo.
- **Forza** (0…100 %): con 0 resta l'automazione, con 100 % la mappa vale per intero.
- Un descrittore che manca (per esempio l'altezza in un rumore) non sposta il suono.
- **Brillantezza e f0 sono due descrittori separati**, da usare anche insieme su due assi. La brillantezza è sempre **riferita a f0**: nei fotogrammi armonici misura la ricetta delle armoniche riportata a 220 Hz, quindi non sale con la nota, e così non ripete quello che dice già f0. Nei fotogrammi non armonici (rumori) è la brillantezza normale. Il vecchio interruttore riferita/assoluta è stato tolto (v3c).

Valori di partenza: Dietro/Davanti ← attacco (secco = davanti), Elevazione ← brillantezza (brillante = in alto), Sx/Dx ← nessuno. Tutte e due le scelte vanno nella stessa direzione della percezione: transitori e acuti si perdono con la distanza, e i suoni brillanti si sentono più in alto (Pratt 1930).

La **mappa 3D** a sinistra ha gli stessi assi dello spazio:
- croce = l'**Asse Centrale**, cioè il posto dato dall'automazione (dove sta il suono quando il descrittore vale la calibrazione);
- punti = i suoni nell'istante del cursore;
- puntini tenui = il loro percorso nella selezione (casella *percorso*).

Le parole ai capi degli assi dicono quale valore va da quella parte.

### I descrittori (continui, 20 al secondo, valori 0…1)

| Descrittore | Come si misura |
|---|---|
| attacco | baricentro temporale dell'ultimo attacco (come la v1.2), tenuto fino all'attacco dopo. Gli eventi senza attacco riconoscibile tengono il valore precedente |
| brillantezza | baricentro sulle 24 bande critiche (energia^0,3), 4…16 Bark |
| rumorosità | rapporto armonico/rumore dal picco dell'autocorrelazione, 30 dB → 0, −5 dB → 1 |
| densità | attacchi della traccia negli ultimi 3 s (guarda solo il passato), da 1 in 3 s a 8 al secondo |
| dinamica | loudness pesata K su 100 ms, da −54 a −6 LUFS |
| f0 (altezza) | stima della frequenza fondamentale (autocorrelazione) nei fotogrammi armonici, da 50 a 1500 Hz in ottave |
| inviluppo (v3d) | livello pesato K su finestre di 5 ms, 200 al secondo, da −54 a −6 LUFS, seguito da un inseguitore: sale subito sul colpo, scende con il **Rilascio** |

- **Silenzi.** Nei silenzi (45 dB sotto il picco della traccia) si tiene l'ultimo valore.
- **Salti d'ottava.** f0 e brillantezza passano per una mediana di 3 fotogrammi, che toglie i salti d'ottava sugli attacchi.
- **Lisciatura.** Poi tutto passa per una lisciatura di 0,15 s che guarda solo il passato, così lo spazio non anticipa il suono.

### Inviluppo e Rilascio (v3d, per i suoni percussivi)

L'attacco dà un valore per colpo e non cambia dentro il colpo; la dinamica è lisciata e nei silenzi resta ferma. L'**inviluppo** serve per «attacco da una parte, coda dall'altra»: sul colpo il suono va verso *colpo*, poi torna verso *coda*.

- **Rilascio** (riga sotto i tre assi, 5…1000 ms, 150 di default; attivo solo se l'inviluppo è su un asse): il tempo con cui torna. Corto = la coda segue il decadimento del suono; lungo = scivola indietro piano anche se il suono si spegne subito. Cambiarlo non rifà l'analisi.
- **Niente lisciatura e niente valori tenuti**: nei silenzi l'inviluppo continua a scendere fino a 0.
- **Griglia più fitta**: con l'inviluppo su un asse il passo scende da 0,05 a 0,01 s (fino a 40 s di selezione; oltre, il passo si allarga per restare in 4000 punti). Ogni punto prende il massimo dell'ultimo passo, così un colpo non cade fra due punti.
- **Esempio** con due percussioni alternate: Dietro/Davanti ← inviluppo, verso +, calibrazione bassa (0,2–0,3): chi colpisce viene avanti, l'altro scivola indietro.
- **Limite**: un encoder è un punto. Se il suono colpisce di nuovo mentre la sua coda suona, la coda salta avanti con lui. Per avere attacco e coda in due posti nello stesso momento servono due tracce (transitorio e coda) su due sorgenti.

## Centro: gruppo

| Controllo | Che cosa fa |
|---|---|
| **Regola** (−1…+1) | + accordo: chi si somiglia si unisce. − contraddizione: chi si somiglia resta lontano, si uniscono i diversi. 0 = regola spenta. Si può automatizzare (corsia *Regola* del pannello). |
| **Forza** | 0 = resta l'uscita del singolo suono, 100 % = la regola per intero. |
| **Sensibilità** (0…1, di default 0,6) | centro della finestra della somiglianza, larga 0,5. Con 0,6: sotto 0,35 (*Molti*) ognuno resta al suo posto, sopra 0,85 (*Uno*) i suoni simili sono un punto solo, in mezzo il passaggio è lineare. Sono i valori tarati sulla v2.1. |
| **Unione** (s, di default 1) | quanto ci mette il legame a crescere. |
| **Separazione** (s, di default 0,3) | quanto ci mette a calare. Unione lenta e separazione veloce = il gruppo si accumula piano e poi scoppia; il contrario = si forma di colpo e si svuota piano. |

**Come funziona.**
1. Per ogni coppia di suoni, somiglianza s = sovrapposizione spettrale. È la stessa misura del *Legame variabile* (Overlap): profili sulle 24 bande Bark, somma dei minimi.
2. g = (s − Molti) / (Uno − Molti), limitata fra 0 e 1.
3. Legame obiettivo = Regola × g in accordo, |Regola| × (1 − g) in contraddizione.
4. Il legame segue l'obiettivo guardando solo il passato, con il tempo di Unione o di Separazione.

**Carrier spento: grappoli.** Ogni suono va verso i posti dei suoni a cui è legato, con pesi W = L / (2 − L). L'azimut si muove lungo il cerchio; distanza e altezza vanno verso la media.
- Con due suoni il risultato è identico alla v2.1: separazione = (1 − L) × angolo fra i posti. La prova lo verifica con un errore di 0,004°.
- Con tutti i legami a 1 i suoni vanno nello stesso punto. Con legami solo fra alcuni si formano grappoli fra simili.

**Carrier acceso.** Tutti vanno verso il carrier, che non si sposta: con legame L un suono percorre la frazione L della strada, con L = 1 lo raggiunge.
- **Ritardo.** Il suono insegue la posizione che il carrier aveva τ secondi prima. In accordo τ = Ritardo massimo × (1 − g): chi gli somiglia lo segue subito, chi è diverso dopo. In contraddizione τ = Ritardo massimo × g.
- **Scegliere il carrier.** Con ◀ ▶, con un clic sul ◉ nella tabella, oppure automatizzando il cursore *Carrier*, con punti quadri.
- **Cambio di carrier.** Si passa dal vecchio al nuovo nel tempo di Unione.

Il gruppo si scioglie fino ai posti dati dal singolo suono, non oltre: la regola non spinge mai i suoni verso i bordi.

**Da dove parte il gruppo (v3b).**
- **Modulo 1 acceso:** tutto riparte dall'automazione di base salvata (`base_automazione.txt`). Un secondo WRITE dà lo stesso risultato, non si somma.
- **Modulo 1 spento:** il gruppo parte dalle **curve presenti adesso sull'encoder**. Per esempio: calcoli il timbro, poi spegni il modulo 1 e ricalcoli: il gruppo lavora sopra il risultato del timbro.
- **Ricalcolare solo il gruppo** più volte (cambiando regola, forza, tempi) riparte ogni volta dalle stesse curve: la partenza è salvata in `partenza_gruppo.txt`, così il gruppo non si somma a se stesso.
- **Se tocchi le curve a mano** (o fai Annulla), la partenza diventa quella che c'è adesso sull'encoder, compreso un gruppo già scritto.
- **Riaccendendo il modulo 1** torna l'automazione di base; la base non cambia mai con il solo gruppo.
- **Suoni tutti nello stesso punto** (di solito al centro): il gruppo non ha distanze da cambiare. Lo script lo dice e chiede: Sì accende il modulo 1 e calcola timbro + gruppo dalla base, No annulla.
- Nota di ascolto: con tutti i suoni al centro le distanze le crea il modulo 1, e seguono già il timbro. In accordo (+) il gruppo conferma la mappa e cambia poco (scarto medio 0,01); in contraddizione (−) si sente di più.

**Adesso** (sotto il carrier) mostra, nell'istante del cursore:
- la somiglianza media delle coppie, con la finestra Molti/Uno in grigio;
- il legame medio;
- il suono più legato.

## Fascia in mezzo: vicinanza temporale (modulo 3, v3f, 14 dicembre)

Il modulo 3 è a sé, **indipendente dalla sovrapposizione spettrale**: guarda solo quando avvengono gli eventi dei suoni. Viene dopo il gruppo (catena: singolo suono → gruppo → vicinanza temporale) e funziona anche da solo. Il 14 dicembre la misura è cambiata: la *temporal proximity* (vicinanza temporale) sostituisce la correlazione degli inviluppi della v3e, su decisione di Lorenzo dopo il prototipo in `../prototipo_vicinanza_temporale_2026-12-14/`. La v3e è archiviata in `../archivio/timbro_spazio3_v3e_prima_della_v3f_2026-12-14/`.

- **Misura.** Per ogni coppia e ogni istante: per ogni evento delle due tracce negli ultimi secondi di **Memoria** si prende la distanza dall'evento più vicino dell'altra traccia, nei due versi. La distanza si confronta con metà dell'intervallo tipico fra gli eventi *dentro* ciascuna traccia: **entro 35 ms vale 1 (insieme), a metà fra due eventi vale 0, in mezzo lineare**; poi la media. Non presuppone cicli: si rapporta alla densità locale, quindi vale anche per gesti acusmatici liberi. **Tetto assoluto di 1 s**: in un brano rado due eventi a più di 1 s non sono mai vicini. Un evento conta 35 ms dopo il suo inizio (il compagno simultaneo ha il tempo di arrivare). Se in memoria una delle due tracce non ha eventi si tiene l'ultimo valore. Su eventi sintetici a 4 al secondo: insieme 1,00, alternati 0,00, indipendenti 0,57; in un brano rado (un evento ogni 4 s) un ritardo di 0,5 s vale 0,52 e uno di 1,2 s vale 0.
- **Eventi.** Quelli del rilevatore della v1.2 (attacchi ed entrate), salvati nell'analisi: con la v3f l'analisi si rifà da sola la prima volta. Sopra le code lunghe delle risonanze qualche attacco può sfuggire.
- **Regola** (−1…+1, automatizzabile come quella del gruppo): + accordo = eventi vicini nel tempo → suoni vicini nello spazio, eventi lontani → suoni separati; − contraddizione = gli eventi lontani (alternanza, hoquetus) si uniscono in un punto, l'unisono ritmico si apre nella sala.
- **Forza**, **Sensibilità** (centro della finestra Molti/Uno, ±0,25, di default 0,5), **Unione** e **Separazione** (di default 0,3 s): come nel gruppo.
- **Memoria** (era *Finestra*; 0,05…5 s, **di default 1,5 s**): quanto passato guarda la misura. Nei progetti già aperti il cursore resta al valore salvato (0,5 s): portalo a 1,5 s.
- Niente carrier: ognuno va verso chi ha eventi vicini ai suoi (grappoli).
- Con il modulo 1 spento anche il solo ritmo parte dalle curve presenti sull'encoder, come il gruppo.
- Nella tabella, la colonna **vicin.** dà il valore con il carrier o con la riga selezionata; nella fascia c'è il legame di ritmo medio dell'istante.
- Il pannello è più alto (890 px): se lo vedi tagliato, allarga la finestra.

## v3g, opzioni sperimentali (20 dicembre 2026, NON decise)

Nate dalla prova sulle tre tracce di *descriptors tests* (`../../ICST_Zurich.md` §152), dove il plugin "si muoveva poco". **Tutte spente = v3f identica** (simulatore 70/70). Dalla sera del 20 dicembre sono **cursori del pannello** (40–46), spenti di default: un progetto vecchio si apre con le opzioni spente e calcola come la v3f. La finestra `timbro_spazio3_esperimenti.lua` del pomeriggio non serve più (copia in `../archivio/timbro_spazio3_v3g_prima_dei_cursori_2026-12-20/`).

Dove stanno nel pannello:
- **Single sound**, riga sotto la vista del cubo: *Map* **XYZ / polar** e *Calibration* **fixed / auto / per sound**. Con la mappa polare le righe degli assi si chiamano *Rotation*, *Distance*, *Height*. Con la calibrazione automatica i cursori di calibrazione spariscono e al loro posto c'è il valore usato nell'ultimo calcolo (*auto, median*; per l'Height *auto, 5th pct*); anche la croce *central axis* nel cubo si sposta lì. Con *per sound* non c'è un centro solo.
- **Single sound**, due righe sopra Strength: *Turn up to* (rotazione massima, ±90°) e *Rise up to* (quota massima, 60°), attive solo con la mappa polare; *Smoothing* (0 = off) e *Release*.
- **Group**: casella **relative** accanto a ciascuna *Sensitivity*. Dopo un Preview la riga sotto dice quali valori di sovrapposizione (o di vicinanza) corrispondono ai due percentili, e le tacche Molti/Uno del misuratore si spostano lì.

Il pannello va **rimesso** nel progetto (o il progetto riaperto) perché REAPER compili la versione nuova: il 20 dicembre l'istanza di *descriptors tests* è stata sostituita da uno script con gli stessi valori (punto di Undo *Timbro e spazio 3: pannello v3g*). Lo script trova il pannello sia con il nome vecchio nella cache di REAPER (*Timbro e spazio 3*) sia con quello del file dal 15 dicembre (*Timbre and Space 3*): prima, dopo un aggiornamento della lista degli effetti, non l'avrebbe più trovato.

| Opzione | Valori | Che cosa fa |
|---|---|---|
| Calibrazione automatica | fixed / auto / per sound | La calibrazione di ogni asse diventa la mediana del descrittore nella selezione (solo mentre i suoni suonano) e l'escursione intera va dal 5° al 95° percentile. *comune*: un valore per tutti, restano le differenze fra i suoni. *suono*: uno per suono, resta solo il movimento di ciascuno. L'Elevazione parte dal 5° percentile (mai sotto l'ascoltatore). Le calibrazioni del pannello vengono ignorate. |
| Mappa polare | XYZ / polar | Sx/Dx diventa **rotazione** attorno all'ascoltatore (+ orario, fino a *rotazione massima*, 90°); Dietro/Davanti diventa **distanza** (+ vicino, verso 0,15; − lontano, verso 1); Elevazione diventa **angolo** (fino a *quota massima*, 60°). Lo stesso descrittore fa lo stesso gesto da qualunque posto. Nelle coordinate cartesiane, invece, Sx/Dx su un suono già a destra cambia solo la distanza, cioè il volume. |
| Lisciatura singolo suono | secondi (0 = no) | Lisciatura che guarda solo il passato, sopra quella di 0,15 s dei descrittori. Con 0,5 s rumorosità e f0 smettono di far tremare i suoni (da 120–300 a 10–45°/s). L'inviluppo non viene lisciato. |
| Sensibilità relativa (overlap, proximity) | casella *relative* | Molti e Uno diventano percentili della somiglianza osservata nella selezione: Sensibilità 0,6 = dal 35° all'85° percentile. Il legame usa tutta la sua escursione anche quando i suoni si somigliano sempre. Accordo e contraddizione danno quantità di movimento simili. |

Il registro non ha colonne nuove: le opzioni accese si aggiungono alla colonna *versione* (per esempio `2026-12-14-v3f+v3g(polare90-60/cal-comune/liscio0.50/rel2)`), e tutte stanno nella prima riga di ogni `risultato.csv` (anche nelle copie in `registro/`), con le soglie usate (`molti`, `uno`, `molti3`, `uno3`) e i centri della calibrazione automatica (`centro`).

**Altre due correzioni della v3g, sempre attive.**
- Più ascoltatori accesi insieme non rifanno più lo stesso calcolo: ogni pressione del pannello ha un numero (gmem 950) e chi la trova già calcolata (gmem 956) esce. Il 20 dicembre l'ascoltatore era acceso otto volte e ogni tasto faceva otto calcoli e otto passi di Undo.
- Niente cambia nei calcoli con le opzioni spente.

**Attenzione alla base.** Accendendo il modulo 1 lo script riparte da `timbro_spazio3_analisi/base_automazione.txt`. Se quel file è stato scritto quando l'encoder dava valori sbagliati (il problema del 20 dicembre alle 17:13), le sorgenti saltano: controllalo, o cancellalo perché venga riletto dalle curve di adesso.

## Destra: spazio

Per ogni suono ci sono tre segni, collegati da una linea:
- **anello** = la tua automazione;
- **puntino grigio** = dopo il singolo suono;
- **punto pieno** = dopo il gruppo, cioè quello che va all'encoder.

L'anello nero triplo indica il carrier. Dopo un Preview compare la scritta *preview: niente scritto*.

## Sotto: sorgenti

- **CH**, **Nome**, **◉** (carrier).
- **X, Y, Z** finali e **Δ** (scarto dall'automazione).
- **forza**, il cursore di ogni suono (quanto il timbro lo sposta).
- **I sette descrittori** (att., brill., rumor., dens., dinam., f0, inv.). Quelli collegati a un asse sono in grassetto, con ↔ ↕ ⇡.
- **sovrapp.**: sovrapposizione con il carrier, o con la riga selezionata se il carrier è spento.
- **legame**: con il carrier acceso si chiama *segue*.

## Registro

`timbro_spazio3_analisi/registro/registro.csv` tiene una riga per calcolo, con tutti i controlli e gli scarti dei due moduli. Accanto c'è la copia del risultato di quel calcolo (`AAAA-MM-GG_hhmmss_risultato.csv`). Il risultato ha, per ogni suono: X/Y/Z finali, X/Y/Z dopo il singolo suono, legame e i sette descrittori, più la somiglianza di ogni coppia.

## Prova con il REAPER simulato (8 dicembre; ripetuta il 14 dicembre sulla v3f: 63 su 63)

Quattro suoni di `suoni_prova/eventi_2026-11-26`, selezione 2–26 s: **63 verifiche su 63** (19 dell'8 dicembre, più 22 della sera: caso «tutti al centro», partenza dalle curve dell'encoder, tasti Preview/WRITE, elevazione mai sotto l'ascoltatore, asse spento, brillantezza sempre riferita; più 11 dell'inviluppo v3d: passo 0,01 s, formula, colpo in un passo, coda non più veloce del rilascio, rilascio più lungo = coda più lunga senza rifare l'analisi, memoria condivisa, registro, ritorno a 0,05 s senza inviluppo; più 11 del ritmo v3e: misura su colpi sintetici, valori fra 0 e 1, il ritmo lega e sposta con il gruppo spento, Forza 0, contraddizione, Regola automatizzata, solo ritmo dalle curve dell'encoder, memoria condivisa, registro).
- Preview non scrive niente e mette il risultato nel pannello; da Actions vale come WRITE.
- Il singolo suono segue la formula: errore 0,00005, cioè l'arrotondamento del file. Il dente scuro scende fra −0,45 e −0,17; il dente secco viene avanti.
- Forza del suono 0: il suono resta sull'automazione.
- Un secondo WRITE dà lo stesso risultato e non si somma; l'analisi viene riusata.
- Forza 0 con il gruppo spento, e regola 0: torna l'automazione.
- Due suoni, accordo, tempi 0: separazione (1 − L) × D come la v2.1, errore 0,004°.
- Carrier: il carrier non si muove e nessuno si allontana da lui.
- Regola automatizzata da −1 a +1: letta come curva.
- Curva modificata a mano dopo un WRITE: compare la domanda, e Sì prende la nuova base.
- Due suoni al centro, solo il gruppo: compare l'avviso; No non scrive niente, Sì accende il modulo 1 e le curve si muovono.
- Solo il gruppo dopo un calcolo del timbro: parte dalle curve scritte (scarto 0,004, il diradamento); ricalcolato uguale non si somma; un punto aggiunto a mano entra nella partenza e non nella base; riaccendendo il modulo 1 torna la base.

Il pannello **non è ancora stato aperto in REAPER**. Un JSFX si compila solo lì. È passato da un controllo automatico (parentesi, notazione scientifica, nomi che differiscono solo per le maiuscole, funzioni non definite), lo stesso che sul pannello v2 non trova nulla. Se all'apertura compaiono solo i cursori, o un messaggio `@gfx:riga: syntax error`, mandami la riga.

```sh
python prove/finto_reaper_timbro_spazio3.py    # serve lupa, vedi legame_v2_README.md
```

## Limiti

- **Analisi.** È quella dell'audio degli item, prima degli effetti, come nelle versioni precedenti.
- **Grappoli.** Con più di due suoni sparsi tutt'attorno, cioè oltre mezzo giro, i legami a 1 possono non portare tutti esattamente nello stesso punto: l'azimut si media lungo il cerchio dal punto di vista di ciascuno.
- **Altezza.** La f0 è quella dell'autocorrelazione della v1.2 (50–1500 Hz). Nei suoni molto gravi o molto acuti manca.
- **Densità.** Guarda solo il passato. Il primo attacco di una sezione conta solo da quando arriva.
- **Quota.** L'Elevazione si sente bene solo con suoni ricchi sopra i 4–5 kHz (`funzioni_di_forma_sciarrino_2026-12-07.md` §4): va verificata sulla cupola, non in cuffia.
