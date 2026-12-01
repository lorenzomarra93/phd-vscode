# Più di un valore: misurare le differenze di timbro fra quattro suoni

26 novembre 2026. Proposta, **non decisa**. Richiesta di Lorenzo: un solo valore di differenza (colore in comune, 0–1) è poco; dall'analisi spettrale ricavare più valori, solo nel dominio del timbro, efficaci nella percezione; con quattro suoni ognuno si rapporta agli altri tre (6 coppie).

## 1. Perché un valore non basta: le prove dai nostri suoni

Dalla scheda del 18 novembre (`suoni_prova/colore_2026-11-18/`):

- **C5, sinusoide a 1000 Hz contro rumore stretto a 1000 Hz:** sovrapposizione 0,87, spostamento 0,1 bande. Per la misura i due suoni sono quasi uguali; all'ascolto stanno ai due capi dell'asse suono/rumore, che Saariaho usa al posto della tensione armonica. Il profilo per bande non vede la rumorosità.
- **C3b quinta (0,67) e C3c ottava (0,68):** stesso valore. L'ottava però si fonde molto più facilmente, perché i parziali del suono acuto cadono tutti nella serie del grave. Il profilo per bande non vede l'armonicità comune e dipende dall'altezza.
- **Direzione:** due coppie con lo stesso valore possono differire per motivi opposti (B più brillante di A, oppure B più rumoroso). Un numero solo non dice *in che cosa* né *in che verso*.

## 2. Che cosa dice la letteratura

1. **Poche dimensioni reggono alla prova.** Le dimensioni confermate con suoni sintetici sono brillantezza (centroide), tempo d'attacco e irregolarità spettrale (struttura fine: rapporto fra armoniche pari e dispari). Il flusso spettrale crolla quando variano anche centroide e attacco [Caclin et al. 2005]. Oltre alle dimensioni comuni, ogni suono ha tratti propri (*specificità*) che nessuna dimensione condivisa cattura [McAdams et al. 1995].
2. **Circa dieci gruppi di descrittori indipendenti** su oltre 6000 suoni di strumenti; molti descrittori dicono la stessa cosa [Peeters et al. 2011].
3. **Scale percettive.** Kazazis, Depalle e McAdams [2022] ricavano scale a intervalli e a rapporti per centroide, ampiezza (spread), asimmetria (skewness), rapporto dispari/pari, deviazione e pendenza spettrale. Con queste scale una differenza si conta in passi percepiti, non in hertz.
4. **Somiglianza globale.** Le modulazioni spettrotemporali spiegano i cinque assi percettivi dei suoni orchestrali [Elliott et al. 2013] e i giudizi di 17 esperimenti [Thoret et al. 2021]. Per Thoret i pesi sono in parte generici e in parte dipendono dal contesto, cioè dall'insieme di suoni ascoltato. Gli MFCC restano un buon modello dello spazio timbrico dei suoni stazionari [Terasawa et al. 2005] e competitivi anche contro le reti neurali; CLAP dà un vantaggio piccolo [Tian et al. 2025].
5. **Suoni simultanei.** La fusione fra due strumenti dipende dall'inviluppo spettrale, in particolare dall'allineamento del formante principale, che resta quasi fermo al variare dell'altezza: un modello su questi tratti spiega l'87 % dei giudizi di fusione [Lembke & McAdams 2015]. La tassonomia degli effetti di raggruppamento distingue la fusione (aumento timbrico, emergenza timbrica) dall'eterogeneità: due strumenti possono rispettare sincronia e armonicità e non fondersi lo stesso [McAdams, Goodchild & Soden 2022].
6. **Composizione.** Ehresman e Wessel [1978] definiscono l'*intervallo timbrico* come vettore fra due punti dello spazio timbrico; gli ascoltatori ne riconoscono in parte le analogie (A sta a B come C sta a D) [McAdams & Cunibile 1992]. Wessel [1979] usa lo spazio timbrico come struttura di controllo; Lerdahl [1987] costruisce gerarchie e una consonanza timbrica in cui lo spettro armonico è il più stabile; Saariaho [1987] fa dell'asse suono/rumore la tensione del brano. Sul piano semantico tre assi condivisi fra lingue: luminanza, tessitura, massa; la massa è il meno legato alla percezione [Zacharakis et al. 2014].

Conseguenza per noi: le misure devono (a) separare qualità che la percezione separa, (b) dare un verso, (c) contare in passi percepiti, (d) distinguere la somiglianza fra suoni ascoltati uno per volta da ciò che succede quando suonano insieme.

