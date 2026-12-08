# Timbro e spazio 3 · singolo suono e gruppo (8 dicembre 2026, sera)

Nasce dallo schizzo di Lorenzo dell'8 dicembre e dalle sue risposte alle sette domande (`../proposta_timbro_spazio3_2026-12-08.md`). Sta accanto alla v1.2, congelata per lo studio di dicembre e gennaio, e alla v2, e non le sostituisce.

Due moduli in catena sopra la tua automazione:

```
automazione  →  SINGOLO SUONO (sinistra)  →  GRUPPO (centro)  →  encoder
```

- **Singolo suono.** Ogni suono si sposta attorno al posto che gli dà la sua automazione, secondo i suoi descrittori, istante per istante. La mappa è comune a tutti i suoni.
- **Gruppo.** È la regola 1 del *Legame variabile* v2.1, estesa fino a 8 suoni. In accordo (+) chi si somiglia si unisce. In contraddizione (−) chi si somiglia resta lontano, cioè si uniscono i diversi.
- **Spazio** (destra): il panner 3D. **Sorgenti** (sotto): la tabella.

Tenuta minima e Transizione non ci sono più. I descrittori sono continui, quindi non ci sono stati da tenere né passaggi fra uno stato e l'altro.

## File

| File | Che cosa fa |
|---|---|
| `timbro_spazio3_pannello.jsfx` | il pannello. Copia installata in `~/Library/Application Support/REAPER/Effects/ICST_regole/`: se modifichi quello qui, ricopialo là. |
| `timbro_spazio3.lua` | il calcolo: esporta l'audio, chiama Python, scrive X/Y/Z nell'encoder, aggiorna il pannello. Azione: **Custom: timbro_spazio3.lua** |
| `timbro_spazio3_ascolta.lua` | l'ascoltatore: lancia `timbro_spazio3.lua` quando premi CALCOLA nel pannello (come nella v2) |
| `../pipeline/timbro_spazio3.py` | `analizza` (descrittori continui, 20 fotogrammi al secondo) e `applica` (i due moduli) |
| `prove/finto_reaper_timbro_spazio3.py` | prova con un REAPER simulato (Lua vero, Python vero, audio vero) |

**Non tenere nello stesso progetto il pannello della v1**: lo script v1 cerca un effetto che si chiami "timbro e spazio" e troverebbe anche questo. La v2 e la v3 non si confondono fra loro, ma scrivono le stesse sorgenti dell'encoder: usane una alla volta. La v3 scrive in `timbro_spazio3_analisi/`, accanto al progetto.

## Uso

1. Aggiungi **JS: Timbro e spazio 3 (ICST 2026)** a una traccia qualsiasi (F5 nel browser degli effetti se non compare).
2. Una volta per sessione: *Actions → Load ReaScript… → `timbro_spazio3_ascolta.lua`* → Run. Il pulsante CALCOLA diventa chiaro. Senza ascoltatore puoi lanciare **Custom: timbro_spazio3.lua** da Actions.
3. Fai una selezione temporale e seleziona le tracce dei suoni (da 2 a 8). La prima traccia va sulla *prima sorgente* dell'encoder (in basso a destra della tabella, di default 1).
4. Scegli **Mostra** (anteprima nel pannello, non scrive niente) o **Applica** (scrive X/Y/Z dentro la selezione).
5. Premi **CALCOLA**. Se cambi un controllo, ripremilo: la barra in basso avvisa.

Senza selezione temporale o senza tracce selezionate, CALCOLA usa quelle dell'ultimo calcolo. L'analisi si rifà solo se cambiano l'audio, la selezione o le tracce.

**L'automazione resta tua.** Al primo calcolo lo script copia le curve X/Y/Z delle sorgenti in `base_automazione.txt` e calcola sempre a partire da quella copia, quindi un secondo Applica non si somma al primo. Se dopo un Applica modifichi a mano una curva, lo script se ne accorge e chiede:
- Sì = la curva di adesso diventa la nuova base;
- No = tiene la copia;
- Annulla = esce.

Cambiare il numero di tracce selezionate non conta come modifica.

## Sinistra: singolo suono

Una riga per asse dello spazio: **Sx/Dx**, **Dietro/Davanti**, **Elevazione**. Ogni riga ha tre controlli:
- **descrittore** (◀ ▶): nessuno, attacco, brillantezza, rumorosità, densità, dinamica, altezza;
- **verso** (+ / –): con + il valore alto va a destra, davanti e in alto; con – al contrario;
- **neutro** (0…1, di default 0,5): il valore del descrittore per cui il suono sta esattamente al suo posto.

