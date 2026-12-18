---
title: "Advanced sound system for programme production (Recommendation ITU-R BS.2051-3)"
authors: "ITU-R (Radiocommunication Sector, Study Group 6)"
year: 2022
venue: "ITU, Recommendation ITU-R BS.2051-3 (05/2022), BS Series; Ginevra 2022, con correzioni editoriali del marzo 2023"
citekey: itu_bs2051
strand: [standard]
tags: [ADM, object-based, renderer-agnostic]
status: letto
pdf: "PDF gratuito ITU (www.itu.int/dms_pubrec/itu-r/rec/bs/R-REC-BS.2051-3-202205-I!!PDF-E.pdf), 22 pp. di PDF, pagine stampate 1–20 (pagina stampata = pagina PDF − 2). Letto PER INTERO il 10 dic 2026 sul testo estratto con pdftotext; le tabelle 2 e 13 e le figure 1–2 sono immagini e non le ho viste (ho letto le loro didascalie e note)."
related: ["[[zotter2019ambisonics]]", "[[MOC_standard_tecnici]]"]
---

# ITU-R BS.2051-3 (2022), le disposizioni di altoparlanti per l'audio avanzato

*Nota dell'agente (10 dic 2026, giro del pomeriggio). Citata nel cap. 4 della tesi, §4.5: "il palcoscenico frontale, il settore fra i canali anteriori sinistro e destro a ±30° (ITU-R BS.2051)". Il §4.6 e il §4.8 usano il 7.1.4, che nella norma è il Sound System J (4+7+0). Letta per verificare gli angoli dei frontali, gli intervalli ammessi, la disposizione 4+7+0 (dove stanno gli altoparlanti "dietro" a cui R1 manda la tensione) e la convenzione degli angoli. La verifica del 6 dic in `salute_della_tesi.md` aveva già trovato l'intervallo +30 .. +45; qui c'è la lettura intera.*

## In una frase
La raccomandazione definisce il "sistema audio avanzato" (a canali, a oggetti, a scena, o misto, sempre con metadati) e fissa dieci disposizioni di altoparlanti per la produzione, da A (0+2+0) a J (4+7+0), più le cuffie (Z), con etichette, angoli nominali e intervalli ammessi.

## Tesi / risultato centrale
- **Definizioni (p. 3).** Audio a oggetti: elementi separati con metadati che permettono a un renderer di generare i segnali "most appropriate to the playback system"; "The metadata may vary over time, for example to change the spatial position of an element of the content." Audio a scena (es. HOA): "The programme production is decoupled from the reproduction and allows the creation of mixed programme material while being agnostic to the number and position of the target loudspeakers."
- **Requisiti per i metadati (pp. 3–4).** Un modello standardizzato che contenga tutto il necessario per riprodurre un programma "in all reproduction scenarios [...] based on a single representation", con elementi "fully described such that they can be used by any renderer" e uno schema XML aperto (p. 4). È la descrizione dei requisiti a cui risponde l'ADM (BS.2076), che però qui non è nominato.
- **Etichette e angoli (p. 4).** Etichetta = iniziale dello strato (M, U, T, B) + azimut a tre cifre. "Azimuth: the azimuth angle expressed in degrees, positive values rotate to the left when facing the front." Il centro dello schermo è a 0°.
- **Tabella 1 (pp. 5–7).** M+030 e M−030 (±30°, elevazione 0) sono presenti in tutte e dieci le disposizioni. Nota 1: "The loudspeakers are assumed to be on a sphere" (p. 7); se non lo sono, vanno allineati in tempo al punto d'ascolto centrale.
- **Intervalli e simmetria (p. 9).** Gli altoparlanti "should be placed within the sectors defined by the azimuth and elevation range as given in Tables 3 to 12 to lessen the sound quality variations by loudspeaker positions differences." Le coppie con azimut nominale oltre 45° possono essere simmetriche entro 10°; le altre coppie devono essere perfettamente simmetriche. Le posizioni reali vanno salvate nei metadati, e il programma va adattato quando passa a un altro impianto (p. 9).
- **Sound System J, 4+7+0 (tabella 12, p. 14).** L/R "+30 .. +45" e "–30 .. –45" (elevazione 0); C a 0°; Lss/Rss da ±85 a ±110; Lrs/Rrs da ±120 a ±150; Ltf/Rtf da ±30 a ±45 di azimut e da +30 a +55 di elevazione; Ltb/Rtb da ±100 a ±150, elevazione da +30 a +55; un LFE. Fra i due surround dello stesso lato l'angolo deve stare fra 30° e 60° (p. 14). Nessun altoparlante a 180°.
- **Confronto con i formati più vecchi.** Nei sistemi B–E (derivati da BS.775) L e R sono fissi a ±30° (tabelle 4–7, pp. 9–11); l'intervallo ±30 .. ±45 compare nei sistemi G, I e J (tabelle 9, 11, 12, pp. 12–14). Nel sistema H (9+10+3) i frontali principali sono a ±45 .. ±60 e quelli a ±22,5 .. ±30 si chiamano "Front left centre" e "Front right centre" (tabella 10, p. 13).
- **Cuffie (p. 17).** Il sistema Z: chi produce "should also be able to monitor the programme via headphones"; azimut ed elevazione non si applicano. La norma non dice nulla sul rendering binaurale.
- **Schermo (allegato 2, p. 20).** Gli schermi televisivi sono "frequently narrower than the defined angular spacing between the main left and right loudspeakers (e.g. M+030 and M-030)", quindi suono e immagine "cannot be reliably aligned"; i metadati riferiti allo schermo e la coppia Lsc/Rsc risolvono il problema.

