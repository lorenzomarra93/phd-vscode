---
title: "A computational lens into how music characterizes genre in film"
authors: "Ma, Benjamin; Greer, Timothy; Knox, Dillon; Narayanan, Shrikanth"
year: 2021
venue: "PLOS ONE 16(4): e0249957, DOI 10.1371/journal.pone.0249957"
citekey: ma2021computational
strand: [film, analitico]
tags: [spectral-descriptors, dataset, python-tool]
status: letto
pdf: "accesso aperto (CC BY), PDF PLOS ONE (versione stampabile). Letto per intero il 15 dic 2026, pp. 1–14 (numerazione dell'articolo, bibliografia compresa)."
related: ["[[redfern2023]]", "[[MOC_film_music]]"]
---

# Ma et al. 2021, la musica di 110 film e il genere

*Nota dell'agente (15 dic 2026). Letta perché Elvemo 2013, Martin 2013 e Kirby 2021 non avevano una copia aperta raggiungibile. Serve al §3.2 e al §3.3 come esempio di studio su corpus che misura la musica del film ma non lo spazio.*

## Riferimento completo
Ma, B., Greer, T., Knox, D. e Narayanan, S. (2021). A computational lens into how music characterizes genre in film. *PLOS ONE*, 16(4), e0249957. https://doi.org/10.1371/journal.pone.0249957. Ricevuto il 2 ottobre 2020, accettato il 27 marzo 2021, pubblicato l'8 aprile 2021 (p. 1). 14 pagine. I primi tre autori hanno lo stesso peso (p. 1). University of Southern California.

**Discrepanze con i metadati.** In `tesi.bib` il quarto autore è "Shrikanth Shri Narayanan"; nel PDF è "Shrikanth Narayanan". Il campo `pages` "e0249957--e0249957" va bene come numero d'articolo, ma l'articolo ha 14 pagine. Anno, volume e numero coincidono.

## In una frase
Gli autori stimano il genere di 110 film (Action, Comedy, Drama, Horror, Romance, Sci-Fi) a partire dalla sola musica usata nel film, con reti neurali, e poi controllano se la musica "da commedia" va insieme a immagini "da commedia" (luminosità e contrasto).

## Tesi / risultato centrale
- **Corpus.** I film più redditizi del 2014–2019 con colonna sonora in commercio, comprata in MP3 (p. 4). Generi presi da IMDb; 33 film hanno un solo genere, 77 più di uno (p. 4, Tab. 1).
- **Score Stamper.** Un metodo per trovare dove ogni brano della colonna sonora compare nel film: impronta audio (Dejavu) su finestre di 5 secondi (pp. 4–5). Provato su tre film (84 cue, 162 minuti annotati a mano): precisione media 0,94, richiamo 0,47 (p. 5). Trova poco, ma quel che trova è giusto.
- **Descrittori.** Descrittori MIR (dinamica, altezza, ritmo, timbro, tono) dal MIRtoolbox di MATLAB, più gli embedding VGGish (p. 6, Tab. 2). Tutto su file stereo commerciali: nessun dato di canale.
- **Risultati.** Il modello migliore (attenzione singola su VGGish) arriva a F1 = 0,65 (p. 11); il migliore sui descrittori MIR (average pooling) a F1 = 0,61 (p. 9). Nel testo di p. 9 si legge però "macro-F1 scores of 0.62 from our best-performing models": piccola incoerenza interna. Gli MFCC sono il gruppo più importante per ogni genere; per l'horror conta molto il gruppo "Tone" (modo, forza della tonalità, brillantezza, entropia spettrale, inarmonicità) (p. 10).
- **Musica e immagine.** Le differenze di luminosità e contrasto fra generi si attenuano se il genere è quello "predetto dalla musica"; e nei falsi positivi vanno spesso nella direzione opposta (pp. 11–12). La musica di un genere non porta con sé l'aspetto visivo di quel genere.

