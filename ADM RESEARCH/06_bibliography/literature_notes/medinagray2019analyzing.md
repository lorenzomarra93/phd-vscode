---
title: "Analyzing Modular Smoothness in Video Game Music"
authors: "Medina-Gray, E."
year: 2019
venue: "Music Theory Online 25(3)"
doi: "10.30535/mto.25.3.2"
citekey: medinagray2019analyzing
strand: [analitico, compositivo]
tags: [rules-as-composition, narrative-space]
status: letta
pdf: "Versione PDF della rivista ad accesso aperto, https://www.mtosmt.org/issues/mto.19.25.3/mto.19.25.3.medina.gray.pdf ; scaricata e letta per intero il 28 dic 2026 (giro della sera). MTO non ha pagine: si cita per paragrafo, [n]. Gli esempi interattivi (mappe, video, rubriche come Example 2-3) sono sul sito e non tutti nel PDF."
related: ["[[heikkila2026sound]]", "[[dibben2026listening]]", "[[huron2001tone]]"]
---

# Medina-Gray 2019, la continuità fra moduli nella musica dei videogiochi

*Nota dell'agente (28 dic 2026, sera, cap. 1). Testo letto per intero. Citazioni per paragrafo [n], come si usa per MTO.*

## In una frase
Un metodo per analizzare se due moduli musicali di un videogioco, quando il gioco li accosta o li sovrappone, si fondono ("smoothness") o restano separati ("disjunction"), con cinque aspetti (metro, timbro, altezze, volume, bruschezza), due rubriche e un calcolo delle probabilità su tutte le giunture possibili; esempi da *The Legend of Zelda: The Wind Waker* e *Portal 2*.

## Tesi / risultato centrale
La musica dei giochi è fatta di moduli e di regole che li attivano: "distinct musical modules are stored in a game's code along with rules for how those modules can be triggered and modified during gameplay" [4]. Ogni partita è una realizzazione diversa dello stesso sistema [4-5]. L'analisi guarda le giunture, in successione o in sovrapposizione [10], e le giudica con criteri presi dalla percezione: smoothness e disjunction sono "similar to integration and segregation of sonic events in auditory streaming (Bregman 1990)" [11]. Per il timbro la regola è semplice: strumenti in comune danno continuità, nessuno strumento in comune dà separazione [23-25]. La giuntura in successione si giudica su una finestra fissa, "the one clock-second after the seam" contro "the five seconds before the seam" [16]. Poiché le giunture possibili sono moltissime, l'analisi le enumera tutte con programmi in Python e music21, a passi di sedicesimo [39], e riporta percentuali (fra oceano e isola: 13 % di forte continuità delle altezze, 57 % lieve, 30 % forte separazione [38]). Né continuità né separazione sono un pregio in sé: la separazione può segnare un cambio di luogo o di stato del gioco [13, 40].

## Cosa citare (e dove nella mia tesi)
- "Smoothness and disjunction here are neutral qualities that describe two modules' real-time connectedness, similar to integration and segregation of sonic events in auditory streaming (Bregman 1990)." [11] → §1.1 e di lato §5.2: nella musica applicata interattiva la domanda "uno o molti" (fusione o separazione di flussi) è già un criterio d'analisi, ma riguarda il tempo e i moduli, non lo spazio.
- "this musical disjunction is the only indication that a player has crossed the boundary between ocean and island, since the game provides no other cues (visual, aural, or tactile) to mark this boundary. In short, the musical disjunction is entirely responsible for defining the game's virtual landscape in this case." [40] → §1.1, di lato §6.1: la musica definisce un confine dello spazio del gioco. È un caso di freccia dal suono allo spazio, anche se lo spazio qui è la geografia del gioco, non la posizione dei suoni.
- Sulla colonna sonora pubblicata di *Portal 2*: il disco "treats the modules as freely equivalent stems in a mix, that is, as material for arrangement into a larger (and fixed) aesthetic whole", mentre nel gioco le regole tengono separati i livelli [58] → §1.1, accanto a Dibben 2026: gli stem come materiale da mix, contro le regole che decidono come i materiali stanno insieme.
- La finestra "5+1 seconds", motivata con la memoria a breve termine (Snyder 2009) [16] → di lato §5.4: un esempio di finestra d'analisi fissata e dichiarata, da confrontare con le finestre dei descrittori.
- "Although tailored to video game music [...] this approach may also productively inform analyses of other modular music outside of video games" [59] → §1.3: il metodo si offre ad altre musiche modulari.

