"""commenta_vecchio.py -- aggiunge i problemi come commenti visibili alla copia del paper inviato.

Crea "i3da v1 commentato/i3da v1 commentato.tex" a partire da paper.tex (che resta intatto):
- nel preambolo carica todonotes e definisce quattro tipi di commento:
    \\revisore{titolo}{testo}  azzurro  commento del revisore, nel punto che cita
    \\critico{titolo}{testo}   rosso    errore che cambia un risultato o un'affermazione
    \\medio{titolo}{testo}     arancio  imprecisione che un lettore attento trova
    \\minore{titolo}{testo}    giallo   forma, stile, riferimenti
- dopo \\maketitle mette l'elenco di tutti i commenti con la pagina;
- inserisce ogni commento dopo il paragrafo che finisce con la stringa-ancora.
Il testo del paper non cambia.
"""

from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
SRC = BASE / "paper.tex"
OUT = BASE / "i3da v1 commentato" / "i3da v1 commentato.tex"

PREAMBLE = r"""
% --- commenti di revisione (1 novembre 2026) --------------------------
\usepackage[textsize=scriptsize,colorinlistoftodos]{todonotes}
\newcommand{\commento}[3]{\todo[inline,color=#1,caption={#2}]{\scriptsize\textbf{#2.} #3}}
\newcommand{\revisore}[2]{\commento{cyan!22}{REVISORE -- #1}{#2}}
\newcommand{\critico}[2]{\commento{red!25}{CRITICO -- #1}{#2}}
\newcommand{\medio}[2]{\commento{orange!30}{MEDIO -- #1}{#2}}
\newcommand{\minore}[2]{\commento{yellow!40}{MINORE -- #1}{#2}}
"""

HEADER = r"""

\listoftodos[Commenti di revisione]

\minore{Legenda}{Copia commentata del paper inviato (I3DA 2026, n.~16), testo invariato. Azzurro: commento del revisore nel punto che cita. Rosso: errore che cambia un risultato o un'affermazione. Arancio: imprecisione che un lettore attento trova. Giallo: forma, stile, riferimenti. Ogni commento dice dove il problema e' risolto nella versione \emph{i3da edit 1 Novembre}.}

\minore{Stile in tutto il testo}{50 em-dash (\texttt{---}), il segnale piu' forte di testo generato; ortografia mista (organised, realised accanto a spatialization); sei punti di contributo per un estratto di 13 accordi. Nella versione 1 Novembre: zero em-dash, ortografia uniforme, quattro contributi.}
"""

COMMENTS = []  # (anchor, text, position) position: "after" | "before"


def add(anchor, text, where="after"):
    COMMENTS.append((anchor, text, where))


# --- abstract ----------------------------------------------------------------------
add(r"\end{abstract}", r"""\medio{Abstract}{(1) Dice che la pipeline produce parametri ADM-OSC \emph{azimuth, elevation, distance}, ma l'uscita e' cartesiana, \texttt{/adm/obj/n/xyz}. (2) Elenca \emph{dynamics and harmonic features} e dimentica il registro, che guida R3. (3) Manca il risultato centrale, che il supervisore chiede sempre: nessun numero. (4) \emph{The rules operate across several levels} e' vago. Versione 1 Novembre: abstract riscritto con risultati e limiti (geometria, non percezione).}""")

# --- introduction -------------------------------------------------------------------
add(r"musical dimension from another).", r"""\medio{Parafrasi di Dobos senza citazione}{La prima frase e la proposta (\emph{treat space as a compositional element}) ricalcano quasi parola per parola l'abstract di Dobos [13]: \emph{usually applied during music production; after the music creation but before the exhibition (performance or playback) phases, with spatial decisions typically made during the mixing process, often in absence of a spatial-musical concept}. Qui non c'e' citazione. Versione 1 Novembre: attribuita esplicitamente (\emph{As Dobos observes}) e riformulata.}""")

add("    reproducible ADM-OSC output from notation alone.\n\\end{itemize}", r"""\revisore{Main 4 (claim percettivi)}{Il revisore chiede cautela percettiva in tutto il paper. Qui \emph{spatial tension follows harmonic tension} e' un'affermazione percettiva, mai verificata con un ascolto. Inoltre \emph{reproducible ... from notation alone} non e' vero finche' la cache di music21 cambia i risultati (vedi Fig.~3). Versione 1 Novembre: contributi in linguaggio geometrico, quattro invece di sei.}""")

