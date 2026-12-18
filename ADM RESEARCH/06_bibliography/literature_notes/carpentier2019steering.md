---
title: "Steering Behaviors for Spatial Sound Authoring"
authors: "Carpentier, T.; Gerzso, A."
year: 2019
venue: "45th International Computer Music Conference (ICMC), giugno 2019, New York (secondo la pagina HAL e la copertina HAL del PDF; data in HAL: 2019-06-16). Nessun DOI sulla pagina HAL; HAL Id hal-03127947, depositato il 1° feb 2021."
citekey: carpentier2019steering   # provvisoria: la voce non è ancora in tesi.bib
strand: [compositivo]
tags: [spatialization-tools, rules-as-composition]
status: letto
pdf: "accesso aperto su HAL (licenza 'Autorisation HAL'): https://hal.science/hal-03127947 (PDF di 5 pp.: p. 1 è la copertina HAL, l'articolo occupa le pp. 2–5 senza numeri stampati). Qui 'p. N' = pagina N dell'articolo = pagina N+1 del PDF; p. 4 contiene solo la fine della conclusione e la bibliografia. Letto per intero il 10 dic 2026."
related: ["[[garcia2015]]", "[[mathew2017]]", "[[carpentier2016]]", "[[ellberger2016]]", "[[schwarz2007]]", "[[MOC_filone_compositivo]]"]
---

# Carpentier e Gerzso 2019, traiettorie da un campo vettoriale

*Nota dell'agente (10 dic 2026, giro del pomeriggio). Testo nuovo, non ancora in `tesi.bib`. Letto per il §4.1, cioè i precedenti in cui lo spazio nasce da regole o comportamenti invece di essere disegnato a mano, per il confronto con il motore a regole del §4.4, e per il §2.6 (strumenti: Max, Spat, OSC).*

*Sull'anno: la pagina HAL dà ICMC giugno 2019, New York; la nota di copyright a p. 1 del testo porta però l'anno 2018. Tengo il 2019 della pagina HAL. Gli atti ICMC 2019 non li ho controllati.*

*Sui tag: `rules-as-composition` perché il compositore progetta regole locali (campo e operatori delle celle) e non le traiettorie. Va letto con la riserva della sezione finale: le regole non vengono dalla musica.*

## In una frase
*simone* è un oggetto per Max, distribuito con Spat~, che disegna un campo vettoriale 2D su una griglia: i punti "lanciati" nel campo si muovono da soli seguendo la cella su cui si trovano, come agenti autonomi con *steering behaviors* (Reynolds), e le loro posizioni diventano traiettorie di oggetti sonori.

## Tesi / risultato centrale
Gli autori dividono gli strumenti per scrivere traiettorie in tre famiglie (p. 1): editor "low-level" che trattano i dati spaziali come tracce di automazione (curve, breakpoint, disegno a mano; Zirkonium, Holo-Edit, Ambicontrol, Spatium, ToscA); tecniche algoritmiche (traiettorie parametriche, processi stocastici, stormi, modelli fisici, motori di vincoli, toolbox di composizione algoritmica); editor simbolici (SSMN, IanniX, i-score). Notano che "most authoring environments are not limited to one category or another, as they often provide mixed approaches." (p. 1). *simone* "borrows from both the algorithmically-driven and symbolic approaches" (p. 1).

