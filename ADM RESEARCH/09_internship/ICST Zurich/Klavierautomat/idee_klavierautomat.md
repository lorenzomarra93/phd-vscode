# Klavierautomat: idee

Cartella creata il 5 dicembre 2026 per il progetto collaterale sul Klavierautomat dell'ICST. È il robot pianista di Winfried Ritsch (versione *Rhea*): 88 solenoidi su un telaio che si monta su qualsiasi pianoforte, comandati via MIDI o OSC. Philippe Kocher ha detto sì il 22 ottobre e aiuta a montarlo.

Stato al 5 dicembre: niente registrato. La finestra 24 novembre – 11 dicembre è persa e il 4 dicembre il progetto è stato rimandato a gennaio 2027. Le strade possibili sono due: una sessione corta il 25–29 gennaio, oppure la residenza ICST 2027 "Klavierautomat (Algorithmic Composition)".

Fonti in questo repository:
- `09_internship/ICST_Zurich.md` §34 (strumento, concetto, distanza vera e simulata), §40 (sì di Kocher), §41 (EP, paper, tre domande), §43 (sedi);
- note di lettura `06_bibliography/literature_notes/kocher2018.md`, `ritsch2011.md`, `giannoutakis2026.md`;
- nel file master della tesi: cap. 6, Note di lavoro del 4 dicembre, e decisione aperta 8.

---

## 1. L'idea di partenza (7–23 ottobre)

**Lo spazio come parametro creativo per uno strumento polifonico.** L'organo è già spaziale: i corpi d'organo stanno in punti diversi della chiesa e la cassa espressiva avvicina e allontana. Il pianoforte invece è una sorgente sola. L'idea era di **dare al pianoforte i corpi dell'organo**:
- registri come corpi in posizioni diverse: passate separate per gravi, medi e acuti, più una passata "tutto insieme" come riferimento, con la risonanza per simpatia;
- distanza dei microfoni come cassa espressiva: near, mid e far. "La distanza è il filtro": il crescendo si fa avvicinando il pianoforte invece di aprire un filtro;
- la distanza sopravvive al missaggio stereo, la posizione no.

**Perché proprio questa macchina.**
- È deterministica: passate per registro e passata d'insieme hanno tempi identici, cosa impossibile con un pianista.
- La velocità è poco affidabile (Kocher 2018), quindi la distanza può fare da dinamica.
- Suona tutti gli 88 tasti insieme e ripete lo stesso tasto fino a circa 50 ms (Ritsch 2011). Conviene progettare sopra gli 80 ms.

**Il concetto di partenza (7 ottobre).** Un pianoforte normale che a un certo punto si sente gigantesco, vicinissimo, lontano o "storto", con i gravi in alto e gli acuti dietro.

**Le tre domande (23 ottobre, non decise).**
- D1, uno o molti: quando un pianoforte smette di sembrare uno solo?
- D2: distanza registrata contro distanza simulata, con tre versioni: A = microfono far; B = near allontanato dal renderer; C = near convoluto con la risposta all'impulso far.
- D3: note e spazio dalla stessa regola.

**Le due uscite pensate.**
- Un paper per Organised Sound 32/3 *Art and Craft* (scadenza 15 gennaio 2027, ormai fuori portata) o per SMC/ICMC 2027. Tesi: "quando suona la macchina, la maestria passa dalle dita al microfono".
- Un EP di 3–4 brani minimali alla Maxime Denuc: avvicinamento, fasi, risonanza, uno.

## 2. Che cosa è cambiato da allora

1. **La prova P1 dell'ICST** (2–5 dicembre, intermedia, 20 prove su 48). Quattro suoni con attacco sincrono si dividono allo stesso modo comunque li si disponga: altezza e timbro decidono i gruppi, e lo spazio si sente solo come rapporto. Applicato al pianoforte: separare i registri nello spazio, con accordi che attaccano insieme, probabilmente **non** fa sentire "molti pianoforti". La D1 com'era formulata è più debole di quanto sembrasse a ottobre. Il pianoforte diventa molti nel tempo: sfasamenti, ritmi indipendenti, successioni, cioè il brano "fasi" più che il brano "uno".
2. **La tesi ha preso forma**, con il cap. 4 (regole dalla partitura), il cap. 5 (ICST) e il cap. 6 (Greenwich). Il Klavierautomat può servire la tesi solo se risponde a una domanda di uno di questi capitoli.
3. **La demo dell'I3DA è stata ritirata** il 12 ottobre perché mancava la registrazione del quartetto. Il problema era avere voci separate, acustiche e senza rientri, da spazializzare con le regole. La macchina lo risolve: una passata per voce, tempi identici, suono acustico vero.

