---
title: "music21: A Toolkit for Computer-Aided Musicology and Symbolic Music Data"
authors: "Cuthbert, M. S.; Ariza, C."
year: 2010
venue: "Proc. 11th International Society for Music Information Retrieval Conference (ISMIR 2010), Utrecht, pp. 637-642"
citekey: cuthbert_music21
strand: [analitico]
tags: [python-tool]
status: letto
pdf: "accesso aperto: https://ismir2010.ismir.net/proceedings/ismir2010-108.pdf; letto per intero il 5 dic 2026 (6 pp.)."
related: ["[[librosa]]"]
---

# Cuthbert e Ariza 2010, music21

*Nota dell'agente (5 dic 2026, giro del pomeriggio). Testo citato nel cap. 4 (§4.3) e ancora senza nota: serve anche alla verifica delle citazioni.*

## In una frase
Gli autori presentano music21, una libreria Python orientata agli oggetti per analizzare, cercare e trasformare musica in forma simbolica (partiture), pensata sia per musicologi con poca programmazione sia per programmatori con poca teoria.

## Tesi / risultato centrale
I compiti analitici dei musicologi restano fatti a mano perché le complessità della notazione e della teoria rendono insufficienti gli strumenti statistici generici (p. 637). music21 risponde con oggetti musicali (Note, Chord, Interval, Stream) che sanno analizzarsi da soli e con contenitori annidati, gli *Stream*, che permettono di "quickly find simultaneous events, follow a voice" (p. 638).

## Cosa citare (e dove nella mia tesi)
- "Music21 is an object-oriented toolkit for analyzing, searching, and transforming music in symbolic (score-based) forms" (p. 637, abstract). → §4.3, §2.6.
- Gli accordi "can find their own roots, create closed-position versions of themselves, compute their Forte prime forms" (p. 638). → §4.3: la teoria degli insiemi (Forte 1973) è già dentro la libreria.
- Gli *Stream* servono a "find simultaneous events, follow a voice, or represent instruments playing in different tempi and meters" (p. 638). → §4.3: è la base del passo in cui il motore riduce la partitura a momenti accordali e conserva l'identità di ogni voce.
- Formati letti nel 2010: Humdrum/Kern, MusicXML e formati definiti dall'utente, "with MIDI and MuseData forthcoming" (p. 638). → §4.3 (il caso di studio entra come MusicXML).
- L'esempio 5.4 (pp. 641-642) mette alla prova le *regulae* di *musica ficta* di Nicolaus de Capua su un corpus: un modo di usare il codice per controllare se una regola scritta descrive la musica. → §4.2, §7.5: un precedente musicologico di "regola esplicita applicata a una partitura".

## Metodo riusabile
—. (La funzione `chordify` usata dal motore non compare nel testo del 2010: è una funzione della libreria descritta nella documentazione, non nell'articolo. Se il §4.3 vuole una fonte per `chordify`, serve la documentazione di music21 o un articolo successivo.)

## Come si collega al mio lavoro
È la fonte giusta per dire che il motore legge la partitura con music21 (§4.3). Non dice nulla sullo spazio. Il problema che il capitolo racconta (dinamiche lette dopo `chordify`, tabelle di maggio sbagliate) è proprio il tipo di "metaricerca" che gli autori vogliono ridurre (p. 637): utile se il capitolo vuole dire che la trasparenza dello strumento non basta.

## Gap / limiti (spazio che lascio io)
Nessun legame fra analisi simbolica e resa; nessuna uscita verso l'audio o i metadati. La pipeline della tesi aggiunge questo passo.

## Bibliografia utile da inseguire
Documentazione di music21 per `chordify`; Huron, Humdrum (citato come [6]).
