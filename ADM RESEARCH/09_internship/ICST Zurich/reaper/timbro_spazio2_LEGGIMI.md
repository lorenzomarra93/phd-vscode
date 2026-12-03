# Timbro e spazio 2 · carrier (3 dicembre 2026)

La v2 sta accanto alla v1.2 e non la sostituisce. La v1.2 è congelata dal 30 novembre per lo studio di dicembre e gennaio. L'analisi è la stessa: sei qualità per evento (attacco, brillantezza, rumorosità, densità, altezza, dinamica). Cambiano tre cose:

1. **La mappa del timbro mostra soltanto.** I suoi assi sono i primi tre descrittori collegati alla regola scelta sopra la mappa.
2. **I descrittori si collegano alle regole con dei cavi, come moduli.** Una regola usa solo i descrittori collegati, ognuno con il suo peso.
3. **Carrier.** Una traccia del gruppo fa da guida: le altre seguono il suo percorso, o non lo seguono, a seconda di quanto le somigliano sui descrittori collegati a Segui.

Per ora le regole sono due: **Distanza** e **Segui**.

## File

| File | Che cosa fa |
|---|---|
| `timbro_spazio2_pannello.jsfx` | il pannello. Copia installata in `~/Library/Application Support/REAPER/Effects/ICST_regole/`: se modifichi quello qui, ricopialo là. |
| `timbro_spazio2.lua` | il tasto: analizza, applica le regole, scrive X/Y/Z nell'encoder, aggiorna il pannello |
| `../pipeline/timbro_spazio2.py` | `analizza` (passa alla v1) e `applica` (nuovo) |
| `prove/finto_reaper_timbro_spazio2.py` | prova con un REAPER simulato |

**Non tenere nello stesso progetto il pannello v1 e il pannello v2.** Lo script v1 cerca un effetto che si chiami "timbro e spazio" e troverebbe anche la v2. La v2 scrive in `timbro_spazio2_analisi/`, quindi la base salvata della v1 resta intatta.

## Uso

1. Aggiungi **JS: Timbro e spazio 2 · carrier (ICST 2026)** a una traccia qualsiasi (F5 nel browser degli effetti se non compare).
2. Collega i descrittori alle regole nella patch al centro (vedi sotto).
3. Scegli il carrier: clic sul ◉ della sua riga nella tabella, oppure clic sul modulo Carrier.
4. Fai una selezione temporale e seleziona le tracce dei suoni (da 2 a 8). Scegli Mostra o Applica.
5. *Actions → Load ReaScript… → `timbro_spazio2.lua`* → Run.
6. Se cambi un controllo, un cavo o il carrier, rilancia lo script. La barra in basso avvisa.

## La patch (centro)

- **Moduli con un'uscita ●:** i sei descrittori e il **Carrier**. **Moduli regola:** Distanza e Segui, con gli ingressi a sinistra (uno per descrittore, l'ultimo, viola, per il carrier).
- **Collegare:** trascina dall'uscita ● di un modulo fin sopra una regola. Il peso parte da 1,00.
- **Peso:** trascina in su o in giù l'etichetta a metà cavo (da 0,05 a 1, a passi di 0,05).
- **Scollegare:** tasto destro sull'etichetta del cavo.
- **Spostare un modulo:** trascina la testata (i descrittori si prendono ovunque). Le posizioni restano salvate nel progetto.
- Pesi e cavi sono cursori nascosti del pannello, quindi si possono automatizzare.
- **Più descrittori sulla stessa regola:** la distanza di timbro è la media quadratica pesata delle differenze sui descrittori collegati.

## Le due regole

**Distanza** (−1…+1). È la regola della v1, con i descrittori collegati al posto degli assi.
- *Con il carrier collegato:* misura ogni sorgente contro il carrier. In accordo, chi somiglia al carrier gli va vicino e chi è diverso si allontana; in contraddizione succede il contrario.
- *Senza il carrier collegato:* vale fra tutte le coppie, sul piano orizzontale, come la v1.

**Segui**, cioè un guinzaglio ritardato (−1…+1, più il ritardo massimo). Ha bisogno del cavo del carrier. Ogni sorgente aggiunge alla sua automazione lo spostamento del carrier, moltiplicato per un legame L e in ritardo di τ:

  posizione = automazione + L · (carrier(t − τ) − carrier all'inizio del tratto)

- In accordo, chi somiglia al carrier lo segue tutto e subito (L vicino a 1, τ vicino a 0). Chi è diverso lo segue poco e tardi, fino al ritardo massimo, oppure non lo segue (L = 0).
- In contraddizione succede il contrario.
- Il seguire vale anche in Z.

**Il carrier non si sposta mai.** Si muove solo con la sua automazione. Una sorgente senza automazione parte dal suo punto fisso. Con il carrier a 0 (nessuno), Segui è spenta.

**Carrier che cambia nel tempo.** Automatizza il cursore **Carrier** del pannello. Conviene usare punti quadri: con una rampa da 1 a 3 il valore passerebbe anche per 2. Al cambio, le sorgenti lasciano il guinzaglio del vecchio carrier e passano al nuovo nel tempo di Transizione. Chi seguiva torna alla sua automazione e da lì segue il nuovo carrier.

**Forza, Transizione, Sensibilità, Tenuta minima, Categorie, Brillantezza e Prima sorgente** funzionano come nella v1.

## Le viste

- **Timbro** (sinistra). Mostra soltanto. I pulsanti *Distanza* e *Segui* sopra la mappa scelgono di quale regola mostrare gli assi: i primi tre descrittori collegati, nell'ordine attacco → dinamica. Il carrier ha l'anello viola.
- **Spazio** (destra), in 3D:
  - cerchio vuoto = la tua automazione; punto pieno = dopo le regole;
  - anello viola = carrier;
  - linea viola tenue = il percorso del carrier nella selezione; linea viola piena = la sua scia negli ultimi RITARDO ms;
  - linea tratteggiata = guinzaglio, dalla sorgente al punto della scia che sta inseguendo. Più è opaca, più la sorgente segue.
- **Tabella:**
  - ◉ pieno = il carrier scelto adesso; anello = il carrier usato dal calcolo in quel punto;
  - *segue* = L; *ritardo* = τ;
  - *d. timbro* = distanza di timbro dal carrier, calcolata sui descrittori della Distanza.

## Registro

`timbro_spazio2_analisi/registro/registro.csv` tiene una riga per lancio: pesi delle due regole, cavi, carrier usati, accordo, scarto, versione. Accanto c'è la copia del risultato di ogni lancio.

## Prova fuori da REAPER

```
python3 -m venv /tmp/lupa_env && /tmp/lupa_env/bin/pip install lupa soundfile numpy
cd prove && /tmp/lupa_env/bin/python finto_reaper_timbro_spazio2.py
```

Prova tre lanci: Mostra, Applica con il carrier fisso, carrier automatizzato da 1 a 3 con Distanza e Segui. Il pannello JSFX non si può provare fuori da REAPER: gli errori di EEL2 compaiono solo lì.
