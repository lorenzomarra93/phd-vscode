# I3DA 2026 · Speech

**Score-Driven Spatial Automation: A Rule-Based Pipeline for Object-Based Audio Composition**  
S11 *Creative Practice & Immersive Media*, venerdì 20 novembre 2026, ore 9:30, Warwick hall · chair Jonathan Berger · slot di 15' con le domande

Durata a 115 parole al minuto, cambi slide compresi: **12:59**. Senza le frasi segnate *[taglio]*: **12:15**. A 110 parole al minuto: 13:31; a 120: 12:30. Parole dette: 1420, di cui 84 tagliabili.

Il testo inglese è quello da dire. Le righe con la barra a sinistra sono note di regia, in italiano. Le frasi che cominciano con *[taglio]* si possono saltare se sei in ritardo o se il chair vuole più tempo per le domande. È una bozza: cambia le parole che non senti tue, i tempi reggono finché resti vicino alla lunghezza.

## Prima del talk: cose da sistemare nelle slide

Queste correzioni servono perché testo e slide dicano la stessa cosa. Il .pptx era aperto in PowerPoint, quindi non l'ho toccato.

1. **Slide 12, figura (la più importante).** È quella del vecchio caso di studio: "17 % within ±30°" e curva fino a 127°. Il paper dei 12 accordi dice 19 % → 38 %, estremi a 178° e 175°. Sostituiscila con `Score_Driven_…/figures/fig_calibration_front.png` (due pannelli, "uncalibrated 19 %", "calibrated 38 %") e togli la curva, oppure rifalla fino a 178°. Anche la riga "Every voice is drawn toward the front (±30°)" è imprecisa: le voci vanno *verso* il fronte, non *dentro* ±30°. Proposta: "Every voice is drawn toward the frontal stage (±30°); the two extremes stay."
2. **Slide 8, formula.** Corretta il 17 novembre: θᵢ = (1−t)·π·pcᵢ/11 + t·2π·pcᵢ/12. Resta da sistemare solo il corsivo dei numeri, se vuoi.
3. **Slide 7.** "t = mean weight over all of voices" → "over all pairs of voices"; "(Ics)" → "(ICs)".
4. **Slide 11, video.** Nella partitura del video mancano cinque alterazioni: b. 4 F♯ e B♮, b. 8 C♯, b. 10 G♯ e B♮. Con il Si bemolle in chiave il cluster di b. 10 si legge sbagliato. La slide 10 è giusta. Il video va rigenerato con lo script corretto il 13 novembre. Titolo: *excerpt* fa pensare a un brano esistente, gli accordi li hai scritti tu → "Test: twelve chords for string quartet".
5. **Refusi.** s1 virgolette »Arrigo Pedrollo» → "Arrigo Pedrollo"; s2 "enters in post-production stage" → "enters at the post-production stage", "(live of virtually)" → "(live or virtually)"; s3 "may are not straightforward,they requires time" → "are not straightforward: they require time"; s4 "structural ne" → "structural one", "reseach" → "research", "beheviors" → "behaviours", "(Cowell 1930)" → "(Cowell, 1930)"; s5 "SSMN ideveloped" → "SSMN developed", "transmits" → "transmit"; s6 "extract" → "extracts", "CompositionalRule" → "Compositional Rule".
6. **Da verificare.** Se la borsa è PNRR, l'obbligo di pubblicità chiede il logo NextGenerationEU e la formula del finanziamento anche nelle presentazioni: controlla il bando.

## Lo speech

### 1 · Title · 0:00 → 0:29

> Aspetta che il chair finisca di presentarti, poi parti senza fretta.

Good morning. I am Lorenzo Marra, a composer and a PhD researcher at the Conservatory of Vicenza.

Imagine a dissonant chord for string quartet. Where should it sound from? In front of you, or behind you? Usually someone answers this question late, in the mixing room. In this work, the answer comes from the score.

> Pausa breve dopo *behind you?* La domanda torna nell'ultima slide.

### 2 · Introduction – The problems · 0:29 → 1:03

Space often enters music at the end of the chain. The composer writes melodies, rhythms and dynamics.

*[taglio]* Musicians record them, or virtual instruments play them.

Only then, in post-production, does someone decide where each sound sits. By then, nothing ties the positions to what the music does. A chord can grow tense while its sounds stay where the mix left them.

> Mentre parli della catena, indica i tre riquadri da sinistra a destra e fermati su quello rosso.

### 3 · The problems · 1:03 → 1:34

Immersive audio tools are powerful, but composing with them is not straightforward. Drawing each position by hand, one automation curve after another, is slow, and it pulls the spatial decisions away from the structure of the piece. What is missing is a method that connects the writing of music to the behaviour of sound in space.

