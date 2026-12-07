---
title: "The Timbre Toolbox: Extracting audio descriptors from musical signals"
authors: "Peeters, Geoffroy; Giordano, Bruno L.; Susini, Patrick; Misdariis, Nicolas; McAdams, Stephen"
year: 2011
venue: "Journal of the Acoustical Society of America 130(5): 2902–2916; doi:10.1121/1.3642604"
citekey: peeters2011
strand: [analitico, percettivo]
tags: [spectral-descriptors]
status: letto
pdf: "manoscritto accettato (accesso aperto, repository McGill): https://mcgill.scholaris.ca/bitstreams/13660f8a-14d0-479c-9a8b-c451cf3d10e7/download (scheda https://hdl.handle.net/20.500.14905/78246). Letto per intero il 7 dic 2026 (testo, tabelle e didascalie; 48 pp. di PDF). Le pagine citate sono quelle del manoscritto, numerate in basso da 1 a 47 (la p. N del manoscritto è la p. N+1 del PDF, perché la prima pagina è un frontespizio). La versione a stampa (pp. 2902–2916) non è stata vista: prima di citare nella tesi, ricontrollare le pagine sulla versione dell'editore."
related: ["[[bernardes_tivlib]]", "[[tremblay2021]]", "[[mcadams2022]]", "[[librosa]]"]
---

# Peeters, Giordano, Susini, Misdariis e McAdams 2011, la Timbre Toolbox

*Nota dell'agente (7 dic 2026, giro del pomeriggio, modulo B). Serve a §5.2 (quali descrittori, con quali statistiche) e a §2.6 (gli strumenti di analisi). Testo citato dal paper ICST e dal cap. 5, finora senza nota.*

## In una frase
Gli autori presentano una raccolta di funzioni Matlab che calcola molti descrittori audio del timbro da quattro rappresentazioni del segnale, e misurano su più di 6000 suoni strumentali quanto i descrittori si ripetono fra loro.

## Tesi / risultato centrale
Gli studi sul timbro usano descrittori diversi, calcolati in modi diversi, e questo rende i risultati poco confrontabili: alla letteratura manca "an exhaustive standard for the acoustical characterization of the signals" (p. 5). La Timbre Toolbox organizza i descrittori come operatori (per esempio la formula del centroide) applicati a rappresentazioni d'ingresso (inviluppo d'energia, STFT, modello uditivo ERB, parziali armoniche) (pp. 7–9). Sui 6037 suoni della McGill University Master Samples (p. 23) l'analisi delle correlazioni trova due cose. La scelta della rappresentazione cambia poco; la scelta della statistica (mediana o scarto interquartile) cambia molto (pp. 26, 28–29). I descrittori si raccolgono in circa dieci gruppi "relatively independent" (abstract, p. 3), con correlazioni fra gruppi sotto 0,6 in valore assoluto (p. 33).