## 3. L'idea di ottobre va bene?

Sì, nel nucleo: uno strumento polifonico acustico, spazializzato per voci o registri, con la distanza come parametro. Ha però due problemi:
- **Troppe domande per un progetto collaterale.** D1, D2, D3, l'EP e le idee con FluCoMa sono cinque progetti diversi.
- **D1 va riformulata** dopo la P1: lo spazio da solo non divide un accordo; lo divide il tempo.

## 4. Proposte più legate al dottorato

**A (consigliata). La partitura come sorgente dello spazio, su uno strumento acustico vero (cap. 4).**
- Il file MIDI che fa suonare la macchina *è* la partitura. Le stesse regole del paper I3DA (armonia, dinamica, registro → metadati spaziali) leggono quel file e scrivono lo spazio; la macchina suona le voci in passate separate e identiche.
- Lo spazio nasce davvero nella scrittura, prima della ripresa e del missaggio, su un suono acustico. È proprio il paradosso della tesi: nella musica per film lo spazio lo decide il mix.
- Recupera la demo mancata dell'I3DA, con un pianoforte al posto del quartetto, e dà al cap. 4 un secondo caso con suono vero, oltre al MIDI e ai campioni.
- Domanda possibile: *to what extent do score-derived spatial rules still hold when the voices are real acoustic recordings rather than synthetic sources?* Cioè: le regole che funzionavano sui suoni sintetici reggono quando le voci hanno attacchi, risonanze e radiazione di un pianoforte vero?
- Le note e lo spazio vengono dalla stessa partitura: è la D3 di ottobre, ma dentro il cap. 4.

**B. Il pianoforte da film, con la distanza scritta (cap. 3 e cap. 6).** Si può fondere con A come materiale.
- Il pianoforte è lo strumento simbolo della musica per film di oggi, il pianoforte "vicino" e intimo di Jóhannsson, Richter e Frahm. I 12 accordi del test I3DA vengono già da lì.
- In quel repertorio la vicinanza è una scelta di ripresa e di missaggio, non di scrittura.
- Con near, mid e far nella stessa sessione, la distanza diventa una riga della partitura: per esempio un tema che si avvicina mentre l'armonia si chiude.
- La sessione produce anche il materiale della D2 (A/B/C con le risposte all'impulso), cioè lo studio-ponte già proposto per il §6.2.

**C. La regola ICST in successione (cap. 5).** La P1 dice di passare ai suoni in successione (il percorso e la scia). Una linea di pianoforte divisa per registro e per colore, a tempi sopra e sotto la soglia di separazione dei flussi, è il caso ideale. Il rischio: si sovrappone al paper ICST, che deve avere domande e dati suoi (§43). Conviene solo se lo studio ICST ha bisogno di una fonte acustica.

**Il mio consiglio:**
- A come domanda;
- B come repertorio e come seconda raccolta nella stessa sessione;
- C solo se serve all'ICST;
- l'EP resta un'uscita artistica possibile, separata dalla tesi e da chiedere prima a Germán e a Kocher;
- le idee con FluCoMa restano parcheggiate.

Una sessione sola, ben preparata, dà materiale ai cap. 4 e 6 senza aprire un fronte nuovo.

## 5. Che cosa serve per registrare (quando si riapre, a gennaio)

- **File MIDI**, uno per voce o registro, più la passata d'insieme, ciascuno con una nota di sincronizzazione all'inizio. OSC solo per il tempo reale.
- **Ripresa** near, mid e far sulla stessa esecuzione; **risposte all'impulso** della sala in mid e far, con lo sweep da un altoparlante al posto del pianoforte.
- **Filmare** le sessioni: la macchina è visiva, e le sessioni non si rifanno.
- **Da chiedere a Kocher:**
  - il player legge il CC64 del pedale?
  - si possono abbassare i tasti senza suono (firmware)?
  - qual è la taratura della dinamica?
  - quale studio con pianoforte (da prenotare tramite Germán)?
- **Da chiedere a Germán e a Kocher** prima di qualsiasi uscita commerciale: uso dello strumento e dello studio, eventuale coautorato, credito "recorded at ICST".

---

## 6. Idee di Lorenzo

*(Spazio per gli appunti, con la data.)*

