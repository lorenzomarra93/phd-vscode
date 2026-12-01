"""inserisci_note.py -- inserisce i commenti per paragrafo (\\nota{...}) nel paper.

Ogni commento ha tre parti: Spiegazione (cosa dice il paragrafo), Funzionamento
(come funziona cio' che descrive) e Difesa (obiezioni possibili e risposta).
Le note vanno dopo il paragrafo che finisce con la stringa-ancora indicata.
Il testo del paper non viene toccato. Lo script rifiuta di girare due volte.

Uso: python inserisci_note.py
"""

from pathlib import Path

TEX = Path(__file__).resolve().parent.parent / "i3da edit 1 Novembre" / "i3da edit 1 Novembre.tex"

S, F, D = r"\textbf{Spiegazione.} ", r" \textbf{Funzionamento.} ", r" \textbf{Difesa.} "


def nota(sp, fu, di):
    return "\\nota{" + S + sp + F + fu + D + di + "}"


NOTES = []


def add(anchor, sp, fu, di):
    NOTES.append((anchor, nota(sp, fu, di)))


add(r"no listening test has been run." "\n" r"\end{abstract}",
    "L'abstract dice il problema (lo spazio si decide al mix, lontano dalla partitura), il metodo (tre descrittori, tre regole, una calibrazione) e il risultato con i numeri, come chiede il tuo supervisore: un abstract non e' un teaser.",
    "Ogni numero viene dai dati rigenerati con la pipeline corretta: tutte le voci delle dieci triadi nel semipiano frontale; tre voci su quattro dietro a b.~19, dove $t = 0.39$; media di $x$ da $-0.41$ a 0; compressione del 22 per cento; azimut spostati fino a 29\\textdegree. L'uscita e' dichiarata cartesiana: il paper inviato parlava di azimut, elevazione e distanza, ma la pipeline scrive $x, y, z$.",
    "L'ultima frase disinnesca il main~4 prima che qualcuno lo sollevi: il paper dichiara di parlare di geometria. Se ti chiedono che cosa si sente, la risposta e': questo e' un contributo di metodo e di specifica; la verifica percettiva e' il passo successivo, dichiarato.")

add(r"a rule that derives one musical dimension from another.",
    "Apre con il problema e lo attribuisce subito a Dobos. Nel paper inviato la prima frase ricalcava quasi parola per parola l'abstract di Dobos senza citarlo in quel punto: era il rischio piu' delicato dell'introduzione.",
    "Tre mosse. Il problema: lo spazio arriva tardi. Il paradosso: l'ADM rende facile l'automazione, ma la partitura non conta. La proposta: una regola esplicita, la \\emph{formula compositiva}.",
    "La definizione di formula compositiva e' stretta (una regola che deriva una dimensione musicale da un'altra). Nessuno puo' accusare il paper di chiamare composizione qualunque mappatura: lo e' solo se la regola la progetta il compositore.")

add(r"explicit formula. We" "\n" r"extend that move to space.",
    "Genealogia della formula compositiva, da Fux a Xenakis.",
    "Non serve a nobilitare il lavoro. Mostra che derivare una dimensione musicale da un'altra e' un gesto compositivo antico, e il paper lo estende allo spazio. Ho accorciato l'elenco e messo Xenakis in fondo, come caso estremo.",
    "Se un revisore trova l'elenco ornamentale, il punto da tenere e' la frase finale (\\emph{one musical dimension follows from another}): e' la tesi che lega il livello L1 alla tradizione e che regge l'analogia con P\\\"art piu' avanti.")

add(r"keeps it tied to" "\n" r"that material by construction.",
    "I tre paradigmi (manuale, generativo, a regole) e la domanda di ricerca.",
    "La domanda e' posta in forma interrogativa, come suggerisce il tuo supervisore al posto degli \\emph{advance organizers}. Il paradigma a regole sta in mezzo: il compositore scrive le mappature una volta, il sistema le applica a tutta la partitura.",
    "Obiezione tipica: anche un sistema generativo puo' essere trasparente. Risposta: il criterio non e' l'algoritmo, e' la tracciabilita' dalla scelta compositiva al risultato. Nel paradigma a regole ogni posizione si ricostruisce da una formula scritta e da una nota della partitura.")

