---
title: "A listener preference model for spatial sound reproduction, incorporating affective response"
authors: "Moiragias, George; Mourjopoulos, John"
year: 2023
venue: "PLOS ONE 18(6): e0285135, pubblicato il 14 giugno 2023; doi:10.1371/journal.pone.0285135. Audio and Acoustic Technology Group, University of Patras. Editor dell'articolo: Sławomir K. Zieliński."
citekey: moiragias2023listener
strand: [percettivo]
tags: [perceptual-eval, emotion, channel-correlation]
status: letta
pdf: "https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0285135&type=printable (PLOS ONE, versione editoriale, CC BY); scaricato il 1 gen 2027. 24 pagine PDF. L'articolo ha solo il numero e0285135: le pagine citate sono quelle del PDF, stampate in fondo a ogni pagina come \"n / 24\". Testo estratto con pdftotext. Letto per intero, bibliografia compresa; le formule e le figure solo nel testo che le commenta. Dati su figshare: doi:10.6084/m9.figshare.22776620.v1 (p. 1)."
related: ["[[francombe2017evaluation]]", "[[agrawal2020]]", "[[cuadrado2020arousing]]", "[[williams2024camera]]", "[[MOC_percettivo]]"]
---

# Moiragias e Mourjopoulos 2023: la musica piace per la musica, poi per l'impianto

*Nota dell'agente (1 gen 2027, giro del pomeriggio). Per §7.3 (regole indipendenti dall'impianto, ascolto che dipende dall'impianto; tema D). Voce `da-leggere` del cap. 7, aggiunta il 1° gen dal solo abstract.*

**Metadati.** Autori, titolo, rivista, volume, numero, anno e DOI corrispondono a `tesi.bib`. Due precisazioni. Il campo `pages` di `tesi.bib` ha la forma `e0285135--e0285135`: basta `e0285135`. Il campo `perche` dice che il testo "mostra che il giudizio cambia con l'impianto di ascolto": è vero solo a metà. Stereo e 5.1 piacciono più del mono, ma fra stereo e 5.1 la differenza non è significativa (p. 14).

## In una frase
Venticinque ascoltatori di Patrasso giudicano 15 estratti di musica di circa 20 secondi in mono, stereo e 5.1, in tre sedute a distanza di circa 10 giorni: prima quanto piace il brano, poi avvolgimento e chiarezza, infine l'esperienza d'ascolto complessiva (OLE) e l'emozione provata (valenza e attivazione); gli autori ne ricavano modelli lineari e un "albero lineare" che predicono l'OLE.

## Tesi / risultato centrale
Il fattore più forte è quanto piace il contenuto (CP), giudicato prima in cuffia e in mono (pp. 3, 9). In tutti i modelli CP ha il peso maggiore; l'impianto, o l'avvolgimento, pesa meno; l'attivazione quasi niente (p. 17). L'albero lineare spiega un po' di più (R² corretto 0,679 contro 0,619-0,635 dei modelli lineari; tabella 6, p. 20). Aggiunge un dettaglio: se il brano non piace affatto (CP ≤ −24), l'avvolgimento conta poco; se piace, contano anche avvolgimento e attivazione (pp. 17-18).

Sull'impianto: l'avvolgimento separa bene i tre formati (d = 2,6 stereo contro mono, 3,8 surround contro mono, 1 surround contro stereo); la chiarezza separa poco stereo e surround (d = 0,36; tabella 3, p. 13). L'OLE sale dal mono allo stereo e al 5.1, ma il passo da stereo a 5.1 non è significativo (d = 0,3, p = .075; tabella 4, p. 14). Gli autori parlano di saturazione (p. 14).

Sull'emozione: il segno dell'attivazione dipende dal brano, non dal formato (p. 15). Il valore assoluto dell'attivazione invece cresce con stereo e 5.1 rispetto al mono, senza differenza fra stereo e 5.1 (p. 16). La valenza coincide quasi con l'OLE (r = 0,829), e per questo esce dall'analisi (p. 15).

