---
title: "Music Across Music: Towards a Corpus-Based, Interactive Computer-Aided Composition"
authors: "Ghisi, Daniele"
year: 2017
venue: "Tesi di dottorato, Université Pierre et Marie Curie (IRCAM), HAL tel-01880061"
citekey: ghisi2017
strand: [compositivo]
tags: [rules-as-composition, spectral-descriptors, spatialization-tools]
status: letto
pdf: "tesi_ircam/ghisi.pdf"
related: ["[[barrett2010]]", "[[schwarz2007]]"]
---

# Ghisi 2017, Music Across Music

*Letta per intero il 3 dicembre 2026 (testo più OCR delle 72 pagine in immagine). Pagine secondo la numerazione stampata (PDF − 11). Uso per lo studio ICST in `09_internship/ICST_Zurich.md` §108.*

## In una frase
Tesi di un compositore sulla composizione basata su corpus e sugli strumenti per scriverla (bach, cage, dada), dentro una pratica artistica che si dichiara personale.

## Tesi / risultato centrale
Comporre con un corpus (tabula plena) sposta il lavoro dal trattamento del grano alla scelta e all'ordine dei grani. Gli strumenti sono "pencils", i descrittori "rulers", i database "paper sheets" (p. 8). Gli strumenti nascono "for my own, very personal, purposes" e non cercano l'universalità (p. 12). Il capitolo 4 sostiene una composizione assistita con parametri intrecciati (paradosso di Sadai) e prova reti neurali come "scatole grigie".

## Cosa citare (e dove nella mia tesi)
- Concatenazione secondo un solo parametro percettivo: "the unity of the gesture" tiene insieme materiale eterogeneo (p. 39) → cap. 5, famiglie di materiale.
- Sette osservazioni sulla concatenazione (pp. 40–41): un'"aura" comune; "a path on a map", seguita "with a finger"; le transizioni "reveal and hide at the same time"; ironia senza barzelletta; il processo come gioco di cui non si dichiara la fine; durata "as long as musically possible" → cap. 5, funzione "percorso" e forma.
- Descrittori di basso livello affidabili, di medio livello più musicali ma dipendenti dall'implementazione (pp. 25–26); mancano ruvidità, inarmonicità, baricentro temporale (p. 107) → cap. 5, §5.2 (già nel paper §2.3).
- *I mille fuochi dell'universo*: pubblico fra due file di altoparlanti, un "electroacoustic tunnel"; durante il rilascio i suoni vanno sempre nella stessa direzione, dal fronte al fondo (p. 157) → cap. 5, funzione "scia"; precedente di movimento ricavato dal suono.
- *Mon corps parle tout seul*: bocca di goccioline nebulizzate, suono localizzato in WFS sulla bocca; assioma: l'articolazione del suono segue sempre le labbra (p. 43) → cap. 6 e Salento, regola di sincronia immagine–spazio.
- *Any Road*: due altoparlanti come due giocatori di Pong, partita di parole (p. 46) → dialogo fra due poli, funzione lasciata da parte.
- Ablinger e la soglia d'intelligibilità (p. 42) → parola come modello per "uno o molti".
- dada.boids: separazione, allineamento, coesione (Reynolds 1987) (p. 100) → lettura delle regole come sciame (coesione = regola 1, allineamento = legame).
- dada.bodies (pp. 87–89), dada.kaleido e *Orogenesis* (p. 90), dada.bounce ed evento 995 (p. 87) → metafore spaziali per il cap. 5, non adottate.
- La sorpresa come nucleo del comporre (Schell, p. 96) → contraddizione fra timbro e spazio come sorpresa.

## Metodo riusabile
Variare un solo parametro percettivo per volta dentro una famiglia di materiale. Separare il processo globale (un rallentando, un ordinamento) dalle articolazioni locali. Meta-partiture: una partitura di parametri che genera la partitura.

## Come si collega al mio lavoro
Ghisi ordina e concatena; lo spazio nei suoi brani è disposizione scenica (tunnel, Pong, bocca), non regola ricavata dai descrittori. Lo studio ICST prende da lui la concatenazione come percorso e la sostiene con la segregazione dei flussi: la regola 1 applicata fra suoni successivi. Collega [[barrett2010]] ("a sounding object becomes a sounding space") e Sciarrino (little bang) alla funzione "scia".