## Cosa citare (e dove nella mia tesi)
- Sul perché il richiamo basso è accettabile: "The recall is sufficient because the cues recognized are likely the most influential on audience response, as they are included on the commercial soundtrack and mixed clearly over sound effects and dialogue in the film." (p. 5) → §3.2 e §3.5, D5: il metodo vede solo la musica che emerge sopra effetti e dialoghi. La musica fusa con il sound design, cioè proprio quella che D5 vuole studiare, è quella che sfugge.
- Le cause del richiamo basso: "the omission of some songs in a film from its purchasable soundtrack, variations on the soundtrack rendition of the song, and muted placement of songs in the mix of the film’s audio." (p. 5) → §3.2: argomento per lavorare sul mix del film e non sull'album della colonna sonora. Il mix cambia la musica.
- Sul genere come somma: "This result is consistent with the idea that a film’s genre is characterized by all the musical cues in totality, and not by a single musical moment." (p. 9) → §3.3 e §3.6: un'indicazione di metodo. Anche un profilo spaziale di un film va letto come somma di molte cue, non come una scena simbolo.
- Sul disaccordo fra musica e immagine: "we suspect that even when musical style subverts genre expectations in a film, the visual style may stay consistent with the genre, causing the observed discrepancies between the two modes." (p. 12) → §3.5, D2 (accoppiamento con l'immagine): sostiene, sul piano del genere, che musica e immagine possono andare per strade diverse. È un'ipotesi degli autori, non un risultato provato.
- Conclusione: "we investigate the interaction between musical and low-level visual features across film genres, but do not find evidence that music characteristic of a genre implies low-level visual features common in that genre." (p. 12) → §3.5, D2.

## Metodo riusabile
- L'idea di Score Stamper (trovare con un'impronta audio dove la musica dell'album compare nel film, a finestre di 5 s) può servire per segmentare le cue nel corpus del cap. 3 prima di misurare i canali. Va però tenuto conto del richiamo basso (0,47, p. 5), soprattutto per la musica sotto il dialogo. Codice aperto: https://github.com/usc-sail/mica-music-in-media (p. 1). Non l'ho scaricato né provato.
- La "permutation feature importance" per gruppi di descrittori (pp. 9–10) è un modo semplice per dire quali gruppi contano. Si può applicare ai descrittori spaziali (distribuzione fra canali, correlazione) se il cap. 3 usa un classificatore.

## Come si collega al mio lavoro
Sta con [[redfern2023]] e con Gillick e Bamman 2018 nel filone degli studi su corpus di musica per film. Questi lavori misurano timbro, tono e ritmo, ma trattano il film come segnale unico: né spazio né canali. Il testo conferma quindi il vuoto da cui parte il cap. 3: esistono misure della musica di film su corpus (110 film qui), ma nessuna dice dove la musica sta nel mix. Per D3 (spettro-spazio) dà un appoggio indiretto: i descrittori spettrali (MFCC, brillantezza, inarmonicità) distinguono i generi; resta da vedere se si legano anche alla posizione nei canali. Per D2 il risultato "negativo" su musica e immagine è utile come contrasto.

## Gap / limiti (spazio che lascio io)
- Nessuna dimensione spaziale: audio dell'album in MP3, nessun canale, nessun formato di mix.
- La musica è quella dell'album, non quella del mix del film; la musica sepolta sotto effetti e dialoghi sfugge (p. 5).
- L'immagine è ridotta a luminosità e contrasto (p. 6); niente montaggio, inquadratura, campo e fuori campo.
- Il genere viene da IMDb ed è un'etichetta del film intero, non della scena.
- Nessuna distinzione fra musica diegetica e non diegetica (D1 assente).
- Horror (11 film) e Romance (13) sono pochi, e i risultati per questi generi variano di più (pp. 4 e 10).

## Bibliografia utile da inseguire
Austin et al. 2010 (genere dal timbro della partitura, ICASSP); Gillick e Bamman 2018, *Telling stories with soundtracks*; Brownrigg 2003, *Film music and film genre* (tesi, Stirling); Chen et al. 2012 sul colore per genere (*Empirical Studies of the Arts* 30(1)); Wingstedt et al. 2010, *Narrative Music, Visuals and Meaning in Film* (*Visual Communication* 9(2)).
