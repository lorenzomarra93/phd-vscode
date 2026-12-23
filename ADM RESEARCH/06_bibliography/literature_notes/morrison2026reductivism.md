---
title: "On the Reductivism of Disentangled Representations in AI Music Applications"
authors: "Morrison, Landon; McPherson, Andrew"
year: 2026
venue: "Music and Data 1(1), pp. 85-112 (University of California Press), doi:10.1525/mad.2026.1.1.85"
citekey: morrison2026reductivism
strand: [analitico, compositivo]
tags: [spectral-descriptors]
status: letta
pdf: "https://spiral.imperial.ac.uk/bitstreams/9f0b4031-928b-4fb0-9d2b-b064d201e9c3/download (versione dell'editore nel deposito aperto dell'Imperial College; scaricata il 23 dic 2026). Letta per intero il 23 dic 2026, testo e figure (dalle didascalie); note scorse, lette quelle citate qui. Pagine: quelle stampate della rivista (pp. 85-112)."
related: ["[[siedenburg2026]]", "[[gille2025insights]]", "[[ghisi2017]]", "[[carpentier2016_annotazioni]]", "[[MOC_filone_analitico]]", "[[MOC_filone_compositivo]]"]
---

# Morrison e McPherson 2026, i descrittori come costruzione

*Nota dell'agente (23 dic 2026, pomeriggio). Fonte da verificare del digest del 23 dic. Serve al §5.8, D2: dove l'analisi sbaglia. Il testo dice che separare un suono in fattori indipendenti (altezza, volume, timbro) è una scelta di chi costruisce lo strumento, non una scoperta, e mostra un caso preciso in cui una misura spettrale esagera una differenza. Saggio critico, non un esperimento. DOI preso dal PDF.*

## Riferimento completo
Morrison, L. e McPherson, A. (2026). On the Reductivism of Disentangled Representations in AI Music Applications. *Music and Data*, 1(1), 85-112. University of California Press. https://doi.org/10.1525/mad.2026.1.1.85. Morrison: Eastman School of Music, University of Rochester; McPherson: Dyson School of Design Engineering, Imperial College London (p. 85). Il DOI è stampato a p. 85. `accademico.py cerca` dà la voce aperta senza DOI e una seconda voce chiusa con DOI 10.1525/9780520438972-006, che sembra la stessa opera in un volume dell'editore: da controllare prima di sceglierne uno. Non in `tesi.bib` (`accademico.py "c'e"` risponde NO). Il 23 dic pomeriggio `accademico.py aggiungi 10.1525/mad.2026.1.1.85` ha risposto "NON VERIFICATA" (DOI non ancora su OpenAlex): la voce resta fuori da `tesi.bib` finché OpenAlex non la registra.

## In una frase
Gli autori criticano le "rappresentazioni districate" dell'IA musicale, cioè l'idea che un suono si possa scomporre in fattori indipendenti da girare come manopole, e lo mostrano su due sistemi di trasferimento del timbro (DDSP e RAVE) e su due brani (Schubert, *Convergence*; Feldman, *Produce and Control*).

## Tesi / risultato centrale
- **La tesi.** "these applications rely on a reduction of sound from a dynamic relational phenomenon to a fixed entity composed of independent parameters." (p. 85). Districare presuppone che i fenomeni si analizzino in "control knobs that only affect one thing at a time" (p. 89).
- **Due presupposti.** Primo, la musica come oggetto: "First, it assumes that music is an object rather than a relational activity, with the audio signal providing all of the data that we need." (p. 90). Secondo, l'esistenza di fattori "veri" nascosti nei dati. Ma serve sempre un intervento umano (etichette, rilevatori d'altezza), quindi "disentangled representations are effectively constructed rather than being indicative of some objective reality underlying the data." (p. 91).
- **Il timbro dipende dalla misura.** "How timbre ultimately gets defined depends on the underlying metrics of evaluation involved in its context of use, which can vary dramatically between different fields of study." (p. 91). Il MIR usa decine di descrittori per predire; la psicologia ne usa pochi per spiegare (p. 91).
- **DDSP.** Altezza e volume sono tolti all'inizio con rilevatori espliciti; il timbro è "quello che resta" (p. 92). Il rilevatore unico d'altezza esclude suoni polifonici o senza altezza (p. 92). "notions of pitch and loudness are enacted by DDSP at least as much as they are extracted by it." (p. 93).
- **RAVE.** Nessun rilevatore d'altezza, ma 128 dimensioni latenti senza significato musicale; anche dopo la riduzione, ogni dimensione è spesso "some entangled combination of such features" (p. 93, citando Caillon ed Esling). Il decoder separa comunque parte armonica e rumore (pp. 93-94).
- **La misura spettrale sbaglia.** Entrambi i sistemi si addestrano con la perdita spettrale a più scale (MSS). Questa misura ignora la fase e "a slight detuning between two audio signals will place energy into different FFT bins in at least some of the scales, with the result that the loss function may exaggerate the difference between the signals" (p. 94). Il risultato udibile: lo strumento si riconosce, ma l'esecuzione no; gli attacchi diventano approssimazioni sfocate (p. 94).
- **Timbro e contenuto.** "the systems cannot truly separate timbre and musical content, since these things were never separate to begin with." (p. 95).
- **Conclusione.** Non rifiutano i sistemi; chiedono di vederli come "differently entangled" e di dichiarare le scelte (p. 105): "disentanglement is not only a performance; it is performative in the sense of enacting the reality it purports to describe." (p. 105).