> "Tools are powerful" tiene insieme slide e paper: la tecnologia funziona, il problema è usarla per comporre.

### 4 · Theory · 1:34 → 2:24

I propose to connect the two through compositional rules: explicit formulas that derive one musical dimension from another. In Fux's counterpoint, harmony follows from the melodic lines. In Partiels, Grisey derived the harmony from the spectrum of one low trombone note. Henry Cowell turned harmonic ratios into rhythm.

*[taglio]* A fifth, three to two, becomes three beats against two.

In each case, choosing the conversion is a compositional act. A rule is a conceptual choice, not only a structural one. In this research, rules derive space from the score: from harmony, dynamics and register.

> I tre esempi seguono l'ordine della slide, da sinistra: Fux, Grisey, Cowell.

### 5 · Related Work · 2:24 → 3:19

> Il video SSMN parte da solo appena arriva la slide: 25 s, senza audio. Ci parli sopra.

The closest work comes from ICST in Zurich, where I am now a visiting researcher. Ellberger, Toro Pérez and colleagues developed Spatialization Symbolic Music Notation: graphic symbols for space that the composer places in the score, inside MuseScore. The editor sends them as OSC messages to a renderer.

*[taglio]* In the video, the cursor runs through a string quartet, and each symbol becomes a position on the right.

This is the most systematic way I know to write space into a score. My approach goes the other way. It adds no symbols: it reads space out of the notes already on the page.

> L'ultima frase è il contrasto che il pubblico deve portarsi via: SSMN scrive lo spazio con simboli nuovi, la tua pipeline lo ricava dalle note che ci sono già.

### 6 · Methodology – The Pipeline / The case study · 3:19 → 4:15

The pipeline starts from an ordinary MusicXML score. A Python analyser, built on music21, splits it into chords and extracts musical descriptors. The Compositional Rule Engine turns these descriptors into positions, through rules that the composer designs. An optional stage applies constraints to the whole piece, and OSC messages drive the panners.

> Riga sotto: segui le frecce verdi con la mano.

In the case study, harmonic tension shapes each chord, dynamics set its distance, and register its height. Each instrument is one audio object. The positions reach Nuendo and its Dolby Atmos renderer, in 7.1.4, as ADM-OSC messages. I monitored the scene on headphones, through the binaural downmix.

> La frase sulle cuffie non va tolta: la slide dice 7.1.4 e il paper dice che hai ascoltato in binaurale. Detta qui, toglie la domanda prima che arrivi.

### 7 · Musical descriptors – Harmonic tension · 4:15 → 5:09

The central descriptor is harmonic tension, t. For every pair of notes in a chord, the analyser takes the interval class, the interval without octaves or inversions, and gives it a dissonance weight. The semitone weighs one, the tritone 0.85, fourths and fifths only 0.05. Tension is the mean weight over all pairs. A C major triad scores 0.13; a semitone cluster on C, C sharp and D scores 0.90.

I chose these weights as a composer. They express a harmonic sensibility, not a perceptual measurement, and another composer can change them.

> Non dire *key descriptor*: in un talk di musica *key* si sente come tonalità.

### 8 · R1 Harmonic tension → voicing geometry · 5:09 → 6:16

Rule one turns tension into geometry. Each pitch class, each note name from C to B, has its own direction, shown by the grey dots. At zero tension they fill the front half of the circle, from C on the right to B on the left. As tension grows, the arc opens toward a full circle, and the notes from G to B move behind the listener.

So the C major triad stays in front, and the cluster on A, B flat and B goes behind. The note sets the direction; tension decides how much of the circle the chord can use. A cluster on C would stay in front, so rule one depends on the key.

*[taglio]* Rule one also spreads tense chords in height.

> La frase sul cluster in Do serve: la slide 7 mostra C–C♯–D, questa A–B♭–B. Il cluster C–C♯–D (t = 0,90) resterebbe nella metà davanti, verso destra: C esattamente a destra, C♯ e D davanti a destra. Detto da te è trasparenza; scoperto dal pubblico sembrerebbe una contraddizione. La glossa *each note name from C to B* (e alla slide 7 *without octaves or inversions*) costa due secondi e tiene dentro gli ingegneri del suono, che a I3DA sono molti.

### 9 · R2 and R3 move the whole chord · 6:16 → 6:48

Rules two and three move the whole chord and keep its shape. Rule two scales the chord around the listener according to its dynamics: loud chords come closer, soft chords move away, and at mezzo piano nothing changes. Rule three lifts or lowers the chord according to its mean pitch.

*[taglio]* The directions stay where rule one put them.

### 10 · Case study · 6:48 → 7:42

To test the rules, I wrote twelve chords for string quartet, one per bar, four seconds each. Tension, in red, starts from an open fifth on D and A, which also closes the piece. It peaks in bar ten with a chromatic cluster, the highest tension four notes can reach. Dynamics, in blue, go from pianissimo to fortissimo, and the mean pitch, in green, rises by three octaves.

