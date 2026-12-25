---
title: "Pursuing Listeners’ Perceptual Response in Audio-Visual Interactions – Headphones vs Loudspeakers: A Case Study"
authors: "Mróz, Bartłomiej; Kostek, Bożena"
year: 2022
venue: "Archives of Acoustics 47(1), pp. 71-79"
citekey: mroz2022pursuing
strand: [percettivo]
tags: [binaural, perceptual-eval, phantom-imaging]
status: letto
pdf: "https://journals.pan.pl/Content/122950/PDF/aoa.2022.140733.pdf (PDF dell'editore, rivista ad accesso aperto, CC BY-SA 4.0; scaricato il 25 dic 2026). Letto per intero il 25 dic 2026, bibliografia esclusa. Le pagine citate sono quelle stampate (pp. 71-79)."
related: ["[[stenzel2019limits]]", "[[anderson2026grounded]]", "[[wincott2023voyage]]", "[[MOC_percettivo]]"]
---

# Mróz e Kostek 2022, la stessa scena in cuffia e in altoparlanti

*Nota dell'agente (25 dic 2026, modulo B, capitolo del giorno: 7). Serve al §7.3: un caso piccolo ma chiaro in cui la stessa scena, resa su due impianti, dà ascolti diversi, e lo stimolo visivo agisce in modo diverso secondo l'impianto.*

## In una frase
Dieci ascoltatori indicano la direzione di un suono (impulsi o musica) da coppie stereo di altoparlanti e dalla stessa disposizione resa in binaurale in cuffia, con o senza un quadrato che pulsa sullo schermo, allineato o no con il suono.

## Tesi / risultato centrale
"The results indicate that the headphone trials showed much higher perceptual ambiguity for the listeners than when the sound is delivered via loudspeakers." (p. 71). Con gli altoparlanti lo stimolo visivo pesa: "The influence of the visual modality dominates the audio-visual evaluation when loudspeaker playback is employed." (p. 71). In cuffia succede l'opposto di quanto atteso. Con gli altoparlanti uno stimolo visivo non allineato abbassa la sicurezza delle risposte; in cuffia no: "Surprisingly, with headphone cases, quite the opposite happens." (p. 77). Le prove in cuffia non differiscono fra loro secondo lo stimolo visivo (p. 77). Gli autori ipotizzano che la cuffia, vicina alle orecchie, lasci meno spazio all'influenza della vista (p. 77).

## Cosa citare (e dove nella mia tesi)
- "As shown in Fig. 5, all headphone trials render much higher residual errors than loudspeaker trials." (p. 77) → §7.3: la stessa posizione scritta non arriva uguale su due impianti. La regola resta la stessa, l'ascolto no.
- "Surprisingly, with headphone cases, quite the opposite happens." (p. 77), riferito all'effetto dello stimolo visivo non allineato → §7.3 e §7.2: nei film l'immagine non tira il suono allo stesso modo in sala e in cuffia. Il legame fra posizione sonora e schermo dipende anche dall'impianto.
- Con le musiche (Mozart, Sonata n. 8, e John Mayer, *Gravity*, p. 74) l'errore in cuffia è minore che con gli impulsi; con gli altoparlanti il tipo di segnale non conta (p. 77) → §7.3: la musica si localizza meglio di un segnale artificiale in binaurale, ma resta peggio che in altoparlanti.
- Le condizioni dichiarate: "There was no headphone equalisation nor was HRTF equalisation applied. The sound level calibration between loudspeakers and headphones was conducted subjectively by ear." (p. 74) → §7.3, cautela: è un esempio di quanto sia difficile confrontare impianti in modo equo. Il risultato dice qualcosa sulla resa binaurale non curata, più che sulla cuffia in sé.

## Metodo riusabile
Riprodurre la stessa disposizione di altoparlanti in Ambisonics e poi in binaurale con *head tracking* (IEM RoomEncoder e BinauralDecoder, HRIR del KU 100, p. 74), e chiedere la direzione percepita sullo stesso modulo. Misura semplice: l'errore residuo al quadrato rispetto alla posizione attesa, poi Kruskal-Wallis e confronti di Dunn-Šidák (pp. 75-76). Per il §7.3 basterebbe sostituire le coppie stereo con una scena ADM resa sul 7.1.4 e in binaurale.

## Come si collega al mio lavoro
Sostiene la seconda metà del §7.3: le regole che scrivo sono indipendenti dall'impianto, ma l'ascolto dipende dall'impianto. Va letto con [[stenzel2019limits]] (quanto scarto fra suono e immagine si accetta) e con [[anderson2026grounded]] (preferenza per gli altoparlanti contro il visore). Dà anche un argomento contro l'idea che il binaurale "porti" il mix immersivo intatto in cuffia, idea che compare nella pratica descritta da [[wincott2023voyage]] e da Dewey et al. 2024 ([[dewey2024practitioners]]).

## Gap / limiti (spazio che lascio io)
Studio molto piccolo: dieci uomini, tutti esperti di prove d'ascolto (p. 74). Solo il piano orizzontale e solo sorgenti fantasma fra coppie stereo, niente altezza. Cuffie chiuse, HRTF non individuali, nessuna equalizzazione, livelli pareggiati a orecchio (p. 74). Il testo ha alcune incoerenze: la didascalia della Fig. 4 dice due volte "headphones" per le prove 1-24 e 25-64 (p. 75); il risultato sulla larghezza delle coppie in altoparlanti è descritto prima come "the wider spacing of loudspeaker pairs generates lower mean errors" e poi come "for loudspeakers, increasing the width results in lower certainty" (p. 77). La musica è usata solo come segnale da localizzare, mai come forma. La tesi fa ciò che qui manca: scrive regole di spazio legate alla musica e chiede che cosa cambia nell'ascolto della forma, non solo della direzione, da un impianto all'altro.

## Bibliografia utile da inseguire
Hendrickx et al. 2015 (coerenza fra voce e immagine nel cinema stereoscopico); Stenzel et al. 2017, 2019 e Stenzel e Jackson 2018 (scarto accettabile fra suono e immagine); Pike e Stenzel 2016; Woodcock et al. 2019 (audio valutato senza la parte visiva); Komiyama 1989 ("image proximity effect"); Zaunschirm et al. 2018 (decodifica binaurale MagLS).