Un risultato tecnico utile: un modello dell'avvolgimento calcolato sul segnale (da George et al., rif. [44, 45] del testo: trasformata di Karhunen-Loève, correlazione interaurale, rapporto fra energia dietro e davanti) spiega l'84% della varianza dei giudizi medi (R² corretto 0,843, p. 14). Nei modelli dell'OLE può prendere il posto dei giudizi degli ascoltatori (p. 17).

## Cosa citare (e dove nella mia tesi)
Citazioni copiate dal testo estratto e ricontrollate con una ricerca esatta; pagine del PDF (n / 24).
- "Although OLE ratings for both St and Sr are statistically significant different of those for M (evoking higher OLE ratings), the difference between St and Sr is not significant, indicating that potentially the Sr system does not further increase OLE ratings." (p. 14) → §7.3: più canali non vuol dire un ascolto migliore. Va con Agrawal et al. 2020 ("irrespective of the content" come idea minoritaria) e con Williams et al. 2024 (*Gravity* in Atmos contro stereo, nessuna differenza di immersione).
- "This indicates that the emotional response related to A depends primarily on the stimulus and not on the different reproduction format." (p. 15) e "Thus, both St and Sr reproduction formats lead to more intense Arousal-related emotions compared to mono (M)." (p. 16) → §7.3 e §1.1: l'impianto non cambia la direzione dell'emozione, al massimo la sua intensità, e solo rispetto al mono. Per la tesi: l'emozione viene dalla musica; lo spazio la amplifica poco.
- "CP has the highest standardized value" (p. 17), detto di tutti e tre i modelli → §7.3: chi ascolta giudica prima il brano, poi l'impianto. Argomento per non misurare una regola spaziale chiedendo "ti piace?": il contenuto copre l'effetto dello spazio.
- "Due to the high variance explained by the Envelopment Model, subjects’ ratings of Env in S2 can be substituted by objective signal-derived features" (p. 14) → §7.3 e §7.2: una misura di avvolgimento sul segnale, da calcolare sui render dello stesso oggetto ADM su impianti diversi. Con cautela: il modello è rifatto su questi dati, con altri coefficienti (p. 5).
- "in accordance with a previous research by Francombe et al. [59], in which the increased listener envelopment (immersion) of the reproduced sound field had been established as the spatial attribute with stronger impact on listeners’ preference." (p. 13) → §7.3: ponte con Francombe et al. 2017 (parte 2, `francombe2017evaluationb`, ancora da leggere).
- Definizione data agli ascoltatori: "Envelopment defines the extent to which sound encloses (‘wraps’) and engages the listener" (p. 10) → §7.3: una definizione operativa pronta, se la tesi chiede l'avvolgimento in una prova d'ascolto.
- "Although the above models cannot be generalized at this stage" (p. 19) → cautela da riportare quando si cita il modello.

## Metodo riusabile
- Tre sedute separate per staccare il giudizio sul brano da quello sull'impianto (pp. 3, 8-9). Il criterio CP sceglie per ogni ascoltatore cinque brani che coprono tutta la scala del gradimento (tabella 2, pp. 10-11). Utile se la tesi fa ascoltare render diversi della stessa scena: prima si misura quanto piace la musica, poi si confrontano i render.
- La ripetizione nascosta di un formato per scartare chi giudica a caso (p. 11).
- Il modello dell'avvolgimento dal segnale (pp. 4-5, 13-14), con le grandezze di George et al.: si può calcolare su un render a canali senza ascoltatori.
- Calibrazione: rumore rosa a 85 dBA per ogni altoparlante alla testa di chi ascolta; LFE circa 10 dBA sopra; sala conforme a ITU-R BS.1116 (p. 8).

## Come si collega al mio lavoro
Il §7.3 dice che le regole non dipendono dall'impianto, mentre l'ascolto sì. Moiragias e Mourjopoulos precisano di quanto. Il passo dal mono allo stereo conta; dallo stereo al 5.1 quasi niente, almeno per l'OLE. E il brano conta più di tutto. Per Lorenzo questo sposta la domanda. Non basta chiedere se un impianto più grande "suona meglio". Bisogna chiedere se la forma spaziale scritta dalle regole (R1-R3 del cap. 4, le distanze di timbro del cap. 5) arriva ancora quando l'impianto cambia.

