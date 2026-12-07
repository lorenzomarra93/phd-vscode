# GR-Motion 1.1: analisi per l'étude ICST (7 dicembre 2026)

Strumento: `~/Desktop/gr-motion/GR-Motion 1.1.amxd` (Max for Live, Andreas Tegnander, v1.0 del 3 dic 2026; il manuale in cartella è della 1.0). Uso di Lorenzo: un granulatore che genera quattro tracce in simultanea, da spazializzare.

Fonti dell'analisi: il manuale (35 pp.) e il dispositivo aperto. Il file `.amxd` è un contenitore `mx@c` con 55 file: la patch principale (2459 oggetti), 52 script JS (interfaccia, banchi, pad, Multi-CH, sonno) e due motori `gen~`: `granpool_d1f` (il granulatore, ~2800 righe di codice gen) e `gv_follow` (misura dei livelli per il display). Lo script `estrai_amxd.py` in questa cartella ripete l'estrazione su una versione nuova.

**Lettura della richiesta:** "quattro tracce" = Streams 4 e pagina Multi-CH accesa, con gli stream 1–4 mandati a quattro tracce audio. Se invece usi quattro istanze, vale quasi tutto, salvo il §4 (le istanze non condividono nulla).

---

## 1. Che cosa fa

Un campione, nove *stream* che lo leggono insieme. Ogni stream ha un *loop* (una finestra del campione) disposto attorno a una testina comune (*playhead*), un punto di lettura che scorre nel loop e una nuvola di grani. Un sistema di movimento (Motion) fa salire e scendere ogni stream da solo. Tre velocità: la testina nel campione (Speed), il punto di lettura nel loop (Scan ±), la frequenza dei grani (Own speed / Grain Hz).

## 2. Come è fatto dentro

- **Un solo motore per tutti gli stream.** Un unico `gen~` calcola i nove stream e ha 18 uscite audio (9 coppie L/R) più una per la posizione della testina. Gli stream non sono nove copie indipendenti: condividono variabili, orologi e un *pool* di 60 voci di grano.
- **Pool di 60 voci condiviso.** Quando le voci in uso superano circa 40 i grani nuovi si accorciano; da 50 prendono una lunghezza minima; a 60 il grano nuovo si scarta. Uno stream denso ruba voci agli altri.
- **Posizione dei loop.** Il centro del loop dello stream *i* è `testina + Distance × ((i−1) − (n−1)/2)`, con *n* stream attivi. Con 4 stream: −1,5, −0,5, +0,5, +1,5 × Distance. L'indice dello stream corrisponde quindi all'ordine nel tempo del campione: lo stream 1 legge più indietro, il 4 più avanti.
- **Periodi del movimento.** Ogni stream ha un ciclo di durata prima, distribuito sugli stream attivi. Con 4 stream, Rate 1: Size *short* 1; 3,5; 6,5; 11,5 s; *medium* 5, 13, 19, 31 s; *long* 16,5; 28,5; 43,5; 61,5 s (pulse: tutto diviso per 8). Anche qui l'ordine segue l'indice: lo stream 1 respira più in fretta, il 4 più piano.
- **Panoramica.** Spread distribuisce gli stream attivi da sinistra a destra in ordine di indice (−1, −⅓, +⅓, +1 con 4 stream); Width sposta ogni grano a caso attorno al suo posto. La legge è a potenza costante, ma si applica come *bilanciamento* su una sorgente stereo: il canale sinistro del grano legge il canale 1 del campione, il destro il canale 2. Con un campione mono entrambi leggono lo stesso canale.
- **Age** (usura da nastro): un solo trasporto per tutto il dispositivo. Wow, flutter e deriva sono gli stessi per tutti gli stream, e i *dropout* colpiscono tutte le 18 uscite nello stesso istante.
- **Casualità senza seme.** 13 chiamate a `noise()` nel motore, nessun seme (il seme esiste solo per la distribuzione *random* dei loop). Lo stesso preset non dà mai due volte lo stesso audio.

## 3. Il percorso fino alle quattro tracce

```
gen~ granpool_d1f ── stream i (L,R) ── fader Multi-CH i ─┬─ somma → Out → fade di nota → uscite 1/2
                                                          └─ × fade di nota → uscite 2i+1 / 2i+2 → traccia audio
```

Che cosa c'è dentro ogni coppia Multi-CH: grani, Spread/Width, Tone dello stream e generale, guadagno del Motion (con Couple e Rest), Age, fader dello stream, fade in/out della nota. Che cosa **non** c'è: il fader Out. Con Drone spento e nessuna nota il motore va a dormire e tutte le uscite tacciono. Spenta la pagina, il percorso multicanale non si calcola (`mute~`).

Lo stream 1 esce su 3/4, il 2 su 5/6, il 3 su 7/8, il 4 su 9/10. Ogni traccia riceve una coppia stereo.

## 4. Che cosa significa per le quattro tracce