## Cosa citare (e dove nella mia tesi)
- Tabella 12, p. 14: L e R del 4+7+0 a "+30 .. +45" e "–30 .. –45". → §4.5: "a ±30° nominali (fino a ±45° nel 4+7+0, ITU-R BS.2051-3, tab. 12)".
- "loudspeakers should be placed within the sectors defined by the azimuth and elevation range [...] to lessen the sound quality variations by loudspeaker positions differences." (p. 9). → §4.5 e §4.8: la norma stessa ammette che le posizioni reali variano e chiede di salvarle nei metadati e adattare il programma; la calibrazione su un impianto è dello stesso genere.
- "The metadata may vary over time, for example to change the spatial position of an element of the content." (p. 3). → §4.1 e §4.4: la posizione che cambia nel tempo è prevista dalla definizione stessa di audio a oggetti.
- "The programme production is decoupled from the reproduction [...] agnostic to the number and position of the target loudspeakers." (p. 3). → §4.9 e cap. 5: la norma dice "agnostico" per l'audio a scena; per gli oggetti parla di un renderer che genera i segnali adatti all'impianto.
- Allegato 2, p. 20. → cap. 3 (film): lo schermo è spesso più stretto di ±30°, quindi il "palcoscenico frontale" a ±30° non coincide con lo schermo.

## Metodo riusabile
- **Usare le tabelle come intervalli, non come punti.** Per un controllo di robustezza, rifare il rendering (o il calcolo del vettore energia di [[zotter2019ambisonics]], eq. 2.7, p. 32) con L/R a ±30° e a ±45°, Lrs/Rrs a ±120° e a ±150°, e vedere se le posizioni del caso di studio cambiano lato o settore.
- **Convenzione degli angoli.** Nella norma l'azimut positivo va a sinistra (p. 4); nell'ADM-OSC del §4.4 $x$ positivo va a destra. Chi converte posizioni fra i due deve cambiare segno; va detto in una nota del §4.4 se la tesi riporta angoli in gradi.

## Come si collega al mio lavoro
La raccomandazione è la cornice normativa dell'uscita del motore: oggetti con metadati di posizione che cambiano nel tempo, resi su un impianto che la norma definisce per intervalli. Fissa i numeri che la tesi usa (±30°, 4+7+0) ma non dà alcuna ragione percettiva per preferire il fronte: è una scelta di L1 appoggiata su Ratliff 1974, Mills 1958 e Blauert, e la norma serve solo per gli angoli. Si collega a [[MOC_standard_tecnici]] e, per il comportamento del fronte fitto in un impianto ITU, a [[zotter2019ambisonics]] (pp. 80–81).

## Gap / limiti (spazio che lascio io)
Una norma di produzione: dice dove stanno gli altoparlanti e che cosa i metadati devono contenere, non come una posizione si percepisce né perché scegliere una posizione invece di un'altra. Nessuna parola su partitura, composizione o regole. Il binaurale è ridotto a due canali di cuffia (p. 17). Il 7.1.4 dei prodotti Dolby non è nominato: l'equivalenza con il 4+7+0 è mia, sulla base del numero e della posizione degli altoparlanti.

## Bibliografia utile da inseguire
ITU-R BS.775 (sistema 3/2 e LFE, Annesso 7 per il livello −10 dB dell'LFE, citato in nota 5, p. 7); ITU-R BS.1909 (requisiti di prestazione del sistema avanzato, pp. 2, 9); Report ITU-R BS.2159 (prove soggettive sulle disposizioni, p. 1); ITU-R BS.2076 (ADM), che la tesi già cita.

## Che cosa conferma, precisa o smentisce del cap. 4
- **§4.5, "il settore fra i canali anteriori sinistro e destro a ±30° (ITU-R BS.2051)": conferma il valore nominale, precisa l'intervallo.** M+030 e M−030 sono a ±30° in tutte le disposizioni (tab. 1, pp. 5–7), ma nel 4+7+0, cioè il 7.1.4 del caso di studio, L e R possono stare fino a ±45° (tab. 12, p. 14). Proposta: "a ±30° nominali (fino a ±45° nel 4+7+0)".
- **§4.5, la ragione percettiva del palcoscenico frontale: la norma non c'entra.** BS.2051 non dice nulla sulla stabilità delle immagini fantasma; il capitolo fa bene a citarla solo per l'angolo e a chiamare la scelta "di L1".
- **§4.8, "R1 manda la tensione dietro": precisa che cosa c'è dietro nel 7.1.4.** Nel 4+7+0 i surround posteriori stanno fra ±120° e ±150° e non c'è un altoparlante a 180° (tab. 12, p. 14): fra Lrs e Rrs restano almeno 60° senza altoparlanti, fino a 120°. Le voci mandate dritte dietro sono immagini fantasma su quella coppia larga. È un'inferenza dalla tabella, non una frase della norma, ma rafforza il limite già scritto nel §4.8.
- **§4.6, "Renderer Dolby Atmos [...] in configurazione 7.1.4": da precisare la corrispondenza.** La norma chiama la disposizione 4+7+0 (Sound System J); "7.1.4" non compare. Basta una volta "7.1.4 (4+7+0, ITU-R BS.2051-3)".