Qui c'è un limite che il testo condivide con Francombe et al. 2017: stereo e 5.1 sono due mix diversi fatti in produzione, e il mono è la somma dei due canali stereo (p. 8). Il confronto fra formati è anche un confronto fra versioni. Una scena scritta da regole e salvata nei metadati ADM è una sola: cambiando il render resta la stessa. È il caso in cui l'effetto dell'impianto si potrebbe isolare (mia lettura, non del testo). Il modello dell'avvolgimento dal segnale potrebbe misurare che cosa il render fa alla stessa scena su 7.1.4, 5.1 e binaurale. Va con [[francombe2017evaluation]], [[agrawal2020]], [[cuadrado2020arousing]] (lo stereo contro il 9.1 non cambia l'emozione dei bambini) e [[williams2024camera]] in [[MOC_percettivo]].

## Gap / limiti (spazio che lascio io)
- Solo 5.1 su altoparlanti economici (KRK Rokit 5, p. 8): niente altezza, niente audio a oggetti, niente binaurale.
- Versioni di mix diverse per ogni formato (p. 8): impianto e mix restano confusi.
- 25 ascoltatori, quasi tutti studenti e ricercatori greci; dodici non avevano mai fatto una prova d'ascolto (p. 8). Cinque brani a testa (p. 10).
- Estratti di 20 secondi: niente forma nel tempo, niente musica per immagini.
- Gli autori stessi dicono che l'analisi brano per brano richiede più dati (p. 19). Citano Zielinski et al. 2003: il downmix danneggia di più i brani con materiale in primo piano anche dietro (p. 19). È proprio il caso delle regole del cap. 4, che mandano la tensione dietro. Resta da provare.
- L'attivazione mescola emozioni diverse: gli autori chiamano lo studio "exploratory" su questo punto (p. 19).

## Bibliografia utile da inseguire
- Schoeffler, Conrad e Herre 2014, "The influence of the single/multi-channel-system on the overall listening experience", AES 55th International Conference (Spatial Audio) (rif. [20]): il precedente diretto.
- Schoeffler, Silzle e Herre 2016, "Evaluation of spatial/3D audio: Basic audio quality versus quality of experience", *IEEE Journal of Selected Topics in Signal Processing* 11(1): 75-88 (rif. [4]): la stessa saturazione con l'audio 3D.
- George et al., "Development and validation of an unintrusive model for predicting the sensation of envelopment arising from surround sound recordings", *JAES* (rif. [45]; il testo indica 2011, 58(12): 1013-1031) e la versione della AES Convention 125, 2008 (rif. [44]).
- Zielinski, Rumsey e Bech 2003, "Effects of down-mix algorithms on quality of surround sound", *JAES* 51(9): 780-798 (rif. [63]).
- Francombe, Brookes, Mason e Woodcock 2017, parte 2 (rif. [59]; `francombe2017evaluationb`). Attenzione: nella bibliografia di Moiragias il DOI di questa voce è quello della parte 1 (10.17743/jaes.2016.0070).
- Rumsey, Zieliński, Kassier e Bech 2005 (`rumsey2005relative`), citato per il peso di timbro e spazio.

## Note dell'agente (1 gen 2027)
Letto per intero. Dodici stringhe cercate con una ricerca esatta sul testo estratto, pagina per pagina, con a capo e trattini normalizzati: undici trovate alla pagina indicata. Le nove citazioni della nota sono tutte fra queste. La dodicesima, "preference of the content has the greatest impact on OLE" (p. 17), non passa la ricerca perché un simbolo di formula cade dentro la parola spezzata: cito solo "CP has the highest standardized value", che passa. La frase "irrespective of the content" è di Agrawal et al. 2020 (p. 406) e viene dalla loro nota, non da questo testo. I numeri (partecipanti, d di Cohen, R²) sono parafrasati dalle pp. 8, 13-20. "formals" a p. 5 è un refuso del testo. La lettura sulla scena ADM unica come caso "separabile" è mia.
