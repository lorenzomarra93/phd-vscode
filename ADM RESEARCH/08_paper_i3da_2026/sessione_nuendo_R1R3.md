# Sessione Nuendo con il percorso del paper (R1 → R2 → R3)

3 novembre 2026. Serve a rifare la fase (c) del caso di studio con le posizioni del paper, sincronizzate al trasporto di Nuendo via MTC, e a registrarle come automazione.

## File pronti (verificati: identici ai dati del paper)

Nel repository `ADM RESEARCH/03_parameter_space_mapping_pipeline/outputs/`:

- `i3da_final_calibrated.csv`: timeline calibrata, **da usare** (è l'ordine della pipeline in Fig. 2: regole → calibrazione → ADM-OSC);
- `i3da_final_raw.csv`: timeline grezza, per un secondo passaggio facoltativo di confronto (utile al talk);
- 52 righe ciascuna: 13 attacchi (0, 8, 16 … 96 s) × 4 oggetti.

Oggetti: violino I = 1, violino II = 2, viola = 3, violoncello = 4.

## Prima di premere play in Nuendo

1. Apri la sessione del quartetto (progetto 7.1.4, renderer Dolby Atmos interno, quattro tracce MIDI con Kontakt, ognuna su un oggetto Atmos 1–4).
2. **Inizio del progetto a 00:00:00:00** e battuta 1 all'inizio. Le posizioni sono in secondi dall'inizio della partitura: se il progetto parte da 01:00:00:00, il programma salta tutti gli eventi.
3. **MTC in uscita** verso *IAC Bus 1*, a **25 fps** (impostazioni di sincronizzazione del progetto, destinazioni MIDI Timecode). È la stessa configurazione che funzionava a marzo.
4. **Ingresso ADM-OSC** attivo sulla porta **8000**.
5. Pannner dei quattro oggetti in **scrittura di automazione** (X, Y, Z).
6. Ascolto in cuffia (Sony MDR-MV1), monitor binaurale del renderer.

## Comandi

Dal Terminale:

```
cd "/Users/lorenzomarra/Desktop/PHD - VScode/ADM RESEARCH/03_parameter_space_mapping_pipeline"

# 1. prova a secco: premi play in Nuendo, il terminale deve stampare le posizioni senza inviarle
../.venv/bin/python src/cre/mtc_sync.py --timeline outputs/i3da_final_calibrated.csv --dry-run

# 2. passaggio vero (Ctrl+C per fermare)
../.venv/bin/python src/cre/mtc_sync.py --timeline outputs/i3da_final_calibrated.csv
```

Fai partire il play dalla battuta 1 e lascia andare fino a 100 s.

## Dopo

- Controlla che nell'automazione ci sia un punto per oggetto a 0, 8, 16 … 96 s.
- **Il movimento è a gradini o morbido?** Se è morbido, lo smussa Nuendo o il renderer (opzione `ispositionsmoothed` nel progetto): va scritto nel paper.
- Fai uno screenshot dell'automazione e un render binaurale (per il talk e il video della slide 12).
- Scrivi a Claude: timeline usata, automazione registrata sì/no, gradini o morbido, eventuali anomalie.

## Cosa cambia nel paper

Con questo passaggio diventa vera la frase della fase (c): invio agganciato al trasporto di Nuendo via MIDI Time Code, con le posizioni di R1 → R2 → R3. Nel testo andranno: Nuendo 14.0.20, renderer Dolby Atmos interno, progetto 7.1.4, mock-up con Kontakt, ascolto binaurale in cuffia (Sony MDR-MV1), quale timeline, 8 messaggi per attacco (`/xyz` + `/w` per quattro oggetti), 104 in tutto.

Modifica al codice (3 nov): `src/cre/mtc_sync.py` ha l'opzione `--timeline` (prima calcolava sempre le posizioni con le regole JSON vecchie) e invia anche `/w`, come `send_adm_osc.py`. Non committata.

## MIDI delle quattro tracce

`08_paper_i3da_2026/quartetto_i3da_estratto.mid` (copia di `~/Desktop/ICST Pipeline/quartetto_i3da_estratto.mid`, 12 ott). Verificato il 3 nov: i 13 accordi coincidono nota per nota con i dati del paper; tempo 60; attacchi a 0, 8 … 96 s; semibrevi; tracce Violin 1, Violin 2, Viola, Violoncello; velocity 45 (pp, bb. 1–5), 81 (mp, 7–11), 126 (f, 13), 127 (ff, 15–17), 63 (p, 19–25).

Import in Nuendo: trascinare ogni parte MIDI sulla traccia Kontakt corrispondente, all'inizio del progetto (battuta 1 = 00:00:00:00); tempo del progetto 60.

## Partitura Dorico

Il file `.dorico` principale non esiste più; restano i backup automatici in `~/Documents/Progetti di backup/`. Il MusicXML del paper è stato esportato il 26 mag 12:40 (Dorico 5.1): il backup più vicino (12:37) è copiato qui come `Quartetto archi i3da (backup 26 mag 12.37).dorico`. PDF dell'estratto: `figures/01 - Partitura completa - Quartetto archi.pdf` (2 pagine, 29 mag).

## Stato al 3 nov sera

- **Ricezione OSC in Nuendo**: Studio → OSC Object Position Tracking → *Activate*, porta 8000; **Stage Dimensions** X e Y da −1 a 1, Z da 0 a 1; **Track Mapping** Object 1 → violino I, 2 → violino II, 3 → viola, 4 → violoncello (prima erano "Unmapped"). Test dei quattro angoli riuscito.
- Gli oggetti Atmos nel renderer sono 11–14 (1–10 = bed): non c'entrano con i numeri OSC, che passano dal Track Mapping.
- **Prova a secco MTC riuscita**: posizioni a TC 0.000 s e 8.000 s, in sincronia.
- **Da fare**: passaggio vero con automazione in scrittura (vedi "Comandi", senza `--dry-run`), controllo dei punti, render binaurale.

## Passaggio del 4 nov (registrazione schermo 11:49, 116 s)

File: `~/Desktop/Registrazione schermo 2026-11-04 alle 11.49.27.mov` (2160×1620, 60 fps).

- **Sincronia OK.** Gli oggetti 11–14 si aggiornano 13 volte, una ogni 8 s esatti (nel video a ~8, 15/16, 23 … 103 s): sono i 13 attacchi della timeline. Il play parte a ~8 s del video.
- **Movimento a gradini** nella Object View del renderer: fra un attacco e l'altro gli oggetti restano fermi, nessuna interpolazione visibile.
- **Niente audio.** Le quattro tracce sono `Audio 01–04` vuote (nessuna parte MIDI/Kontakt), il renderer resta a −80 LUFS: questo passaggio non dà un render binaurale.
- **Automazione probabilmente NON scritta.** Modo Touch, pulsanti W delle quattro tracce spenti prima e dopo, nessuna corsia di automazione visibile alla fine.
- Da controllare: il righello sembra a ~2 s per battuta (battuta 49 ≈ 96 s), cioè tempo 120 in 4/4 e non 60 come il MIDI. Non conta per l'OSC (lo script legge i secondi del timecode), conta quando si importa il MIDI.

Prossimo passaggio: mettere il suono sulle quattro tracce (stem audio dei quattro strumenti da Kontakt, a partire da 00:00:00:00, oppure le tracce MIDI+Kontakt sullo stesso oggetto), accendere W sulle quattro tracce, rilanciare lo script, controllare le corsie X/Y/Z, poi esportare il binaurale.

## 4 nov: interpolazione (decisione di Lorenzo)

Il dispatcher ora interpola: a ogni attacco ogni oggetto va dalla posizione precedente alla nuova in linea retta (cartesiana) in **1000 ms** (una semiminima a 60), inviando `/xyz` ogni **20 ms (50 Hz)**; poi resta fermo fino all'attacco successivo. `/w` una volta per attacco. Totale sul caso di studio: 2452 `/xyz` + 52 `/w`.
- Codice: `src/cre/glide.py` (funzione del timecode, usata anche dal video) + `mtc_sync.py` (`--glide-ms`, default 1000; `--rate`, default 50; `--glide-ms 0` = vecchio comportamento a gradini).
- Corretto anche il decoder MTC: TC ricostruito sul quarter frame 7 (prima ogni 8 QF a caso, rischio di nibble di due frame), +2 frame di ritardo dello standard (prima ogni attacco partiva ~80 ms tardi), e fra due aggiornamenti (80 ms) il TC avanza con l'orologio locale. La prova a secco ora stampa 8.080 s invece di 8.000 per il frame 00:00:08:00: è corretto.
- Comando invariato: `../.venv/bin/python src/cre/mtc_sync.py --timeline outputs/i3da_final_calibrated.csv`.
- Paper DEFINITIVO aggiornato (Output Layer, Fig. 2, caso di studio b e c). Backup del .tex prima della modifica nello scratchpad della sessione.

## 4 nov (2): rampa rivista dopo il secondo passaggio

Osservazioni di Lorenzo: la rampa partiva sull'attacco (doveva finire lì), era troppo lenta, e dopo la rampa gli oggetti tornavano sempre nella stessa posizione.
- Ora la rampa **anticipa**: dura **250 ms** (1/16 di battuta 4/4 a 60) e **finisce sull'attacco** (es. 7,75 → 8,00 s). Default di `--glide-ms` = 250.
- Il ritorno era il modo **Touch** di Nuendo: quando lo script smetteva di inviare, Nuendo "rilasciava" il controllo e tornava all'automazione precedente. Ora lo script ripete la posizione ferma a **10 Hz** (`--hold-rate`, 0 = spento) e continua fino a 8 s dopo l'ultimo attacco. Per il passaggio usare comunque **Latch** (o Write) invece di Touch, e cancellare l'automazione scritta nei passaggi precedenti.
- Test offline: 4220 `/xyz` + 52 `/w`; violoncello da fermo 63 invii con un solo valore.
- Paper e video aggiornati (rampa 250 ms prima dell'attacco, ripetizione a 10 Hz, media x spostata < 1e-4).

## 5 nov 2026, timeline calibrata cambiata

`outputs/i3da_final_calibrated.csv` è ora la rotazione di 11,6° (baricentro entro ±30°), non più sposta e comprime, che resta in `outputs/i3da_final_calibrated_sposta_comprime.csv`. Il comando di `mtc_sync.py` non cambia. Il prossimo passaggio in Nuendo usa già la nuova.

Aggiornamento dello stesso giorno: `outputs/i3da_final_calibrated.csv` è ora l'attrazione verso il fronte (k = 1,5), non la rotazione. La rotazione resta in `outputs/i3da_final_calibrated_rotazione.csv`. Il comando di `mtc_sync.py` non cambia.
