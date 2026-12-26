---
title: "Spatial Audio Quality Perception (Part 2): A Linear Regression Model"
authors: "Conetta, Robert; Brookes, Tim; Rumsey, Francis; Zieliński, Sławomir; Dewhirst, Martin; Jackson, Philip; Bech, Søren; Meares, David; George, Sunish"
year: 2015
venue: "Journal of the Audio Engineering Society 62(12), pp. 847-860 (fascicolo datato 2014 December)"
doi: "10.17743/jaes.2014.0047"
citekey: conetta2015spatial
strand: [percettivo, standard]
tags: [perceptual-eval, binaural, spectral-descriptors, renderer-agnostic]
status: letto
pdf: "https://openresearch.surrey.ac.uk/view/delivery/44SUR_INST/12138622140002346/13140315830002346 (Surrey Open Research, accesso aperto; scaricato il 26 dic 2026). Letto per intero (pp. 847-860 più la copertina del deposito). Le pagine citate sono quelle della rivista."
related: ["[[toole2006loudspeakers]]", "[[papadimitriou2026towards]]", "[[riionheimo2021movieb]]", "[[marentakis2016]]", "[[kato2014effect]]", "[[smith2018]]"]
---

# Conetta et al. 2015, un ascoltatore artificiale per la qualità spaziale

*Nota dell'agente (26 dic 2026, pomeriggio, capitolo 5). Testo letto per intero.*

## In una frase
Il progetto QESTRAL (Surrey, Bang & Olufsen, BBC) costruisce un modello che prevede la qualità spaziale percepita a partire da misure fatte su due segnali di prova sintetici, resi in 5 canali e ripresi in binaurale in un ambiente anecoico simulato. Il modello viene tarato su 308 giudizi di ascoltatori esperti (parte 1 dello studio), che valutano sei brani degradati da 48 processi tipici dell'impianto di casa (downmix, codifica, altoparlanti spostati, canali scambiati, e altri).

## Tesi / risultato centrale
Bastano cinque misure e due componenti principali per prevedere il giudizio con r = 0,89 e un errore (RMSE) dell'11 %, dopo una correzione per i suoni di qualità alta (pp. 853 e 856). La misura più importante riguarda la posizione delle sorgenti nel fronte (scarto angolare fra 0° e 30° e fra 330° e 350°); la seconda è l'IACC su 9 bande, legata ad avvolgimento e larghezza; la meno importante è spettrale e riguarda il timbro (p. 856). La prima componente, spaziale, spiega il 73 %; la seconda, timbrica, il 2 % (p. 853). Il modello però non sa nulla del brano: per lo stesso processo sbaglia in un verso con il rock e lo sport, che hanno sorgenti nei canali posteriori, e nell'altro con la musica classica, che dietro ha solo riverbero (p. 855). Con gli algoritmi di surround virtuale la previsione va al contrario (r = -0,92, ma su soli 4 casi, p. 854).

