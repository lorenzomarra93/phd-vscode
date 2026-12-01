# Modulo 3. Dal segnale al descrittore: rappresentazioni e statistiche (16 novembre 2026)

## 3.1 La catena in quattro passi (Peeters et al. 2011)
1. **Segmentazione:** dove comincia e finisce l'evento. Nella Timbre Toolbox l'unità è l'evento sonoro.
2. **Rappresentazione d'ingresso:** in che forma si guarda il segnale (inviluppo, STFT, banco di filtri uditivi, modello armonico).
3. **Descrittore:** una formula applicata alla rappresentazione. Globale (un valore per evento) o variabile nel tempo (un valore per finestra).
4. **Riassunto statistico:** come si riduce la serie temporale a pochi numeri.

## 3.2 Le rappresentazioni
- **Inviluppo d'energia.** Ampiezza nel tempo, calcolata ad alta risoluzione temporale. Ne derivano tempo d'attacco, decadimento, centroide temporale, durata efficace.
- **STFT (trasformata di Fourier a breve termine).** Spettro di finestre brevi e sovrapposte. Compromesso tempo/frequenza: risoluzione in frequenza Δf = fs/N. Una finestra lunga separa le armoniche ma sfoca gli attacchi; una corta fa il contrario. Timbre Toolbox: finestra di Hamming di 23,2 ms, passo di 5,8 ms (circa 172 valori al secondo). Ampiezza o potenza: la potenza dà più peso ai picchi forti, e un centroide in potenza è diverso da uno in ampiezza.
- **Scale uditive (ERB, Bark, Mel).** L'orecchio risolve meglio le basse frequenze: le bande critiche sono strette in basso e larghe in alto. ERB (Glasberg & Moore 1990) e Bark (Zwicker) raggruppano lo spettro come la coclea, con un banco di filtri gammatone o raggruppando i bin della STFT. Mel è la scala delle MFCC. Un centroide in Hz e uno in ERB danno numeri diversi; la brillantezza segue meglio le scale uditive (la nota su Wessel 1979 parla già del centroide corretto con il modello di Zwicker).
- **Modello armonico (sinusoidale).** Si stimano la fondamentale e le parziali (frequenza e ampiezza nel tempo). È la base dei descrittori armonici: rapporto pari/dispari, tristimulus, inarmonicità, deviazione spettrale armonica. Timbre Toolbox: finestra di Blackman di 100 ms, passo di 25 ms. Richiede un'altezza: sui rumori non funziona (il limite del modulo 1). L'analisi con Loris del 12 ottobre è questa rappresentazione.
- **Modulazioni spettro-temporali.** Quanto lo spettrogramma oscilla nel tempo (Hz) e lungo le frequenze (cicli per ottava). È la rappresentazione di Thoret et al. 2021, vicina alla corteccia uditiva.
- **Embedding appresi.** Vettori prodotti da reti addestrate (CLAP e simili). Ne parliamo nel modulo 4.

## 3.3 Globali e variabili nel tempo
- **Globali:** tempo d'attacco (in log), centroide temporale, durata efficace. Hanno bisogno di un evento delimitato: per questo la scelta di un profilo per eventi (3 ottobre) non è solo pratica, è una condizione dei descrittori temporali.
- **Variabili:** centroide, spread, flatness, flux… uno per finestra.

## 3.4 Il riassunto statistico: mediana e scarto interquartile
- La Timbre Toolbox usa solo **mediana** (tendenza centrale) e **scarto interquartile (IQR)** (variabilità). Motivo dichiarato: le finestre di silenzio danno valori privi di senso per il timbro, che diventano valori anomali e spostano molto media, deviazione standard, minimo e massimo. Una soglia di loudness eliminerebbe il silenzio, ma è difficile da generalizzare fra suoni diversi.
- Esempio: nel silenzio il centroide misura il rumore di fondo, spesso molto acuto. Un suono scuro con molte pause risulta "brillante" se si usa la media.
- Per una distribuzione normale la mediana è uguale alla media e l'IQR vale 1,349 volte la deviazione standard.
- **Il risultato più importante del paper:** cambiare la rappresentazione (STFT in ampiezza o in potenza, ERB) cambia poco le correlazioni fra descrittori. Cambiare la statistica (mediana o IQR) le cambia molto: le mediane dei descrittori variano insieme in un modo, gli IQR in un altro. Conclusione degli autori: conviene curare la caratterizzazione statistica dei descrittori nel tempo più che la messa a punto delle rappresentazioni. Per il profilo morfologico: la variabilità di un descrittore porta informazione propria, non è rumore attorno al valore centrale.
- Dall'analisi delle correlazioni emergono circa **dieci gruppi** di descrittori relativamente indipendenti (modulo 4).