## 3. Tre possibilità

### Proposta 1: quattro qualità, differenze con il segno

**Idea.** Ogni suono ha un profilo nel tempo su quattro qualità, una per gruppo indipendente e ciascuna confermata dall'ascolto. Per ogni coppia si calcola la differenza qualità per qualità, con il segno, in passi percepiti.

| Qualità | Descrittore | Perché |
|---|---|---|
| Brillantezza | sharpness (controllo: centroide sulla scala di Kazazis) | segue l'ascolto meglio del centroide [Czedik-Eysenberg 2025] |
| Rumorosità | armonicità / aperiodicità | l'asse di Saariaho; risolve C5 |
| Forma fine dello spettro | irregolarità, rapporto dispari/pari ("cavo" / "pieno") | dimensione confermata [Caclin 2005] |
| Tessitura | ruvidità (Vassilakis, scala log) per i suoni continui; tempo d'attacco per gli eventi | ruvidità r = 0,82 [Czedik-Eysenberg 2025]; attacco confermato [McAdams 1995] |

Facoltativa: ampiezza spettrale (spread), che Kazazis scala bene.

**Che cosa esce con quattro suoni.** Per coppia: 4 differenze con il segno (24 numeri) e una distanza complessiva. Per suono: la posizione su ogni qualità (chi è il più brillante, il più rumoroso). Lettura compositiva: "A e B hanno la stessa brillantezza, ma B è più rumoroso di 3 passi".

**Nello spazio.** Il menu *Misura* del pannello attuale (oggi sovrapposizione / spostamento) si allarga alle quattro qualità: la regola sceglie *quale differenza* apre o chiude, con il peso ±1 di accordo/contraddizione. Oppure ogni qualità guida uno dei tre rapporti nello spazio (distanza, estensione, vicinanza).

**Pro.** Ogni numero ha un nome; si tara a orecchio; quando l'analisi sbaglia si capisce perché (D2). È l'estensione diretta del nucleo di quattro descrittori del paper (§4.3), senza la loudness, che non è timbro.
**Contro.** Perde le specificità; la brillantezza sale con l'altezza; i pesi fra le qualità vanno tarati.
**Costo stimato.** 1–2 giorni (Python, poi pannello).

### Proposta 2: la costellazione dei quattro

**Idea.** Si guarda il gruppo intero. Una distanza globale per ogni coppia (MFCC con media e scarto, oppure modulazioni spettrotemporali; CLAP come secondo parere) riempie una matrice 4×4. Lo scaling multidimensionale la trasforma in quattro punti: con quattro suoni le sei distanze stanno esattamente in tre dimensioni.