Formula, per ogni asse e ogni suono:

  posizione = automazione + Forza × escursione del suono × 2 × (descrittore − neutro) × verso

- Il **posto** del suono è la sua automazione: è il punto 0 della mappa. Con brillantezza → Elevazione, un suono più scuro del neutro scende sotto il suo posto, uno più brillante sale.
- **Escursione** (nella tabella, una per suono, 0…1, di default 0,5): quanto quel suono si allontana dal suo posto quando il descrittore va da neutro a 0 o a 1. Con 0 il suono resta fermo.
- **Forza** (0…100 %): con 0 resta l'automazione, con 100 % la mappa vale per intero.
- Un descrittore che manca (per esempio l'altezza in un rumore) non sposta il suono.
- **Brillantezza riferita a f0** (di default) o **assoluta**. La brillantezza assoluta sale con l'altezza della nota. Quella riferita, nei fotogrammi armonici, misura la ricetta delle armoniche riportata a 220 Hz, quindi la stessa ricetta vale uguale su ogni nota. Nei fotogrammi non armonici le due coincidono.

Valori di partenza: Dietro/Davanti ← attacco (secco = davanti), Elevazione ← brillantezza (brillante = in alto), Sx/Dx ← nessuno. Tutte e due le scelte vanno nella stessa direzione della percezione: transitori e acuti si perdono con la distanza, e i suoni brillanti si sentono più in alto (Pratt 1930).

La **mappa 3D** a sinistra ha gli stessi assi dello spazio:
- croce = il neutro, cioè il posto;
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
| altezza | f0 nei fotogrammi armonici, da 50 a 1500 Hz in ottave |

- **Silenzi.** Nei silenzi (45 dB sotto il picco della traccia) si tiene l'ultimo valore.
- **Salti d'ottava.** Altezza e brillantezza riferita passano per una mediana di 3 fotogrammi, che toglie i salti d'ottava sugli attacchi.
- **Lisciatura.** Poi tutto passa per una lisciatura di 0,15 s che guarda solo il passato, così lo spazio non anticipa il suono.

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
- **Modulo 1 acceso:** tutto riparte dall'automazione di base salvata (`base_automazione.txt`). Un secondo Applica dà lo stesso risultato, non si somma.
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

## Destra: spazio

Per ogni suono ci sono tre segni, collegati da una linea:
- **anello** = la tua automazione;
- **puntino grigio** = dopo il singolo suono;
- **punto pieno** = dopo il gruppo, cioè quello che va all'encoder.

L'anello nero triplo indica il carrier. In modo Mostra compare la scritta *anteprima*.

## Sotto: sorgenti

- **CH**, **Nome**, **◉** (carrier).
- **X, Y, Z** finali e **Δ** (scarto dall'automazione).
- **escursione**, il cursore di ogni suono.
- **I sei descrittori.** Quelli collegati a un asse sono in grassetto, con ↔ ↕ ⇡.
- **sovrapp.**: sovrapposizione con il carrier, o con la riga selezionata se il carrier è spento.
- **legame**: con il carrier acceso si chiama *segue*.

## Registro

`timbro_spazio3_analisi/registro/registro.csv` tiene una riga per calcolo, con tutti i controlli e gli scarti dei due moduli. Accanto c'è la copia del risultato di quel calcolo (`AAAA-MM-GG_hhmmss_risultato.csv`). Il risultato ha, per ogni suono: X/Y/Z finali, X/Y/Z dopo il singolo suono, legame e i sei descrittori, più la somiglianza di ogni coppia.

## Prova con il REAPER simulato (8 dicembre)

Quattro suoni di `suoni_prova/eventi_2026-11-26`, selezione 2–26 s: **33 verifiche su 33** (19 dell'8 dicembre, più 14 della sera: caso «tutti al centro» e partenza dalle curve dell'encoder).
- Mostra non scrive niente e mette l'anteprima nel pannello.
- Il singolo suono segue la formula: errore 0,00005, cioè l'arrotondamento del file. Il dente scuro scende fra −0,45 e −0,17; il dente secco viene avanti.
- Escursione 0: il suono resta sull'automazione.
- Un secondo Applica dà lo stesso risultato e non si somma; l'analisi viene riusata.
- Forza 0 con il gruppo spento, e regola 0: torna l'automazione.
- Due suoni, accordo, tempi 0: separazione (1 − L) × D come la v2.1, errore 0,004°.
- Carrier: il carrier non si muove e nessuno si allontana da lui.
- Regola automatizzata da −1 a +1: letta come curva.
- Curva modificata a mano dopo un Applica: compare la domanda, e Sì prende la nuova base.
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
