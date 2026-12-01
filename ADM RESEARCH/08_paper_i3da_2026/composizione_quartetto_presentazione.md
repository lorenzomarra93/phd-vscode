# Quartetto per la presentazione I3DA: direzione compositiva (8 ottobre 2026)

## Come le regole leggono la partitura (da paper_rules.py)
- **R1, azimut = classe di altezza.** A tensione bassa le 12 note stanno sul semicerchio frontale (Do a destra, Fa#/Sol al centro, Si a sinistra); a tensione alta si distribuiscono sul cerchio intero (Do destra, Re# fronte, Fa# sinistra, La dietro). Scegliere la nota = scegliere il posto.
- **Tensione con 4 voci:** quinte vuote 0.03, triadi 0.10, settima di dominante 0.36, quarte 0.29, Do-Fa#-Sol-Do# 0.63, cluster cromatico 0.77 (massimo possibile). L'estratto del paper resta fra 0.1 e 0.4.
- **Raddoppi d'ottava:** stessa classe di altezza = stesso azimut, separati solo in altezza. Fusione spaziale.
- **R3, altezza = registro medio**, normalizzato su tutto il pezzo (p_mid, p_range globali). Su Atmos la z sotto 0 viene tagliata: il registro grave resta sull'orizzonte.
- **R2, dinamica = distanza:** debole, non va esibita.
- Le posizioni cambiano solo agli attacchi degli accordi e restano ferme fino al successivo; le pause tengono l'ultima posizione.

## Attenzione
Il pezzo nuovo va in un file separato: se si incorpora l'estratto del paper, p_mid e p_range cambiano e i numeri del paper (R3, calibrazione -0.41) non tornano più.

## Forma proposta (circa 3–4 minuti, un accordo ogni 3–5 s)
1. **Fronte** (t circa 0.1): corale in quinte e triadi, il violino I sale per grado e attraversa la scena da destra a sinistra.
2. **Apertura** (t da 0.1 a 0.77): il violoncello tiene una nota fissa, le altre voci si stringono verso il cluster. Lo spazio si apre e avvolge; la nota tenuta si sposta senza cambiare altezza.
3. **Registro** (t costante): la stessa forma d'accordo trasposta dal medio all'acuto; cambia solo l'altezza.
4. **Ripresa:** la melodia della prima sezione con armonia dissonante, poi chiusura consonante: la cadenza richiude lo spazio davanti.
Dinamica quasi costante dentro ogni sezione, così R2 non confonde.

## Scrittura
Omoritmica, senza vibrato, attacchi netti agli accordi. Sul ponticello e tremolo localizzano meglio (spettro ricco); sul tasto, flautando e armonici si localizzano peggio. Niente tecniche senza altezza come materiale principale. Campioni asciutti, microfoni vicini, mono per strumento, senza stanza incorporata.

## Ascolti
Pärt, *Summa* e *Fratres* (quartetto); Feldman, *Structures*; Nono, *Fragmente – Stille, an Diotima*; Kurtág, *12 Microludes* op. 13; Scelsi, Quartetto n. 4; Ligeti, Quartetto n. 2 (III mov.); Haas, Quartetto n. 3 *In iij. Noct.*; Harvey, Quartetto n. 4; Caroline Shaw, *Entr'acte*.

## Revisione: quartetto d'accompagnamento + Haken Continuum (8 ottobre)
- La melodia è affidata al **Haken Continuum** (altezza continua, simile alle onde Martenot); il quartetto accompagna. Stile: Pärt / Caroline Shaw.
- **Il Continuum resta fuori dalle regole**: oggetto fisso davanti al centro, la figura stabile contro cui si sente muoversi lo sfondo. "La melodia scorre, lo spazio scatta." Motivi: le altezze continue non hanno una classe di altezza leggibile; le sue note entrerebbero nella tensione e in p_mid/p_range.
- La pipeline usa `chordify()` di music21 su tutte le parti e non ha un filtro per parte: **esportare un MusicXML con il solo quartetto** per `run_paper_pipeline.py`.
- `chordify()` crea un evento a ogni attacco in qualunque voce, con tutte le note che suonano in quel momento. Conseguenze: accordi ripetuti = stesse posizioni (nessun danno); arpeggi a note brevi non sovrapposte = eventi di una voce sola, t = 0, sempre davanti. Tenere le voci sovrapposte.
- Tessitura: accordi pulsati alla Shaw/Glass (ogni riattacco rende udibile la posizione), ritmo armonico 3–5 s; voci T di Pärt (note della triade) come stato di partenza frontale, poi seconde aggiunte e ritardi fino al cluster.

## Pedale del violoncello sotto accordi o melodie armonizzate (8 ottobre)
Funziona: la nota tenuta (anche legata) è attiva a ogni evento ed entra nel calcolo. Conseguenze:
- il pedale conta nella tensione: i suoi intervalli con le voci sopra pesano come gli altri;
- si sposta solo quando cambia la tensione, e quanto dipende dalla nota (0° = destra, 90° = davanti, 180° = sinistra, 270° = dietro; da t=0.1 a t=0.77): Do 0°→0° (fermo), Re 35°→54°, Fa 89°→134°, Sol 124°→188°, La 160°→242°, Si 195°→296°. Do e Do# = pedale-ancora; La, Si♭, Si = pedale che viaggia dietro. **Correzione:** "la nota tenuta si sposta" vale solo per le note alte della scala cromatica;
- sta sotto agli altri in altezza (termine d'ottava) e abbassa il registro medio, quindi tutta la scena scende (su Atmos la z sotto 0 si taglia);
- ogni attacco in qualunque voce ricalcola tutte e quattro le posizioni, pedale compreso: melodie veloci e note di passaggio fanno scattare lo spazio a ogni nota;
- doppie corde: la pipeline legge solo la nota più acuta della parte.

## Modifiche alla pipeline (8 ottobre): pedale ancorato e doppie corde
Due opzioni nuove di `run_paper_pipeline.py`, spente per default: con le opzioni spente la partitura del paper esce identica all'uscita canonica (`outputs/quartetto_i3da_timeline.csv`, verificato byte per byte su 6 run).
- `--hold-common-tones`: una voce che ha la stessa nota (o la stessa doppia corda) dell'evento precedente tiene la posizione. Vale per pedali legati, note ribattute e note comuni nella condotta delle parti. La voce ferma conta comunque nella tensione. La posizione del pedale è quella calcolata al suo primo accordo.
- `--double-stops`: tutte le note di una doppia corda entrano in tensione, altezza media e registro del pezzo; la posizione dell'oggetto resta data dalla nota più acuta (uno strumento = un oggetto = un posto).
- Corretto un difetto della mappatura delle parti in `rule_engine.py`: "Violin II" / "Violino II" contengono "violin i" e finivano sull'oggetto del violino I. Il paper usa "Violin 1/2", quindi non era toccato.
- Test sintetico (pedale La2 legato, violini e viola dalla triade al cluster, doppia corda La3+Sol#4 alla viola): senza opzioni il pedale va da 161° a 243°; con `--hold-common-tones` resta a 161°. Con `--double-stops` la battuta 3 passa da t=0.767 a 0.730 (il La3 fa ottava col pedale e pesa zero).
Comando: `python scripts/run_paper_pipeline.py QUARTETTO.musicxml --hold-common-tones --double-stops`

## Ascolti sulla scia di Shaw e Greenwood (8 ottobre)
- Accordi e pulsazione: Shaw, *Blueprint*, *Plan & Elevation* (disco *Orange*, Attacca Quartet); Górecki, Quartetti n. 1 *Already It Is Dusk* e n. 2; Glass, Quartetto n. 3 *Mishima*; Dessner, *Aheym*.
- Bordoni e spazio: Thorvaldsdottir, *Enigma*; Bryars, Quartetti n. 1–3; Vasks, Quartetto n. 4.
- Greenwood (archi d'orchestra): *48 Responses to Polymorphia*, *Popcorn Superhet Receiver*, colonne sonore *There Will Be Blood*, *Phantom Thread*, *The Power of the Dog*. Vicini: Mica Levi, *Under the Skin*.
- Melodia sopra accompagnamento: Mazzoli, *Quartet for Queen Mab*; Volans, *White Man Sleeps*; Riley, *G Song*; Tavener, *The Last Sleep of the Virgin*.
- Partiture gratuite da studiare: Kronos Quartet, *Fifty for the Future*.
- Attenzione: quarti di tono e glissandi alla Greenwood. La pipeline legge altezze intere agli attacchi; un cluster che scivola resta fermo nello spazio fino al prossimo attacco. Verificare come music21 arrotonda i quarti di tono prima di usarli.

## Ascolti meno noti, semplici e contemporanei (10 ottobre, verificati)
- Laurence Crane (UK, 1961): triadi, accordi di sesta aggiunta e settima, due accordi che oscillano. *Sparling 2000* (clarinetto e quartetto) in *Chamber Works 1992–2009*, Apartment House, Another Timbre; String Quartet No. 2 (2023, Esposito Quartet, non registrato).
- Jürg Frey (CH, Wandelweiser): *Streichquartett II* (1998–2000), String Quartet 1988, String Quartet No. 3 (2010–14); Quatuor Bozzini, Edition Wandelweiser (registrato a Zurigo).
- Linda Catlin Smith (CA): *Folkestone* (Quartetto n. 3), *Gondola* (n. 4) in *Drifter* (Bozzini, Another Timbre 2017); *Flowers of Emptiness* (Apartment House, 2024).
- Anna Clyne: *Breathing Statues* (2019, Calidore Quartet), la musica che "respira" fra due accordi con silenzi.
- Kate Moore: *Cicadidae* (Quartetto n. 3, 2019, Australian String Quartet).
- Jessie Montgomery: *Strum* (2006–12), pizzicato strappato come base ritmica. Attenzione: pizzicati arpeggiati a note brevi = eventi di una voce, tensione 0.
- Fonti di repertorio simile: Quatuor Bozzini, etichetta Another Timbre, Apartment House.

## Modelli per pianoforte e organo (10 ottobre)
Idea di Lorenzo: prendere come modello pezzi minimalisti per pianoforte o organo, accordi lenti con colori diversi, nel registro acuto e grave.
- Organo: Kali Malone, *The Sacrificial Code* (2019, microfoni vicini, senza riverbero di chiesa; brani anche di Ellen Arkbro; ristampa 2025 con organo mesotonico); Ellen Arkbro, *For Organ and Brass*; Kara-Lis Coverdale, *Aftertouches*; Sarah Davachi, *Gave in Rest*. Ligeti, *Volumina* per i cluster della sezione tesa.
- Pianoforte: Feldman, *Palais de Mari*; Howard Skempton, *Well, well, Cornelius*; Silvestrov, *Bagatelle*; Harold Budd (*The Pearl*, con Eno); Ryuichi Sakamoto, *12*.
- Dal modello al quartetto: accordi di 5–6 note → 4 voci più doppie corde (`--double-stops`); registri larghi (violoncello grave, violino acuto) attivano il termine d'ottava e R3; registrazione d'organo ↔ tecnica d'arco (fondi = sul tasto, ance e ripieno = ponticello). Malone e Arkbro usano spesso intonazione naturale: la pipeline legge semitoni, va bene come ispirazione.
- Diritti: prendere idee (condotta, registri, ritmo armonico) e scrivere materiale proprio; trascrivere un brano intero per un'esecuzione pubblica richiede il permesso dell'editore.

## Bozza generata in MusicXML (10 ottobre)
- File: `Partiture/quartetto_presentazione_bozza.musicxml` (apribile in Dorico), generato da `Partiture/genera_quartetto_bozza.py` (music21). 29 battute 4/4 a 54, circa 2'10", un accordo per battuta, parti "Violin 1/2, Viola, Violoncello".
- Forma: intro quinta vuota (bb. 1–3) → triadi (4–9) → violini acuti e seconde aggiunte su pedale Re2 legato (10–15) → cluster che sale cromaticamente (16–19) → climax ff–fff sul pont. (20–21) → silenzio con corona (22) → cluster pp che si apre in consonanza (23–27) → armonici su quinta vuota pppp (28–29).
- Verifica con `--hold-common-tones --double-stops`: tensione da 0.03 a 0.78; dinamica da 0 a 1; voci dietro l'ascoltatore 0 nelle sezioni consonanti, tutte e 4 da b. 18 a b. 23.
- **Scoperta compositiva:** un cluster avvolge solo se costruito su Fa#–Si. Le classi Do–Fa restano davanti anche a tensione massima (angolo naturale fra 0° e 150°). Trasporre il cluster in su cromaticamente lo fa girare attorno all'ascoltatore. Prima versione con cluster su Do–Fa: nessuna voce dietro.
- b. 17: z da -1.14 a +1.33, fuori dal cubo [-1, 1] (problema già noto della review I3DA); l'invio OSC taglia.

## Bozza 2: 32 battute, più contemporanea (10 ottobre)
Lorenzo: la bozza 1 era "troppo pop"; chiede 32 battute alla Shaw, con contrappunti e momenti tesi, in cui i cambi di spazio si sentano molto bene.
- File: `Partiture/quartetto_presentazione_bozza2.musicxml`, script `Partiture/genera_quartetto_bozza2.py` (righe per parte in sintassi compatta: `D3:2`, `r:2`, `~` legatura, `x8` ripetizione, `!h` armonico, `@ff`, `^` corona). 4/4, semiminima 60, circa 2'08".
- I. Entrate (1–8): motivo Re–Mi–La–Sol in imitazione, violoncello → viola → violino II → violino I, poi pedale Re2. Ogni entrata compare in un posto nuovo.
- II. Pulsazione (9–16): crome ribattute alla Shaw; l'armonia cambia una voce alla volta (con `--hold-common-tones` si muove solo la voce che cambia nota); b. 13 tutte cambiano su un cluster Sol–La# ff sul pont. e la scena gira dietro; b. 14 subito p, torna.
- III. Tensione (17–24): due coppie a distanza di semitono in canone sfasato di un quarto (violini) e di una metà (viola e violoncello), salita cromatica, crescendo fino a fff sul pont., taglio sfz, battuta di silenzio con corona.
- IV. Hoquetus e coda (25–32): melodia pentatonica passata nota per nota fra violini e viola in pizzicato sopra un Re3 tenuto del violoncello; ritorno di un accordo; armonici finali su Re2–La3, pppp.
- Verifica (con `--hold-common-tones --double-stops`): I 14 cambi di spazio in 32 s, distanza minima 2 s; II 8 cambi (uno ogni 4 s) nonostante 60 eventi, fino a 4 voci dietro a b. 13; III 25 cambi, uno al secondo, la sezione più agitata; IV 13 cambi. Altezza oltre il cubo in I (-1.28, Re2 grave) e III (+1.11).

## Bozza 3: 72 battute, 4 minuti (10 ottobre)
Richiesta: 4 minuti, 4 sezioni, molto più complessa; doppie corde, armonici, effetti; pulsazione con divisioni diverse (Crane, *Symphony 2*), colori degli accordi di Crane, armonie di Shaw (*Entr'acte*), grandi salti di registro a blocchi (su, giù, destra, sinistra).
- File: `Partiture/quartetto_presentazione_bozza3.musicxml`, script `Partiture/genera_quartetto_bozza3.py` (token: `D3+A3:4` doppia corda, `1/3` terzine, `!h` armonico, `!t` tremolo, `!a` accento, `!p` tenuto, `@sfz`, `^` corona; forcelle `<`, `>`, `<>` per battuta). 4/4, semiminima 72, 240 s esatti. Estensioni verificate.
- I. Risveglio (1–16): armonici e sul tasto, due accordi alla Crane (Re–La–Mi–Fa#, Si–Fa#–Do#–Re; poi Sol–Re–La–Si, Mi–Si–Fa#–Sol) con cambi sfalsati voce per voce; poi i primi blocchi.
- II. Pulsazione (17–36): divisioni diverse per strumento (violino I minima+semiminime, violino II semiminime, viola crome, violoncello terzine), forcelle su ogni battuta; alternanza di accordi colorati e blocchi in ottave; re minore con linea cromatica della viola alla Shaw; arresto improvviso.
- III. Tensione (37–56): re minore in terzine portato (Dm, Si♭, Sol m6, La7♭9), canone a semitoni in tremolo sul pont., cluster in doppie corde su Fa#–Si (avvolgono), col legno battuto, blocchi Do/Si e Fa alto/basso a mezza battuta, climax fff, taglio sfz, pausa generale, armonico e Re2 isolati.
- IV. Coda (57–72): hoquetus pizzicato di ottave (ogni nota da un punto diverso), alternanza di armonici acuti, re minore lento con la viola cromatica, accordo finale in armonici fino al niente.
- **Blocchi in ottave = tensione 0**: tutto il quartetto nel punto della nota (Do x=+1 destra, La#/Si x=-1 sinistra, Fa centro davanti). Blocchi alti e bassi **compatti** (quartetto tutto in alto o tutto in basso): z da -0.38 a +0.38. Con blocchi larghi su quattro ottave lo scarto era la metà. Il limite viene da R3 (Δz = 2(p̄ - p_mid)/p_range): se serve più verticalità, è un parametro di regola da alzare.
- Verifica: I 17 cambi di spazio, intervallo mediano 3.3 s; II 289 attacchi ma 18 cambi (pulsazione ferma nello spazio, blocchi che saltano); III 30 cambi, uno ogni 0.8 s, tensione fino a 1, tutte e 4 le voci dietro; IV 27 cambi.
- Su Atmos la z negativa viene tagliata: i blocchi bassi restano sull'orizzonte. Con i tool ICST (ambisonico) l'emisfero basso è utilizzabile se la sala ha altoparlanti sotto.