add(r"so" "\n" r"    that the spatial scene can be regenerated from the score alone." "\n" r"\end{itemize}",
    "I contributi passano da sei a quattro, uno per idea.",
    "Modello a tre livelli; pipeline con le tre regole; calibrazione con il suo costo; caso di studio completamente specificato.",
    "Ogni punto e' verificabile nel testo. Il quarto risponde ai main~1 e~3 (riproducibilita') e promette solo cio' che il paper da' davvero (equazioni, costanti, temporizzazione), non effetti percettivi. Tolta la frase del paper inviato \\emph{spatial tension follows harmonic tension}, che era percettiva.")

add(r"\label{fig:paradigms}" "\n" r"\end{figure}",
    "La figura colloca il lavoro fra manuale e generativo.",
    "L'asse sotto i riquadri va dalla trasparenza compositiva alla scala dell'automazione. Figura invariata.",
    "La didascalia dice cosa resta al compositore (l'autorialita' della mappatura) e cosa guadagna (la scala), senza aggettivi valutativi.")

# --- related work -----------------------------------------------------------
add(r"in the recording, mixing and mastering stages rather than in" "\n" r"composition.",
    "La linea teorica: Wishart, Smalley, Br\\\"ummer, Dobos.",
    "Le citazioni di Br\\\"ummer sono verificate sul PDF (p.~52 e p.~58). Quelle di Dobos sono verificate sul suo testo: lo spazio come quinta qualita' intrinseca della nota, dopo altezza, timbro, durata e intensita', e la frase \\emph{with an overwhelmingly wide margin}.",
    "Br\\\"ummer e' il precedente piu' utile: chiede letteralmente sistemi che implementino regole come agenti software per distribuire e muovere i suoni. Il paper risponde a quella richiesta, e lo puoi dire a voce.")

add(r"of convenient trajectory editing.",
    "Perche' lo spazio entra male nella notazione su pentagramma.",
    "Asimmetria fra il piano altezza--tempo e parametri spaziali continui e multidimensionali; Merlier documenta i limiti dei DAW.",
    "Il paper non dice che la notazione spaziale sia impossibile, dice che e' costosa. E' la premessa per proporre di derivare lo spazio invece di scriverlo.")

add(r"MuseScore-based editor and transmit as OSC to a dedicated rendering" "\n" r"engine.",
    "Le soluzioni storiche, fino a SSMN.",
    "SSMN e' verificato sui due paper dell'ICST: simboli inseriti in un editor basato su MuseScore e inviati via OSC a un motore di rendering dedicato.",
    "A Zurigo SSMN e' di casa (Ellberger, Toro P\\'erez), quindi la differenza va detta con rispetto: SSMN scrive lo spazio, questo lavoro lo deriva. Le due cose sono complementari, non concorrenti.")

add(r"once placed, a symbol behaves identically" "\n" r"whatever the surrounding musical context.",
    "La critica alla logica di inscrizione.",
    "Due argomenti: il doppio lavoro (un secondo strato compositivo parallelo) e il congelamento (un simbolo non reagisce al contesto musicale).",
    "SSMN prevede operazioni sulle traiettorie (ripetizione, scala), quindi qualcuno puo' obiettare che non tutto e' congelato. Ma quelle operazioni agiscono sui simboli spaziali, non leggono armonia o dinamica: l'argomento regge.")

add(r"generates them from the score's existing content," "\n" r"without supplementary notation.",
    "Il DAW come partitura spaziale e la domanda su chi genera le curve.",
    "Chiude la sezione con la lacuna: oggi le curve si disegnano a mano in post-produzione.",
    "La frase finale descrive cosa fa il sistema, senza dire che supera gli altri: genera le curve dal contenuto della partitura, senza notazione aggiuntiva.")

add(r"algorithms whose logic is not exposed at the score level.",
    "Il panorama algoritmico, dal substrato di rendering ai sistemi generativi.",
    "Nuovi precedenti: Kim-Boyle e Normandeau (spazializzazione spettrale) e Yang e von Coler, presentato proprio a I3DA~2023, che mappa descrittori audio estratti in tempo reale sulla geometria dei diffusori.",
    "Citare un paper di I3DA mostra che conosci la comunita' della conferenza e rende netta la differenza: loro leggono il segnale, tu leggi la partitura, dove funzione armonica e forma sono esplicite. E' anche la tua prior art timbro--spazio (memoria del progetto ICST).")

