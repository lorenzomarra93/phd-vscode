# Modulo 4. Il catalogo dei descrittori: formule, correlati percettivi, ridondanza (16 novembre 2026)

Notazione: a_k ampiezza del bin k, f_k sua frequenza, p_k = a_k / Σ a_k (lo spettro trattato come distribuzione di probabilità).

## 4.1 La forma dello spettro: i momenti
- **Centroide** μ = Σ f_k p_k. Baricentro dello spettro. Correlato più solido di tutta la letteratura timbrica: **brillantezza**.
- **Dispersione (spread)** σ = √(Σ (f_k − μ)² p_k). Quanto lo spettro è largo attorno al centroide. Molto correlata al centroide nei suoni naturali.
- **Asimmetria (skewness)**: energia sbilanciata sotto o sopra il centroide. **Curtosi**: spettro piatto (< 3) o appuntito (> 3) attorno al centroide.
- **Kazazis, Depalle & McAdams (2022):** con stimoli sintetici che variano un descrittore alla volta, gli ascoltatori stimano intervalli e rapporti per centroide, dispersione, asimmetria, rapporto pari/dispari, deviazione spettrale e pendenza. Esistono scale percettive a intervalli e a rapporti per questi descrittori: si può dire "il doppio più brillante" e misurarlo. Le scale non sono lineari in Hz.

## 4.2 Pendenza, rolloff, piattezza
- **Pendenza (slope):** retta di regressione dell'ampiezza sulla frequenza. Quanto cala lo spettro verso l'acuto.
- **Rolloff:** frequenza sotto la quale sta il 95 % dell'energia (Timbre Toolbox; librosa usa l'85 % come valore predefinito). Un'altra misura della brillantezza.
- **Piattezza (flatness):** media geometrica / media aritmetica dello spettro di potenza. Vicina a 0 = tonale (picchi), vicina a 1 = rumore (spettro piatto). Spesso espressa in dB. Correlato: rumorosità, tonale contro rumoroso.

## 4.3 Il cambiamento nel tempo
- **Flusso spettrale:** distanza fra spettri successivi. È la seconda dimensione di Grey e la terza di McAdams 1995. Attenzione: lo stesso nome copre formule diverse. Timbre Toolbox: *spectral variation* = 1 − correlazione normalizzata fra due spettri successivi. Altri: distanza euclidea fra spettri normalizzati. Il flusso con raddrizzamento a semionda serve invece a trovare gli attacchi, ed è un'altra cosa. Va sempre dichiarata la formula.

## 4.4 I descrittori armonici (servono un'altezza)
- **Fondamentale F0** e **inarmonicità:** scarto pesato delle parziali da h·F0 (campane, piano grave, metalli).
- **Rapporto pari/dispari:** energia delle armoniche dispari su quella delle pari (il clarinetto nel registro grave ha armoniche pari deboli).
- **Tristimulus** (Pollard & Jansson 1982): T1 = fondamentale, T2 = armoniche 2–4, T3 = armoniche dalla 5 in su, ciascuna sul totale. Un "colore" in tre coordinate, per analogia con la visione.
- **Irregolarità o deviazione spettrale** (Krimphoff 1994): quanto l'inviluppo delle armoniche è frastagliato rispetto a una versione levigata.
- **Rapporto armonico/rumore** (noisiness): energia non spiegata dalle armoniche sull'energia totale.

## 4.5 Inviluppo e descrittori globali
- **Log del tempo d'attacco** = log₁₀(t_fine − t_inizio). Prima dimensione di McAdams 1995. Inizio e fine col metodo "weakest effort" (Peeters 2004).
- **Centroide temporale:** baricentro dell'energia nel tempo. Distingue suoni percussivi (energia all'inizio) da suoni tenuti.
- **Durata efficace:** tempo sopra una certa frazione dell'energia massima (Timbre Toolbox: 40 %).
- **Modulazione d'ampiezza:** frequenza e profondità di tremolo e vibrato d'ampiezza.

## 4.6 Energia
- **RMS** e **loudness** (Zwicker, ISO 532-1, in sone). Non sono timbro, ma servono a normalizzare e a pesare le altre statistiche. Non c'è timbro senza controllo dell'intensità: la brillantezza percepita cresce col livello.

## 4.7 I modelli psicoacustici (Zwicker & Fastl)
- **Sharpness (acutezza, acum, DIN 45692):** centroide della loudness specifica su scala Bark, con un peso maggiore sopra i 3 kHz circa. È il centroide passato attraverso un modello dell'orecchio.
- **Roughness (ruvidità, asper):** sensazione da modulazioni rapide fra circa 15 e 300 Hz, massima attorno ai 70 Hz. 1 asper = tono di 1 kHz a 60 dB modulato al 100 % a 70 Hz.
- **Fluctuation strength (forza di fluttuazione, vacil):** modulazioni lente, massima a circa 4 Hz.
- **Czedik-Eysenberg & Reuter (DAGA 2025):** la brillantezza giudicata segue la sharpness (r = 0,73), la ruvidità segue la roughness di Vassilakis in scala log (0,82), la percussività segue la differenza di loudness fra parte percussiva e armonica dopo HPSS (0,71).