## Metodo riusabile
Tre cose. (1) Le rubriche (Example 2-3): ogni aspetto ha una scala da forte continuità a forte separazione, con criteri espliciti, e una riga vuota per aspetti aggiuntivi [18, 32]. Lo spazio (posizione, distanza, ampiezza) potrebbe entrare come sesto aspetto: Medina-Gray non lo considera. (2) Il calcolo su tutte le giunture possibili, a passi regolari, con le percentuali [37-39]: è lo stesso tipo di risposta che serve alla tesi quando una regola produce molte realizzazioni (le opzioni v3g, le varianti del pannello). (3) L'approccio "black box": ricostruire il sistema da ripetute prove di gioco quando il codice non è accessibile [9]; utile come termine per descrivere come un ascoltatore o un valutatore ricostruisce le regole della tesi senza il codice (bando, art. 20).

## Come si collega al mio lavoro
Il cap. 1 parla della musica applicata in generale: qui c'è il caso in cui la musica è già fatta di regole. I criteri di fusione e separazione di Medina-Gray sono gli stessi che la tesi usa per lo spazio (Bregman), ma applicati a metro, timbro, altezza e volume; lo spazio manca dalla rubrica. La nota a piè di pagina 8 mostra che i trigger dipendono "to the location of the virtual camera, rather than Link's position" [n. 8]: la posizione è un comando per la musica, mai una sua proprietà. Con [[heikkila2026sound]] conferma che negli studi sulla musica dei giochi lo spazio non è una variabile; con [[dibben2026listening]] condivide la critica agli stem trattati come materiale da distribuire.

## Gap / limiti (spazio che lascio io)
- Lo spazio non è fra gli aspetti: nessuna posizione, distanza o ampiezza dei moduli, anche se l'analisi di *Portal 2* parla di "motions through a virtual space" [58].
- Il timbro è ridotto all'identità degli strumenti, con un rinvio generico alle componenti del timbro per i suoni senza strumento [25]; nessun descrittore.
- Le soglie (50 ms per l'allineamento [21], classi d'intervallo per la consonanza [29]) sono dichiarate ma non verificate con ascolti; l'autrice dice che il metodo non modella esperienze universali [14].
- Solo due giochi, scelti per illustrare, non un corpus [60].

## Bibliografia utile da inseguire
- Summers 2016, *Understanding Video Game Music* (analytical play), non cercato.
- Collins 2008b, *Game Sound* (in `tesi.bib` come `collins2008game`).
- Nick Collins 2008, *The Analysis of Generative Music Programs* (*Organised Sound* 13(3)), per l'approccio black box: non cercato.
- Hoffert 2007, *Music for New Media* (sette elementi di contrasto), non in `tesi.bib`.
- Medina-Gray 2014, 2016, 2017 (lavori precedenti sulla modularità), non cercati.
- Huron 2006, *Sweet Anticipation*; Bregman 1990 (in `tesi.bib`).

## Note dell'agente (28 dic 2026)
Letto per intero il PDF della rivista, testo estratto con pdftotext. Citazioni copiate dal testo estratto, ricucendo le parole spezzate a fine riga; i segni musicali (♯, ♭) si perdono nell'estrazione e non compaiono nelle citazioni scelte. I collegamenti con lo spazio e con la tesi sono miei.