add(r"score, with no patch or parallel spatial program to author.",
    "Perche' nessuno dei quattro approcci basta.",
    "Quattro limiti in quattro frasi. Il substrato e' cieco alla partitura; la mappatura dal segnale legge il suono, non la sua funzione; la composizione assistita richiede programmazione; il generativo nasconde le regole.",
    "La posizione del paper e' stretta e difendibile: regole esplicite su una partitura MusicXML semplice, senza patch parallele. Non pretende di essere migliore in assoluto.")

# --- system architecture ---------------------------------------------------------
add(r"to the renderer, carrying time-varying $(x, y, z)$ coordinates for" "\n" r"each object.",
    "I tre impegni di progetto.",
    "La partitura decide tutto; la regola e' un atto compositivo (con la definizione di regola usata in tutto il paper); ADM-OSC collega motore e renderer.",
    "Tolta la frase del paper inviato secondo cui le regole esprimono gradi di complessita' che l'automazione a mano non puo' raggiungere: non era dimostrata e un revisore poteva contestarla.")

add(r"different reproduction systems~\cite{ebu_audio_types}. As data, the" "\n" r"metadata also lend themselves to analysis and transformation.",
    "Perche' l'audio a oggetti.",
    "I metadati viaggiano separati dal segnale: la scena si adatta a impianti diversi e i metadati si possono analizzare come dati.",
    "La frase e' prudente (\\emph{can be rendered on different systems}), coerente con la sezione dei limiti: adattabile non vuol dire identica su ogni impianto.")

add(r"or, serialized, alongside broadcast streams~\cite{zbyszynski_admosc}.",
    "Perche' l'ADM come formato di scambio.",
    "Corretto un errore del paper inviato: l'ADM non e' il formato canonico del cinema, e copre audio a canali, scene e oggetti. Le forme concrete (XML dentro un file BWF, ADM seriale per lo streaming) sono citate dal paper ADM-OSC presentato a I3DA~2023.",
    "Il paper ADM-OSC di I3DA (L-Acoustics, Radio France, BBC) appoggia le affermazioni sull'industria a una fonte della stessa conferenza, non solo a una pagina GitHub.")

add(r"ADM-OSC, such as Nuendo with its Dolby Atmos renderer, used here, or" "\n" r"SPAT Revolution~\cite{zbyszynski_admosc}.",
    "ADM-OSC come strato di controllo.",
    "Il motore manda posizioni ADM via OSC e lascia il rendering a strumenti che accettano ADM-OSC: Nuendo, usato qui, o SPAT Revolution. Entrambi sono nell'elenco delle implementazioni del paper ADM-OSC.",
    "Ho tolto Ircam Spat: non riceve ADM-OSC in modo nativo (nella tua architettura e' lo strato esteso via OSC proprio). Dirlo davanti a un pubblico tecnico sarebbe stato un punto debole. La citazione di Carpentier non e' piu' usata.")

add(r"updates the panner of the corresponding object, and the updates can" "\n" r"be recorded as standard automation.",
    "Il flusso dalla partitura al renderer.",
    "Analizzatore, motore delle regole, calibrazione opzionale, dispatcher ADM-OSC, panner del DAW.",
    "La calibrazione ora compare anche in Fig.~2, mentre prima mancava: figura e testo dicono la stessa cosa.")

add(r"\label{fig:pipeline}" "\n" r"\end{figure}",
    "Lo schema a blocchi della pipeline.",
    "Aggiunti il blocco della calibrazione e il dispatcher con la sua regola temporale (un messaggio a ogni attacco, tenuto fino al successivo).",
    "La figura risponde da sola a meta' del main~3: si vede dove nasce il flusso e con quale cadenza.")

add(r"post-tonal set theory: pitch class and interval class.",
    "La grandezza centrale e' la tensione armonica $t$.",
    "Passa per due astrazioni della teoria post-tonale: classe di altezze e classe di intervalli.",
    "Niente centro tonale: il metodo vale per musica tonale e non tonale e non dipende da un'analisi armonica interpretativa.")

