# Note di lettura — la letteratura timbro/spazio

*Letti integralmente 2026-07-27. PDF in `bibliography/`.*

1. **David Kim-Boyle**, *Spectral Spatialization — An Overview*, ICMC 2008.
2. **Robert Normandeau**, *Timbre Spatialisation: The medium is the space*, Organised Sound 14(3), 2009, pp. 277–285.

Nota storica che inquadra entrambi: sono **anteriori all'audio object-based**. L'ADM è EBU Tech 3364 del 2014, ITU-R BS.2076 del 2017. Diversi dei loro limiti sono artefatti dell'era channel-based.

---

## 1. Kim-Boyle 2008

**Livello di lavoro**: il **bin FFT**. Ogni bin riceve una posizione.

**Tecniche**: ritardi spettrali che sfruttano l'effetto di precedenza; sistemi particellari in Jitter (`jit.p.shiva`, `jit.p.vishnu`, `jit.p.bounds`); stormi di **boids** (Reynolds, oggetto Max di Eric Singer); infine distribuzione **stocastica** guidata da un segnale di rumore, con soglia dinamica sotto la quale il bin va uniformemente a tutte le uscite.

**Origine del comportamento spaziale**: una **simulazione**, arbitraria rispetto alla musica. Il legame descrittore→spazio compare in una sola frase di passaggio: la velocità dei boids può essere pilotata da un'analisi timbrica in tempo reale, con i suoni rumorosi mappati su velocità basse. È un esperimento, non un sistema.

**Uscita**: instradamento di segnale, VBAP o panning sinusoidale su quadrifonia. Legata al layout.

### Le due ammissioni che lavorano per noi

> *"there is little need to use FFT sizes much greater than 256 bins as the various individual trajectories cannot be discretely perceived but instead tend to coalesce into complex spatial gestalts"* (cita Bregman)

> *"Perceptually, the use of a noise control source is virtually indistinguishable from the use of boids."*

Dopo aver costruito un sistema di stormi con separazione, allineamento e coesione, constata che all'orecchio è indistinguibile dal rumore casuale, e che togliere il controllo fine comporta *"little qualitative loss"*.

**La spazializzazione per bin sbatte contro un soffitto percettivo**: l'orecchio ricompone i bin in gestalt, quindi la struttura composta non si sente. È la motivazione del nostro livello di lavoro, scritta da lui e non raccolta.

### La trappola sui transitori

Kim-Boyle osserva che i suoni transitori si spazializzano *meno chiaramente* dei continui. Sembra contraddire la nostra ipotesi (transitori = localizzazione netta = legame che cede prima).

Non la contraddice: lui descrive spazializzazione **basata sul ritardo**, dove ritardare i bin di un transitorio lo spappola. È una proprietà della tecnica, non del transitorio. Con oggetti panned in ampiezza vale la psicoacustica standard, e Blauert — che lo afferma — è citato da lui stesso.

**Accorgersi della differenza è già un contributo**: la relazione fra timbro e localizzabilità **dipende dalla tecnica**, e nessuno l'ha mappata.

**Da recuperare**: Kendall, *The Artistic Play of Spectral Organization: Spatial Attributes, Scene Analysis and Auditory Spatial Schemata*, ICMC 2007, che Kim-Boyle cita sul raggruppamento percettivo.

---

## 2. Normandeau 2009

**Pubblicato su *Organised Sound***, cioè la rivista che stiamo puntando.

**La premessa è sua, non nostra.** Da sapere prima della call:

> *"It is not a conception of space that is added at the end of the composition process — an approach frequently seen, especially today with multitrack software — but a truly composed spatialisation."*

E sostiene che lo spazio vada trattato come parametro musicale al pari di altezza, ritmo e durata. Cita Kupper 1988: *"The space parameter is no more an effect in pitch music, but pitch is only an effect in space music."*

**Conseguenza operativa**: citarlo per primo come punto di partenza acquisito. Presentare quella premessa come tesi propria, davanti a chi conosce il paper, è un errore evitabile.

**Meccanismo**: quattro filtri passa-banda dinamici dividono lo spettro, ogni banda va a diffusori diversi, e il timbro **si ricompone solo virtualmente nella sala** — ogni punto rappresenta solo una parte dell'insieme. I parametri dei filtri sono animati a mano dal compositore. Nessuna analisi, nessuna mappatura, nessun motore.

**Ciclo di opere**: *Clair de terre* (1999, il movimento *Couleurs primaires et secondaires*), *StrinGDberg* (2001–03, 16 canali, ghironda e violoncello; forma e ritmi derivati dall'improvvisazione originale), *Éden* (2003), *Palindrome* (2006–09, 24 tracce), *Kuppel* (2006–09, per il Klangdom ZKM).

**Traiettoria tecnica**: da uno-a-uno traccia/diffusore a VBAP con Zirkonium, cioè verso l'indipendenza dal layout. Anche lui si muove in quella direzione, ma l'uscita resta audio.

**Distinzione utile** (da Chion 1988): spazio **interno**, messo nell'opera dal compositore, e spazio **esterno**, aggiunto dalla sala.

### Il regalo: la sua sezione sul futuro

> *"We don't know that much about the perception of the space in a musical context. Of course, psycho-acousticians have explored the perception of distance and localisation but most of the time they have done so by using very primitive sounds, such as static, that don't address how musical gestures in space are perceived."*

E fra le ricerche necessarie elenca: *"how we perceive the same musical gesture presented at the front of the audience compared to the back... **what the perceptual threshold regarding location angle is**"*.

**La nostra domanda sullo scostamento angolare è un problema aperto dichiarato su Organised Sound dalla figura di riferimento del campo.** Per una submission a quella rivista non esiste inquadramento migliore.

In più, il suo programma SSHRC 2009–2012 annunciava ricerca su ambienti immersivi **audio e video**, e il paper non contiene una riga sull'immagine.

---

## 3. Cosa non è nostro, e cosa lo è

**Non è nuovo**: lo spazio come parametro compositivo e non come post-produzione (Normandeau 2009, Kupper 1988); il timbro che guida lo spazio; la decomposizione spettrale distribuita in sala; i descrittori che pilotano parametri spaziali (Kim-Boyle, una frase).

**È nostro su quattro punti:**

1. **Il livello.** Loro stanno al bin (Kim-Boyle) o alla banda fissa (Normandeau). Noi stiamo al **descrittore e alla fase d'inviluppo**, cioè alla scala a cui l'analisi della scena uditiva forma davvero gli oggetti. Non è una preferenza estetica: è dove punta il risultato percettivo che Kim-Boyle constata senza raccoglierlo.
2. **L'origine del comportamento spaziale.** Simulazione arbitraria in Kim-Boyle, mano del compositore in Normandeau, **regola esplicita e ispezionabile** da noi. La regola è l'oggetto composto: la tesi di I3DA estesa al continuo.
3. **L'uscita.** Entrambi producono audio instradato ai diffusori. Noi produciamo **metadati object-based**: la decisione spaziale sopravvive come dato, separata dal rendering, ri-renderizzabile e **analizzabile dalla nostra stessa pipeline analitica**. Nei loro lavori la decisione spaziale non lascia traccia leggibile. Questo chiude il ciclo fra binario analitico e binario compositivo.
4. **L'immagine.** Nessuno dei due la tocca.

**Formula per la call**: *the timbre-space literature was written before object-based audio existed, and some of what it treats as a perceptual limit is a limit of channel-based output.*
