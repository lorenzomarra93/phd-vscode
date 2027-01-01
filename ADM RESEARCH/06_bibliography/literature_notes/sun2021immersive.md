---
title: "Immersive audio, capture, transport, and rendering: a review"
authors: "Sun, Xuejing"
year: 2021
venue: "APSIPA Transactions on Signal and Information Processing 10, e13 (Cambridge University Press per APSIPA; sezione \"industrial technology advances\"); doi:10.1017/ATSIP.2021.12. Ricevuto il 19 ottobre 2020, rivisto il 24 agosto 2021. Twirling Technologies, Pechino."
citekey: sun2021immersive
strand: [standard]
tags: [object-based, ADM, atmos, renderer-agnostic, binaural]
status: letta
pdf: "https://www.cambridge.org/core/services/aop-cambridge-core/content/view/A39094D58238A0F66750D48362D5FF17/S2048770321000123a.pdf/div-class-title-immersive-audio-capture-transport-and-rendering-a-review-div.pdf (versione editoriale, CC BY 4.0); scaricato il 1 gen 2027. 24 pagine; la numerazione stampata (\"page n of 24\") coincide con quella del PDF. Testo estratto con pdftotext. Letto per intero, bibliografia compresa; le formule solo nel testo che le commenta."
related: ["[[itu_bs2076]]", "[[herre2015mpegh]]", "[[carpentier2015spat]]", "[[catena2024]]", "[[moiragias2023listener]]", "[[MOC_standard_tecnici]]"]
---

# Sun 2021: la catena dell'audio immersivo vista da chi vende microfoni

*Nota dell'agente (1 gen 2027, giro della sera, coda di riserva §11.1). Per §1.1 e §7.4, di lato §4.1 e §7.3. Voce `da-leggere` dei cap. 1 e 7, aggiunta il 14 dic.*

**Metadati.** Autore, titolo, rivista, volume, anno e DOI corrispondono a `tesi.bib`. Una precisazione: `tesi.bib` ha `number = {1}`, ma l'articolo ha il numero e13 (intestazione, p. 1). Conflitto d'interessi dichiarato: l'autore è fondatore e amministratore delegato di Twirling Technologies, che produce microfoni ambisonici (p. 22).

## In una frase
Una rassegna tecnica di taglio industriale: tre famiglie di formati (canali, oggetti, scena), poi ripresa, codifica e trasporto, resa su altoparlanti e in cuffia, upmix, e infine i mercati (broadcast e cinema, musica, auto, VR, casa).

## Tesi / risultato centrale
Il testo non ha una tesi forte: è una mappa. Il punto che conta per la tesi sta all'inizio. L'audio a oggetti separa la scrittura della scena dalla sala: i metadati descrivono posizione e volume di ogni oggetto, e il renderer decide come portarli sugli altoparlanti che trova (pp. 2-3). Per il cinema le coordinate sono normalizzate su un cubo che rappresenta una sala ideale, con lo schermo sul piano frontale (p. 3). Sun presenta questa separazione come un cambio di paradigma del flusso di lavoro (p. 2).

Il resto è un catalogo. Ambisonics di primo ordine e di ordine alto, con le formule (pp. 3-6). Microfoni binaurali, ambisonici e distribuiti (pp. 6-10). Codifica multicanale, MPEG-H, Dolby Atmos con la codifica congiunta degli oggetti e AC-4, SMPTE ST 2098 (pp. 10-15). Resa con VBAP, DBAP, decodificatori ambisonici come AllRAD, binaurale con HRTF, tracciamento della testa, cancellazione della diafonia (pp. 15-19). Upmix con separazione delle sorgenti, da Spleeter a Demucs (pp. 19-20).

Due osservazioni sui mercati. La musica resta quasi tutta stereo; il problema del 360 Reality Audio e di Atmos Music è la scarsità di contenuti a oggetti, circa 2000 brani dichiarati (p. 20). Nel cinema SMPTE 2098 permette a sale con renderer diversi di leggere lo stesso pacchetto (p. 20). Ma l'ascolto finale resta affidato al renderer proprietario della sala (p. 15).

## Cosa citare (e dove nella mia tesi)
Citazioni copiate dal testo estratto e ricontrollate con una ricerca esatta; pagine stampate.
- "This separation of content creation from the actual playback venues makes the system agnostic to vast heterogeneous rendering devices." (p. 2) e "The concept of “mix once, play everywhere” is flagged as one of the strongest selling point of the new immersive audio systems." (p. 2) → §4.1 e §7.3: la premessa dell'approccio indipendente dall'impianto, detta da un ingegnere dell'industria. Va con Catena e Frisk 2024. Notare il lessico: lo slogan è un argomento di vendita, non una prova percettiva.
- "This metadata is transferred to the rendering side and it’s up to the renderer to map the object audio position within the cube to cinema loudspeakers or other playback settings." (p. 3) → §7.3: chi scrive la scena fissa una posizione nel cubo; dove finisce il suono lo decide il renderer.
- "The ultimate playback experience depends on the proprietary renderer used by the theater to decode the bitstream" (p. 15) → §7.3: la stessa scena, renderer diversi. È il lato "ascolto che dipende dall'impianto" detto dall'industria stessa.
- "Finally, the latest development of immersive audio has fundamentally changed the paradigm of content creation workflow." (p. 2) → §1.1: il cambio riguarda il mix (gli ingegneri "are no longer limited by a fixed 5.1 loudspeaker arrangement", p. 2), non la scrittura. Nel testo il compositore non compare mai.
- "Music is predominantly stereo. Multichannel music, e.g. 5.1, has not entered the mainstream even as of today." (p. 20) e "One of the challenges for promoting immersive audio in music is the lack of object audio-based content." (p. 20) → §1.1: la musica è la parte che manca all'audio a oggetti. La soluzione proposta è estrarre gli oggetti da mix già fatti con la separazione delle sorgenti (p. 20): lo spazio viene ancora dopo la musica.
- "Unfortunately, blind upmixing without any assistance of side information (metadata) proves to be extremely challenging." (p. 19) → §7.4: senza metadati la scena non si ricostruisce. Argomento per conservare le decisioni spaziali nei metadati.
- "This makes ambisonic rendering suitable for certain sound for aesthetic reasons, e.g. ambience or moving audio sources." (p. 17) → di lato §5.4 o §4.4: la scelta fra oggetti e Ambisonics come scelta di carattere, non solo tecnica.
- "Originated in game audio, object audio becomes the de facto foundation of the new immersive audio taxonomy." (p. 2) → §1.1, genealogia: l'audio a oggetti viene dai giochi.
- "hurdles remain in mass content production and distribution as the content producers would naturally be faced with a learning curve in mastering the new technology." (p. 22) → §1.1: la conclusione vede solo un problema di apprendimento tecnico.