# --- related work ---------------------------------------------------------------------
add("absent from the\ncomposition phase.", r"""\minore{Dobos parafrasato in modo impreciso}{Dobos indica come qualita' intrinseche della nota \emph{pitch, timbre, duration and loudness} e propone lo spazio come quinta; scrive che le tecnologie spaziali sono usate \emph{in the recording, mixing and mastering stages}, non solo in \emph{mixing and mastering}. Versione 1 Novembre: parafrasi allineata al testo.}""")

add("internal logic is not exposed at the\nscore level.", r"""\minore{Manca la prior art segnale$\to$spazio}{Mancano i sistemi che derivano lo spazio dal suono: spazializzazione spettrale (Kim-Boyle 2008, Normandeau 2009) e Yang e von Coler, \emph{Autogenous spatialization for arbitrary loudspeaker setups}, presentato proprio a I3DA 2023. Sono il confronto piu' naturale: loro leggono il segnale, questo lavoro legge la partitura. Versione 1 Novembre: aggiunti in II-C.}""")

# --- system architecture ---------------------------------------------------------------
add("gestures from a single rule layer.\n\\end{itemize}", r"""\minore{Affermazione non dimostrata}{\emph{able to express degrees of complexity that hand-drawn automation cannot reach}: il paper non lo dimostra, e chiunque puo' disegnare a mano una curva complessa. Versione 1 Novembre: frase tolta.}""")

add(r"in broadcast, ADM BWF or XML files in the studio~\cite{adm_osc}.", r"""\minore{ADM e cinema}{(1) L'ADM non e' \emph{the canonical metadata format ... in broadcast and cinema}: copre audio a canali, scene e oggetti, e il cinema usa l'Immersive Audio Bitstream (SMPTE ST 2098-2). (2) Le affermazioni sull'industria sono appoggiate a una pagina GitHub [26]. Versione 1 Novembre: descrizione corretta e citazione del paper ADM-OSC presentato a I3DA 2023 (Zbyszynski et al.).}""")

add(r"Atmos Renderer or Ircam Spat~\cite{carpentier_spat}.", r"""\minore{Ircam Spat e ADM-OSC}{Ircam Spat non riceve ADM-OSC in modo nativo (nella tua architettura e' lo strato esteso via OSC proprio). Le implementazioni ADM-OSC note sono Nuendo, SPAT Revolution, L-ISA e altre. Versione 1 Novembre: \emph{Nuendo with its Dolby Atmos renderer, used here, or SPAT Revolution}.}""")

add("  \\label{fig:pipeline}\n\\end{figure}", r"""\minore{Fig.~2 senza calibrazione}{Lo schema non contiene lo stadio di calibrazione globale, che pure e' un contributo dichiarato, ne' la cadenza del dispatcher. Versione 1 Novembre: aggiunti i blocchi calibrazione e dispatcher (un messaggio a ogni attacco).}""")

add(r"precomputed over all active voices to anchor that mapping.", r"""\revisore{Main 2 (altezza della singola voce o media)}{Il revisore nota che qui si dice che R3 mappa l'altezza di \emph{ogni voce}, mentre in III-D R3 e' una traslazione rigida sulla media dell'accordo. E' un errore vero, localizzato in questa frase: $p_i$ serve a R1 (termine octave-rank, ordine interno all'accordo), $\bar p$ serve a R3. Versione 1 Novembre: frase esplicita, \emph{No rule maps the pitch of a single voice directly to its absolute height}.}

\medio{Dinamiche e forcelle non specificate}{(1) Non sono dati i valori delle dinamiche: nel codice pp $= 0.25$, p $= 0.375$, mp $= 0.5$, mf $= 0.625$, f $= 0.75$, ff $= 0.875$, fff $= 1$. (2) \emph{ramps linearly across hairpins}: nel codice la rampa va sempre verso un target fisso (ff per il crescendo, p per il diminuendo), qualunque sia la dinamica scritta dopo. Versione 1 Novembre: entrambe le cose dichiarate.}""")

add(r"weighting expresses a different harmonic sensibility.", r"""\revisore{Minor 1 (perche' questi pesi)}{Il revisore accetta che i pesi siano una scelta compositiva, ma chiede una frase sul perche' di questi valori. Versione 1 Novembre: l'ordine coincide con la Series 2 di Hindemith (quinta e quarta, terze e seste, seconde e settime; il tritono, che Hindemith mette a parte, qui sta subito sotto il semitono); la spaziatura rende $t$ sensibile soprattutto agli intervalli stretti. Da confermare che sia la tua motivazione.}""")