## 4.8 MFCC e rappresentazioni apprese
- **MFCC:** energie in bande Mel → logaritmo → trasformata del coseno. c0 ≈ energia, c1 ≈ inclinazione dello spettro (legata inversamente alla brillantezza), i coefficienti alti = dettagli dell'inviluppo. Compatte e ottime per classificare; poco leggibili.
- **Embedding (CLAP e simili):** vettori di centinaia di dimensioni da reti addestrate. Tian et al. (ISMIR 2025): per la somiglianza timbrica vincono le *style embeddings* di CLAP. Catturano anche l'identità della sorgente (modulo 1), ma non dicono perché due suoni sono simili.

## 4.9 La ridondanza: i dieci gruppi della Timbre Toolbox
Su oltre 6000 suoni strumentali, le correlazioni fra descrittori formano circa dieci gruppi relativamente indipendenti. I quattro grandi (verificato sul testo):
1. **mediane dei descrittori spettrali** (centroide, curtosi…);
2. **IQR dei descrittori spettrali**;
3. **descrittori temporali ed energetici** (log del tempo d'attacco, variabilità dell'energia);
4. **periodicità** (F0, rumorosità).
Gli altri sono gruppi minori. Regola pratica: un descrittore per gruppo, o una distanza che tenga conto delle correlazioni (componenti principali, distanza di Mahalanobis). Tre descrittori dello stesso gruppo pesati alla pari contano tre volte la stessa dimensione.

## 4.10 Che cosa vuol dire per "uno o molti"
- Il profilo v1 (sharpness, roughness, loudness, centroide, rolloff, piattezza in dB, percussività HPSS, armonicità Praat) contiene **tre misure della brillantezza** (centroide, rolloff, sharpness), quasi certamente nello stesso gruppo.
- Per la fusione contano soprattutto i gruppi 3 e 4: sincronia degli attacchi e periodicità comune (modulo 5). Il centroide pesa di più per l'affinità e la distinzione.

## 4.11 Domande di verifica
1. Un tono armonico con poche parziali acute e un rumore filtrato a banda stretta hanno lo stesso centroide. Quale descrittore li distingue?
2. Perché la sharpness è preferibile al centroide in Hz per la brillantezza? Quando il centroide può bastare?
3. Nel profilo v1 ci sono centroide, rolloff e sharpness insieme. Che cosa succede alla distanza timbrica se li pesi alla pari, e come lo risolvi?

## Fonti
- Peeters et al. (2011), Timbre Toolbox, *JASA* 130(5) (formule, rolloff 95 %, weakest effort, gruppi verificati sul testo).
- Peeters, G. (2004). Rapporto CUIDADO, IRCAM.
- Kazazis, S., Depalle, P., & McAdams, S. (2022). Interval and ratio scaling of spectral audio descriptors. *Frontiers in Psychology* 13, 835401. https://www.frontiersin.org/articles/10.3389/fpsyg.2022.835401
- Pollard, H. F., & Jansson, E. V. (1982). A tristimulus method for the specification of musical timbre. *Acustica* 51, 162–171.
- Zwicker, E., & Fastl, H. (2007). *Psychoacoustics: Facts and Models*, 3ª ed. Springer (sharpness, roughness, fluctuation strength).
- DIN 45692 (2009), sharpness. ISO 532-1 (2017), loudness di Zwicker.
- Vassilakis, P. (2001). *Perceptual and physical properties of amplitude fluctuation and their musical significance*. Tesi, UCLA.
- Czedik-Eysenberg, I., & Reuter, C. (2025). DAGA 2025 (vedi `strumenti_analisi_audio.md`).
- Tian et al. (2025). ISMIR 2025 (somiglianza timbrica con CLAP; vedi `strumenti_analisi_audio.md`).
- Caetano, Saitis & Siedenburg (2019), cap. 11, SHAR 69.

## Risposte e discussione (16 novembre)
1. **Lorenzo:** inarmonicità. **Famiglia giusta, descrittore sbagliato.** L'inarmonicità misura quanto le parziali si scostano dai multipli di F0: richiede delle parziali e sul rumore non è definita. Distingue un tono armonico da uno inarmonico (corda contro campana), non un tono da un rumore. Qui servono **piattezza** (picchi contro spettro piatto) o **rumorosità / armonicità** (rapporto armonico-rumore, Praat), cioè il gruppo 4, periodicità. Anche la curtosi aiuta: il tono ha picchi stretti.
2. **Lorenzo:** perché tiene conto dei modelli dell'orecchio. **Giusto ma da sviluppare.** Tre cose concrete: (a) scala Bark al posto di Hz: in Hz l'acuto ha moltissimi bin e pesa troppo; (b) loudness specifica: tiene conto del mascheramento e delle curve isofoniche, quindi del livello; (c) peso sopra i 3 kHz tarato sui giudizi di acutezza. Il centroide basta quando si confrontano suoni allo stesso livello, nella stessa regione spettrale, per ordinarli dentro una famiglia omogenea; e quando serve velocità (la sharpness di MoSQITo costa circa 2,5 s di calcolo per secondo d'audio).
3. **Lorenzo:** danno valori diversi, quindi distanze diverse; uno per gruppo. **Soluzione giusta, diagnosi da correggere.** Il problema non è che danno valori diversi, ma che sono molto correlati: pesati alla pari, contano tre volte la brillantezza, che finisce per dominare la distanza rispetto ad attacco, percussività, armonicità. Uno per gruppo: tenere la sharpness, che ha la validazione percettiva migliore. Alternative: componenti principali o distanza di Mahalanobis, che tolgono le correlazioni automaticamente.
