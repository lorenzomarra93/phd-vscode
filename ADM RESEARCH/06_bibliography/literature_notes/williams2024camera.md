---
title: "Camera-Sourced Heart Rate Synchronicity: A Measure of Immersion in Audiovisual Experiences"
authors: "Williams, Joseph; Francombe, Jon; Murphy, Damian"
year: 2024
venue: "Applied Sciences 14(16): 7228, doi:10.3390/app14167228"
citekey: williams2024camera
strand: [percettivo, film, standard]
tags: [atmos, object-based, emotion, perceptual-eval, python-tool]
status: letta
pdf: "https://www.mdpi.com/2076-3417/14/16/7228/pdf (PDF dell'editore ad accesso aperto, CC BY; scaricato il 22 dic 2026). Letta per intero il 22 dic 2026, pp. 1–20 (numerazione stampata 'x of 20', bibliografia pp. 17–20)."
related: ["[[williams2022]]", "[[agrawal2020]]", "[[langiulli2023effect]]", "[[idrovo2022]]", "[[idrovo_thesis]]", "[[mera2016materializing]]", "[[benetello2026immersive]]", "[[MOC_percettivo]]", "[[MOC_film_music]]"]
---

# Williams, Francombe e Murphy 2024, immersione misurata con il battito

*Nota dell'agente (22 dic 2026). Voce `da-leggere` del cap. 3 dal 15 dic. Serve soprattutto al §3.7 (casa e sala) e al cap. 7 §7.3; di lato al §3.1 e al §3.5 D2.*

## Riferimento completo
Williams, J., Francombe, J. e Murphy, D. (2024). Camera-Sourced Heart Rate Synchronicity: A Measure of Immersion in Audiovisual Experiences. *Applied Sciences*, 14(16), 7228. https://doi.org/10.3390/app14167228

## In una frase
Due gruppi guardano i primi 16:35 minuti di *Gravity* (Cuarón 2013), uno con l'Atmos su 7.1.4 Genelec, l'altro con lo stereo Dolby Digital dagli altoparlanti del televisore; l'immersione si misura con un questionario e con la sincronia del battito tra spettatori, ricavata da una telecamera: nessuna differenza tra i gruppi.

## Tesi / risultato centrale
- **Il disegno.** Studio tra gruppi (non confronto diretto), uno spettatore alla volta, in una sala di controllo trattata. Alta gamma: Atmos in Dolby TrueHD su 7.1.4 secondo le guide Dolby. Base: Dolby Digital 2.0 a 320 kbps sugli altoparlanti del TV da 42 pollici (pp. 1, 5–6). Volume pareggiato a orecchio da un ascoltatore esperto; la registrazione binaurale mostra differenze sotto i 200 Hz e sopra i 15 kHz (Figura 2, p. 7).
- **La misura.** ISC-HR: la media delle correlazioni tra il battito di uno spettatore e quello di ciascun altro (equazione 1, p. 4). Il battito viene dal video del volto (pyVHR, finestra di 60 s, passo 1 s) e, per controllo, da una fascia ECG Polar H10 (pp. 7–8). Questionario: i 24 item del Film IEQ più una domanda singola, "While watching the film I felt completely immersed" (p. 9).
- **I numeri.** 32 partecipanti analizzati su 37 (p. 10). Punteggio di immersione: 1411,6 (alta gamma) contro 1404,8 (base), t(30) = 0,086, p = 0,868 (p. 11). ISC-HR dalla telecamera: differenza delle mediane 0,020, p = 0,491 (p. 12). La telecamera segue bene l'ECG: errore medio 1,522 BPM, correlazione media 0,782 (p. 13). ISC-HR e questionario correlano solo dopo aver tolto due valori anomali (SCC = 0,472, p = 0,009 per la telecamera) (p. 13).
- **La conclusione.** "The results of the study suggest that audio presentation alone may not be capable of changing a spectator's feeling of immersion during a film-viewing experience." (p. 16) Gli autori aggiungono: "We now consider that the experiential value of new audio technologies is overstated in this context." (p. 16)
- **Le spiegazioni che danno.** Forse *Gravity* si traduce male fuori dalla sala grande: lo schermo del cinema dà una migliore "spatial congruency between the moving image and the soundtrack", e le guide Dolby per la casa non fissano la misura dello schermo (p. 16). Propongono *Joker* (2019), dove il suono spaziale fa da sfondo e non ricostruisce un ambiente coerente con l'immagine, come stimolo più vicino al mix comune (p. 16).