## Gap / limiti (spazio che lascio io)
Nessuna regola fra descrittori e spazio: lo spazio è scelto per ogni brano. I rapporti fra suoni simultanei non sono trattati. Nessuna verifica d'ascolto delle scelte spaziali.

## Bibliografia utile da inseguire
Reynolds 1987 (boids); Favory 2007 (unità semiotiche temporali); Kramer 2016 (ironia in musica); Schell 2014; Sadai 1992; Lachenmann 2004 (aura).

## Metodo e validazione (riletto il 13 dicembre 2026)
- **§1.3 "A disclaimer" (p. 12):** la tesi "is neither a musicological nor a scientific thesis". Lo scopo "is not to methodically investigate the intricacies of a musical posture, but rather to express my choices and motivate the beliefs which led me to make them". Gli algoritmi sono descritti "only with the goal to assess their influence in a musical context—and primarily in my own work".
- **Ambito:** gli strumenti (dada compresa) sono "for my own, very personal, purposes, and do not aspire to universality"; ogni considerazione "is, hence, strictly personal". L'eccezione sono bach e cage, pensate per una comunità più larga.
- **La validazione è il giudizio del compositore dentro la pratica:** lo strumento è "both as a discovery 'playground' and as a validation environment".
- **Prove:** i brani come casi (patch, materiali, scelte), non ascolti né utenti.
- **Unico punto in cui chiede una verifica esterna:** le rappresentazioni nello spazio latente andrebbero valutate "in conjunction with techniques borrowed from psychoacoustics and gestalt psychology" (cap. 6); dichiarato come lavoro futuro.
- **Per il mio studio:** Ghisi è il precedente della posizione in prima persona e dichiarata come tale. Il mio disegno va oltre in due punti: la traccia delle decisioni (registro, versione a mano prima) e una lettura esterna (miniature, ascolto alla cieca).

## Che cosa ha sottolineato Lorenzo (annotazioni Zotero, esportate il 16 dic 2026; nota dell'agente del 19 dic)

Chiave Zotero `S455QNSX`; in `tesi.bib` la voce importata è `ghisiMusicMusicCorpusBased` (registrata come articolo: è una tesi, vedi ICST_Zurich §148, controllo Zotero del 15 dic). Una sola sottolineatura, a p. 26, con il commento di Lorenzo "Descriptors".

- p. 26, la divisione dei descrittori in tre livelli. Basso livello: «low-level features, describing basic yet powerful computational properties of the sound (e.g., centroid, flux, zero-crossing rate)». Sono i più affidabili: «there is large consensus on their definition and implementation, which makes low-level features the most reliable descriptors, as well as the less implementation-dependent». Medio livello: «mid-level features, containing information ‘cooked’ into a musically relevant form (e.g., fundamental frequency estimation, partial tracking, chroma vector extraction, rhythmic density)», spesso «implementation-dependent». Alto livello: «high-level features, describing the audio in a chiefly symbolical way (e.g., chord recognition, score transcription, melody extraction, rhythm transcription)». Ghisi aggiunge che la divisione si basa in parte su McKay e Fujinaga 2006 e Kitahara 2010 e che «there is no general agreement on the subdivision, especially between mid- and high-level features». In fondo, una seconda divisione, ortogonale: descrittori globali e istantanei, da Peeters 2004.
- Commento di Lorenzo: "Descriptors".

**Dove serve.** È il passo che Lorenzo ha usato nel documento di metodologia per Hanna (ICST_Zurich §148: «Ghisi p. 26 con McKay & Fujinaga e Peeters 2004», verificato il 15 dic; Peeters 2004 solo "as cited in" Ghisi). Per la tesi: §5.2 (quali descrittori usa lo strumento e perché quelli di basso livello sono la base). Lettura dell'agente, da verificare con Lorenzo: le due misure di gruppo dello strumento v3f stanno a livelli diversi della scala di Ghisi. La sovrapposizione spettrale nasce da descrittori di basso livello; la vicinanza temporale usa gli attacchi, cioè un'informazione già "cotta" e dipendente dall'implementazione (soglia di 35 ms, tetto di 1 s, ICST_Zurich §143.5). Il §5.2 potrebbe dirlo come limite dichiarato.