add(r"pitches of the piece, $p_{\min}$ and $p_{\max}$, anchor R3.",
    "Le grandezze per voce e la risposta al main~2.",
    "Tabella completa delle dinamiche, una voce senza indicazione vale \\emph{mp}, comportamento delle forcelle. Poi la frase chiave: $p_i$ serve a R1 (ordine interno all'accordo), $\\bar p$ serve a R3 (traslazione rigida), nessuna regola mappa la singola voce sull'altezza assoluta.",
    "Due insidie disinnescate. Il paper inviato diceva pianissimo $= 0$ e fortissimo $= 1$, mentre il codice usa 0.25 e 0.875. E le forcelle hanno un target fisso (\\emph{ff} o \\emph{p}): e' una scelta strana, ma ora e' dichiarata, e nel caso di studio non cambia nessun valore.")

add(r"music21~\cite{cuthbert_music21}, which supplies the pitch-class" "\n" r"machinery.",
    "Come si calcola $t$.",
    "Media dei pesi su tutte le coppie di voci, con le ottave contate come zeri, cosi' $t$ resta fra 0 e 1 qualunque sia il numero di voci; con una voce sola $t = 0$.",
    "Il calcolo e' descritto com'e' nel codice, che non usa \\emph{intervalVector} di music21. Contare le ottave come zeri abbassa la tensione delle triadi raddoppiate (0.108 invece di 0.133): un dettaglio che un replicatore deve conoscere.")

add(r"6 & tritone  & 0.85 & augmented fourth \\" "\n" r"\bottomrule" "\n" r"\end{tabular}" "\n" r"\end{table}",
    "I pesi di dissonanza per classe di intervalli.",
    "Tabella invariata rispetto al paper inviato.",
    "La didascalia dice gia' che i pesi sono una scelta compositiva; il paragrafo successivo spiega perche' questi valori (minor~1).")

add(r"$t = 0.39$ (bar~19 in Sec.~\ref{sec:demo}).",
    "Risponde al minor~1: perche' questi valori.",
    "L'ordine coincide con la Series~2 di Hindemith, verificata: quinta e quarta, poi terze e seste, poi seconde e settime, con il tritono a parte in fondo. L'unica differenza e' il tritono, che qui sta subito sotto il semitono. La spaziatura e' una scelta dichiarata, con un effetto verificabile nei dati (triadi intorno a 0.1, b.~19 a 0.39).",
    "La frase dice che l'ordine segue Hindemith, non che i pesi derivano da Hindemith: resta vera anche se li hai scelti a orecchio. \\textbf{Da confermare} che rispecchi la tua intenzione.")

add(r"\textbf{mean MIDI pitch} $\bar p$, used by R3.",
    "Due esempi di calcolo e i descrittori medi.",
    "Do maggiore: 0.13; cluster cromatico: 0.90. Le somme sono esplicite, cosi' il lettore rifa' il conto a mente.",
    "L'invarianza per trasposizione e rivolto vale per $t$, che dipende solo dalle classi di intervalli, ma non per R1. Per questo piu' avanti il paper dice esplicitamente che R1 non e' invariante.")

add(r"contribute" "\n" r"nothing to $t$, $\bar v$ or $\bar p$.",
    "Come si individuano gli eventi.",
    "\\emph{chordify} crea un momento a ogni cambio di voce; i momenti senza note non generano eventi; per ogni parte si guarda quale nota suona (per una doppia corda, la piu' acuta).",
    "Prima questi dettagli mancavano. Sono quelli che servono a chi vuole rifare il lavoro su un'altra partitura (main~1).")

add(r"deterministically and produces the per-voice spatial timeline." "\n" r"\end{itemize}",
    "Il modello L1/L2/L3.",
    "L1: progettazione delle regole (\\emph{patch design}). L2: scrittura della partitura. L3: esecuzione deterministica.",
    "Il revisore l'ha lodato e lo ha chiamato \\emph{rule design}: \\emph{patch design} e \\emph{rule design} sono sinonimi. L'obiezione classica e' che L3 non sia composizione, e infatti il modello non lo dice: compone chi progetta L1 e chi scrive L2; L3 ne e' la conseguenza, come la voce tintinnabuli.")

add(r"tintinnabuli voice (L3) follows mechanically.",
    "Che cosa dimostra il paper e che cosa no.",
    "L1 e' fisso. Tu sei sia il progettista delle regole sia il compositore del caso di studio, in due ruoli distinti; corretto anche il plurale \\emph{authors} del paper inviato.",
    "L'affermazione e' minima e verificabile: la separazione funziona, e una L1 fissa trasforma qualunque partitura in un output deterministico. Non si promette un'interfaccia per altri compositori.")