add(r"chord-level aggregates.", r"""\minore{Casi limite non dichiarati}{Per rifare il lavoro su un'altra partitura mancano quattro comportamenti del codice: con una sola voce $t = 0$; una doppia corda conta come la nota acuta; una voce senza dinamica vale mp ($0.5$); i momenti di \emph{chordify} senza note non generano eventi. Versione 1 Novembre: dichiarati.}""")

add("deterministic spatial output from any L2\nscore.", r"""\minore{Autore singolo}{\emph{designed by the authors}: l'autore e' uno solo. Versione 1 Novembre: \emph{we designed the rules ... the composer, who is also the author, acts at L2 only}.}""")

add(r"chord---consonance stays gathered in front, dissonance wraps around.", r"""\revisore{Main 1 (equazioni di R1)}{Il revisore chiede equazioni, tabella o pseudocodice per il blend angolare e lo spostamento verticale: qui la regola e' solo qualitativa. Le equazioni esistono nel codice (\emph{paper\_rules.py}). Versione 1 Novembre: Eq.~(1)--(5), costanti in Tabella II, definizione di $k_i$; la reimplementazione indipendente riproduce l'output con scarto $10^{-16}$.}

\medio{La classe 6 non va dietro}{A $t = 1$ la classe 6 ha $\theta = \pi$, cioe' $y = 0$: sta esattamente a sinistra, non dietro. Dietro vanno solo le classi 7--11. Versione 1 Novembre: corretto.}

\minore{Divisore 11 contro 12}{Il layout frontale divide per 11, il cerchio per 12: non e' detto. Con 11 la classe 11 cade esattamente a $\pi$ (l'arco e' usato tutto), ma do e si, un semitono, finiscono agli estremi opposti. Versione 1 Novembre: spiegato in una frase, insieme al fatto che R1 non e' invariante per trasposizione.}""")

add(r"registers vertically as well as angularly.", r"""\critico{Indice di fase alfabetico}{\emph{depends on its pitch class and on its position within the chord} si legge come posizione registrale. Nel codice il termine e' $t\,\sin(2\theta_i + 0.7\,i)$, con $i$ l'indice della voce fra quelle \emph{attive}, ordinate alfabeticamente (cello, viola, violin\_1, violin\_2). Quindi permutare le parti nel file cambia la geometria, e una pausa reindicizza le altre voci (con la viola in pausa, $z$ del violino II passa da $-0.355$ a $-0.138$). Nel caso di studio suonano sempre tutte e quattro, quindi i numeri non cambiano. Versione 1 Novembre: $k_i$ fisso per strumento; patch pronta in \emph{patch\_pipeline.diff}.}""")

add(r"different geometries within the same qualitative regime.", r"""\revisore{Main 4 (linguaggio percettivo)}{\emph{the harmonic instability now reads as spatial instability}, \emph{octave doublings separate cleanly}: sono affermazioni percettive, non verificate. Inoltre \emph{the relative amplitudes ... are calibrated} non dice quali siano le ampiezze (0.7 rad, 0.3). Versione 1 Novembre: paragrafo sostituito dalle equazioni e dalla Tabella II con le costanti.}""")

add("survives untouched---only its distance\nchanges.", r"""\medio{pianissimo $= 0$, fortissimo $= 1$: falso}{Nel codice pp vale 0.25 e ff 0.875; $\bar v = 1$ e' fff, $\bar v = 0$ e' pppp. Il caso di studio stesso, piu' avanti, scrive ff $= 0.875$: contraddizione interna. Manca anche l'equazione, $s = 1 + 0.3\,(0.5 - \bar v)$. Versione 1 Novembre: Eq.~(3) e valori corretti.}""")

add(r"R1 and R2 are unchanged.", r"""\medio{R3: intervallo e prossimita'}{(1) \emph{the piece's full pitch range maps to} $[-1, +1]$ e' vero come formula, ma le medie degli accordi stanno lontane dagli estremi: nel caso di studio lo spostamento va da $-0.38$ a $+0.14$. (2) \emph{proximity ... unchanged}: una traslazione verticale cambia la distanza 3D dall'ascoltatore; restano invariati azimut e distanza orizzontale. Manca l'equazione. Versione 1 Novembre: Eq.~(4) e precisazioni.}""")

