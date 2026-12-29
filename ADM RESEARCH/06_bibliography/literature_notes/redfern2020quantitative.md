---
title: "Quantitative Analysis of Sound in a Short Horror Film"
authors: "Redfern, N."
year: 2020
venue: "Humanities Bulletin 3(2), pp. 246-257 (2020); senza DOI"
citekey: redfern2020quantitative
strand: [film, analitico]
tags: [spectral-descriptors, emotion, python-tool]
status: letta
pdf: "PDF aperto della rivista, https://journals.lapub.co.uk/index.php/HB/article/download/1682/1350 ; scaricato e letto per intero il 29 dic 2026. 12 pp.; le pagine citate sono quelle stampate in basso (246-257 = pagina del PDF + 245)."
related: ["[[redfern2023]]", "[[carreiro_filmsound]]", "[[MOC_film_music]]", "[[MOC_filone_analitico]]"]
---

# Redfern 2020, misure del suono in un cortometraggio horror

*Nota dell'agente (29 dic 2026, cap. 3). Testo letto per intero. Senza DOI e non presente in `tesi.bib` (controllo `c'e`: NO). Le pagine sono i numeri stampati in basso.*

## In una frase
Analisi computazionale della colonna sonora di un solo cortometraggio horror, *Behold the Noose* (Jamie Brooks, 2014, 9:28 min): con lo spettrogramma (STFT) e l'inviluppo di potenza aggregato e normalizzato, Redfern segmenta il film e lega energia e ampiezza di banda ai momenti di paura.

## Tesi / risultato centrale
L'inviluppo di potenza mostra una struttura a tre scale (p. 255): eventi transitori, sezioni ben distinte, e un salto di livello fra la costruzione della tensione e la violenza finale (mediana dell'inviluppo 2,19 × 10⁻⁵ nel segmento II contro 5,41 × 10⁻⁵ nel IV, p. 251; il IV dura il 30,1 % del film ma porta il 45,3 % dell'energia, p. 251). Nelle sequenze di esplorazione della casa l'energia sale in modo non lineare, lenta e poi accelerata fino al culmine (p. 252); i singoli picchi stanno dentro questa crescita e non si separano da essa, contro Hanich (p. 253). I bassi e sub-bassi (20-250 Hz) sono una presenza costante di inquietudine; i momenti più intensi aggiungono medi e acuti, cioè allargano la banda (pp. 253-254).

## Cosa citare (e dove nella mia tesi)
- Catena di preparazione del segnale: "I downloaded Behold the Noose from YouTube as an mp4 file (24 fps)" (p. 248) e poi "exported the film’s audio as a mono 16-bit wave file sampled at 22.05 kHz" (p. 248), normalizzato a 0 dB. → §3.7 e §3.3: un esempio chiaro di misura fatta su una copia domestica e ridotta a mono. Tutta l'informazione di spazio è buttata via prima dell'analisi. È proprio la scelta che la mia catena non può fare.
- "This increase in sound energy is related to the spatial experience of the film’s “terrible place:”" (p. 252): mentre il vicesceriffo entra nella casa, l'energia cresce fino al punto più lontano dalla salvezza. → §3.5 D2 (accoppiamento): lo spazio della storia è letto attraverso l'energia, non attraverso la posizione. Utile come contrasto: la stessa scena si potrebbe misurare per canali.
- "“Presence” refers to the listener’s experience spatial relationship with a sound source" (p. 254; refuso dell'originale): per Redfern, seguendo Owsinski, la banda 4-6 kHz fa sentire la sorgente vicina, e i ronzii della sezione III danno "the aural sensation of being in the room with rather than simply watching the deputy move through the house." (p. 255). → §3.5 D3 (spettro e spazio): un'ipotesi spettro → distanza percepita, presa da un manuale di mix e non verificata. Da usare con cautela, come esempio di spazio dedotto dallo spettro in un segnale mono.
- "This feature is not identifiable from simply listening to the film’s soundtrack or from examining either the waveform or the short-time Fourier Transform of the soundtrack" (p. 255). → §3.3: un argomento a favore della misura accanto all'ascolto. Va però discusso: la "crescita non lineare" è una descrizione del grafico, non un risultato provato contro l'ascolto.
- "When analysing horror film soundtracks it is therefore necessary to examine not only those moments of extreme horror but also their place within the larger structure of the soundtrack." (p. 253) → §3.3 e §3.1: le unità d'analisi brevi (un cue, un piano) vanno lette nella forma lunga.
- Lacuna dichiarata: "the analysis of sound in the cinema is not yet a significant part of the digital humanities" (p. 247). → §3.6 o rassegna del §3.3.
- Costi: "they are easy to compute using freely available software, though the computing power and the time required for analysing feature film soundtracks will be high" (p. 255). → §3.3: oggi la mia catena fa il film intero di *Oppenheimer* in 52 s; il limite indicato da Redfern nel 2020 non c'è più.
- "the greater the range of frequencies used the more intense the emotional shock" (p. 254) → §3.5 D3, solo come ipotesi: è un'affermazione letta sul grafico di un solo film, senza misure dello spettatore.

## Metodo riusabile
Python 3.5 e librosa 0.4 (p. 248). STFT con finestra di Hann di 2048 campioni e hop di 512 a 22.05 kHz (24464 spettri, uno ogni 0,0232 s, p. 248). L'inviluppo di potenza aggregato è la somma della densità spettrale di potenza per ogni spettro, normalizzata ad area unitaria e trattata come distribuzione di probabilità; poi una curva LOWESS (pp. 248-249). La segmentazione (tabella 1, p. 250) nasce dalla curva LOWESS e da statistiche per sezione (mediana, IQR, quota cumulata di energia). Si può rifare per canale o per coppia di canali: l'inviluppo per canale e la quota di energia per canale per sezione sarebbero una misura di spazio semplice e leggibile. Il codice è descritto in Redfern (n.d.), oggi `redfern2022computational`.

## Come si collega al mio lavoro
È il precedente più diretto per il §3.3 sul lato "misura del segnale" nel film: segmentare la colonna con l'energia e leggere la banda. Ma è anche il caso tipico della lacuna del capitolo 3: il segnale è ridotto a mono e preso da YouTube, quindi lo spazio del mix non può comparire; lo spazio entra solo come spazio della storia ("terrible place") o come vicinanza dedotta dallo spettro ("presence"). Per il §3.7 è un esempio di quale mix si misura: una copia di streaming a 22.05 kHz, senza dichiarare il formato originale. Con [[redfern2023]] (sussulti acustici nei trailer, solo abstract) e `redfern2022computational` forma un piccolo gruppo di lavori dello stesso autore, sempre su horror e sempre senza spazio. [[MOC_film_music]], [[MOC_filone_analitico]].

## Gap / limiti (spazio che lascio io)
- Mono: nessuna misura di direzione, larghezza o rapporto fra canali.
- Un solo cortometraggio, un solo analista, nessun ascolto di controllo, nessuna misura sugli spettatori: gli effetti emotivi sono attribuiti, non misurati.
- Fonte YouTube a 22.05 kHz: la banda sopra 11 kHz non c'è, e il mix originale (stereo, 5.1?) non è dichiarato. Le affermazioni sulla banda "brilliance" (6-20 kHz, p. 254) sono quindi in parte fuori dalla portata del segnale analizzato: Redfern parla di espansione fino a 10 kHz (p. 254), dentro il limite, ma la questione non è discussa.
- Le bande di frequenza e la loro funzione percettiva ("presence") vengono da un manuale di mix (Owsinski 2006), non da studi percettivi.
- Il testo dice "This article is the first to adopt a quantitative approach to understanding how sound functions in a horror film" (p. 247), ma subito prima cita Moncrieff et al. 2002, che misuravano già eventi di energia nei film horror; la priorità va presa con cautela.

## Bibliografia utile da inseguire
- Moncrieff, Dorai e Venkatesh 2002, "Determining Affective Events Through Film Audio" (in *Media Computing*, Kluwer, pp. 131-157): eventi di energia e affetto nei film horror.
- Orio 2013, "Soundscape Analysis as a Tool of Movie Segmentation" (*Cinergie* 3, pp. 157-163).
- Sbravatti 2019, "Acoustic Startles in Horror Films" (*Projections* 13(1), pp. 45-66).
- Hanich 2010, *Cinematic Emotion in Horror Films and Thrillers* (Routledge), sul rapporto figura e sfondo nello stinger (p. 134).
- Redfern n.d., la versione su Academia del lavoro sul trailer, oggi `redfern2022computational` in `tesi.bib`.
Nessuna di queste è stata verificata con `aggiungi`; i dati vengono dalla bibliografia dell'articolo (pp. 256-257).

## Note dell'agente (29 dic 2026)
Letto per intero, testo estratto con pdftotext pagina per pagina. Le citazioni sono copiate dal testo estratto e controllate con una ricerca sulla pagina indicata; le pagine sono quelle stampate (PDF + 245). Il fascicolo è "Humanities Bulletin, Volume 3, Number 2, 2020" (intestazione delle pagine dispari); sul PDF non compare un DOI. Le letture per canale e i collegamenti con la tesi sono miei.