Some bars isolate one rule. Bar twelve repeats bar one three octaves higher. Between bars nine and ten the register stays where it is, while the tension jumps to its peak.

> Indica i tre grafici quando nomini i colori, poi le battute 1, 12, 9 e 10. Fra 9 e 10 cambia anche la dinamica (da ff a diminuendo): per questo il testo dice che resta fermo il registro, non tutto il resto.

### 11 · Test on 12 bar string quartet excerpt (video) · 7:42 → 9:02

Here is the scene in real time: a view from above, with the front at the top, a front view and a 3D view. Below runs the score. One detail: Dolby Atmos places nothing below the listener's plane. Empty markers show where the rules put a voice, filled markers where Atmos renders it.

> **[CLIC]** parte il video: 50 s, senza audio, a tempo reale (la battuta *n* comincia a (*n* − 1) × 4 s). Le frasi sotto vanno dette sopra il video, lasciando silenzio fra l'una e l'altra.

| nel video | battuta | da dire |
|---|---|---|
| 0:00 | 1 | Bar one, the open fifth: all in front, lifted to the plane. |
| 0:04 | 2–3 | Follow violin two, the green square: the harmony carries its held A further left, then just behind. |
| 0:13 | 4 | Bar four: the chord opens around the listener. |
| 0:24 | 7 | From here, the register climbs, and the scene rises with it. |
| 0:32 | 9 | Bar nine, B flat major, fortissimo: all in front. |
| 0:36 | 10 | Bar ten, the cluster: all four voices behind. |
| 0:44 | 12 | Bar twelve: the opening fifth, in its old directions, three octaves higher. |

> Non leggere le note sulla partitura del video: mancano cinque alterazioni (vedi sopra). Se il video si blocca, la slide 10 basta: racconta le battute 1, 9, 10 e 12 da lì.

### 12 · Global Calibration · 9:02 → 9:58

Because the positions are data, we can also act on the whole scene at once. We locate sounds most precisely straight ahead, and the rules ignore this. So, as a design choice, I favour the frontal stage, plus or minus thirty degrees. Every voice moves toward the front along an exponential curve, while the two widest positions of the piece, circled, stay in place. No voice changes side, distance or height. The share of positions in the frontal stage doubles, from 19 to 38 percent, and the cluster keeps all four voices behind. The cost: the angles between voices no longer follow rule one exactly.

> I numeri sono quelli del paper (19 → 38 %). Sulla slide di oggi c'è la figura vecchia (17 %, curva fino a 127°): va sostituita, altrimenti dici 19 e il pubblico legge 17. *Design choice* è importante: il fronte è una scelta compositiva, non un risultato percettivo.

### 13 · Three ways to control space / Three-Level Compositional Model · 9:58 → 11:05

This short piece has forty-eight positions. By hand, each one is a decision, and longer pieces multiply them. A generative system would decide for me, but I could not say why. Rules sit in between: I design the mapping once, and every position follows from it.

The model below has three levels, and two belong to the composer. At level one, the composer designs the patch: which descriptor drives which spatial axis. At level two, the composer writes the score. Level three belongs to the engine, which applies the patch to the score.

*[taglio]* Arvo Pärt's tintinnabuli follows this logic: a fixed rule derives a second voice from each note of the melody.

In this study I fixed level one and then wrote only notes.

> Quarantotto = 12 accordi × 4 voci. Partire dal numero rompe la simmetria manuale/regole/generativo che la figura già mostra.

### 14 · Limits · 11:05 → 11:59

These results describe a geometry; they do not tell us what we hear. I ran no listening test, and I monitored the scene on headphones only. Determinism cuts both ways: one mapping for a whole piece can stiffen spatial invention. I see the engine as a tool for musical form, not for single gestures. A composer can still draw those by hand.

*[taglio]* Rule one also depends on the key, as the two clusters showed.

The analyser reads only common-practice notation; extended techniques and graphic scores escape it. And the rules still live in Python code: composers need a front end.

### 15 · Conclusions · 11:59 → 12:59

I began by asking where a dissonant chord should sound from. In this pipeline the composer answers once, with a rule, and the notes do the rest. The cluster of bar ten goes behind the listener, and nobody draws its position by hand. For harmony, dynamics and register, on twelve chords, the score can drive the placement of its voices. Notation becomes data.

Next come listening tests on loudspeakers, a front end where composers edit rules instead of curves, and more descriptors, from the score and from the audio. In each step, space stays where this work puts it: in the writing of the music, not after it. Thank you.

> Dopo *Thank you* resta sulla slide: rimane proiettata durante le domande.

## Domande probabili