## Cosa citare (e dove nella mia tesi)
- "the model has no input variable related to program type and so is incapable of making program-specific predictions." (p. 855) → §5.8 (D2): un caso preciso di misura che non vede il contenuto. Il modello misura l'impianto con segnali di prova, non i rapporti fra i suoni del brano. Lo stesso guasto pesa in modo diverso secondo che cosa c'è dietro.
- "Fig. 6a illustrates, for one SAP, this program-specific quality over-estimation (for TV sport and rock/pop music, having foreground sources in the rear channels) and underestimation (for classical music, having only reverberation in the rear)." (p. 855) → §5.8 (D3): quanto un cambio d'impianto si sente dipende da come è composta la scena. È un argomento a favore dell'idea che la tenuta al cambio di sala sia una proprietà del brano, non solo della sala.
- "The results revealed a strong correlation between spatial and timbral perception" (p. 851) e "They can also impact on timbre and it is possible that timbral changes can influence spatial perception." (p. 856) → §5.8 (D2): anche qui spazio e timbro non si separano nel giudizio. Si lega a [[kato2014effect]] e a Marentakis e Saitis 2020.
- "Although anechoic reproduction will sound different to reproduction in a listening room, it is expected that the perceptual effect of a SAP on a program item replayed anechoically will be very similar to its effect on reproduction in a listening room." (p. 848) → §5.8 (D3): l'ipotesi che i rapporti (qui: l'effetto di un guasto) reggano meglio dei valori assoluti quando cambia la stanza. Gli autori la scrivono, ma non la provano: è la forma della D3 detta da altri, in un campo vicino.
- "The 14% inter-listener error is indicative of the sometimes highly subjective nature of quality perception." (p. 850) → §5.7: anche con ascoltatori esperti il disaccordo è grande. Un numero da tenere presente per l'ascolto con i colleghi.
- Le otto definizioni degli attributi spaziali date agli ascoltatori (Tab. 3, p. 850: coverage angle, larghezza della sorgente, larghezza dell'insieme, avvolgimento, spaziosità, distanza, profondità, posizione) → §5.7: un vocabolario breve e già definito, da adattare se ai colleghi si chiede di nominare che cosa cambia.

## Metodo riusabile
Due idee. La prima: per sapere quali attributi un processo cambia, due ascoltatori esperti segnano su una scala a quattro gradi quanto cambia ciascuno degli otto attributi (p. 850). È un passo veloce prima di una prova vera, utile per il §5.7. La seconda: confrontare il giudizio dal centro e da 1 m a destra (Tab. 10, p. 855). Nelle sale ICST si può fare lo stesso con due posti d'ascolto.

## Come si collega al mio lavoro
QESTRAL fa l'opposto dello strumento *timbro e spazio*: misura l'impianto con segnali di prova e ignora il brano, mentre lo strumento misura i suoni del brano e ignora l'impianto. Il risultato più utile per il §5.8 è proprio il limite che gli autori ammettono: senza sapere che cosa c'è nella scena, la misura sbaglia in versi opposti per brani diversi. Per D3 dà due appoggi. L'ipotesi che l'effetto di un cambio sia simile in stanze diverse (p. 848) è la stessa forma della domanda della tesi, ma non è provata. E fra i processi c'è "Altered loudspeaker locations" (Tab. 8, p. 854), cioè un caso di impianto diverso, previsto bene (r = 0,85). Va accanto a [[papadimitriou2026towards]] (le sale ICST misurate come sistema), [[toole2006loudspeakers]] (stanza e adattamento), [[riionheimo2021movieb]] (errori nei canali posteriori che nessuno nota) e [[marentakis2016]].

## Gap / limiti (spazio che lascio io)
- Il modello è tarato e provato sugli stessi dati: "At this stage of the research, the model’s accuracy has been tested only against the data from which it was developed and subsets of that data." (p. 856).
- Ambiente anecoico simulato (p. 847): la stanza non entra nel modello. Gli autori dicono che, se l'ipotesi del suono in stanza non regge, bisognerà aggiungere le riflessioni (p. 848).
- Solo qualità complessiva rispetto a un riferimento, mai rapporti fra suoni. Nessuna scena composta per il test, solo brani commerciali (Tab. 9, p. 854).
- Solo ascoltatori esperti, con il rischio dichiarato per la generalità (p. 849).
- Formato 5 canali, nessun canale alto.
- Correzione a posteriori per i suoni di qualità alta (Eq. 3, p. 853), che gli autori stessi dicono discutibile.
- Incoerenze da segnalare se lo si cita: nell'Eq. 2 il primo coefficiente è 361.887 (p. 852), nella Tab. 6 è 61.887 (p. 853); il fascicolo porta "Vol. 62, No. 12, 2014 December" mentre `tesi.bib` dà l'anno 2015; in `tesi.bib` l'autore è "Robert Conetta and et al", da completare con i nove nomi.

## Bibliografia utile da inseguire
- Conetta et al. 2014, *Spatial Audio Quality Perception (Part 1): Impact of Commonly Encountered Processes* (JAES 62, pp. 831-846), rif. [1]: i dati d'ascolto, l'effetto del posto e del brano.
- Rumsey 2002, *Spatial Quality Evaluation for Reproduced Sound: Terminology, Meaning, and a Scene-Based Paradigm* (JAES 50), rif. [24]: le definizioni degli attributi.
- Zieliński et al. 2005, confronto fra qualità di base e fedeltà timbrica e spaziale (JAES 53), rif. [28]: la sovrapposizione fra spazio e timbro.
- Conetta 2011, tesi di dottorato (Surrey, aperta su epubs.surrey.ac.uk/39628/), rif. [27]: i dettagli dei due test brevi.

## Note dell'agente (26 dic 2026, pomeriggio)
Letto per intero il PDF depositato a Surrey (versione editoriale AES, aperta): introduzione, rassegna dei modelli, scelta dei dati e delle misure, segnali di prova, regressione PLS, correzione, valutazione per processi, brani e posti, conclusioni, appendice con le iterazioni (Tab. 12) e note biografiche. Le citazioni sono copiate dal testo estratto con pdftotext e verificate pagina per pagina. Il primo link AES di `tesi.bib` e il link epubs non davano il PDF; ha funzionato il link openresearch. Il collegamento fra p. 848 e la D3 è una mia lettura.