## Cosa citare (e dove nella mia tesi)
- Il timbro escluso dalla posizione: "The term “timbre” encompasses a set of auditory attributes of sound events in addition to pitch, loudness, duration and spatial position." (p. 4). → §5.1, §2.3: la definizione standard tiene timbro e spazio separati per costruzione; la tesi lavora proprio sul loro rapporto.
- Il nome: "audio descriptors" per i parametri acustici correlati a una dimensione percettiva, da Grey e Gordon 1978 in poi (p. 5); nel campo MIR lo stesso oggetto si chiama di solito "feature" (nota 1, p. 34). → §5.2, per fissare il lessico.
- Globali e variabili nel tempo: alcuni descrittori danno un solo valore per tutto il suono (il Log-Attack-Time), altri una sequenza di valori su finestre brevi (il centroide spettrale) (p. 7). → §5.2, §5.4: lo strumento *timbro e spazio* usa entrambi i tipi.
- Mediana e scarto interquartile: "we consider only the median as a measure of central tendency and the interquartile range as a measure of variability" (p. 21), perché i frame di silenzio fanno da valori anomali e falsano media, deviazione standard, minimo e massimo (p. 21). → §5.4: argomento per riassumere i descrittori dello strumento con statistiche robuste.
- Il risultato pratico più forte: gli studi futuri "should focus their attention on the statistical characterization of the time-varying audio descriptors, rather than on the fine-tuning of the characteristics of the spectrotemporal representations from which the descriptors are extracted" (p. 29). → §5.2, §2.6: giustifica l'uso di descrittori calcolati con strumenti diversi (Python, FluCoMa) purché le statistiche siano dichiarate.
- Il minimo da misurare: almeno una tendenza centrale dei descrittori spettrali, una loro dispersione nel tempo, un descrittore dell'energia e dell'inviluppo, uno della periodicità "(e.g., F0 or Noisiness)" (pp. 30–31). E: "Notably, this minimum requirement characterizes few or none of the previous studies on the perception of musical timbre." (p. 31). → §5.2: controllo sulle qualità scelte per lo strumento (brillantezza, rumorosità, attacco, densità).
- Il numero dieci è provvisorio: "the 10-cluster estimates reported here should be considered as a working estimate" (p. 31); chi lavora su un altro corpus deve ripetere l'analisi (p. 31). → §5.8.
- Cautela d'uso: "one should always keep in mind the meaning of each representation and descriptor when interpreting the descriptor values" (p. 12). → §5.8 (dove l'analisi sbaglia).
- Baricentro temporale: "It distinguishes percussive from sustained sounds." (p. 15). → §5.4, accanto a Kazazis et al. 2021 per l'attacco.

## Metodo riusabile
Tre cose. 1) Separare rappresentazione, operatore e statistica quando si descrive un descrittore: nel §5.4 ogni qualità dello strumento si può dichiarare così (per esempio: centroide, da STFT, mediana su 3 s). 2) Stimare la ridondanza con la correlazione di rango di Spearman, distanza 1 − |ρ|, e un raggruppamento gerarchico (pp. 24–26): si può rifare sui suoni dello studio per vedere se brillantezza e rumorosità portano informazioni diverse. 3) I parametri di analisi: STFT con finestra di Hamming di 23,2 ms e passo di 5,8 ms (p. 9); parziali armoniche con finestra di 100 ms, passo di 25 ms e 20 parziali (pp. 10–11); inizio e fine dell'attacco con il metodo "weakest-effort", con soglie che si adattano al segnale (p. 14).

## Come si collega al mio lavoro
È la fonte di riferimento per le definizioni dei descrittori del capitolo 5. FluCoMa ([[tremblay2021]]) ne è il lato pratico dentro Max, librosa ([[librosa]]) quello in Python. Il corpus della Timbre Toolbox è fatto di note singole di un solo strumento, senza accordi né insiemi (p. 23): la tesi invece applica i descrittori a strati di una scena, e usa le distanze fra suoni, non i valori di un suono. Per il passaggio dai descrittori allo spazio del timbro vedi [[mcadams2022]].

## Gap / limiti (spazio che lascio io)
Lo spazio è escluso dalla definizione di timbro (p. 4) e non compare mai nel resto del testo. Il corpus è di note isolate di strumenti occidentali, durate fino a circa 8 s (pp. 23–24); gli autori dicono che i risultati valgono per insiemi di suoni simili (p. 32). Nessun ascolto: la ridondanza è statistica, non percettiva. La tesi chiede altro: quali descrittori servono a comporre i rapporti fra suoni in una sala, e se reggono il cambio di sala.

## Bibliografia utile da inseguire
Krimphoff, McAdams e Winsberg 1994 (descrittori e spazio del timbro). Peeters 2004, rapporto tecnico CUIDADO sui descrittori (metodo "weakest-effort"). Caclin et al. 2005 (già in `tesi.bib`: `caclin2005acoustic`). Giordano et al. 2010, sulla riduzione dei descrittori con l'analisi delle componenti principali (p. 31). Kazazis, Esterer, Depalle e McAdams 2017, confronto fra Timbre Toolbox e MIRtoolbox su suoni di prova (segnalato nella bibliografia ICST).