add("engine holds it at its last computed\n$(x, y, z)$.", r"""\revisore{Minor 2 (pause)}{Il revisore chiede se, durante una pausa, l'oggetto audio sia silenzioso, mutato o attivo. Risposta: resta attivo e la posizione continua a essere inviata; il silenzio sta nello stem, perche' la pipeline non tocca mai il segnale. Va detto anche che una voce mai suonata sta nell'origine, e che nel caso di studio ogni battuta pari e' una pausa. Versione 1 Novembre: paragrafo completo.}""")

add(r"hand-drawn automation cannot ensure.", r"""\medio{Cosa conserva davvero la calibrazione}{\emph{so the consonance-in-front and register-to-height semantics survive}: vero per $y$ e $z$. Ma la traslazione e la compressione di $x$ cambiano azimut (R1) e distanze dall'ascoltatore (R2). \emph{hand-drawn automation cannot ensure} e' attaccabile: anche a mano si puo' ricentrare una scena. Versione 1 Novembre: compromesso dichiarato e quantificato; il vantaggio e' renderlo esplicito e misurabile.}""")

add(r"drives any compliant system.", r"""\critico{z tagliata a [0, 1] per Atmos}{Il dispatcher del percorso R1$\to$R2$\to$R3 (\emph{OscScheduler}) taglia $x$ e $y$ a $[-1, 1]$ e $z$ a $[0, 1]$. Nel caso di studio 36 posizioni su 52 hanno $z < 0$ (23 delle 24 delle battute 1--11), quindi in Atmos sono state rese all'altezza dell'orecchio. Le figure mostrano una geometria che il render non ha mai riprodotto. Versione 1 Novembre: dichiarato nell'Output Layer, nel caso di studio e nei limiti.}

\medio{Coordinate fuori dal cubo}{\emph{with coordinates normalised to} $[-1, +1]$: falso. R2 porta il raggio fino a 1.15; nei dati $x$ arriva a $-1.075$ e $y$ a $+1.075$ (12 valori fuori, prima della calibrazione). Versione 1 Novembre: dichiarato che le regole possono uscire dal cubo e che taglia il dispatcher.}

\revisore{Main 3 (dettagli ADM-OSC)}{Qui mancano frequenza dei messaggi e strategia fra un evento e l'altro. Risposta: un messaggio per oggetto a ogni attacco, quattro ogni 8 s, 52 in tutto; nessuna interpolazione; il renderer tiene la posizione (traiettorie a gradini, motivate dall'accordo come unita' spaziale). Versione 1 Novembre: Output Layer riscritto.}""")

# --- case study ---------------------------------------------------------------------------
add(r"Section~\ref{sec:system}---rather than a formal evaluation.", r"""\minore{Struttura dell'estratto non detta}{Non si dice che ogni battuta dispari e' un accordo in semibrevi e ogni battuta pari una pausa (tredici accordi, 8 s fra un attacco e l'altro, 4 s di suono). E' rilevante per le pause (minor 2) e per i pesi temporali della calibrazione. Inoltre 10 accordi su 13 sono triadi con un raddoppio ($t$ fra 0.100 e 0.125). Versione 1 Novembre: descritto.}""")

add("  \\label{fig:descriptors}\n\\end{figure}", r"""\critico{Velocita' degli eventi 2--6 sbagliate (bug della cache di music21)}{La partitura ha pp a b.~1 e mp a b.~7, nessun crescendo. Il pannello centrale mostra invece una rampa 0.25$\to$0.292$\to$0.333$\to$0.375 e poi 0.375 fino a b.~11. Causa: quando music21 ricarica la partitura dalla sua cache, dopo \emph{chordify} il diminuendo di b.~25 risulta all'offset 0; la pipeline genera una rampa fantasma pp$\to$p (target fisso del diminuendo) che copre il mp. I valori corretti sono 0.25, 0.25, 0.5, 0.5, 0.5 (prima esecuzione, o \emph{forceSource=True}). Cambiano le posizioni degli eventi 2--6, Fig.~5 e Fig.~6 (compressione 0.778 invece di 0.790). La riproducibilita' verificata a maggio era solo apparente: deterministica a cache fissata. Versione 1 Novembre: dati rigenerati, figura rifatta, nota a pie' di pagina, patch.}""")

