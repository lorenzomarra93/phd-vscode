# WÆnderer: installazione e uso in lezione

Installato il 23 nov 2026 nel clone `esterni/WAEnderer/` (commit `2e47f64`, invariato dal 10 ott). Ambiente separato `WAEnderer/.venv` (Python 3.12.16 via `uv`, torch 2.7.1, ~1 GB). Pesi del VAE SAME-S scaricati in `~/.cache/huggingface` (nessun account). Analisi del codice in `WAEnderer_analisi.md`.

## Verificato

- `pip check` pulito; test leggeri 14/14 (la suite completa viene uccisa per memoria su 16 GB: non serve).
- **Encode** di un file di prova (44 s, synth): 446 frame a 10,8 Hz in 3 s di calcolo, picco 2,9 GB.
- **Train** (GRU + scorer delle unità), 200 epoche in 37 s. Il browser ne usa 2000: qualche minuto.
- **Server web** su http://localhost:8080, risponde.
- **Decodifica** latenti → audio sulla GPU del Mac (MPS): la risintesi del corpus nell'ordine originale ha lo stesso livello (−21,5 contro −21,8 dBFS) e lo stesso spettro (correlazione 0,93) dell'originale. Una passeggiata fra vicini nel latente (unità di 6 frame, ~0,55 s) suona continua. File in `WAEnderer/prova_render/`.
- Non provato: il Perform completo nel browser con l'audio dal vivo (va fatto una volta a mano prima della lezione).

## Come lanciarlo

```sh
cd "/Users/lorenzomarra/Desktop/PHD - VScode/ADM RESEARCH/PhD Tesis/strumenti/esterni/WAEnderer"
source .venv/bin/activate
waenderer-serve
```

Aprire http://localhost:8080. Ctrl-C nel terminale per fermarlo. Lanciarlo sempre da questa cartella: i corpora stanno in `corpus/`.

Nel browser: **Encode** (cartella di wav, encoder SAME-S) → **Train** → **Start Perform** → trasporto **Start**. Modi: Manual (quattro cursori nella mappa dei descrittori), Wander (Jump Rate, Drift, Timbre Lock, Repeat Avoid, Phrase Scale), Reorganized.

**Per la lezione:** preparare il corpus e l'addestramento il giorno prima, in classe solo Perform. Funziona senza rete una volta scaricati i pesi.

**Corpus:** il consiglio di Thibault è registrare improvvisazioni continue che passano da un timbro all'altro; con suoni separati e brevi il sistema salta poco. File wav, anche in sottocartelle.

## Come presentarlo: è sintesi concatenativa?

In parte. La **logica di selezione** è quella di Schwarz 2007: il corpus si taglia in unità, ogni unità ha descrittori (MFCC, forma spettrale, loudness…), un grafo di vicini e una funzione di costo scelgono l'unità successiva. Nel modo Wander il costo somma termini che corrispondono a quelli di Schwarz:

| Wander (`_choose_next_unit`) | Schwarz 2007 |
|---|---|
| punteggio del grafo, continuità (Jump Rate) | costo di concatenazione |
| distanza dall'attrattore, regione di Timbre Lock | costo di bersaglio |
| costo di ripetizione (Repeat Avoid) | vincolo "evitare le ripetizioni" (Zils & Pachet) |
| lunghezza bersaglio (Phrase Scale) | lunghezza dell'unità |

Il **suono**, invece, non è montato dai pezzi di registrazione: le unità scelte sono sequenze di latenti di un VAE, e il decoder neurale le ritrasforma in audio. Per questo i giunti si sentono meno che in CataRT. Nella classificazione di Schwarz (Fig. 2) WÆnderer sta fra la sintesi concatenativa per corpus e la sintesi parametrica: selezione concatenativa, resa neurale. Il predecessore di Thibault, *Mosaïque* (Max for Live con FluCoMa), era concatenativo in senso stretto.

Frase per la lezione: *WÆnderer chooses units like a concatenative synthesiser, but it does not splice recordings: a neural decoder turns the chosen latent sequences back into sound.*

**Collegamento con la ricerca ICST:** WÆnderer si muove in uno spazio timbrico astratto e non manda la posizione fuori (OSC solo in entrata). Agganciarlo alla sala vorrebbe dire inviare il punto corrente come sorgente ADM-OSC: è il passo di Einbond & Schwarz 2010 e di Cacciatore & Schwarz 2013, con la stessa differenza di sempre (posizione = timbro, non rapporto fra suoni).
