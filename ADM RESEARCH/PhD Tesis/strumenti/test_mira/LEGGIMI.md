# Test di MiRA (Nebula) con segnali noti

*26 ottobre 2026. Segnali generati da `../genera_test_mira.py`: 5.1 in ordine L R C LFE Ls Rs, 48 kHz, 24 bit, 8 s, rumore rosa a circa −20 dBFS.*

Lo scopo è capire **dall'esterno**, usando MiRA normalmente come analizzatore, come rappresenta posizione, larghezza e spettro. La licenza Flux vieta di decompilare o fare reverse engineering: qui non si apre niente, si osserva solo.

## Montaggio in Nuendo
1. Progetto a 48 kHz, traccia audio 5.1, un file per volta (o tutti in fila sulla stessa traccia).
2. MiRA Sample Grabber sul bus 5.1 di uscita; MiRA aperto con il layout "Studio Immersive" o una schermata con **Nebula** e **3D Surround Scope**.
3. Configurazione dei canali in MiRA: **5.1 L-R-C-LFE-Ls-Rs**. Prova due volte: con gli angoli predefiniti di MiRA (L/R ±45°, Ls/Rs ±135°) e con un layout personalizzato ITU (±30°, ±110°).

## Cosa osservare

| File | Contenuto | Domanda |
|---|---|---|
| T1_solo_L | rumore solo in L | Il punto sta all'angolo dichiarato per L? (taratura degli angoli) |
| T2_solo_Ls | rumore solo in Ls | Idem per Ls: 135° o 110° a seconda del layout? |
| T3_LR_coerente | stesso rumore in L e R | Un'immagine stretta al centro? |
| T4_LR_decorrelato | rumori indipendenti in L e R | **Diversa da T3?** Se sì, MiRA usa la coerenza o la fase fra canali; se no, solo l'energia per canale, come lo spread della nostra pipeline |
| T5_cinque_coerente | stesso rumore nei 5 canali | Un punto (o un centro) o un campo? |
| T6_cinque_decorrelato | rumori indipendenti nei 5 | **Diversa da T5?** Stessa domanda di T4 su tutto il campo |
| T7_bande | gravi in L, medi in C, acuti in Rs | **Nebula mostra una direzione per frequenza?** È il test decisivo: spettrogramma spaziale vero o spettro più posizione media? |
| T8_movimento | panning a potenza costante da L a Ls in 8 s | Movimento continuo? Con che ritardo? (parametro IntegrationInMs) |

Annota per ciascuno uno screenshot di Nebula e del 3D Surround Scope.

## Cosa misura la nostra pipeline sugli stessi file (mediane)

| File | x | y | spread | corr L/R | Nota |
|---|---|---|---|---|---|
| T1 | −0,50 | 0,87 | 0,01 | — | punto in L, corretto |
| T2 | −1,00 | 0,00 | 0,01 | — | Ls a −90°: **non risulta dietro** (con ITU ±110° sarebbe y ≈ −0,34) |
| T3 | 0,00 | 0,87 | 0,50 | 1,00 | |
| T4 | 0,00 | 0,87 | 0,50 | −0,05 | **stesso spread di T3**: lo spread non distingue un fantasma coerente da un campo decorrelato; lo fa solo la correlazione |
| T5 | 0,00 | 0,55 | 0,84 | 1,00 | |
| T6 | 0,00 | 0,54 | 0,84 | −0,07 | stesso spread di T5 |
| T7 | 0,01 | 0,68 | 0,73 | — | posizione media a banda larga: non dice quale banda sta dove (OSS fronte/surround −4,4 ottave lo intuisce) |
| T8 | −0,75 | 0,43 | 0,45 | — | posizione mediana a metà percorso, corretto |

## Due conseguenze per la pipeline (da decidere)
1. **Angoli del 5.1.** `multichannel_motion_analysis.py` usa per Ls/Rs ±90° (gli angoli laterali del 7.1) anche nel layout 5.1. Lo standard ITU-R BS.775 per il 5.1 indica 100–120°, tipicamente ±110°. Va corretto prima del pilota, controllando se risultati già pubblicati (I3DA) dipendono da questi angoli.
2. **Larghezza.** Lo spread misura come l'energia è distribuita fra gli altoparlanti, non quanto è larga l'immagine. Per "punto contro campo" servono la coerenza fra canali e, meglio, la direzione e la coerenza per banda (indice di panning e coerenza alla Avendano e Jot).
