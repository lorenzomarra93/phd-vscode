# Timbro e spazio 2 · carrier, versione semplice (3 dicembre 2026, pomeriggio)

La v2 sta accanto alla v1.2 e non la sostituisce. La v1.2 è congelata dal 30 novembre per lo studio di dicembre e gennaio. La versione a moduli della mattina del 3 dicembre è in `archivio/v2_moduli_2026-12-03/`.

Questa versione parte da poco:
- **quattro descrittori**: sovrapposizione spettrale, dinamica (LUFS), centroide o f0, rumorosità;
- **una regola**: Distanza;
- **un carrier**, che si accende e si spegne, con un ritardo massimo;
- **un pulsante CALCOLA** nel pannello.

## File

| File | Che cosa fa |
|---|---|
| `timbro_spazio2_pannello.jsfx` | il pannello. Copia installata in `~/Library/Application Support/REAPER/Effects/ICST_regole/`: se modifichi quello qui, ricopialo là. |
| `timbro_spazio2.lua` | il calcolo: analizza, applica la regola, scrive X/Y/Z nell'encoder, aggiorna il pannello |
| `timbro_spazio2_ascolta.lua` | l'ascoltatore: lancia `timbro_spazio2.lua` quando premi CALCOLA nel pannello |
| `../pipeline/timbro_spazio2.py` | `analizza` (passa alla v1) e `applica` (versione semplice) |
| `prove/finto_reaper_timbro_spazio2.py` | prova con un REAPER simulato |

**Non tenere nello stesso progetto il pannello v1 e il pannello v2.** Lo script v1 cerca un effetto che si chiami "timbro e spazio" e troverebbe anche la v2. La v2 scrive in `timbro_spazio2_analisi/`, quindi la base salvata della v1 resta intatta.

## Uso

1. Aggiungi **JS: Timbro e spazio 2 · carrier (ICST 2026)** a una traccia qualsiasi (F5 nel browser degli effetti se non compare).
2. Una volta per sessione: *Actions → Load ReaScript… → `timbro_spazio2_ascolta.lua`* → Run. Il pulsante CALCOLA diventa blu.
3. Fai una selezione temporale, seleziona le tracce dei suoni (da 2 a 8) e scegli Mostra o Applica.
4. Metti le spine nella matrice e, se vuoi, accendi **Segui il carrier**.
5. Premi **CALCOLA**. Se cambi un controllo, ripremilo: la barra in basso avvisa.

Senza selezione temporale o senza tracce selezionate, CALCOLA usa quelle dell'ultimo calcolo. Così puoi cambiare una spina e ricalcolare senza riselezionare.

### Perché serve l'ascoltatore

Un effetto JSFX non può lanciare script. Quando premi CALCOLA, il pannello scrive un numero nella memoria condivisa. L'ascoltatore, acceso in sottofondo, lo vede e lancia `timbro_spazio2.lua`, come se l'avessi lanciato da Actions.
- Se l'ascoltatore è spento, il pulsante è grigio e un clic ricorda di lanciarlo. Lo script da Actions funziona sempre.
- Per spegnerlo, rilancialo: REAPER chiede se terminarlo.
- Mentre Python calcola, REAPER resta fermo qualche secondo, come con il lancio da Actions.

**Per averlo acceso a ogni avvio di REAPER**, crea (o completa) il file `~/Library/Application Support/REAPER/Scripts/__startup.lua` con questa riga:

```lua
dofile("/Users/lorenzomarra/Desktop/PHD - VScode/ADM RESEARCH/09_internship/ICST Zurich/reaper/timbro_spazio2_ascolta.lua")
```

REAPER esegue `__startup.lua` all'avvio. L'ascoltatore resta acceso anche nei progetti senza pannello e non fa nulla finché nessuno preme CALCOLA.

## La matrice (centro)

Quattro righe, una colonna: **Distanza**.

| Descrittore | Che cosa misura | Tipo |
|---|---|---|
| Sovrapposizione spettrale | quanto due suoni occupano le stesse bande nelle stesse proporzioni (24 bande Bark, loudness; come il "colore in comune" di `somiglianza.py`) | per coppia |
| Dinamica (LUFS) | la loudness dell'evento, da −54 a −6 LUFS, cioè l'andamento dell'ampiezza nel tempo | per suono |
| Centroide **o** f0 | il baricentro dello spettro (scuro … brillante) oppure la fondamentale (grave … acuto). Si sceglie con i due pulsanti nella riga. Nei rumori f0 manca. | per suono |
| Rumorosità | armonico … rumoroso (HNR) | per suono |

- **Spina:** un clic la mette o la toglie. Con la spina, il descrittore decide la distanza.
- **Peso:** il cursore piccolo accanto, da 0,05 a 1. Togliendo la spina il peso si ricorda; rimettendola torna quello di prima.
- **Più spine:** la distanza di timbro è la media quadratica pesata delle differenze sui descrittori con la spina. Per la sovrapposizione la differenza è 1 − sovrapposizione.
- Spine e pesi sono cursori nascosti del pannello: si possono automatizzare.

## La regola Distanza

**Regola** (−1…+1): in accordo (+), chi si somiglia si avvicina e chi è diverso si allontana; in contraddizione (−) succede il contrario.
- **Carrier spento:** vale fra tutte le coppie, sul piano orizzontale, come la v1.
- **Carrier acceso:** ogni sorgente si misura contro il carrier, e in più lo segue (vedi sotto).