**L'hai ascoltato? La posizione dietro si sente davvero?**  
Not yet in a controlled way. I monitored the scene binaurally, and the results I showed are geometric. On a 7.1.4 layout, phantom images are stable across the front pair and less stable at the sides and behind; that is one reason for the frontal calibration. Listening tests on loudspeakers are the next step.

**Perché la tensione va dietro? È un'idea percettiva?**  
It is a compositional metaphor, not a perceptual claim. Consonance faces the listener; tension surrounds them. It is my choice at level one, and another composer could reverse it.

**Perché questi pesi? Perché il Do a destra?**  
Both are level-one choices. I kept the traditional order of the intervals, from the semitone down to the fifth, and left a wide gap between seconds and thirds, so tension reacts mainly to seconds, sevenths and tritones. Other weights, or another origin for the circle, would give another geometry of this kind.

**Che cosa succede se trasponi?**  
Tension does not change, but rule one does, because each pitch class has its own direction. I transposed the twelve chords to every key: the balance between left and right shifts, and the cluster keeps all four voices behind in two keys and none in four. The key of D suits the rule. One option is to make the origin of the circle a parameter, for instance with the tonic in front.

**Funziona solo con Dolby Atmos?**  
No. Up to the last stage the pipeline writes Cartesian ADM-OSC positions, so any renderer that reads them can decode the stream to its own layout. Atmos clips everything below the listener's plane; a layout with loudspeakers below the listener would keep those positions. Distance also needs a renderer with a distance model, otherwise rule two becomes a change of panning.

**Che rapporto c'è con SSMN?**  
They are complementary. SSMN asks the composer to inscribe each spatial element with a symbol; here space is derived from the notes. A composer could use rules for the large form, and symbols or hand-drawn automation for single gestures.

**Non è troppo meccanico?**  
The rigidity sits at level three, where the engine executes. The freedom sits at level one: change a rule and you change the spatial dramaturgy of the whole piece. Pärt's tintinnabuli is just as deterministic, and few would call it mechanical.

**E la melodia, la condotta delle voci?**  
The chord is the spatial unit of this study, because tension belongs to the chord. Between chords each voice glides for 250 milliseconds and arrives on the onset. Melodic and rhythmic descriptors come next, from the score and from the audio.

## Pronuncia

| parola | come dirla |
|---|---|
| chord | kord (senza "ch") |
| semitone · tritone | SEM-ee-tone · TRY-tone |
| Grisey · Partiels | gree-ZAY · par-SYEL |
| Fux · Cowell | fooks · KOW-ul |
| Pärt · tintinnabuli | pairt · tin-tin-NAB-oo-lee |
| music21 | music twenty-one |
| ADM-OSC · 7.1.4 | A-D-M O-S-C · seven one four |
| 0.13 · 0.90 · 0.77 | point one three · point nine · point seven seven |
| binaural · analyser | by-NOR-ul · AN-uh-ly-zer |
| determinism | dih-TER-min-izm |

## Rilettura: lo speech detto da te, ascoltato da chi non conosce la ricerca

- **Filo.** La domanda d'apertura (dove deve suonare un accordo dissonante?) torna nella conclusione con la risposta concreta: il cluster di b. 10 va dietro e nessuno disegna la sua posizione. Chi si perde a metà si ritrova alla fine.
- **Sigle.** Niente CRE, SSMN, L1/L2/L3 a voce: *the rule engine*, il nome per esteso di SSMN una volta sola, *level one/two/three*. Restano OSC, ADM-OSC, MusicXML, che il pubblico di I3DA conosce.
- **Contraddizioni tolte.** (1) Slide 3 dice *not straightforward*, il paper dice che l'automazione per oggetto è semplice: il testo dice che gli strumenti funzionano e che è difficile comporre con essi. (2) Slide 6 dice 7.1.4: il testo aggiunge subito l'ascolto in cuffia. (3) Cluster in Do (slide 7) e in La (slide 8): una frase spiega che la regola dipende dalla tonalità. (4) Tensione 0,90 a tre note e picco 0,77 a quattro: *the highest tension four notes can reach*. (5) Fra le bb. 9 e 10 cambia anche la dinamica: il testo dice che resta fermo il registro, non che cambia solo la tensione.
- **Slide che il testo non può salvare.** La 12 (figura vecchia, 17 % contro il 19 % detto) e il video della 11 (alterazioni mancanti). La formula della slide 8 è già corretta.
- **Ritmo.** Frasi brevi, soggetto all'inizio e informazione importante alla fine. Nessun annuncio della struttura del talk. Nei punti densi (slide 7, 8, 12) i numeri sono pochi e già scritti sulle slide.
- **Tempo.** Con 13 minuti di discorso restano 2 minuti per le domande. Se il chair chiede di stare nei 12, salta le frasi *[taglio]*.