add(r"$z$ from low to high, with the listener at" "\n" r"the origin.",
    "Le tre regole in serie e il sistema di coordinate.",
    "Ogni regola cambia un attributo (forma, dimensione, altezza); coordinate ADM-OSC, con l'ascoltatore nell'origine.",
    "Dichiarare l'orientamento degli assi e' indispensabile per la riproducibilita': senza, le equazioni non dicono dove sta la sinistra.")

add(r"shape of the voicing. It acts on angle and height only; distance" "\n" r"belongs to R2.",
    "Che cosa fa R1.",
    "Classe di altezze verso direzione, tensione verso forma; nessun termine radiale.",
    "La distanza appartiene solo a R2 per una scelta di progetto del 28 maggio: se anche R1 contraesse il raggio, la vicinanza dovuta alla dissonanza e quella dovuta al forte si confonderebbero.")

add(r"that dwells on some pitch classes leans toward their side, and a" "\n" r"modulation moves the scene.",
    "L'equazione dell'angolo: risposta al main~1.",
    "Interpolazione lineare fra due disposizioni: il semicerchio frontale (divisore 11) e il cerchio intero (divisore 12). Spiegati il perche' dell'11 e il suo prezzo (do e si agli estremi opposti a $t = 0$). Corretto l'errore sulla classe~6, che a $t = 1$ sta esattamente a sinistra, non dietro.",
    "La frase sulla trasposizione anticipa la critica piu' forte: perche' il re dovrebbe stare a destra? Il paper non nasconde che la scena ruota quando si traspone. A voce: ogni classe di altezze ha una direzione stabile, quindi le regioni armoniche diventano regioni spaziali e una modulazione sposta la scena. La calibrazione serve proprio quando questo produce uno sbilanciamento.")

add(r"register of the piece, while this term orders the voices inside it.",
    "L'equazione dell'altezza.",
    "Due termini. Il primo cresce con $t$ e porta fuori dal piano gli accordi dissonanti; lo sfasamento $\\phi k_i$ evita che voci con la stessa classe abbiano lo stesso spostamento. Il secondo (\\emph{octave-rank}) ordina le voci dentro l'accordo, $\\lambda$ per ottava.",
    "$k_i$ e' un indice fisso per strumento. Nel codice attuale coincide con quello del paper solo se suonano tutte le voci, come nel caso di studio. La patch preparata (\\emph{patch\\_pipeline.diff}) lo rende fisso anche con le pause: applicala prima di pubblicare il codice.")

add(r"scaling keeps every direction and the shape of the chord; only its" "\n" r"size and its distance from the listener change.",
    "Dinamica verso distanza.",
    "Scala uniforme intorno all'ascoltatore: $s$ va da 1.15 (\\emph{pppp}) a 0.85 (\\emph{fff}); con \\emph{mp} l'accordo resta dov'e'.",
    "La scala uniforme conserva direzioni e forma, quindi R2 non disturba R1. La debolezza percettiva (un raggio nei metadati non e' una distanza percepita) e' dichiarata nei limiti.")

add(r"unchanged, and with them the azimuths and horizontal distances set by" "\n" r"R1 and R2.",
    "Registro verso altezza.",
    "Traslazione verticale rigida, proporzionale alla distanza della media dell'accordo dal centro del registro del brano. Nel caso di studio va da $-0.38$ a $+0.14$, perche' le medie degli accordi stanno lontane dagli estremi.",
    "La frase \\emph{would rise by 1 only if its mean equalled the highest note} evita l'equivoco del paper inviato, che lasciava credere che R3 usasse tutto l'intervallo da $-1$ a $1$.")

add(r"and R3 can add up to $\pm 1$ to $z$ (see Sec.~\ref{sec:output}).",
    "Le regole possono uscire dal cubo ADM.",
    "R2 porta il raggio fino a 1.15 e R3 aggiunge fino a $\\pm 1$ in $z$; il taglio avviene nel dispatcher.",
    "Il paper inviato dichiarava coordinate normalizzate fra $-1$ e $+1$, ma nei dati $y$ arrivava a 1.07. Ora e' detto prima che qualcuno lo trovi.")

