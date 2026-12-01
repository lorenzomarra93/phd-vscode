# WÆnderer: come è fatto il codice

Analisi del 29 ott 2026 sul clone in `esterni/WAEnderer/` (commit `2e47f64`, 10 ott 2026; repository iniziato il 22 mar 2026). Autori Dominic Thibault (37 commit) e David Piazza (13). Licenza Apache 2.0. Il pacchetto Python si chiama ancora `stable_audio_wanderer`. Non l'ho installato né eseguito: è solo lettura del codice.

## 1. In breve

- **FluCoMa non è usato.** Non è tra le dipendenze e non compare mai nel codice. Il set di descrittori, però, è quello di FluCoMa riscritto in Python con torch e numpy: Mosaïque (Max for Live) usava FluCoMa, WÆnderer ne porta la logica in Python.
- **I tre "spazi" del sistema:** il latente del VAE (64 o 256 numeri per frame), lo spazio dei 35 descrittori, e la mappa 4D ottenuta riducendo i descrittori (PCA di default, UMAP opzionale). Il richiamo va dalla mappa ai latenti attraverso l'indice del frame, che è comune a tutti e tre.
- **Il modo Wander usato dal vivo non è una rete neurale.** Il frammento successivo si sceglie minimizzando una somma pesata di costi scritta a mano. La GRU addestrata esiste, ma la usa il vecchio motore standalone (`perform.py`). Nel percorso web lavorano il pianificatore a regole e, per il modo Reorganized, un piccolo MLP che dà un punteggio alle transizioni.
- **L'OSC va solo in entrata.** Si possono pilotare tutti i parametri, ma il sistema non manda fuori la posizione corrente nello spazio timbrico. Per agganciarlo a una spazializzazione bisognerebbe aggiungere un invio OSC.

## 2. Mappa delle cartelle

| Cartella | Cosa fa |
|---|---|
| `stable_audio_wanderer/cli/` | i comandi: `preprocess.py` (encode), `train_policy.py` (train), `serve.py` (server web), `perform.py` (vecchio motore standalone) |
| `stable_audio_wanderer/vae/` | adattatori per tre VAE (SAME-S di default, Stable Audio Open, EAR), export ONNX, decoder Torch e ONNX |
| `stable_audio_wanderer/policy/` | geometria del latente, GRU (`latent_policy.py`), grafo delle unità e scorer MLP (`v2_units.py`, `v2_transition_model.py`) |
| `stable_audio_wanderer/runtime/` | server WebSocket e OSC, pianificatori dei modi (`wander_windows.py`, `manual_windows.py`), overlap-add, trasporto del decoder |
| `stable_audio_wanderer/preprocess/` | taglio dei silenzi |
| `web/` | interfaccia in p5.js (nuvola 3D, cursori) |
| `tests/`, `eval_scripts/`, `docs/` | molti test e documenti di validazione per fasi (ONNX, multi-VAE, doppia inferenza) |

Circa 21 000 righe di Python. I file più grossi sono `runtime/player.py` (2090, il motore GRU), `cli/perform.py`, `cli/train_policy.py`, `runtime/decoder_player.py` e `cli/preprocess.py`.

## 3. La pipeline, passo per passo

### 3.1 Encode (`cli/preprocess.py`, `run_preprocess`, riga 553)

1. Cerca i `.wav` nella cartella scelta, anche nelle sottocartelle.
2. Carica il VAE. Con **SAME-S** il latente ha 256 dimensioni a 44100/4096 ≈ 10,8 frame al secondo; con **Stable Audio Open** 64 dimensioni a 21,5 Hz (il valore della slide 15).
3. Per ogni file codifica tutto l'audio a blocchi di 60 s con 1 s di sovrapposizione e, **allo stesso passo del latente**, calcola i 35 descrittori. Ogni frame del latente ha così il suo vettore di descrittori.
4. Toglie i silenzi sotto −45 dB più lunghi di 0,25 s, sia dal latente sia dai descrittori.
5. Normalizza i latenti con media e deviazione standard globali, limitando i valori a ±5.
6. Standardizza i descrittori in modo robusto (mediana e MAD), applica i pesi per gruppo e riduce a 4 dimensioni: è la mappa che si vede e si naviga.
7. Calcola la geometria del latente: k vicini, riassunti del contesto recente (medie esponenziali veloce e lenta), PCA a 64.
8. Dalla velocità nel latente ricava la finestra di decodifica: dove il suono cambia in fretta finestre corte (2 frame), dove è stabile finestre lunghe (64 frame).
9. Costruisce le **unità** per il modo Reorganized: segmenti da 2 a 10 s (bersaglio 5 s), tagliati dove i descrittori cambiano meno, e un grafo dei 24 vicini fra unità.
10. Salva tutto in `corpus/<nome>_<data>/corpus.npz` più i file accessori.