Il funzionamento (pp. 2–3). Una griglia di N × M celle (17 × 17 nell'esempio), ognuna con un vettore di direzione e velocità. A ogni passo di calcolo la traiettoria di un punto viene aggiornata secondo la cella su cui si trova. Il passo lo dà il messaggio `/move`, "typically from a metronome" (p. 2): la frequenza del metronomo decide la velocità. Le coordinate cartesiane escono in [−1; 1] (pp. 2–3). Un parametro di inerzia usa la storia del punto: "Higher inertia makes the trajectory smoother, while points with low value of inertia might suddenly change direction if the vector field exhibits singularities." (p. 3). Undici operatori di cella (p. 3): cella vuota, vettore semplice, vettore con intervallo casuale, cella radiale, *paddle* (riflessione), cella casuale, *repeller*, *attractor* (orbita), *teleport*, *speed*, *deviation*. Il campo può cambiare in tempo reale: parametri delle equazioni, dati esterni, il mouse come magnete, punti che modificano le celle che visitano (p. 3).

## Cosa citare (e dove nella mia tesi)
- L'idea dell'articolo, dall'abstract: lo strumento serve "in a number of compositional contexts, where one wants to navigate through a parameter space in a physically-inspired and improvisational manner." (p. 1). → §4.1: una via generativa dichiarata, che punta sull'improvvisazione, non sul legame con la partitura.
- La tassonomia in tre famiglie e la frase sugli approcci misti (p. 1). → §4.1, il paragrafo delle tre vie (manuale, generativa, per regole): l'IRCAM divide il campo in modo simile ma con un'altra terza famiglia (simbolica, non per regole).
- Sugli *steering behaviors*: "They do not rely on a global formulation of the characters’ action (ultimate goal or long-term planning), but rather use local information, updating the agents’ trajectory by incremental adjustment step by step." (p. 2). → §4.4 e §4.5: il contrario della calibrazione del §4.5, la "regola che guarda tutto il brano".
- Il campo rende il risultato "partly predictable (a vector field is easily grasped at first glance), and partly “improvised” (singularities in the field can make the particles deviate from their expected trajectory)." (p. 2). → §4.1: tra controllo e sorpresa; nel cap. 4 la regola è deterministica.
- "However, our claim is to make simone a creative tool for composers, and not a strictly accurate physical model." (p. 2). → §4.1, §2.6.
- "The computation tick is triggered by sending the /move message, typically from a metronome." (p. 2). → §4.4: il tempo del movimento viene da un orologio esterno, non dagli attacchi della partitura.
- Da dove viene il campo: "The underlying vector field itself can be generated with various techniques, e.g. mathematical equations, hand-drawing, or data mapping, etc." (p. 3); prima, come esempio di dati esterni, "real-time weather charts" (p. 3). → §4.1: la porta da cui potrebbe entrare la partitura c'è, ma non viene usata.
- "simone is a Max external object, written in C++, and built with the Juce framework. It is freely distributed with the Ircam spat∼ package [25]." (p. 3), con preset, snapshot e OSC; lo *pattern matching* OSC assegna un tipo a gruppi di celle (`/row/[2-5]/col/*/type repeller`, p. 3). → §2.6.
- Lavoro futuro: "constraints between multiples trajectories so that several points can produce collective steering behaviors." (p. 4). → §4.4: nel motore del cap. 4 l'unità è l'accordo, cioè un comportamento collettivo fin dall'inizio.

## Metodo riusabile
- **Un'altra via per lo stato.** L'inerzia sulla storia dei punti (p. 3) è una memoria della posizione. Nel cap. 4 la prima parte con stato è la posizione tenuta durante le pause (§4.4). Un'inerzia simile, applicata fra un accordo e l'altro, ammorbidirebbe i salti senza toccare le regole. Ipotesi mia, non testata.
- **Il campo come seconda regola.** Si potrebbe usare la posizione ricavata da R1–R3 come punto di partenza e lasciare che un campo, scelto dal compositore, la muova fra due attacchi. Anche questa è una mia ipotesi per il cap. 7 (lo spazio con forma propria), non un risultato dell'articolo.
- **Coordinate in [−1; 1] e OSC** (pp. 2–3): l'uscita di *simone* è già compatibile con lo spazio dei nomi cartesiano di ADM-OSC usato nel §4.4, a parte la terza dimensione.

## Come si collega al mio lavoro
È il precedente IRCAM più vicino all'idea "lo spazio nasce da regole e non da curve disegnate". Si aggiunge a [[garcia2015]] (i compositori chiedono il controllo del tempo dei processi spaziali) e a [[mathew2017]] (i professionisti usano figure fisse e lavorano a mano). Nella tassonomia di p. 1 il motore del cap. 4 non sta in nessuna famiglia: non è un editor di curve, non è un generatore senza legame con la musica, non è notazione simbolica. È la terza via del §4.1 ("per regole"), che la tassonomia IRCAM non nomina. Per il §2.6, *simone* è un esempio di strumento Max/Spat con uscita OSC, come la catena del cap. 4. Per [[schwarz2007]]: gli autori indicano come seconda applicazione la sintesi concatenativa per corpus (pp. 3–4), dove il campo naviga uno spazio di descrittori.

## Gap / limiti (spazio che lascio io)
Lo strumento è solo 2D (p. 2). L'articolo non contiene opere, esempi musicali o valutazioni, né con compositori né con ascoltatori: presenta lo strumento e lo dichiara "intuitive to use" (p. 3) senza prove. Il campo non dipende dalla musica che i suoni suonano. La sua forma viene da equazioni, disegno o dati esterni (p. 3), e il tempo da un metronomo (p. 2). Il legame fra struttura musicale e posizione resta aperto: è il terreno del cap. 4.

## Bibliografia utile da inseguire
Reynolds 1999, *Steering Behaviors For Autonomous Characters* (Game Developers Conference) e Reynolds 1987 (*boids*); Pachet e Delerue 1998, *Constraint-Based Spatialization* (DAFx): un motore di vincoli per la spazializzazione, da guardare come precedente "per regole" del §4.1; Kim-Boyle 2006 (spazializzazione con i *boids*, ICMC); Davis e Rebelo 2005 (auto-organizzazione); Schumacher e Bresson 2010 (*Organised Sound* 15(3), sintesi spaziale nella composizione assistita); Garcia, Carpentier e Bresson 2017 (*JNMR* 46(1), rassegna degli strumenti di authoring); Normandeau 2015 (Octogris2 e ZirkOSC2, JIM).

## Quanto è vicino al motore a regole del cap. 4 (§4.4) e in che cosa differisce
Il motore del §4.4 applica tre regole in serie a ogni accordo: R1 (tensione → forma e apertura verso il retro), R2 (dinamica → scala radiale), R3 (registro → spostamento verticale), con le costanti scelte dal compositore, la posizione tenuta nelle pause e un glissando di 250 ms prima di ogni attacco.

**Dove è vicino.**
- **Il compositore progetta regole, non traiettorie.** In *simone* si progettano il campo e gli operatori delle celle, e i movimenti ne seguono (pp. 2–3). Nel cap. 4 si progettano R1–R3 e le posizioni ne seguono. In tutti e due i casi lo spazio non si disegna punto per punto.
- **Regole semplici, risultato complesso.** Gli *steering behaviors* sono "simple forces and interactions" che producono una navigazione "lifelike" (p. 2). Anche nel cap. 4 tre formule brevi producono scene diverse per ogni accordo.
- **Una memoria.** L'inerzia sulla storia (p. 3) e la posizione tenuta nelle pause (§4.4) sono due forme di stato: la posizione non dipende solo dall'istante presente.
- **Catena tecnica.** Coordinate cartesiane normalizzate, uscita OSC, ambiente Max/Spat (pp. 2–3): la stessa famiglia di strumenti del §2.6.

**Dove differisce.**
- **Da dove vengono gli ingressi.** In *simone* il campo viene da equazioni, disegno a mano o dati esterni come le carte meteo (p. 3). Nel cap. 4 gli ingressi sono la tensione armonica, la dinamica e il registro della partitura. È la differenza principale: l'articolo non lega mai il movimento al contenuto musicale dei suoni.
- **Locale contro globale.** Gli *steering behaviors* usano solo informazione locale, senza "long-term planning" (p. 2). Il cap. 4 ha una regola globale: R3 e la calibrazione del §4.5 guardano il registro di tutto il brano ($p_{\mathrm{mid}}$, $p_{\mathrm{range}}$).
- **Caso contro determinismo.** Diversi operatori sono casuali (vettore con intervallo, cella radiale, cella casuale, p. 3) e gli autori cercano l'improvvisazione (pp. 1–2). Le regole del cap. 4 sono deterministiche: la stessa partitura dà sempre la stessa scena, e ogni posizione si spiega con una decisione del compositore.
- **Il tempo.** In *simone* il passo viene da un metronomo (p. 2) e il movimento è continuo. Nel cap. 4 le posizioni cambiano sugli attacchi degli accordi, con un glissando breve prima di ognuno: il tempo dello spazio è quello della partitura.
- **L'unità e le dimensioni.** In *simone* l'unità è il punto singolo, in 2D; il comportamento collettivo è un lavoro futuro (p. 4). Nel cap. 4 l'unità è l'accordo, in 3D, e R2–R3 agiscono su tutta la configurazione.
- **Valutazione.** Né l'articolo né il cap. 4 hanno test d'ascolto; l'articolo non mostra neanche un'opera, mentre il cap. 4 ha il caso di studio dei dodici accordi.

In sintesi: *simone* conferma che all'IRCAM lo spazio ricavato da comportamenti invece che da curve è una via riconosciuta (p. 1). È però una via generativa nel senso del §4.1: il risultato non si riconduce alla partitura. Per il §4.1 è il precedente che mostra la differenza fra regole sul *moto* (campo, agenti) e regole sulla *musica* (armonia, dinamica, registro).