add(r"R3 & $\bar p$ & vertical shift & (\ref{eq:r3}) & none \\" "\n" r"    \bottomrule" "\n" r"  \end{tabular}" "\n" r"\end{table}",
    "Le tre regole con ingressi, azione, equazione e costanti.",
    "Le costanti sono scelte L1, e la didascalia lo dice.",
    "Con la tabella e le equazioni chiunque ricostruisce le posizioni dalla partitura. Ricalcolando indipendentemente tutte e 52 le posizioni, lo scarto dalla pipeline e' dell'ordine di $10^{-16}$.")

add(r"back. A voice that has not yet sounded sits at the origin. Resting" "\n" r"voices do not enter $t$, $\bar v$ or $\bar p$.",
    "Risponde al minor~2.",
    "In pausa l'oggetto resta attivo, la posizione viene tenuta e reinviata, il silenzio sta nello stem; una voce che non ha ancora suonato sta nell'origine; le voci in pausa non entrano nei descrittori.",
    "La pipeline non tocca mai il segnale audio, quindi non puo' mutare nulla: e' una conseguenza dell'architettura, non una dimenticanza.")

add(r"the centre only when the shift would leave $[-1, 1]$. The constraint" "\n" r"is declared once, at L1, and holds for any L2 score.",
    "La calibrazione globale.",
    "Media di $x$ pesata sul tempo di permanenza; poi una traslazione e, solo se serve, una compressione intorno al centro (Eq.~5).",
    "E' l'unico stadio globale. Il paper lo presenta come un vincolo dichiarato una volta, in L1, e garantito per qualunque partitura.")

add(r"Sec.~\ref{sec:results} quantifies the trade.",
    "Risponde al minor~3: che cosa conserva e che cosa altera la calibrazione.",
    "La traslazione conserva le distanze lungo $x$ e l'ordine sinistra--destra, ma cambia gli azimut e le distanze dall'ascoltatore; la compressione accorcia anche le distanze lungo $x$; $y$ e $z$ restano intatti.",
    "Invece di minimizzare, il paper dice che la calibrazione scambia parte degli angoli di R1 e delle distanze di R2 con una garanzia globale. E' la risposta piu' forte possibile, perche' i numeri arrivano nei risultati.")

add(r"when the harmony changes, not on a clock. Smooth transitions would be" "\n" r"a further L1 decision, not a correction of this one.",
    "Risponde al main~3, parte generale.",
    "Un oggetto ADM per voce; indirizzo \\texttt{/adm/obj/n/xyz} piu' larghezza zero; un messaggio per oggetto a ogni attacco; nessuna interpolazione: traiettorie a gradini.",
    "Il gradino e' motivato (l'unita' spaziale e' l'accordo): non e' un limite tecnico ma una decisione, e interpolare sarebbe un'altra decisione L1.")

add(r"stream to its own layout, and a DAW can record it as object" "\n" r"automation.",
    "Il taglio delle coordinate per Atmos.",
    "ADM-OSC ammette valori fra $-1$ e $1$ su tutti gli assi; il dispatcher, scritto per Atmos, taglia $z$ fra 0 e 1.",
    "Dichiararlo e' indispensabile: nel caso di studio 36 posizioni su 52 hanno $z$ negativo. Cosi' si salva anche il claim agnostico: la pipeline resta indipendente dal renderer fino al dispatcher, ed e' il dispatcher a fare la scelta per Atmos.")

# --- case study -----------------------------------------------------------------
add(r"register through the rules of Sec.~\ref{sec:system}, not a formal" "\n" r"evaluation.",
    "Il materiale del caso di studio.",
    "25 battute, 13 accordi in semibrevi sulle battute dispari e pause sulle pari; dieci triadi con un raddoppio ($t$ fra 0.100 e 0.125) e tre accordi piu' tesi (b.~1: 0.23; b.~21: 0.31; b.~19: 0.39).",
    "Dire che l'estratto copre solo la parte bassa della tensione previene la critica che il regime pieno a $t = 1$ non sia mostrato. Dire che l'obiettivo e' qualitativo inquadra correttamente il contributo.")