add(r"Dolby Atmos renderer in Nuendo decodes to the monitoring layout.", r"""\critico{MTC dichiarato, mai usato}{\emph{the dispatch slaved to the DAW transport over MIDI Time Code (MTC)}: falso per il percorso R1$\to$R2$\to$R3. \emph{send\_adm\_osc.py} parte sul messaggio \texttt{/transport/play} di Nuendo e poi segue l'orologio del computer. L'MTC esiste solo in \emph{mtc\_sync.py}, che usa le vecchie regole JSON, e non e' mai stato provato end-to-end. Versione 1 Novembre: descrizione corretta, piu' la stima della deriva (circa 5 ms su 100 s).}

\revisore{Main 3 (Nuendo, renderer, layout)}{Il revisore chiede versione e configurazione di Nuendo e del renderer e il layout di ascolto: qui c'e' solo \emph{the monitoring layout}. Versione 1 Novembre: oggetti 1--4 e numero di messaggi; versioni, sistema di ascolto e timeline inviata come segnaposto rosso da riempire con i dati veri.}

\minore{Codice non disponibile}{Nessuna frase sulla disponibilita' di codice, partitura e timeline: e' la risposta piu' forte ai main 1 e 3. Attenzione all'art.~20 del bando: serve l'autorizzazione del Conservatorio per pubblicare il codice. Versione 1 Novembre: segnaposto per l'URL.}""")

add(r"contribution of R2 and R1.", r"""\critico{b.~1 non e' l'accordo meno teso}{\emph{the two chords with the highest and lowest harmonic tension}: b.~1 ha $t = 0.225$, mentre dieci accordi stanno fra 0.100 e 0.125. b.~1 e' l'accordo d'apertura (un sol minore settima), non il minimo.}

\critico{b.~1 non e' un semicerchio frontale sul cerchio unitario}{La viola (Si bemolle 3) e' gia' dietro ($y = -0.27$); il raggio e' 1.075 (R2 con pp), non 1; tutte e quattro le voci stanno sotto il piano ($z$ da $-0.97$ a $-0.10$), perche' R3 abbassa l'accordo di 0.35. Quindi non \emph{close to the equatorial plane}. Versione 1 Novembre: descrizione con le coordinate vere.}

\medio{R3 non alza b.~19}{\emph{R3 shifts the whole chord upward}: $\Delta z = +0.035$, quasi nullo, perche' la media dell'accordo (65.25) sta vicino al centro del registro (64.5). E' piu' alto di b.~1 di 0.38, ma non perche' R3 lo sposti in alto.}

\minore{Risultati tautologici}{\emph{no two events share the same geometry} e, per b.~15, \emph{azimuthal geometry is unchanged, confirming the independent contribution of R2 and R1}: sono vere per costruzione (la scala uniforme non cambia gli angoli). Sono verifiche dell'implementazione, non risultati. Versione 1 Novembre: tolte o riformulate.}""")

add("  \\label{fig:results}\n\\end{figure}", r"""\medio{Fig.~4: didascalia e leggibilita'}{(1) \emph{the two extreme events} e \emph{balanced frontal semicircle on the unit circle} sono false (vedi sopra). (2) Il frammento di b.~19 non ha chiavi, armatura e nomi degli strumenti: le altezze non si leggono. (3) I grafici 3D non hanno etichette sugli assi, quindi non si capisce dove sia il davanti. Versione 1 Novembre: figura a due colonne con partiture complete, vista dall'alto e altezze $z$ scritte accanto alle voci.}""")

add(r"leftward lean ($x < 0$) across most events.", r"""\critico{b.~19 non e' l'unica con voci dietro}{\emph{bar 19 alone reaches the rear hemisphere}: falso. Le posizioni con $y < 0$ sono cinque, cioe' le tre di b.~19 piu' un Si bemolle a b.~1 (viola) e uno a b.~21 (violino II): sono gli unici tre accordi con $t > 0.2$. Versione 1 Novembre: corretto, ed e' un risultato piu' interessante.}""")

add("  \\label{fig:scatter}\n\\end{figure}", r"""\medio{Fig.~5}{Didascalia con la stessa affermazione falsa (\emph{bar 19 alone reaches the rear}); etichetta dell'asse $z$ tagliata; colore per tempo poco leggibile. Versione 1 Novembre: vista dall'alto con le cinque posizioni dietro etichettate, piu' l'altezza per accordo con la fascia sotto l'orecchio, cioe' quella tagliata nel render.}""")