## Metodo riusabile
Nessun metodo sperimentale. Due cose servono come riferimento tecnico:
- La tabella delle tre famiglie (canali, oggetti, scena) e il glossario di SMPTE ST 2098 (Audio Object, Bed, Soundfield Group; pp. 14-15): utile per il glossario della tesi.
- L'elenco dei metodi di resa con i loro difetti: VBAP localizza bene ma con larghezza che cambia secondo la direzione; Ambisonics ha energia costante ma immagine meno netta (pp. 15-17). Utile per spiegare perché la stessa scena ADM suona diversa su 7.1.4 e in binaurale.

## Come si collega al mio lavoro
Sun descrive con precisione la catena che la tesi usa: metadati di posizione, renderer, impianto. Cita l'ADM, il renderer EBU (EAR) e la raccomandazione ITU per il renderer ADM (p. 20). Il suo racconto, però, si ferma al mix. Lo spazio nasce quando il tecnico muove una sfera nella finestra di Atmos che imita una sala con lo schermo davanti (p. 10). Per la musica propone di ricavare gli oggetti da brani stereo già finiti (p. 20). È il paradosso del §1.1 detto senza accorgersene: il formato libera lo spazio dalla sala, ma nessuno scrive lo spazio insieme alla musica.

Per il §7.4 il testo dà un argomento tecnico: senza metadati l'upmix alla cieca è molto difficile (p. 19). I metadati ADM scritti dalle regole del cap. 4 sono quindi anche un archivio della scena. Per il §7.3 Sun ammette che l'esperienza finale dipende dal renderer della sala (p. 15), ma non lo misura. Qui si aggancia [[moiragias2023listener]]: l'effetto dell'impianto esiste, ma da stereo a 5.1 è piccolo. Vedi [[itu_bs2076]], [[herre2015mpegh]], [[carpentier2015spat]], [[catena2024]] in [[MOC_standard_tecnici]].

## Gap / limiti (spazio che lascio io)
- Rassegna industriale senza metodo di selezione della letteratura; molte fonti sono pagine di aziende (pp. 18-22).
- Conflitto d'interessi dichiarato (p. 22). Il confronto fra registrazione ambisonica di primo ordine e binaurale a quattro direzioni è solo "informal" (p. 6).
- Nessuna prova d'ascolto. Lo slogan "mix once, play everywhere" resta un argomento di vendita (p. 2).
- Nessuna parola su composizione, forma musicale o musica per immagini: lo spazio è una proprietà del mix e del formato.
- Refuso: il testo scrive "Pukki" per Pulkki (pp. 15-16); la bibliografia ha la forma giusta (rif. [22]).

## Bibliografia utile da inseguire
- ITU-R BS.2127, *Audio Definition Model renderer for advanced sound systems*, 2019 (rif. [61]) ed EBU Tech 3388, ADM Renderer, 2018 (rif. [60]): il renderer di riferimento per la scena ADM della tesi.
- Lau e Meier 2020, "Optimized binaural rendering of Next Generation Audio using virtual loudspeaker setups", 148th AES Convention (rif. [39]): il renderer binaurale aggiuntivo per l'EAR.
- Zotter e Frank 2012, "All-round ambisonic panning and decoding", *JAES* 60(10): 807-820 (rif. [30]).
- Carpentier, Noisternig e Warusfel 2015, "Twenty years of Ircam Spat" (rif. [36]; nota [[carpentier2015spat]]).
- SMPTE ST 2098-1:2018, *Immersive Audio Metadata* (rif. [2]).

## Note dell'agente (1 gen 2027)
Letto per intero, bibliografia compresa. Sedici stringhe cercate con una ricerca esatta sul testo estratto, pagina per pagina, con a capo e trattini normalizzati. Quindici sono alla pagina indicata: le undici citazioni della sezione "Cosa citare", la frase sul conflitto d'interessi (p. 22), "are no longer limited by a fixed 5.1 loudspeaker arrangement" (p. 2), "informal" (p. 6) e "which represents an idealized cinema model" (p. 3). La sedicesima, sulla finestra di Atmos che imita una sala, è a p. 10 e non a p. 11 come avevo scritto: corretta, e resa in parafrasi. I dati su Atmos per la casa (128 oggetti, 34 altoparlanti, p. 21) e sui 2000 brani (p. 20) sono parafrasati. La lettura "il compositore non compare mai" è mia.