add(r"\label{fig:descriptors}" "\n" r"\end{figure}",
    "I descrittori accordo per accordo.",
    "Figura rigenerata con le velocita' corrette: \\emph{pp} sulle battute 1--5, \\emph{mp} sulle 7--11. Il paper inviato mostrava una rampa graduale prodotta dal bug della cache di music21. Grafico a gradini, perche' i valori sono tenuti fino all'attacco successivo; le dinamiche hanno etichette musicali sull'asse.",
    "E' la figura su cui si vede l'errore corretto. Se qualcuno la confronta con la versione inviata, la nota a pie' di pagina spiega la differenza.")

add(r"generated timelines are available at \dacompletare{[URL]}.",
    "Risponde al main~3, parte di sessione.",
    "Stem campionati in Nuendo, un oggetto Atmos per strumento (1--4); la pipeline produce 13 posizioni per voce; il dispatcher invia 52 messaggi, parte su \\texttt{/transport/play} e segue l'orologio del computer; deriva stimata sotto i 5~ms su 100~s; clipping di $z$ con le sue conseguenze.",
    "Corretto il punto piu' delicato del paper inviato: diceva MTC, ma l'MTC non e' mai stato usato nel percorso R1$\\to$R2$\\to$R3. I campi rossi (versioni, sistema di ascolto, timeline calibrata o no, URL) vanno riempiti con dati veri. Per pubblicare il codice serve l'autorizzazione del Conservatorio (art.~20 del bando).")

add(r"\label{fig:results}" "\n" r"\end{figure*}",
    "Dalla partitura allo spazio, a b.~1 e b.~19.",
    "Figura rifatta a due colonne: frammenti di partitura con chiavi e armatura (prima b.~19 non le aveva), vista dall'alto con ascoltatore e cerchio unitario, altezze $z$ scritte accanto a ogni voce.",
    "La vista dall'alto rende leggibile cio' che il 3D nascondeva: a b.~1 una voce e' gia' dietro, e a b.~19 i due La stanno nella stessa direzione ad altezze diverse, effetto del termine \\emph{octave-rank}.")

add(r"(65.25) sits near the midpoint, so R3 barely moves it" "\n" r"($\Delta z = +0.03$).",
    "I due accordi di Fig.~4, descritti con i numeri veri.",
    "b.~1: tre voci davanti e la viola appena dietro; R2 allarga del 7.5 per cento; R3 abbassa di 0.35; le altezze dipendono da entrambi i termini di R1. b.~19: tre voci dietro a sinistra; i due La separati solo in altezza; R3 quasi nullo ($+0.03$).",
    "Il paper inviato descriveva b.~1 come un semicerchio frontale bilanciato sul cerchio unitario e diceva che R3 alzava b.~19: entrambe le cose erano false. Ora ogni affermazione corrisponde a una coordinata.")

add(r"\label{fig:positions}" "\n" r"\end{figure}",
    "Tutte le 52 posizioni.",
    "(a) Vista dall'alto, con le cinque posizioni dietro etichettate per battuta. (b) Altezza per accordo, con la fascia sotto il livello dell'orecchio in grigio.",
    "La (b) mostra apertamente cio' che il render Atmos ha perso: tutto cio' che sta nella fascia grigia e' stato reso a $z = 0$. E' trasparenza, non debolezza.")

add(r"ear level, and the voices rise above it from bar~13, where the mean" "\n" r"pitch leaps.",
    "La lettura complessiva della scena.",
    "Solo cinque posizioni dietro, tutte La o Si bemolle, negli unici tre accordi con $t > 0.2$; le triadi restano tutte nel semipiano frontale; R2 cambia solo il raggio; l'altezza segue il registro.",
    "E' il risultato centrale dell'abstract, formulato in modo geometrico e verificabile. Il legame con la tensione e' mostrato dai dati, non affermato.")

add(r"of five). Which invariant prevails is itself an L1 decision; a manual" "\n" r"workflow faces the same trade-off, one automation lane at a time.",
    "Lo sbilanciamento a sinistra e il costo della calibrazione: risposta completa al minor~3.",
    "39 posizioni su 52 a sinistra, media $-0.41$: Sol, La e Si bemolle sono 32 note su 52 e a bassa tensione cadono a sinistra. La calibrazione azzera la media e conserva l'ordine sinistra--destra, ma sposta gli azimut (17\\textdegree{} di mediana, 29\\textdegree{} al massimo) e avvicina le voci di sinistra fino a 0.53. Una rotazione di 42\\textdegree{} conserverebbe le distanze ma porterebbe dietro 7 posizioni invece di 5.",
    "La frase finale trasforma il costo in argomento: il mix manuale ha lo stesso compromesso, ma lo affronta corsia per corsia senza vederlo.")