### 3.2 Train (`cli/train_policy.py`)

Dal browser il pulsante Train chiama `run_train` con `navigation_mode="all"` e addestra due cose:

- la **GRU** (2 strati, 256 unità): dato il punto corrente nel latente, la velocità, 6 controlli e il contesto, predice il passo successivo come mistura di 4 gaussiane. La perdita (`compute_latent_losses`, riga 239) somma ricostruzione del frame successivo, levigatezza (accelerazione piccola), vicinanza alla varietà del corpus (centroide dei k vicini), diversità e finestra. Default 2000 epoche: sono le "epochs" della demo;
- lo **scorer MLP** delle transizioni fra unità (3 strati, 192 unità, 120 epoche) per il modo Reorganized.

### 3.3 Perform (`runtime/`)

Tre modi:

- **Manual:** quattro cursori (x, y, z, w) nella mappa 4D; il sistema prende i frame più vicini e li decodifica.
- **Wander:** il pianificatore a regole descritto qui sotto.
- **Reorganized:** sequenza di unità sul grafo, con lo scorer MLP opzionale.

Il decoder (ONNX su CPU o Torch) trasforma le sequenze latenti in audio con overlap-add normalizzato.

## 4. Il cuore: la regola del modo Wander

In `runtime/wander_windows.py`, `_map_graph_controls` (riga 456) traduce i cursori in grandezze interne:

| Cursore | Grandezza interna |
|---|---|
| Phrase Scale | lunghezza bersaglio dell'unità |
| Jump Rate | continuità = 1 − jump_rate |
| Timbre Lock | raggio = 1 − timbre_lock (la regione intorno all'attrattore) |
| Drift | wander e motion_rate |
| Repeat Avoid | novità |
| Crossfile | penalità per il cambio di file |

`_choose_next_unit` (riga 548) valuta ogni unità vicina a quella corrente nel grafo e le assegna un costo:

```
costo = (0,20 + 0,85·continuità) · punteggio del grafo
      + (0,10 + 0,55·continuità) · distanza dall'attrattore sulla mappa
      + (0,35 + 1,15·continuità) · costo di regione (fuori dal raggio di Timbre Lock)
      + (0,10 + 0,35·continuità) · scarto dalla lunghezza bersaglio
      + (0,20 + 1,10·novità)     · costo di ripetizione (unità suonate da poco)
      +  1,30·penalità_file      · cambio di file
```

Ordina i candidati per costo e ne sceglie uno a caso fra i primi N, dove N cresce con l'esplorazione:

```
esplorazione = 0,45·(1 − continuità) + 0,25·novità + 0,20·wander + 0,10·motion_rate
```

Il caso è deterministico: un hash del seme, della posizione e del numero della decisione. A parità di parametri il percorso si ripete.

Il "robot" della lezione è quindi una regola locale di transizione con sei pesi. La forma emerge dal concatenarsi di scelte locali: la stessa architettura delle regole fra suoni della tua pipeline, applicata all'asse del tempo invece che a quello dello spazio.

## 5. FluCoMa e il codice di WÆnderer a confronto

| Passo | In FluCoMa | In WÆnderer (`preprocess.py`) | Differenze |
|---|---|---|---|
| MFCC | `fluid.mfcc~` | `torchaudio.transforms.MFCC`, 20 coefficienti, usati 1–13 (escluso c0, cioè l'energia) | stessa idea di FluCoMa con `startCoeff 1` |
| Forma spettrale | `fluid.spectralshape~`: centroid, spread, skewness, kurtosis, rolloff, flatness, crest | gli stessi sette, nello stesso ordine, calcolati sullo spettro di potenza (FFT 2048) | FluCoMa dà flatness e crest in dB e può dare il centroide in MIDI; qui sono rapporti lineari e Hz |
| Chroma | `fluid.chroma~` | matrice fatta a mano che somma i bin per classe di altezza, normalizzata | più grezza: nessun filtro per ottave |
| Altezza | `fluid.pitch~`: altezza e confidenza dallo stesso algoritmo | `torchaudio.functional.detect_pitch_frequency` (50–2000 Hz) | la **confidenza è finta**: deriva dal crest factor, non dall'algoritmo di pitch |
| Loudness | `fluid.loudness~` (pesatura K, picco vero) | log(1 + RMS dello spettro) | nessuna pesatura percettiva |
| Scaling robusto | `fluid.robustscale~` (mediana e intervallo interquartile) | mediana e MAD ×1,4826, valori limitati a ±8 | stesso principio |
| Pesi per gruppo | si fanno a mano (es. `fluid.bufscale~`) | MFCC 0,50; forma 0,22; texture 0,18; loudness 0,07; chroma 0,02; pitch 0,01 | chroma e pitch quasi spenti, e pesati ancora per la confidenza al quadrato |
| Riduzione | `fluid.pca~`, `fluid.umap~` | SVD di numpy (default) o `umap-learn` con `random_state=42` | con il seme fisso anche UMAP è riproducibile |
| Ricerca dei vicini | `fluid.kdtree~` | `scipy.cKDTree`, faiss, o distanza esatta con numpy | — |
| Segmentazione | `fluid.noveltyslice~`, `fluid.onsetslice~` | taglio dove la velocità dei descrittori è minima, fra 2 e 10 s | non c'è rilevazione di attacchi |

In pratica lo spazio timbrico di WÆnderer è dominato da MFCC e forma spettrale: misura il colore, quasi mai l'altezza.

## 6. Cosa serve al mio lavoro

1. **Lo stesso set di descrittori, già allineato a FluCoMa.** Con `python-flucoma` (installato il 17 ott) si possono calcolare i descrittori veri di FluCoMa sugli stessi file e confrontarli con quelli di WÆnderer. Utile anche per lo strumento ICST: posso dichiarare un set equivalente a quello usato da Thibault.
2. **Agganciare lo spazio timbrico alla sala.** Basta un invio OSC (per esempio `/waenderer/point x y z w`) nel punto in cui il pianificatore sceglie il frame. La posizione nella mappa timbrica diventerebbe una sorgente ADM-OSC nella tua pipeline: traiettoria nel timbro, traiettoria in sala. È il passo che né Mosaïque né WÆnderer fanno. Il precedente diretto è Einbond & Schwarz 2010, che proiettano lo spazio dei descrittori di un corpus nella sala con WFS e VBAP; più lontani Kim-Boyle 2008 e Normandeau 2009, che spazializzano bande spettrali.
3. **La regola come modello.** La funzione di costo di `_choose_next_unit` è un esempio pulito di regola locale con pesi interpretabili e una sola manopola di esplorazione. Si può citare come precedente per le regole sull'asse orizzontale, e anche come contrasto: i pesi li ha scelti l'autore e non li giustifica.
4. **Riproducibilità.** UMAP con il seme fisso e un caso deterministico rendono il sistema ripetibile. La nota su thibault2025 va corretta: il problema del non determinismo riguarda Mosaïque, non WÆnderer.
5. **Limiti da tenere presenti:** confidenza del pitch derivata dal crest, loudness senza pesatura, chroma senza ottave. Per un'analisi che deve reggere (film, tesi) meglio i descrittori di FluCoMa.

## 7. Per provarlo

Serve Python 3.12 in un ambiente separato (`requirements.txt` installa torch 2.7.1 e stable-audio-3 da GitHub). SAME-S scarica i pesi da solo al primo Encode; Stable Audio Open richiede un account Hugging Face e l'accettazione della licenza. **Installato e verificato il 23 nov 2026:** vedi `WAEnderer_LEGGIMI_lezione.md`.