## Cosa citare (e dove nella mia tesi)
Citazioni copiate dal testo estratto; pagine stampate.
- "The results of the study suggest that audio presentation alone may not be capable of changing a spectator's feeling of immersion during a film-viewing experience." (p. 16) → §3.7 e §7.3: il dato più netto contro l'idea che il formato da solo cambi l'esperienza. Rafforza la posizione della tesi (lo spazio è una decisione di mix, non un effetto del sistema), ma va detto che qui si confronta l'impianto, non le scelte di mix.
- "the dimensions of the cinema screen may provide better spatial congruency between the moving image and the soundtrack" (p. 16) → §3.5 D2 (accoppiamento suono-immagine) e §3.7: in casa la relazione tra posizione del suono e immagine cambia con la misura dello schermo. Un argomento in più per non leggere il mix domestico come quello di sala.
- "The term audio presentation refers to a holistic concept that includes the soundtrack, all aspects of the system utilised for its reproduction, and the acoustics of the room where it is presented." (p. 1) → §3.3, §3.7: definizione utile per separare ciò che la tesi misura (il render dei canali) da ciò che arriva all'orecchio.
- Sulla musica, in parafrasi: nel gruppo base uno spettatore scrive che la musica all'inizio lo ha fatto sentire immerso; due notano che il suono veniva solo dal televisore (p. 10). Nel gruppo alta gamma cinque commenti usano parole come "immersive", "intense" o "impressive", contro due nel gruppo base, ma gli autori non lo considerano un risultato (p. 15) → §3.1: un indizio debole che la musica immerge anche senza spazio. Da usare con cautela: è un solo commento libero.
- Rassegna degli studi precedenti (p. 3), in parafrasi: Lipscomb e Kerins non trovano differenze tra stereo e 5.1 per la musica, con un leggero aumento per le clip di film; Oramus e Neubauer non trovano l'Atmos più immersivo; Williams e colleghi trovano che i suoni dai surround posteriori in un mix 7.1 possono distrarre → §3.7, §3.1: quadro rapido degli esiti nulli o deboli.

## Metodo riusabile
(1) Il disegno tra gruppi, senza confronto diretto, è più vicino alla visione reale di un test A/B; serve al §3.7 come modello se la tesi farà mai un ascolto. (2) La registrazione binaurale con testa artificiale per confrontare le due condizioni nello spettro (Figura 2, p. 7): un controllo semplice da riprendere quando confronto render diversi dello stesso film. (3) Il codice è pubblico (GitHub AudioLabYork, "Camera-Sourced-Heart-Rate-Synchronicity", rif. 67) e usa pyVHR in Python; per la tesi però la misura del battito resta fuori dal metodo.

## Come si collega al mio lavoro
Continua [[williams2022]] (stesso autore, stessa definizione di immersione: "placing one's full attention within the film world", p. 3) e usa il modello a filtri di [[agrawal2020]] (fisico, sensoriale, affettivo; p. 2). Sta accanto a [[langiulli2023effect]], che invece trova effetti del surround, e a [[benetello2026immersive]], che sente una differenza in cuffia con un solo ascoltatore. Sceglie *Gravity* sulla base di [[idrovo_thesis]], Liang 2016 e Mera 2016 (pp. 1, 5); vedi anche [[idrovo2022]]. Per il cap. 3 il punto forte è il §3.7: la differenza tra casa e sala riguarda anche il rapporto con lo schermo, non solo il numero di canali.

## Gap / limiti (spazio che lascio io)
Un solo film, una sola scena, 32 persone; l'alta gamma è una sala di controllo con un televisore da 42 pollici, non una sala cinematografica. Confronta l'intero impianto (Atmos su 7.1.4 contro stereo del TV), quindi non isola lo spazio dal timbro: la Figura 2 mostra che cambiano anche i bassi e gli acuti. Non analizza il mix: non dice dove stanno musica, dialoghi o effetti nei canali. La partitura (Steven Price) non è mai studiata; compare solo in un commento libero. Rispetto alla domanda del cap. 3 il testo non misura come la musica occupa i canali in un corpus; risponde solo in parte alla seconda domanda (per la musica conta lo spazio?), e in modo indiretto, perché la sua variabile è la qualità complessiva della resa, non la posizione della musica. La tesi colma proprio questo: misura il mix, canale per canale, su più film.

Nota sulle fonti: il testo scrive due volte "electroencephalogram (ECG)" (abstract, p. 1) e "electroencephalography (ECG)" (p. 4); dal resto dell'articolo è chiaro che si tratta dell'elettrocardiogramma. Non riprendere la svista.

## Bibliografia utile da inseguire
- Williams, J., Francombe, J. e Murphy, D. 2023, "Exploring the influence of multichannel soundtracks on film immersion", AES International Conference on Spatial and Immersive Audio, Huddersfield: lo studio sui surround posteriori che distraggono. Non è in `tesi.bib`.
- Oramus, T. e Neubauer, P. 2019, "Comparison Study of Listeners' Perception of 5.1 and Dolby Atmos", AES Convention 147, New York: l'Atmos non giudicato più immersivo.
- Lipscomb, S. D. e Kerins, M. 2004, "An empirical investigation into the effect of presentation mode in the cinematic and music listening experience", 8th ICMPC, Evanston: stereo contro 5.1 per musica e per film.
- Liang, D. 2016, "Sound, space, gravity: A kaleidoscopic hearing", parti I e II, *The New Soundtrack* 6: 1–15 e 191–202.
- Mera, M. 2016, "Towards 3-D sound: Spatial presence and the space vacuum", in *The Palgrave Handbook of Sound Design and Music in Screen Media*, 91–111 (in `tesi.bib` come `mera2016towards`).
- Kerins, M. 2021, "Hearing reality in Joker", *New Review of Film and Television Studies* 19: 89–100.
- Hammond, H., Armstrong, M., Thomas, G. A. e Gilchrist, I. D. 2023, "Audience immersion: Validating attentional and physiological measures against self-report", *Cognitive Research: Principles and Implications* 8: 22.