add(r"\label{fig:calibration}" "\n" r"\end{figure}",
    "Il baricentro $x$ per accordo, prima e dopo.",
    "Rigenerata con i dati corretti (media $-0.41$, compressione 0.78 invece di 0.79); etichette delle medie fuori dal grafico; niente piu' $-0.00$.",
    "La didascalia dice che una sola mappa affine vale per tutti gli accordi, e non piu' correzione uniforme, che poteva far pensare a una semplice traslazione.")

# --- discussion ---------------------------------------------------------------
add(r"composer's work lies in the rule, not in the single event.",
    "Che cosa offre il lavoro sui metadati.",
    "La scena come dato, da analizzare e trasformare; il compositore ragiona sulla forma.",
    "L'analogia con P\\\"art e Xenakis e' dichiarata deliberata, ma limitata a un punto preciso: il lavoro del compositore sta nella regola, non nel singolo evento.")

add(r"and measurable, is part of what rule-based spatialization offers.",
    "La calibrazione come esempio di che cosa aggiunge il lavoro sui dati e di che cosa costa.",
    "Una dichiarazione sostituisce la revisione di ogni corsia di automazione, ma ha conseguenze geometriche.",
    "E' la versione onesta del claim del paper inviato (\\emph{a calibration hand-drawn automation cannot ensure}), che era attaccabile: anche a mano si puo' ricentrare. Il vantaggio vero e' rendere il compromesso esplicito e misurabile.")

add(r"most direct line of future work.",
    "Perche' la tensione armonica, e che cosa viene dopo.",
    "La tensione si riduce a un numero e suggerisce uno spostamento da una disposizione frontale stabile; altri descrittori, anche estratti dall'audio, possono guidare la geometria.",
    "Tolti i termini percettivi (\\emph{instability}, \\emph{image}): la motivazione resta di progetto, non di percezione.")

add(r"hear these configurations as intended, and they are the next step.",
    "I limiti.",
    "Regole fisse; tensione massima 0.39; immagini fantasma instabili ai lati e dietro; raggio di R2 che non equivale a una distanza percepita; clipping di $z$ nel render; nessun test d'ascolto.",
    "La frase finale riporta tutto alla geometria e indica i test percettivi come passo successivo. E' la risposta diretta al main~4, scritta in modo che il resto del paper la rispetti.")

add(r"geometry encodes remains open. The claim made here is narrower: space" "\n" r"can be composed at the level of the rule, before the mix.",
    "La conclusione.",
    "Apertura forte (alla partitura manca solo una regola), riepilogo del metodo, ritorno all'esempio di b.~19 (il tuo supervisore consiglia di riprendere l'esempio concreto), limite percettivo, frase finale.",
    "Il claim finale e' stretto di proposito: lo spazio si puo' comporre al livello della regola, prima del mix. Non dice che si sente meglio; dice dove si puo' decidere.")

add(r"No.~629/2024 (or 630/2024), CUP \ldots.'' Facoltativo: ringraziamento" "\n" r"ai supervisori.]}",
    "Il ringraziamento al finanziamento.",
    "La borsa e' PNRR (DM 629 o 630/2024): la formula del finanziamento NextGenerationEU va inserita nelle pubblicazioni.",
    "Chiedi in segreteria il testo esatto e il CUP; facoltativo il ringraziamento a Biscarini e Pellegrin.")


def main():
    src = TEX.read_text(encoding="utf-8")
    if "\\nota{" + S in src:
        raise SystemExit("le note sono gia' presenti: niente da fare")
    for anchor, note in NOTES:
        n = src.count(anchor)
        if n != 1:
            raise SystemExit(f"ancora trovata {n} volte (serve 1): {anchor[:70]!r}")
        src = src.replace(anchor, anchor + "\n\n" + note, 1)
    TEX.write_text(src, encoding="utf-8")
    print(f"inserite {len(NOTES)} note")


if __name__ == "__main__":
    main()
