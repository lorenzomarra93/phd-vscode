# Archita enarmonico sul ContinuuMini (18 ottobre 2026)

Scala: *Archytas' Enharmonic* (`Ancient Greek Archytas Enharmonic.scl`), 7 gradi:
1/1, 28/27 (63,0 c), 16/15 (111,7 c), 4/3 (498,0 c), 3/2 (702,0 c), 14/9 (764,9 c), 8/5 (813,7 c), 2/1.

## File
- `Archita Enarmonico Tri.mid`: il preset. È "Diatonic Cluster Triangle" (E. Eagan) con quattro aggiunte:
  - doppia WaveBank triangolare + filtri passa-basso, come l'originale;
  - **rumore** (riga Noise della matrice) negli ingressi dei due filtri a 0,06: soffio e grana che passano nel filtro;
  - **Round Rate 127 + Round Initial**: l'intonazione salta sui gradi, niente glissando continuo;
  - **Tuning = griglia 80** (Custom Grid b0).
- `griglie_archita.mid`: le due griglie di accordatura, da mandare una volta al Mini. Restano nella sua memoria anche da spento.
  - **80 (b0), un tasto = un grado:** il do centrale suona 1/1 (do4, 261,6 Hz) e ogni tasto a destra sale di un grado. 7 tasti fanno un'ottava, quindi sul Mini (tasti 52–80) hai da 104,7 Hz a 1674 Hz. È la versione suonabile: i due microintervalli di 63 e 49 cent hanno ciascuno un tasto intero.
  - **81 (b1), posizioni reali:** ogni grado sta dove cade in cent sulla superficie (28/27 a 63 cent dal do, e così via). Il rounding attira il dito al grado più vicino. È più fedele allo spazio della scala ma molto stretto nel tetracordo.
- `invia_griglie.maxpat`: manda le griglie (seq → midiout).
- `make_archita.py`: rigenera tutto, anche da un altro file .scl (`python3 make_archita.py file.scl`).

## Procedura (una volta sola, poi il Mini va senza computer)
1. **Chiudi l'Haken Editor.** Apri `invia_griglie.maxpat` in Max, scegli la porta del ContinuuMini e premi il pulsante (circa 1 s).
2. **Apri l'Haken Editor** e carica `Archita Enarmonico Tri.mid`. Controlla in Control Panel 1:
   - Tuning = *Custom Grid b0*; se non c'è, sceglilo a mano;
   - Round Rate 127 e Round Initial acceso.
3. **Prova e regola il suono:**
   - **Detune (macro i) basso:** alto aggiunge intervalli diatonici temperati, che litigano con la scala; un filo dà il battimento "analogico".
   - **Balance (ii) lontano dal centro:** triangolo asimmetrico, più armoniche, più sporco.
   - **Fil.Cutoff (iii) e Fil.Res (vi):** filtro e risonanza.
   - **Rumore:** nella matrice, riga *Noise*, colonne *Filter 4 In* e *Filter 5 In* (0,06). Alzalo per più grana.
4. **Salva** in uno dei 16 user preset (dall'Editor o dal display del Mini).

## Note
- Con Round Rate 127 il vibrato del dito sparisce: la nota resta ferma sul grado. Con Round Rate più basso (90–110) il dito può scivolare e poi si assesta.
- Da verificare al primo carico:
  - se il preset conserva la scelta della griglia (ch16 cc51 = 80): nessun preset di sistema la usa, quindi non è garantito;
  - come si comportano i tasti ottava del Mini con la griglia 80.
- I segni sulla superficie del Mini non corrispondono più alle note con la griglia 80: conta i tasti dal do centrale (7 per ottava).
