# Protocollo dello studio ICST

**Versione 1.0 · 30 novembre 2026 · Lorenzo Marra**
Ricerca: *L'analisi del timbro come strumento per comporre lo spazio immersivo* (ICST, ZHdK, 2 novembre 2026 – 29 gennaio 2027).

Ho scritto questo protocollo prima del primo schizzo. Fissa che cosa osservo e come lo annoto, e dice prima che cosa conterà come risposta. Le modifiche si aggiungono in fondo, con data e motivo, senza cancellare il testo.

## 1. Domanda

Che cosa cambia nel comporre lo spazio quando una regola propone i rapporti fra i suoni a partire dal loro timbro? Quando conviene seguirla, correggerla o rovesciarla?

- **D1.** Il rapporto fra distanza di timbro e distanza nello spazio, in accordo o in contraddizione, si sente e serve a comporre? Con quali materiali?
- **D2.** Che cosa mi fa sentire l'analisi che non avevo sentito, e dove sbaglia?
- **D3.** I rapporti reggono il passaggio a un'altra sala?

## 2. Che cosa resta fisso

- **Una regola.** La distanza di timbro diventa distanza nello spazio, con un segno: in accordo i suoni simili si avvicinano, in contraddizione si allontanano. Estensione e vicinanza all'ascoltatore restano fuori da questo studio.
- **Uno strumento.** *Timbro e spazio* (REAPER, Python, pannello JSFX), copiato il 30 novembre in `strumento_v1_2026-11-30/` con le impronte SHA-256. Il codice non cambia, salvo un errore che blocca uno schizzo; la correzione va nel blocco 10 e nel registro, come dato per D2.
- **Valori di partenza del pannello:** Regola ±0,8; Forza 0,6; Transizione 300 ms; Sensibilità 0,75; Tenuta 2000 ms; assi brillantezza (X), rumorosità (Y), densità (Z); Categorie sì; brillantezza riferita; Solo l'angolo no (valori della v1.2 del 1 dicembre; prima Tenuta 500 ms e Z attacco). Cambiarli mentre compongo è una scelta compositiva, e il registro automatico la annota.
- **Materiale:** sintesi modulare (il Serge dell'ICST e il mio sistema), stem mono e asciutti. Per ogni suono annoto i parametri principali del patch.
- **Ascolto di lavoro:** studio di composizione a 17 canali, dal centro.

## 3. Che cosa compongo

Tre schizzi di 1–2 minuti, poi uno studio di 6–8 minuti costruito su di essi. Un progetto REAPER per schizzo.

- **(a)** timbro fermo, spazio che cambia: isola lo spazio;
- **(b)** timbro e spazio che cambiano insieme, in accordo o in contraddizione;
- **(c)** timbro che cambia, spazio fermo: isola il timbro.

## 4. Registro delle decisioni

L'unità è un lancio di *Applica* su una selezione. Lo script annota da solo l'ora (`quando`), i controlli, l'accordo prima e dopo e lo scarto, in `timbro_spazio_analisi/registro/registro.csv`. Io aggiungo una riga in `studio_dati/registro/registro_decisioni.csv`, con la stessa chiave `quando`:

- **decisione:** *tenuto* (la proposta resta com'è); *corretto* (ritocco a mano, oppure cambio Forza o Sensibilità e rilancio); *rovesciato* (cambio il segno della regola); *scartato* (torno alla base con *Ripristina*);
- **motivo**, da questa lista:
  - M1 non si sente: la proposta non produce un effetto udibile;
  - M2 si sente troppo;
  - M3 l'analisi sbaglia: la misura dice una cosa, l'orecchio un'altra;
  - M4 scelta formale: in questo punto voglio altro, per la forma;
  - M5 limite della sala o della diffusione;
  - M6 altro, da descrivere;
- **nota:** una riga libera. Per *tenuto* il motivo è facoltativo; la nota dice che cosa si sente.

## 5. Diario

Dopo ogni sessione, dieci minuti, sempre le stesse tre domande:

1. Che cosa ho sentito che non mi aspettavo?
2. Dove l'analisi mi ha mostrato qualcosa che non sentivo, e dove ha sbagliato?
3. Che cosa cambio la prossima volta?

Un file al giorno in `studio_dati/diario/`.

## 6. Controllo

Due passaggi, uno in accordo e uno in contraddizione, ciascuno in tre versioni costruite sulla stessa base:

- **mano:** la base, scritta senza guardare l'analisi (pannello chiuso, nessun *Mostra*);
- **regola:** la base dopo *Applica* con i valori di partenza e il segno del passaggio, senza ritocchi;
- **caso:** la base con uno scarto casuale di pari ampiezza (stesso scarto medio per sorgente, stessi istanti di cambio, direzione a caso, seme annotato).

Le versioni si rendono allo stesso volume, con nomi in codice; la chiave resta in un file a parte fino all'ascolto. Lo script della versione *caso* va scritto entro il 20 dicembre e non tocca lo strumento.

## 7. Ascolto con i colleghi (gennaio)

- Quattro-sei colleghi dell'ICST che non hanno lavorato al brano, uno o due per volta, al centro dello studio, circa trenta minuti ciascuno.
- Otto estratti di 10–60 s: le sei versioni del controllo e due passaggi dello studio, in ordine casuale. Chi ascolta non sa quale versione sente.
- Per ogni estratto, tre domande con risposta scritta, prima di qualsiasi discussione:
  1. Quanti suoni distinti senti?
  2. Mentre il suono cambia, le posizioni cambiano con lui, contro di lui o senza rapporto? (con / contro / senza rapporto / non so)
  3. In una o due frasi, che cosa succede nello spazio?
- Segue una discussione libera, registrata con il consenso. Le risposte hanno codici anonimi (P1…P6).

Il formato riprende Sharma, Zotter e Frank (2014).

## 8. Che cosa mi aspetto e che cosa mi smentirebbe

L'analisi è descrittiva: conteggi ed esempi, nessun test statistico, campione piccolo e dichiarato come tale.

- **D1.** Mi aspetto che le versioni *regola* ricevano più risposte "con" o "contro" delle versioni *caso*. Se le due ricevono risposte simili, su questo materiale e a queste distanze la regola non produce rapporti udibili.
- **D2.** Mi aspetto più correzioni e rovesciamenti nei passaggi in contraddizione che in quelli in accordo, soprattutto per M2 e M4 (attesa A4 del paper). Una prevalenza di M1 mi smentirebbe: la regola sarebbe troppo debole per servire.
- **D2.** Le voci M3 dicono dove l'analisi sbaglia e con quali materiali. Qui non ho un'attesa: il risultato è un elenco.
- **D3.** In ogni altra sala ascolto prima lo studio così com'è; poi posso ritoccare solo i controlli globali (Sensibilità, Forza) e la decodifica della sala, e annoto ogni ritocco. Mi aspetto che i rapporti restino riconoscibili con soli ritocchi globali. Se devo riscrivere dei passaggi, la sala diventa coautrice del brano.

## 9. Dove stanno i dati

`ICST Zurich/studio_dati/`:
- `registro/`: a fine sessione, copia del registro automatico di ogni progetto, più `registro_decisioni.csv`;
- `diario/`: un file al giorno;
- `render/`: versioni in codice e `chiave.csv`;
- `ascolto/`: schede, consensi, note.

Copia di sicurezza a fine settimana.

## 10. Modifiche

| Data | Che cosa cambia | Perché |
|---|---|---|
| 30 nov 2026 | Primo schizzo: materiale da *Otto archi*, synth in Max (8 oscillatori, una uscita per voce, `Max/otto_archi/`), invece della sintesi modulare. | Lorenzo vuole comporre oggi; il synth registra i suoi parametri in un file accanto all'audio, quindi la ragione del blocco 2 (parametri noti) resta valida. |
| 30 nov 2026 (2) | Il primo schizzo usa *Otto grani* (granulare su campioni con altezza, `Max/otto_grani/`) al posto di *Otto archi*. | Lorenzo vuole materiale da campioni. I parametri della sintesi restano registrati (con nota e guadagno di ogni campione), ma il timbro dei file non è un parametro noto: la verifica dell'analisi con valori noti (D2) vale per Morph, Spread e Brillantezza, non per il timbro proprio dei campioni. |
| 30 nov 2026 (3) | Il primo schizzo usa *Otto nastri* (grani lunghi in fase, varispeed, passaggio fra gli spettri di due campioni con `fluid.audiotransport~`, `Max/otto_nastri/`) al posto di *Otto grani*. | Lorenzo vuole un suono più fermo, "a nastro", e un passaggio fra due timbri. Il valore del passaggio (interpolazione per voce) è un parametro noto e registrato: dà alla regola una differenza di timbro composta e misurabile fra le voci. |
| 30 nov 2026 (4) | Accanto a *Otto nastri* c'è *Otto armonici* (sintesi additiva dagli armonici dei due campioni, `Max/otto_armonici/`); lo schizzo può usare l'uno o l'altro, e il registro dei parametri dice quale. | Con i grani il violoncello conservava saltelli di ~2,3 dB. Gli armonici sono misurati e registrati: per D2 il timbro diventa un parametro noto. |
| 1 dic 2026 | *Timbro e spazio* v1.1: l'altezza (f0, in ottave fra 50 e 1500 Hz) diventa la quinta qualità, sceglibile come asse X, Y o Z; un cambio di nota di almeno un semitono apre uno stato nuovo anche senza attacco. Le quattro qualità del timbro non cambiano. File in `pipeline/` e `reaper/`; la copia `strumento_v1_2026-11-30/` resta com'era. | Gli strumenti in Max mandano 8 voci ad altezze diverse, e la v1 non vedeva i cambi di nota senza attacco (Slop, glissandi a gradini): per gli schizzi con *Otto archi* gli stati mancavano. È un dato per D2: con la brillantezza riferita, la nota e il colore sono due assi separati che il compositore sceglie. |
| 1 dic 2026 (2) | *Timbro e spazio* v1.2: le qualità sono brillantezza, rumorosità, attacco (ora baricentro temporale) e densità di eventi (attacchi al secondo su 3 s); altezza e dinamica (loudness pesata K) restano assi a disposizione; la forma fine esce. Categorie a tre livelli per qualità, accese di default. Pannello: spazio in 3D, gruppi tolti, cursori di REAPER nascosti. Tenuta di default 2000 ms. Copia della v1.1 in `strumento_v1.1_2026-12-01/`. **Ultima modifica dello strumento prima degli schizzi di dicembre.** | Le qualità della v1.1 descrivevano la nota, non la forma. Il criterio è McAdams (1989): una dimensione porta forma se si divide in poche categorie riconoscibili. Le quattro sono quasi indipendenti e corrispondono ai comandi del materiale (filtro, rumore, inviluppo, clock): si possono scrivere sapendo che cosa farà la regola. Le categorie fanno tornare la stessa disposizione quando torna un materiale; la tenuta più lunga porta i movimenti alla scala della frase. Dato per D2. |
| 2 dic 2026 | Prova preliminare agli schizzi: aggregazione / separazione, una qualità alla volta, 16 versioni (regola ±0,8 e caso ±), in `studio_dati/prova_aggregazione_2026-12-02/`. Scritta la versione *caso* del blocco 6 (`pipeline/caso.py`, `reaper/timbro_spazio_caso.lua`): lo strumento non cambia. | Prima degli schizzi serve sapere quali qualità producono gruppi udibili. La simulazione dice che alto e basso devono stare nelle categorie estreme e che la Tenuta ritarda i gruppi fino a 2 s: dati per D2. |
| 2 dic 2026 (2) | La prova preliminare diventa **P1**: brillantezza e rumorosità, posizioni scritte a mano in tre disposizioni (C0 stesso punto, A accordo, X contraddizione) su otto altoparlanti in cerchio, 48 prove in due blocchi, criteri di decisione preregistrati. Materiale e protocollo Word in `studio_dati/prova_P1_2026-12-02/`; sostituisce `prova_aggregazione_2026-12-02/`. Lo strumento non cambia. | Con regola e caso le disposizioni cambiano nel tempo e dipendono dai controlli: un esito negativo non direbbe se manca il rapporto o la taratura. Le disposizioni fisse agli estremi isolano il rapporto; X, permutazione di A, controlla l'effetto delle direzioni. |
| 2 dic 2026 (3) | Prova P1 **versione 1.1**: i quattro suoni attaccano insieme; domanda principale a scelta (massa / simili insieme / vicini insieme / una coppia / quattro voci); criteri C1 gruppi, C1b apertura, C2 rapporto, C3 stabilità come accordo fra i blocchi. Posizioni, ordine e chiave uguali alla 1.0. Cartella `studio_dati/prova_P1b_sincroni_2026-12-02/`. | Nelle tre prove di pratica con attacchi indipendenti le coppie restavano unite e la separazione non seguiva lo spazio: il punto di partenza era già "molti" e la scala delle coppie era al tetto. Con gli attacchi sincroni si parte da "uno" e si chiede se lo spazio apre il suono e lungo quale linea. Modifica decisa prima di ogni prova T. |
| 3 dic 2026 | *Timbro e spazio 2 · carrier*, plugin **nuovo accanto** alla v1.2 (`reaper/timbro_spazio2*`, `pipeline/timbro_spazio2.py`, cartella di lavoro `timbro_spazio2_analisi/`): i descrittori si collegano con dei cavi a due regole, Distanza e Segui, ciascuna con i suoi pesi; una traccia fa da carrier (automatizzabile) e le altre la seguono con un guinzaglio ritardato (legame e ritardo dati dalla somiglianza); la mappa del timbro mostra soltanto. Analisi identica alla v1.2. **La v1.2 resta lo strumento degli schizzi di dicembre e di P1**; la v2 non entra nello studio senza una nuova riga qui. | Richiesta di Lorenzo (frame 8 su Miro): scegliere quali descrittori agiscono su quale regola e dare al gruppo una guida, una traccia che le altre seguono o non seguono secondo il timbro. Il guinzaglio ritardato rende udibile la somiglianza come distanza *e* come tempo (canone nello spazio, §108–109). Tenerla separata protegge i dati già raccolti. |
| 3 dic 2026 (2) | *Timbro e spazio 2*, **versione semplice** al posto di quella a moduli (archiviata in `reaper/archivio/v2_moduli_2026-12-03/`): quattro descrittori (sovrapposizione spettrale, dinamica in LUFS, centroide o f0, rumorosità) con spine e pesi, una sola regola (Distanza), carrier acceso o spento con ritardo massimo; Tenuta e Transizione come la v1.2; pulsante CALCOLA nel pannello tramite lo script `timbro_spazio2_ascolta.lua`. **La v1.2 resta lo strumento degli schizzi di dicembre e di P1.** | La versione a moduli era poco intuitiva: meglio partire da poche qualità e una regola, e aggiungere il resto solo se serve. |
| 7 dic 2026 | *Timbro e spazio 2* **v2.2**: il controllo Regola si può automatizzare; lo script legge l'inviluppo nel tempo (`regola.csv`) e la regola vale punto per punto, con e senza carrier. Con la regola costante il risultato è identico alla v2.1. Copia della v2.1 in `archivio/v2.1_prima_regola_curva_2026-12-07/`. La v1.2 non cambia. | Lorenzo voleva passare da accordo a contraddizione dentro una stessa porzione: lo script leggeva soltanto il valore sotto il cursore e l'automazione non contava. Senza questa lettura la forma della regola nel tempo (§4.9) non si può comporre. |
| 8 dic 2026 | *Legame variabile* **v2.1** (`legame_v2_regola.lua`, stesso pannello): finestra Uno/Molti sulla somiglianza al posto della sensibilità attorno alla media della selezione; legame causale con tempo di unione e tempo di separazione al posto della lisciatura centrata di 1 s; posti delle due sorgenti con distanza e altezza, presi dall'encoder al primo calcolo (prima il raggio era sempre 1 sul piano orizzontale); avviso sui segnali identici. `differenza_spettro.py` ha l'opzione `--liscio` (predefinita 1 s, quindi la v1 e il pannello del 18 nov non cambiano). Copia della v2 in `archivio/legame_v2_prima_v2.1_2026-12-08/`. | Prova in REAPER dell'8 dicembre (video): i suoni più diversi non si separavano del tutto (minimo della misura 0,28), la sensibilità dipendeva dalla selezione, lo spazio si muoveva circa 0,5 s prima del timbro, e la regola portava sempre i suoni al bordo invece di rispettare le posizioni di partenza. Base della futura accumulazione/rarefazione timbrica. |
| 8 dic 2026 (2) | *Legame variabile* **v2.1b** (`legame_v2_regola.lua`): una sorgente al centro dell'encoder (distanza < 0,05) non viene più presa come posto; se entrambi i posti sono a distanza 0 lo script chiede se portarli a 1; la console dice su quale traccia sono scritte le curve X/Y/Z dell'encoder e quanti punti. | Prima prova v2.1 in REAPER: le sorgenti dell'encoder erano al centro (corsie cancellate), lo script ha salvato distanza 0 per entrambe, i due suoni restavano nello stesso punto e le curve dell'encoder erano piatte; si muovevano solo le curve nascoste del pannello. |
| 8 dic 2026 (3) | *Timbro e spazio 3* (`timbro_spazio3_pannello.jsfx`, `timbro_spazio3.lua`, `pipeline/timbro_spazio3.py`), strumento nuovo accanto alla v1.2 congelata e alla v2: modulo del singolo suono (descrittori continui → Sx/Dx, Dietro/Davanti, Elevazione attorno all'automazione, neutro fisso, mappa comune, escursione per suono, Forza) e modulo del gruppo (regola 1 come il legame variabile v2.1 estesa a 8 suoni, Sensibilità = centro della finestra Molti/Uno, tempi di unione e separazione, carrier). Tenuta e Transizione tolte (niente stati). Non ancora usato negli schizzi. | Schizzo e risposte di Lorenzo dell'8 dicembre: separare la mappa del singolo suono dalla forma del gruppo; accumulazione/rarefazione dalla v2.1. |
| 8 dic 2026 (4) | *Timbro e spazio 3*: avviso quando il gruppo è acceso, il modulo 1 spento e i suoni sono tutti nello stesso punto dell'automazione (Sì = accende il modulo 1). Non cambia i risultati. | Prima prova in REAPER di Lorenzo: curve piatte con il solo gruppo e i suoni al centro. |
| 8 dic 2026 (5) | *Timbro e spazio 3* **v3b**: con il modulo 1 spento il gruppo parte dalle curve presenti sull'encoder (per esempio il risultato del timbro), non dall'automazione di base; partenza salvata e riusata finché le curve non cambiano, così il gruppo non si somma. La base del modulo 1 resta. Nel registro: versione 2026-12-08-v3b, mod1 = 0. | Richiesta di Lorenzo: usare il solo gruppo sopra le curve già scritte. |
| 8 dic 2026 (6) | *Timbro e spazio 3*, pannello: tasti **Preview** (sinistra, non scrive) e **WRITE** (destra, scrive) al posto di Mostra/Applica + CALCOLA; da Actions = WRITE. Non cambia i calcoli. | Richiesta di Lorenzo: comandi più intuitivi. |
| 8 dic 2026 (7) | *Timbro e spazio 3* **v3c**, modulo 1: elevazione mai sotto l'ascoltatore (Z ≥ 0), calibrazione dell'Elevazione 0 di default; descrittore acceso/spento con un clic; brillantezza sempre riferita a f0 e f0 come descrittore separato (tolta la scelta riferita/assoluta); «neutro» → calibrazione, croce della mappa → Asse Centrale. Il cursore per suono «escursione» si chiama ora «forza». | Richieste di Lorenzo; l'encoder ICST non va sotto l'ascoltatore. |
| 8 dic 2026 (8) | *Timbro e spazio 3* **v3d**: descrittore 7 **inviluppo** (livello pesato K su 5 ms, 200 al secondo; inseguitore con attacco istantaneo e **Rilascio** 5–1000 ms, 150 di default, nel pannello; nessuna lisciatura né valori tenuti, nei silenzi continua a scendere). Con l'inviluppo su un asse il passo della griglia scende da 0,05 a 0,01 s (fino a 40 s di selezione). Registro: colonna rilascio_ms. Memoria condivisa ridisposta (corretta la sovrapposizione fra coppie e carrier oltre ~1900 punti). | Lorenzo, suoni percussivi alternati: attacco avanti, coda dietro; i descrittori per evento non muovono nulla dentro il colpo. |
| 8 dic 2026 (9) | *Timbro e spazio 3* **v3e**: modulo 3 **ritmo**, a sé e indipendente dalla sovrapposizione spettrale, dopo il gruppo. Somiglianza di ritmo = correlazione degli inviluppi a 200 al secondo sulla Finestra (0,5 s di default, solo passato), riportata a 0…1 (insieme 1, indipendenti 0,5, alternati verso 0). Regola (automatizzabile), Forza, Sensibilità 0,5, Unione e Separazione 0,3 s; niente carrier. Pannello 890 px con la fascia Ritmo; colonna ritmo in tabella; registro con 7 colonne nuove. Modulo spento di default: i calcoli di prima non cambiano. | Lorenzo: «il ritmo un modulo a parte, indipendente dalla sovrapposizione spettrale». Non è una regola nuova: è la regola 1 con un'altra misura della somiglianza (la sincronia del 16 nov). |
| 20 dic 2026 | *Timbro e spazio 3* **v3g**, opzioni sperimentali spente di default (con tutte spente la v3f è identica, 63/63): calibrazione automatica (mediana e percentili 5–95 della selezione, comune o per suono), mappa polare (rotazione, distanza, angolo di quota), lisciatura del singolo suono, sensibilità relativa (Molti/Uno come percentili). Si accendono con `timbro_spazio3_esperimenti.lua`, senza cursori nel pannello. Corretto il calcolo ripetuto quando l'ascoltatore è acceso più volte. | Prova di Claude in REAPER sulle tracce di *descriptors tests* (`ICST_Zurich.md` §152): il plugin si muoveva poco perché il gruppo può solo contrarre, la somiglianza fra i tre suoni armonici varia poco e la calibrazione fissa dà spostamenti costanti (tutti indietro e verso lo zenit). NON deciso se le opzioni restano. Sera: diventano cursori del pannello (40–46, spenti di default); le opzioni accese vanno nella colonna *versione* del registro (simulatore 70/70). |
