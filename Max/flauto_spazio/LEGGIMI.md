# Flauto → spazio (prova del 17 ottobre 2026)

Max analizza il flauto dal vivo con FluCoMa e manda le posizioni agli AmbiEncoder ICST via OSC. Il suono non passa da Max: entra in Reaper e va all'encoder.

## Regole
- **Attacco veloce → davanti, suono tenuto → dietro.**
  - `fluid.ampfeature~` misura di quanto l'inviluppo veloce (1 ms) supera quello lento (50 ms).
  - Da 3 dB in su il suono avanza; a 12 dB è tutto davanti.
  - Poi torna dietro con la costante "ritorno" (600 ms, quindi di nuovo dietro in circa 1,5–2 s).
  - Un crescendo lento non conta come attacco.
- **Acuto → in alto, grave → in basso.** `fluid.pitch~` (in MIDI) porta la nota da do4 (60) a do7 (96) su un'elevazione da −20° a +60°, solo quando la confidenza supera 0,6. Nelle sale a emisfero (ICST) conviene mettere l'elevazione del grave a 0°.
- **Silenzio** (sotto −50 dB): la sorgente resta ferma.
- **Arco:** il percorso fra davanti e dietro è una mezza ellisse. Con 0 passa dal centro, con 1 gira a destra, con −1 a sinistra.

## Messaggio OSC
`/icst/ambi/sourceindex/aed <sorgente> <azimut°> <elevazione°> <distanza>`:
- l'azimut è 0° davanti e +90° a destra;
- la sorgente parte da 1;
- l'host predefinito è 127.0.0.1, la porta 9001 (la stessa del Kristall ICST). Gli invii sono al massimo circa 60 al secondo, subito sugli attacchi.

## Come provarla
1. **Max:** in Options → Audio Status scegli la scheda come ingresso. Attiva Overdrive e lo scheduler in audio interrupt, con vettore di segnale 64. Apri `flauto_spazio.maxpat` e accendi l'audio (altoparlante in alto a sinistra).
2. **Reaper:** una traccia con ingresso 1 (mono), armata e con il monitoraggio acceso. Il suo send va al canale 1 della traccia con l'AmbiEncoder ICST (come nel template ICST); dopo l'encoder, il decoder binaurale per la cuffia. Nell'AmbiEncoder attiva l'OSC in ingresso sulla porta 9001.
3. **Suona:**
   - note tenute: la sorgente va dietro;
   - colpi di lingua o staccati: vengono avanti e poi tornano;
   - scale: la sorgente sale e scende.
4. **Test clic:** manda nell'analisi una raffica di rumore di 20 ms e mostra dopo quanti ms parte l'OSC. La misura comprende analisi, regole e invio, ma non il buffer della scheda e la ricezione nel plugin.

## File
- `flauto_spazio.maxpat`: generata da `make_patch.py`.
- `flauto_spazio.js` (v8): le regole. La logica è provata fuori da Max con un flauto simulato.
- Soglie verificate su `flute.wav` con la CLI FluCoMa (stessi parametri):
  - attacco iniziale 34 dB;
  - parte tenuta: mediana 1,0 dB, 90% sotto 2,1 dB;
  - altezza MIDI 72 con confidenza piena.

## Da fare dopo
- Due sorgenti: strato dei transitori davanti e strato tenuto dietro con `fluid.transients~`. Serve far arrivare due canali da Max a Reaper (per esempio con BlackHole), oppure usare gli encoder ICST dentro Max.
- Leggere `/icst/ambi/sourceindex/xyz` di ritorno, per verificare che il plugin riceva.