**4.1 Stereo o mono.** Ogni traccia è stereo, mentre le regole e il protocollo vogliono stem mono, sorgenti puntiformi (§4.2 del paper). Per avere L = R esatti:
- campione **mono** (con uno stereo, una panoramica tutta a un lato fa sparire un canale del campione);
- **Spread 0** e **Width 0**: ogni stream esce al centro, a guadagno 1 su entrambi i lati;
- **Age 0**: altrimenti i dropout sono diversi fra i due lati (il loro grado di "stereo" è fissato nella taratura di Age e non sta sul pannello).

Poi si tiene un canale solo o si somma a mono senza differenze. Se invece vuoi la larghezza, è una scelta da scrivere nel registro: la coppia di uno stream con Width > 0 è una nuvola decorrelata, non un punto.

**4.2 Streams = 4, non 9.** Con 9 stream attivi e quattro registrati, gli altri cinque suonano solo nella somma stereo, ma consumano voci del pool e cambiano la geometria (Distance, Spread e periodi del Motion si distribuiscono sugli stream *attivi*). Il controllo Streams va messo a 4.

**4.3 Voci.** Con quattro stream densi (Density alta, grani lunghi) il pool si riempie e i grani si accorciano da soli: un cambio di timbro che non viene dal preset. Il display mostra il numero di voci; sotto 40 non succede nulla.

**4.4 Registrazione.** Live: tracce audio con Monitor In, ingresso dalla coppia giusta di GR-Motion. Le tracce sono stereo per forza; la riduzione a mono si fa dopo. Se registri a sample rate diverso dal campione, il dispositivo corregge altezza e durate (parametro *srr*).

## 5. I quattro stream nascono già in rapporto

Per la ricerca questo è il punto principale. Le quattro tracce non sono quattro suoni indipendenti: lo strumento costruisce i loro rapporti, e li costruisce proprio sui due assi della misura (affinità = colore in comune × sincronia).

**Colore in comune.** Stessa sorgente, stessa testina. Con Distance ± tutto a sinistra i quattro stream leggono lo stesso punto e differiscono solo per i grani: colore quasi identico. Aprendo Distance leggono parti più lontane del campione, e il colore si separa quanto il campione cambia nel tempo. **Distance ± è quasi una manopola della somiglianza timbrica fra le quattro tracce**, a patto che il campione sia vario. Altre fonti di differenza: Pitch e Tone per stream, Shape del grano, Own speed (grani rari contro grani fitti).

**Sincronia.** Motion, Couple e Rest decidono quando gli stream salgono insieme. *Couple* è letteralmente una regola di interazione: a destra garantisce che almeno N stream suonino, a sinistra che al massimo N siano forti; *object* fa rispondere uno stream, *texture* tutti un poco. *Wave* fa passare il suono 1 → 2 → 3 → 4 in ordine. Age aggiunge una sincronia artificiale: un dropout cade su tutte le tracce nello stesso campione.

**Ordine interno.** Indice dello stream, posizione nel campione e periodo del Motion vanno nello stesso ordine (§2). Se disponi le quattro tracce nello spazio in ordine di indice, lo spazio ripete un ordine che lo strumento ha già messo nel suono; se le disponi in disordine, lo contraddice. È una scelta da fare consapevolmente, perché tocca proprio la regola somiglianza → distanza.

**Conseguenze per lo studio.**
1. Il rapporto fra le quattro tracce dipende da GR-Motion prima ancora che dalla regola. Il controllo regola/mano/caso resta valido solo se tutte e tre le versioni partono dagli **stessi** quattro file registrati.
2. Distance ± e Couple, automatizzati in Live, sono una partitura dei rapporti: le loro corsie si possono confrontare con ciò che misura `somiglianza.py`. Se la misura del colore in comune non segue Distance ±, l'errore va nel registro come dato per D2.
3. Per le misure di sincronia: Age a 0, oppure annotato.

## 6. Per il protocollo e il registro

- Lo strumento ha cambiato materiale rispetto alla decisione del 30 novembre (sintesi modulare). Se il campione granulato viene dal Serge o dal sistema modulare, la decisione regge: GR-Motion è un trattamento sul mono, come previsto il 16 novembre (granulazione ammessa, niente riverbero né allargamento negli stem). Va scritto come decisione nel registro.
- Da conservare per ogni schizzo: il file `.amxd` con impronta SHA-256 (come per lo strumento v1), il campione, il preset (Banks → Export, perché i banchi utente stanno in un file fuori dal set: "GR-Motion user banks.json"), il set di Live con le corsie. Il dato è il file registrato, non il preset: lo stesso preset non si ripete.
- CPU: un'istanza è pesante. Con quattro istanze conviene registrare e congelare.

## 7. Da chiarire con Lorenzo

1. Quattro stream di un'istanza o quattro istanze?
2. Che campione: registrazione modulare, altro, mono o stereo?
3. Le tracce vanno nella pipeline (stem mono → descrittori → regola) o restano stereo come oggetti larghi?

---
Impronta del file analizzato (SHA-256): `f5c22cae87f1185ecb24a6cad3d0efc3cebf0f17e8e0316cc6faaa7e4b8fd24b  GR-Motion 1.1.amxd`