add(r"at L1 and enforced deterministically for any L2 score.", r"""\medio{Rear-left: falso}{\emph{pitch classes with pc} $\geq 6$\emph{, which map to the rear-left semicircle}: a bassa tensione ($t \approx 0.1$) Sol, La e Si bemolle cadono a sinistra ma \emph{davanti} (il Si bemolle a 88\textdegree, praticamente di lato). Sono 32 note su 52. Versione 1 Novembre: corretto.}

\revisore{Minor 3 (la calibrazione altera distanze e azimut?)}{Il revisore chiede se shift e rescale cambiano in modo musicalmente rilevante le distanze fra oggetti o le relazioni azimutali. Risposta: si'. Conservano l'ordine sinistra--destra, $y$ e $z$; ma gli azimut si spostano di 17\textdegree{} in mediana (29\textdegree{} al massimo), le voci di sinistra si avvicinano fino a 0.53 e l'asse $x$ e' compresso del 22 per cento. Una rotazione di 42\textdegree{} conserverebbe le distanze ma porterebbe dietro 7 posizioni invece di 5. Versione 1 Novembre: tutto dichiarato con i numeri.}

\medio{Numeri dai dati con il bug}{Media $-0.41$ (corretta: $-0.409$, uguale arrotondata), fattore 0.79 (corretto: 0.778). Versione 1 Novembre: 0.78, cioe' compressione del 22 per cento.}""")

add("  \\label{fig:calibration}\n\\end{figure}", r"""\minore{Fig.~6}{Legenda con \emph{mean (cal.) = -0.00}; la didascalia \emph{The correction is uniform across all events} fa pensare a una traslazione, ma e' una mappa affine (traslazione piu' compressione). Versione 1 Novembre: figura rigenerata e didascalia corretta.}""")

# --- discussion, limits, conclusion ---------------------------------------------------------
add("across a large number of values at\nonce.", r"""\minore{Il costo della calibrazione}{La discussione presenta la calibrazione solo come vantaggio. Il punto piu' forte e' il contrario: rendere esplicito e misurabile un compromesso che il mix manuale affronta senza vederlo. Versione 1 Novembre: paragrafo riscritto in questo senso.}""")

add(r"important and necessary step before any perceptual claim can be made.", r"""\revisore{Main 4 (limiti coerenti con i claim)}{Il revisore approva questa sezione e chiede che tutto il paper la rispetti. Mancano due limiti: il clipping di $z$ nel render Atmos, e il fatto che il raggio scritto da R2 non e' una distanza percepita senza un modello di distanza (livello, riverbero). Manca anche che l'estratto arriva solo a $t = 0.39$. Versione 1 Novembre: aggiunti.}""")

add(r"rather than added as a final gesture once the music is finished.", r"""\minore{Conclusione e ringraziamenti}{(1) \emph{these results demonstrate the central idea}: con un solo estratto e nessun ascolto, \emph{demonstrate} e' forte. (2) Manca una sezione Conclusion vera. (3) Manca il ringraziamento al finanziamento: la borsa e' PNRR (DM 629 o 630/2024) e la formula NextGenerationEU e' obbligatoria nelle pubblicazioni. Versione 1 Novembre: conclusione con claim stretto, piu' un segnaposto per il ringraziamento.}""")

add("\\bibliographystyle{IEEEtran}", r"""\minore{Riferimenti}{[2] SMPTE ST 2098-2 e' l'Immersive Audio Bitstream, non \emph{Dolby Atmos}; [15] \emph{Terretektorh} e' registrato come atti di convegno (\emph{in Score}); [26] ADM-OSC citato solo come GitHub, mentre esiste il paper di I3DA 2023. Versione 1 Novembre: voci corrette, piu' cinque riferimenti nuovi (Hindemith, Kim-Boyle, Normandeau, Yang e von Coler, Zbyszynski et al.).}""", where="before")


def main():
    src = SRC.read_text(encoding="utf-8")
    anchor_pre = r"\usetikzlibrary{arrows.meta, positioning}"
    assert src.count(anchor_pre) == 1
    src = src.replace(anchor_pre, anchor_pre + "\n" + PREAMBLE, 1)
    assert src.count(r"\maketitle") == 1
    src = src.replace(r"\maketitle", r"\maketitle" + HEADER, 1)
    for anchor, text, where in COMMENTS:
        n = src.count(anchor)
        if n != 1:
            raise SystemExit(f"ancora trovata {n} volte (serve 1): {anchor[:70]!r}")
        if where == "after":
            src = src.replace(anchor, anchor + "\n\n" + text + "\n", 1)
        else:
            src = src.replace(anchor, text + "\n\n" + anchor, 1)
    OUT.write_text(src, encoding="utf-8")
    print(f"scritto {OUT.name}: {len(COMMENTS)} punti di commento")


if __name__ == "__main__":
    main()