## Il carrier

**Segui il carrier** acceso: le altre sorgenti aggiungono alla loro automazione lo spostamento del carrier, moltiplicato per un legame L e in ritardo di τ:

  posizione = automazione + L · (carrier(t − τ) − carrier all'inizio del tratto)

- In accordo, chi somiglia al carrier lo segue tutto e subito (L vicino a 1, τ vicino a 0). Chi è diverso lo segue poco e tardi, fino al **Ritardo massimo**, oppure non lo segue (L = 0).
- In contraddizione succede il contrario.
- Il seguire vale anche in Z.

**Il carrier non si sposta mai.** Si muove solo con la sua automazione. Una sorgente senza automazione parte dal suo punto fisso.

**Scegliere il carrier:** con le frecce ◀ ▶ nel blocco Carrier, oppure con un clic sul ◉ della sua riga nella tabella. **Per cambiarlo nel tempo**, automatizza il cursore **Carrier** del pannello, con punti quadri: con una rampa da 1 a 3 il valore passerebbe anche per 2. Al cambio, le sorgenti passano dal vecchio al nuovo carrier nel tempo di Transizione.

## Tenuta minima e Transizione

Restano come nella v1.
- **Tenuta minima:** uno stato del gruppo dura almeno questo tempo. Per questo i valori dei descrittori nel pannello cambiano a gradini e non di continuo (con 2000 ms, un gradino ogni 2 s).
- **Transizione:** il tempo in cui si passa da uno stato al successivo, o da un carrier all'altro.

**Forza, Sensibilità e Prima sorgente** funzionano come nella v1.

## Le viste

- **Timbro** (sinistra), in 3D, mostra soltanto: X centroide (o f0), Y rumorosità, Z dinamica. L'etichetta di un asse è in grassetto se quel descrittore ha la spina. Le linee fra le sorgenti sono la sovrapposizione spettrale della coppia: più sono scure e spesse, più i due suoni si sovrappongono. I puntini tenui sono gli eventi di tutta la selezione (casella Corpus). Il carrier ha l'anello viola.
- **Spazio** (destra), in 3D:
  - cerchio vuoto = la tua automazione; punto pieno = dopo la regola;
  - anello viola = carrier; linea viola tenue = il suo percorso nella selezione; linea viola piena = la sua scia negli ultimi RITARDO ms;
  - linea tratteggiata = guinzaglio, dalla sorgente al punto della scia che sta inseguendo. Più è opaca, più la sorgente segue.
- **Tabella:**
  - ◉ = il carrier scelto (un clic lo cambia);
  - *segue* = L; *ritardo* = τ;
  - *sovrapp.* = sovrapposizione con il carrier, o con la sorgente selezionata se il carrier è spento;
  - le colonne chiare sono i descrittori senza spina.

## Registro

`timbro_spazio2_analisi/registro/registro_semplice.csv` tiene una riga per lancio: modo, regola, forza, transizione, sensibilità, tenuta, ritardo, pesi, centroide o f0, segui, carrier usati, accordo, scarto. Accanto c'è la copia del risultato di ogni lancio.

## Prova fuori da REAPER

```
python3 -m venv /tmp/lupa_env && /tmp/lupa_env/bin/pip install lupa soundfile numpy
cd prove && /tmp/lupa_env/bin/python finto_reaper_timbro_spazio2.py
```

La prova fa nove lanci:
1. Mostra, carrier spento, solo sovrapposizione;
2. Applica con sovrapposizione e dinamica;
3. Segui il carrier 1;
4. carrier automatizzato da 1 a 3, con f0;
5. nessuna selezione, quindi il ripiego sull'ultimo calcolo;
6a. Regola fissa +0,8 (riferimento);
6b. Regola automatizzata da +1 a −1 (valori normalizzati), carrier spento;
7. la stessa curva in valori veri;
8. la curva della Regola con il carrier acceso.

Il pannello JSFX non si può provare fuori da REAPER: gli errori di EEL2 compaiono solo lì.

## Regola automatizzata (v2.2, 7 dicembre 2026)

Prima della v2.2 lo script leggeva Regola una volta sola, al valore sotto il cursore di modifica: un'automazione da +1 a −1 dava +1 (o −1) su tutta la selezione. Ora, se il cursore Regola del pannello ha un inviluppo, lo script lo legge in ogni punto della griglia, lo scrive in `timbro_spazio2_analisi/regola.csv` e Python applica la regola punto per punto, con e senza carrier. Senza automazione non cambia niente: con la regola costante il risultato è identico alla v2.1 (differenza 10⁻¹⁶).

- Il riassunto dice "Regola dall'automazione: da … a …": controlla lì che i valori siano quelli della curva.
- Registro: la colonna `regola` riceve la media della curva, la colonna nuova `regola_curva` il primo e l'ultimo valore; la curva intera è copiata in `registro/<quando>_regola.csv`.
- Con la Regola automatizzata il pannello non segnala più "Controlli cambiati" quando il cursore si muove in riproduzione; se modifichi la curva, ricalcola tu.
- Una curva piatta conta come valore unico.
- Copia della v2.1 in `archivio/v2.1_prima_regola_curva_2026-12-07/`.