## Cosa citare (e dove nella mia tesi)
Citazioni copiate dal testo estratto; pagine stampate.
- "a slight detuning between two audio signals will place energy into different FFT bins in at least some of the scales, with the result that the loss function may exaggerate the difference between the signals" (p. 94) → §5.8, D2: un caso tecnico preciso di misura e percezione che divergono. Due suoni quasi uguali all'orecchio risultano lontani per una distanza spettrale. Si mette accanto alla metameria di Lostanlen e Han 2026 (`lostanlen2026musical`, da leggere): anche lì suoni con forme d'onda diverse suonano simili.
- "How timbre ultimately gets defined depends on the underlying metrics of evaluation involved in its context of use, which can vary dramatically between different fields of study." (p. 91) → §5.8, D2 e §5.1: i descrittori dello strumento *timbro e spazio* sono una scelta da dichiarare, non il timbro stesso.
- "disentangled representations are effectively constructed rather than being indicative of some objective reality underlying the data." (p. 91) → §5.1: appoggio alla frase "il timbro non ha una geometria data, costruirla è una scelta".
- "these applications rely on a reduction of sound from a dynamic relational phenomenon to a fixed entity composed of independent parameters." (p. 85) → §5.2 e ipotesi del cap. 5: un argomento esterno per leggere i rapporti fra suoni e non i valori isolati.
- "The focus on spectral metrics and on separating harmonic and noisy components leads to smeared behavior of attack transients" (p. 94) → §5.8, D2: l'attacco è il punto in cui le misure spettrali a finestra perdono di più. Vale anche per la qualità "attacco" dello strumento, misurata con il baricentro temporale.

## Metodo riusabile
Non c'è un metodo sperimentale. Si possono riusare due domande come controllo della D2. (1) Per ogni descrittore dello strumento: quale scelta umana lo fissa (finestra, soglia, rilevatore)? Il testo mostra che il rilevatore d'altezza e la perdita MSS decidono già che cosa conta come differenza (pp. 92-94). (2) Una prova semplice ispirata a p. 94: prendere due suoni quasi uguali (lo stesso suono leggermente stonato) e verificare se la distanza di brillantezza o di spettro dello strumento li separa più di quanto l'orecchio faccia. Se sì, è un caso di errore dell'analisi da riportare nel §5.8.

## Come si collega al mio lavoro
La tesi usa descrittori (brillantezza, rumorosità, attacco) per decidere distanze nello spazio. Morrison e McPherson non parlano di spazio, ma attaccano proprio l'idea che questi parametri siano fattori indipendenti del suono. La risposta della tesi può essere che la regola 1 non pretende di trovare fattori veri: li sceglie e li dichiara, come il §5.1 già dice. Il testo rafforza questa posizione e le dà un nome critico. Si collega a [[siedenburg2026]] (timbro come insieme di indizi), a [[ghisi2017]] (un solo parametro percettivo per concatenazione), alle annotazioni di Lorenzo su [[carpentier2016_annotazioni]] (timbro e forma spaziale restano separati nei sistemi di resa), e a [[gille2025insights]], dove l'analisi spaziale mostra una sorgente "much sharper than it actually is". Per la storia della metafora dello spazio del timbro c'è già in `tesi.bib` l'articolo di Morrison 2024 (`morrison2024timbre`, da leggere). Una mia inferenza, che il testo non prova: la stessa critica vale per la posizione spaziale come "fattore" separato dal timbro; la P1 v1.1 (con attacchi sincroni lo spazio non divide l'accordo) ne è un esempio pratico.

## Gap / limiti (spazio che lascio io)
- **Nessuno spazio.** Il testo non parla di posizione, altoparlanti o sale. Per la D3 non serve.
- **Nessun dato percettivo.** La critica della perdita MSS è un ragionamento tecnico; il testo non misura quanto la distanza esagerata si senta. Il giudizio sugli attacchi sfocati non viene da prove d'ascolto (p. 94).
- **Critica, non proposta.** Gli autori dicono chiaramente di non offrire un metodo migliore (p. 105). La tesi deve costruirlo: descrittori dichiarati, confronto con l'ascolto, rapporti invece di valori.
- **Oggetto diverso.** Il bersaglio è l'IA generativa (DDSP, RAVE, voce), non i descrittori classici della psicoacustica, che gli autori trattano solo di passaggio (p. 91). Va usato con questa cautela.

## Bibliografia utile da inseguire
- Siedenburg, K., Fujinaga, I. e McAdams, S. 2016, "A Comparison of Approaches to Timbre Descriptors in Music Information Retrieval and Music Psychology", *Journal of New Music Research* 45(1): 27-42 (nota 42; già in `tesi.bib` come `siedenburg2016comparison`).
- Aucouturier, J.-J. e Bigand, E. 2012, "Mel Cepstrum & Ann Ova: The Difficult Dialog Between MIR and Music Cognition", ISMIR 2012: 397-402 (nota 42).
- Morrison, L. 2024, "Timbre Space: On the Flat History of a Multidimensional Metaphor", *Music & Science* 7 (nota 41; già in `tesi.bib` come `morrison2024timbre`).
- Engel, J. et al. 2020, "DDSP: Differentiable Digital Signal Processing", arXiv, doi:10.48550/arXiv.2001.04643 (nota 21).
- Caillon, A. e Esling, P. 2021, "RAVE: A Variational Autoencoder for Fast and High-Quality Neural Audio Synthesis", arXiv, doi:10.48550/arXiv.2111.05011 (nota 21).
- Hayes, B., Saitis, C. e Fazekas, G. 2023, "Sinusoidal Frequency Estimation by Gradient Descent", ICASSP 2023 (nota 57; il problema della stonatura nella perdita spettrale).
- Reed, C. N. et al. 2024, "Shifting Ambiguity, Collapsing Indeterminacy: Designing with Data as Baradian Apparatus", *ACM Transactions on Computer-Human Interaction* 31(6): 1-41 (nota 49).
