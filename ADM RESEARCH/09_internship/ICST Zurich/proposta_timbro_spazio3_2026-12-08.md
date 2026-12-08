# Timbro e spazio 3: proposta in tre versioni (8 dicembre 2026, sera)

**NON deciso.** Viene dallo schizzo di Lorenzo dell'8 dicembre. A sinistra il modulo dei singoli suoni (mappa timbro → spazio, on/off, Forza). Al centro le regole di forma dei gruppi: per ora solo accumulazione/rarefazione, dal *Legame variabile* v2.1, con Forza, Sensibilità e carrier. A destra il panner 3D. In basso la tabella delle sorgenti e dei descrittori. Sfondo in scala di grigi. Tenuta minima e Transizione al minimo e nascoste.

Strumento nuovo accanto alla v1.2 (congelata per lo studio dic–gen) e alla v2. Se entra negli schizzi serve una riga nel blocco 10 del protocollo.

## Catena comune alle tre versioni
automazione → **modulo 1** (ogni suono per conto suo, Forza 1) → **modulo 2** (il gruppo, Forza 2) → encoder.
- Assi dello spazio: Sinistra/Destra (X dell'encoder), Dietro/Davanti (Y), Elevazione (Z).
- Modulo 1 spento: passa l'automazione. Modulo 2 spento: passa l'uscita del modulo 1.
- Forza: risultato = ingresso + Forza × (uscita del modulo − ingresso). 0 = resta l'automazione, 1 = il modulo al 100 %.
- Descrittori per il modulo 1 (già misurati per evento dalla v1.2): attacco (morbido…secco), brillantezza, rumorosità, densità degli attacchi, dinamica, altezza (f0). La sovrapposizione spettrale vale solo per coppie, quindi entra solo nel modulo 2.
- Modulo 2 con N sorgenti (2–8): somiglianza = sovrapposizione spettrale, legame causale come la v2.1 (finestra Molti/Uno, poi il gruppo si raccoglie verso un punto). Carrier spento: verso il centro del gruppo, con la somiglianza media di ogni suono con gli altri. Carrier acceso: verso il carrier, con la somiglianza con il carrier; il carrier non si sposta; Ritardo massimo come nella v2.
- Sensibilità (0…1) = centro della finestra Molti/Uno con larghezza fissa 0,5 (Sensibilità 0,6 → Molti 0,35, Uno 0,85, i valori tarati sulla v2.1).

## Versione A: fedele allo schizzo, una mappa per tutti
- Sinistra: grafico 3D del timbro, più tre selettori: Sx/Dx ← [descrittore], Dietro/Davanti ← [descrittore], Elevazione ← [descrittore], ognuno anche "nessuno" e con un pulsante ± (invertito). La stessa mappa vale per tutti i suoni.
- Mappa **assoluta**: valore 0…1 del descrittore → −1…+1 sull'asse. Gli assi senza descrittore tengono l'automazione. È lo spazio del timbro diventato spazio fisico (CataRT/Mosaïque, con assi che hanno un nome).
- Centro: cursore Accumulazione/Rarefazione −1…+1, Forza, Sensibilità, riquadro Carrier.
- Pro: la più veloce, riusa quasi tutto il pannello v2. Contro: suoni con lo stesso timbro finiscono nello stesso punto e i posti dell'automazione si perdono con Forza 1.

## Versione B: una mappa per strumento, attorno alla sua automazione
- Sinistra: lo stesso grafico, ma la mappa appartiene al suono scelto nella tabella (clic sulla riga). Ogni strumento ha i suoi assi, il suo ± e la sua **escursione**: per esempio il flauto con brillantezza → elevazione, il violoncello con attacco → davanti.
- Mappa **per scostamento**: posizione = automazione + escursione × (descrittore − media di quel suono nella selezione). Il suono resta al suo posto e si muove attorno a esso con il suo timbro interno: più brillante del solito sale, più secco del solito viene avanti.
- La tabella mostra la mappa di ogni riga ("El ← brill +, D/D ← att +").
- Pro: rispetta i posti del compositore (stessa lezione della v2.1: la regola non deve portare tutto ai bordi). Contro: un passo in più (scegliere la riga) e una GUI più fitta.

## Versione C: la catena a vista
- Contenuto come A o B, più due cose:
  - il panner mostra tre segni per sorgente: anello = automazione, punto vuoto = dopo il modulo 1, punto pieno = dopo il modulo 2, con una linea sottile fra loro; si vede chi ha spostato cosa;
  - sotto il modulo 2, una piccola linea del tempo con il **riempimento** del gruppo (quanto è raccolto o sparso istante per istante): la curva di forma prodotta da accumulazione/rarefazione. È il ponte verso la v3 di forma (corsia Riempimento scritta a mano, `legame_v2_calibrazione_2026-12-08.md` §5).
- Pro: rende leggibile la catena e mostra la forma, utile per la tesi e per la presentazione. Contro: la più lunga da costruire.

## Domande aperte a Lorenzo
1. Mappa assoluta (A) o per scostamento attorno all'automazione (B)?
2. Una mappa per tutti o una per strumento?
3. "Attacchi": la qualità dell'attacco (morbido/secco) o la densità degli attacchi?
4. Una posizione per evento (gradini, con passaggio breve) o movimento continuo dentro la nota (serve un'analisi fotogramma per fotogramma, nuova)?
5. Il cursore −1…+1. Nella v2.1 +1 = chi si somiglia si unisce, −1 = chi si somiglia resta lontano. Per Sciarrino l'accumulazione si basa sulla diversità e la moltiplicazione sulla somiglianza (p. 27). Nello schizzo l'accumulazione sta a −1: vuol dire "i diversi si uniscono"?
6. Tempi di unione e separazione della v2.1: nascosti a 0 (come Tenuta e Transizione) o nascosti ai valori tarati (1 s / 0,3 s)?
7. Nome del plugin e dimensioni della finestra (oggi 1180 × 780).

## Domanda 1 (8 dicembre, sera): scelta B, ma che cosa vuol dire "del solito"?
Lorenzo sceglie la mappa attorno all'automazione. Il nodo è il riferimento dello scostamento. Quattro possibilità:
- **a. media del suono nella selezione.** Semplice, ma dipende dalla selezione (lo stesso difetto della Sensibilità v2, tolto nella v2.1) e conosce il futuro.
- **b. memoria recente.** Media del passato del suono negli ultimi N secondi, causale. Lo spazio segna il cambiamento: un suono che cambia si sposta e, se resta così, torna piano al suo posto (abitudine). Non distingue un suono sempre brillante da uno sempre scuro.
- **c. punto neutro fisso.** Un valore per descrittore, scelto dal compositore (di default 0,5 sulla scala 0…1 già fissa). Lo spazio segna lo stato: un violoncello scuro sta sempre un po' sotto il suo posto, un flauto brillante sempre un po' sopra. Stabile e leggibile, indipendente dalla selezione.
- **d. il solito dello strumento su quella nota** (da una banca dati, Iowa/TinySOL). Il più musicale (separa il modo di suonare dal registro), ma serve sapere lo strumento e non vale per la sintesi e GR-Motion, il materiale dell'étude. Parcheggiato.

Seconda trappola: la brillantezza (baricentro sulle 24 bande) sale con l'altezza (Marozeau 2003; sessione colore 18 nov). "Più brillante" può voler dire solo "più acuto". Per i suoni armonici si può usare la brillantezza relativa alla fondamentale.

Fisso in ogni caso: lo scostamento si misura sulla scala fissa del descrittore × escursione, non sulla variabilità del suono, così un suono stabile resta fermo.

**DECISO (8 dicembre, sera): riferimento c.** La posizione che il compositore dà alla sorgente (automazione) è il punto 0: lì sta il suono quando il descrittore vale il neutro. Più scuro del neutro → sotto quel punto, più brillante → sopra. Formula per asse: posizione = automazione + escursione × 2 × (descrittore − neutro) × segno, poi Forza, limiti −1…+1. Brillantezza relativa alla fondamentale per i suoni armonici: da confermare.

**DECISO (8 dicembre, sera): domanda 2, mappa comune.** Una sola mappa asse ← descrittore (con ±) per tutti i suoni. Proposta di dettaglio: neutro per asse nel modulo di sinistra (comune), escursione per sorgente nella tabella (0 = quella sorgente non si muove per il timbro).

**Domanda 3 risolta da sé:** ogni asse ha un menu con tutti e sei i descrittori (attacco, brillantezza, rumorosità, densità, dinamica, altezza), quindi "attacchi" è solo il default. Default proposto: Dietro/Davanti ← attacco (secco = davanti: transitori e acuti si perdono con la distanza, quindi la mappa va nella stessa direzione della percezione), Elevazione ← brillantezza, Sx/Dx ← nessuno.

**DECISO (8 dicembre, sera): domanda 4, continuo.** Brillantezza, rumorosità, dinamica e altezza fotogramma per fotogramma (analisi nuova), con lisciatura causale come la v2.1. Attacco e densità restano per evento (sono definiti sull'attacco).

## Domanda 5: il senso del cursore −1…+1 (proposte)
- **A. il cursore è la forma, scritta a mano:** −1 tutti si raccolgono (accumulazione), +1 tutti si spargono oltre i posti verso i bordi (rarefazione), 0 ai posti; la somiglianza decide solo chi si muove prima e di più.
- **B. la v2.1 così com'è:** + chi si somiglia si unisce, − chi si somiglia resta lontano (si uniscono i diversi). Accumulazione e rarefazione sono quello che succede nel tempo, quando la somiglianza sale o scende.
- **C. la matematica di B con i nomi di Sciarrino:** −1 Accumulazione (si raccolgono i diversi, p. 27: "diversità degli elementi accumulati"), +1 Moltiplicazione (si raccolgono i simili); la rarefazione è lo scioglimento, in entrambi i versi, con il tempo di separazione.
Proposta: C (la misura decide la forma, che è la tesi). Limite di B e C: il gruppo si scioglie fino ai posti, non oltre.

**DECISO (8 dicembre, sera): domanda 5, C.** Cursore −1 Accumulazione (si raccolgono i diversi) … +1 Moltiplicazione (si raccolgono i simili), matematica della v2.1 estesa a N suoni; la rarefazione è lo scioglimento, con il tempo di separazione. Il gruppo si scioglie fino ai posti, non oltre.

**RIVISTO (8 dicembre, sera): domanda 5, B al posto di C.** Lorenzo la ritiene più accademica rispetto alla ricerca. Stessa matematica di C; cambiano i nomi: −1 Contraddizione (chi si somiglia resta lontano, si uniscono i diversi) … +1 Accordo (chi si somiglia si unisce), come nella proposta di ricerca del 16 novembre (accordo/contraddizione fra timbro e spazio). Accumulazione e rarefazione sono ciò che il gruppo fa nel tempo. La lettura con Sciarrino (−1 ≈ accumulazione dei diversi, +1 ≈ moltiplicazione) resta nel paper come interpretazione, non nella GUI.

**DECISO (8 dicembre, sera): domanda 6**, tempi di unione e separazione visibili nel modulo del gruppo (1 s / 0,3 s). **Domanda 7**: nome «Timbro e spazio 3», finestra 1180 × 780.

## COSTRUITO (8 dicembre, sera)
`reaper/timbro_spazio3_pannello.jsfx`, `reaper/timbro_spazio3.lua`, `reaper/timbro_spazio3_ascolta.lua`, `pipeline/timbro_spazio3.py`, `reaper/timbro_spazio3_LEGGIMI.md`, prova `reaper/prove/finto_reaper_timbro_spazio3.py` (19 verifiche su 19). Scelte di dettaglio prese da Claude, da confermare:
- escursione per suono 0…1 (predefinita 0,5 = al massimo mezza scena dal posto, con neutro 0,5); Forza del singolo suono predefinita 100 %;
- neutro per asse, comune; valori di partenza Dietro/Davanti ← attacco, Elevazione ← brillantezza, Sx/Dx ← nessuno;
- brillantezza riferita a f0 di default (come la v1.2), assoluta a scelta;
- descrittori a 20 fotogrammi al secondo, lisciatura causale 0,15 s, mediana di 3 fotogrammi su altezza e brillantezza riferita, densità causale sugli ultimi 3 s, dinamica su 100 ms;
- gruppo con N suoni: pesi W = L/(2 − L) verso i posti degli altri (con due suoni = v2.1 esatta), grappoli fra simili; carrier: tutti verso il carrier che resta fermo, ritardo come la v2, cambio di carrier nel tempo di Unione;
- pannello in scala di grigi, colori solo alle sorgenti; puntino grigio nel panner = posizione dopo il singolo suono.