**Che cosa esce.** Per coppia: distanza e direzione (l'intervallo timbrico come vettore). Per suono: isolamento (distanza media dagli altri tre) e vicino più prossimo. Per il gruppo: dispersione e forma del raggruppamento: tutti uno, 3 + 1, 2 + 2, 2 + 1 + 1, quattro distinti. È il vocabolario dei raggruppamenti di Sciarrino e della tassonomia di McAdams, calcolato. Come in Thoret, gli assi che contano li decide l'insieme: la stessa coppia può essere vicina in un gruppo e lontana in un altro. Gli assi si nominano confrontandoli con le quattro qualità della proposta 1.

**Nello spazio.** Si cercano le posizioni degli altoparlanti (o della scena 3D) le cui distanze imitano quelle timbriche (accordo) o le rovesciano (contraddizione: i più simili più lontani), con un allineamento di Procrustes che tiene il baricentro al fronte. Generalizza a quattro suoni l'apertura simmetrica di oggi. Quando la costellazione cambia forma, cambia stato: niente traiettorie, coerente con §4.4.

**Pro.** Rapporti fra tutti e quattro insieme, non sei coppie isolate; la forma del gruppo diventa materiale; si presta all'Ambisonics 3D.
**Contro.** La distanza globale non dice perché due suoni sono vicini (serve la proposta 1 per spiegarla); da un fotogramma all'altro gli assi possono ruotare o ribaltarsi e vanno stabilizzati; misura suoni ascoltati uno per volta, non insieme.
**Costo stimato.** Circa 1 giorno sopra la proposta 1 (o da sola con gli MFCC).

### Proposta 3: che cosa succede quando suonano insieme

**Idea.** Si misura il risultato della sovrapposizione: chi copre chi, chi si fonde con chi. I rapporti diventano asimmetrici.

| Valore | Calcolo | Fondamento |
|---|---|---|
| Mascheramento A → B | quanta loudness di B resta in presenza di A (pattern di eccitazione per banda) | modelli di loudness parziale; mixaggio automatico (Hafezi & Reiss) |
| Allineamento dei formanti | distanza fra i formanti principali degli inviluppi spettrali (non dei profili per banda) | Lembke & McAdams 2015 |
| Armonicità comune | quanto i parziali dei due suoni stanno in una sola serie armonica | fusione per armonicità; Lerdahl 1987; risolve C3 |
| Colore in comune | la misura che c'è già | — |

**Che cosa esce.** 12 valori di mascheramento orientati (A → B ≠ B → A) e 6 indici di fusione. Per suono: quanto è coperto dagli altri tre, cioè la sua salienza nel gruppo. Per coppia: una lettura nelle categorie della tassonomia (aumento, emergenza, eterogeneità).

**Nello spazio.** Separare due suoni li libera dal mascheramento. La regola può separare dove il mascheramento è forte (accordo con la leggibilità) o tenere insieme due suoni che si fondono, per far nascere un timbro nuovo (contraddizione). È il caso più diretto di "aprire un suono".

**Pro.** È la misura più vicina all'ascolto di suoni simultanei; l'asimmetria dà una gerarchia (chi domina); si lega a §2.2 e §2.6 del paper.
**Contro.** Dipende dal livello relativo (la normalizzazione attuale lo toglie) e dall'altezza; modelli più complessi e più lenti; validati quasi solo su strumenti. La sincronia, che già c'è, resta necessaria ma è fuori dal dominio del timbro.
**Costo stimato.** 2–3 giorni.

## 4. Raccomandazione (di Claude)

La proposta 1 come base: è leggibile, si tara a orecchio, continua il pannello e il paper, e serve comunque a spiegare le altre due. Sopra, la 2 se i quattro suoni si alternano o si sovrappongono a tratti; la 3 se suonano quasi sempre insieme.

## 5. Domande aperte per Lorenzo

1. I quattro suoni suonano insieme o si alternano?
2. Sono continui (come i suoni di prova) o eventi con attacco?
3. L'altezza: fissa, diversa fra i suoni, oppure cambia?
4. Serve un valore per passaggio (tavola dei rapporti) o curve nel tempo a 25 al secondo come ora?
5. La scheda d'ascolto del 18 novembre è compilata? C3 e C5 sono i casi che decidono.

## 6. Dopo le risposte di Lorenzo (26 novembre, sera)

Risposte: (1) a volte suonano insieme, a volte si alternano; (2) eventi con attacco; (3) l'altezza cambia nel tempo; (4) valore per passaggio o curve: non sa; (5) la scheda del 18 novembre non è compilata.

**Conseguenze.**
- *Eventi:* l'unità di analisi è l'evento, non il fotogramma. Ogni suono sta sulla sua traccia, quindi gli attacchi si trovano traccia per traccia senza confusione. L'attacco entra fra le qualità ed è la dimensione più solida della letteratura (McAdams 1995, Caclin 2005).
- *Altezza che cambia:* il colore in comune salta a ogni cambio di nota (quinta e ottava già lo mostrano). Lorenzo chiede solo il timbro, quindi le misure devono essere il più possibile indipendenti dall'altezza: brillantezza dall'inviluppo spettrale lisciato, non dai parziali; l'altezza (f0) si misura per evento ma resta fuori dalle differenze, come colonna di controllo insieme alla sharpness assoluta.
- *Insieme e alternati:* servono sia le differenze fra suoni (valgono sempre) sia i rapporti di simultaneità (solo quando due eventi si sovrappongono).
- *Valore o curve:* un valore per evento, tenuto fino all'evento successivo. In Reaper diventa una curva a gradini: uno stato che cambia solo quando un suono attacca. Coincide con il principio di §4.4 del paper (stati, non traiettorie). La lisciatura resta un cursore.
- *Scheda non compilata:* la scheda del 18 novembre era per suoni continui ad altezza fissa, quindi è in parte superata. La taratura a orecchio passa alla verifica già prevista nel paper (§4.3): eventi sintetici in cui cambia una qualità alla volta, a più altezze.

**Disegno combinato proposto (1 + 3 ridotta + 2 gratis).**

*Per evento, per ogni suono:* quattro qualità.

| Qualità | Misura | Indipendente dall'altezza? |
|---|---|---|
| Attacco | tempo d'attacco in scala logaritmica | sì |
| Brillantezza | centroide dell'inviluppo spettrale lisciato (controllo: sharpness assoluta) | in gran parte |
| Rumorosità | armonicità (rapporto armonico/rumore) | sì |
| Forma fine | rapporto dispari/pari se l'evento è armonico; altrimenti vuota | sì |

*Per coppia (6), sempre:* quattro differenze con il segno, in passi tarati a orecchio, e la distanza complessiva.

*Per coppia, solo quando due eventi si sovrappongono:* mascheramento A → B e B → A sui profili per banda **senza** normalizzazione (il livello conta); armonicità comune dal rapporto fra le f0 (quanti parziali coincidono).

*Per il gruppo, senza analisi in più:* i quattro suoni sono quattro punti nello spazio delle quattro qualità. Ne escono l'isolamento di ogni suono e la forma del raggruppamento (tutti uno, 3+1, 2+2, 2+1+1, quattro distinti), con una soglia "Sensibilità". La costellazione della proposta 2 nasce così dalle qualità con un nome, e perde il difetto della scatola nera.

**Passo successivo proposto:** script Python (eventi, quattro qualità, differenze, simultaneità, gruppo) provato su eventi sintetici; poi pannello Reaper.

## Riferimenti

- Caclin, A., McAdams, S., Smith, B. K., Winsberg, S. (2005). Acoustic correlates of timbre space dimensions: A confirmatory study using synthetic tones. *JASA*, 118(1), 471–482.
- Czedik-Eysenberg, I., Reuter, C. et al. (2025). Vedi paper, [@czedik2025].
- Ehresman, D., Wessel, D. (1978). *Perception of timbral analogies*. Rapport IRCAM 13/78. (da verificare)
- Elliott, T. M., Hamilton, L. S., Theunissen, F. E. (2013). Acoustic structure of the five perceptual dimensions of timbre in orchestral instrument tones. *JASA*, 133(1), 389–404.
- Kazazis, S., Depalle, P., McAdams, S. (2022). Interval and ratio scaling of spectral audio descriptors. *Frontiers in Psychology*, 13, 835401.
- Lembke, S.-A., McAdams, S. (2015). The role of spectral-envelope characteristics in perceptual blending of wind-instrument sounds. *Acta Acustica united with Acustica*, 101(5), 1039–1051. (pagine da verificare)
- Lerdahl, F. (1987). Timbral hierarchies. *Contemporary Music Review*, 2(1), 135–160.
- McAdams, S., Cunibile, J.-C. (1992). Perception of timbral analogies. *Philosophical Transactions of the Royal Society B*, 336, 383–389. (pagine da verificare)
- McAdams, S., Winsberg, S., Donnadieu, S., De Soete, G., Krimphoff, J. (1995). Perceptual scaling of synthesized musical timbres: Common dimensions, specificities, and latent subject classes. *Psychological Research*, 58, 177–192.
- McAdams, S., Goodchild, M., Soden, K. (2022). A taxonomy of orchestral grouping effects derived from principles of auditory perception. *Music Theory Online*, 28(3).
- Peeters, G., Giordano, B. L., Susini, P., Misdariis, N., McAdams, S. (2011). The Timbre Toolbox. *JASA*, 130(5), 2902–2916.
- Saariaho, K. (1987). Timbre and harmony: Interpolations of timbral structures. *Contemporary Music Review*, 2(1), 93–133.
- Terasawa, H., Slaney, M., Berger, J. (2005). Perceptual distance in timbre space. *Proceedings of ICAD 2005*.
- Thoret, E., Caramiaux, B., Depalle, P., McAdams, S. (2021). Learning metrics on spectrotemporal modulations reveals the perception of musical instrument timbre. *Nature Human Behaviour*, 5, 369–377.
- Tian, H., Lattner, S., Saitis, C. (2025). Assessing the alignment of audio representations with timbre similarity ratings. *ISMIR 2025*; arXiv:2507.07764.
- Wessel, D. (1979). Timbre space as a musical control structure. *Computer Music Journal*, 3(2), 45–52.
- Zacharakis, A., Pastiadis, K., Reiss, J. D. (2014). An interlanguage study of musical timbre semantic dimensions and their acoustic correlates. *Music Perception*, 31(4), 339–358.