## 3.5 Tre trappole per la pipeline
1. **Frequenza del profilo e attacchi.** Un profilo a 25 Hz ha un valore ogni 40 ms. Un pizzicato o un colpo ha un attacco di pochi millisecondi: a 25 Hz non si misura. Il tempo d'attacco va calcolato sull'inviluppo a risoluzione piena (passo di pochi ms) e salvato come valore globale dell'evento; la serie a 25–50 Hz serve per ciò che cambia più lentamente.
2. **Silenzio e code.** Escludere o pesare per energia le finestre deboli, o usare mediana e IQR. Lo stesso vale per le code di riverbero negli stem non asciutti.
3. **Miscele.** Un descrittore calcolato su un mix descrive il mix (modulo 1, domanda 3). Prima si separa (Loris, HPSS, maschere spettrali), poi si descrive.

## 3.6 Domande di verifica
1. Un suono scuro con lunghe pause: perché la media del centroide lo fa sembrare brillante, e che cosa fai?
2. Il profilo è a 25 Hz. Puoi misurare il tempo d'attacco di un pizzicato? Come lo risolvi?
3. Nel paper della Timbre Toolbox, che cosa cambia di più le correlazioni fra descrittori: la rappresentazione o la statistica? Che cosa ne ricavi per il profilo morfologico?

## Fonti
- Peeters, G., Giordano, B. L., Susini, P., Misdariis, N., & McAdams, S. (2011). The Timbre Toolbox: Extracting audio descriptors from musical signals. *JASA* 130(5), 2902–2916. https://www.mcgill.ca/mpcl/files/mpcl/peeters_2011_jasa.pdf (verificati sul testo: finestre, mediana/IQR e motivazione, effetto rappresentazione vs statistica, dieci gruppi).
- Peeters, G. (2004). *A large set of audio features for sound description (similarity and classification) in the CUIDADO project*. Rapporto IRCAM.
- Glasberg, B. R., & Moore, B. C. J. (1990). Derivation of auditory filter shapes from notched-noise data. *Hearing Research* 47, 103–138.
- Lerch, A. (2012). *An Introduction to Audio Content Analysis*. Wiley-IEEE (2ª ed. 2023).
- Caetano, M., Saitis, C., & Siedenburg, K. (2019). Audio content descriptors of timbre. In *Timbre: Acoustics, Perception, and Cognition*, Springer SHAR 69, cap. 11.

## Risposte e discussione (16 novembre)
1. **Lorenzo:** calcola anche le pause col rumore di fondo, letto come alte frequenze; si può mettere una soglia d'ampiezza, una specie di gate. **Giusto.** Precisazione: Peeters et al. scartano la soglia perché un valore assoluto non vale per tutti i suoni. Soluzione robusta: soglia relativa al picco dell'evento (per esempio −40 o −60 dB dal massimo) più mediana e IQR; oppure statistiche pesate per l'energia, che danno poco peso alle finestre deboli senza un taglio netto.
2. **Lorenzo:** no, l'attacco è più veloce di 40 ms; risoluzione più alta per gli attacchi. **Giusto.** In pratica: inviluppo a passo di pochi ms (RMS o Hilbert), inizio e fine dell'attacco col metodo "weakest effort" di Peeters (2004) invece delle soglie fisse 10 %–90 %, che sono instabili; log del tempo d'attacco salvato come valore globale dell'evento. Attenzione: l'attacco percepito non coincide con quello fisico (la nota su Wessel 1979: attacchi diversi spostano il momento percepito).
3. **Lorenzo:** la statistica. **Giusto.** Manca la conseguenza: nel profilo ogni descrittore variabile va salvato almeno con due numeri (mediana e IQR), e la distanza fra profili deve includere la variabilità come dimensione propria. Due suoni con lo stesso centroide mediano e IQR diversi (uno fermo, uno che si muove) sono timbricamente diversi.
