# Colore in comune in tempo reale, 4 ingressi, uscita OSC (26 novembre 2026)

La stessa misura dell'analisi offline (`pipeline/somiglianza.py`, `differenza_spettro.py`), ma dal vivo in Max: per ogni coppia di suoni, quanto occupano le stesse bande nelle stesse proporzioni.

## File

| File | Che cosa fa |
|---|---|
| `colore_comune_4.maxpat` | la patch: 4 ingressi → bande → calcolo → OSC e grafica |
| `colore_comune.js` | il calcolo (dentro l'oggetto `[js]`): deve stare nella stessa cartella della patch |
| `genera_patch.py` | rigenera la patch |
| `ricevi_osc.py` | stampa i messaggi OSC che arrivano, per controllare |

Serve il pacchetto FluCoMa (installato in Max 8 e Max 9).

## Uso

1. Apri `colore_comune_4.maxpat` e accendi l'audio (pulsante in alto a sinistra).
2. I suoni arrivano dagli ingressi 1–4 della scheda audio. Per provare senza microfoni ci sono quattro lettori di file: *open*, poi la casella per suonare, *loop 1* per ripetere. Da REAPER si può mandare l'audio a Max con un dispositivo virtuale (per esempio BlackHole).
3. Le 6 coppie si vedono nelle barre e nei numeri (1-2 … 3-4).
4. Per controllare l'OSC: `python ricevi_osc.py 9001` nel Terminale.

## Che cosa esce

`udpsend` manda a 127.0.0.1:9001 (cambia con *host … , port …*):

- `/colore/12` … `/colore/34`: colore in comune, da 0 a 1 (1 = stesso profilo, 0 = nessuna banda in comune);
- `/spostamento/12` … `/spostamento/34`: di quante bande va spostata in media l'energia di un profilo per ottenere l'altro, diviso 8, fino a 1.

Un numero per indirizzo, a ogni hop (circa 47 volte al secondo a 48 kHz). È il formato più comodo per REAPER: *Preferences → Control/OSC/web*, poi *Learn* sul parametro da comandare.

## Come calcola

Per ogni ingresso, `fluid.melbands~` dà 24 bande (40 Hz–16 kHz, finestra e FFT 4096, hop 1024). Lo script poi:
1. prende l'energia per banda (ampiezza al quadrato);
2. azzera le bande più di 60 dB sotto la più forte del fotogramma;
3. comprime con ^0,23, come la loudness;
4. normalizza il profilo a somma 1;
5. per ogni coppia somma il minimo banda per banda (colore in comune) e calcola lo spostamento;
6. liscia con una costante di tempo di 1 s.

Nel silenzio (sotto −70 dBFS) un ingresso tiene il suo ultimo profilo.

Messaggi allo script (box nella patch): `liscio <s>`, `soglia <dB>`, `esponente <x>`, `gate <dBFS>`, `scala <bande>`, `indirizzo <prefisso>`, `reset`, `stampa`.

## Differenze dall'analisi offline

- Bande mel di FluCoMa invece delle 24 bande Bark: con 24 bande la forma è simile, ma i valori non coincidono esattamente.
- Lisciatura esponenziale invece della media mobile di 1 s; il ritardo è circa lo stesso.
- Ritardo totale: circa 85 ms di finestra più la lisciatura.

## Prove fatte

- Il calcolo dello script, eseguito fuori da Max con il motore JavaScript di macOS, dà gli stessi valori del calcolo Python offline fino alla quarta cifra (colore in comune e spostamento). Tiene il profilo nel silenzio. La lisciatura segue la costante di tempo (con 1 s e passi di 0,5 s: 0,83 → 0,92 → 0,96 → 0,98).
- Le connessioni della patch rispettano ingressi e uscite degli oggetti, e gli attributi di `fluid.melbands~` sono quelli della documentazione installata.
- **La patch non è mai stata aperta in Max.**
