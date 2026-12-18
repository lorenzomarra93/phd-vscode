---
title: "Acoustical correlates of perceptual blend in timbre dyads and triads"
authors: "Lembke, S.-A.; Parker, K.; Narmour, E.; McAdams, S."
year: 2017
venue: "Musicae Scientiae 23(2): 250–274 (online first 2017), doi:10.1177/1029864917731806"
citekey: lembke2017acoustical
strand: [percettivo]
tags: [spectral-descriptors, perceptual-eval]
status: letta
pdf: "accesso aperto (green), manoscritto accettato nel deposito McGill (mcgill.scholaris.ca, bitstream ee5b5d6c…; il link escholarship.mcgill.ca/downloads/47429g585 risponde con un controllo anti-bot). Letto per intero il 13 dic 2026, pp. 1–48 del manoscritto (testo, bibliografia, tabelle e figure). Le pagine citate qui sotto sono quelle del manoscritto, non della rivista."
related: ["[[tardieu2012]]", "[[mcadams2022]]", "[[siedenburg2026]]", "[[peeters2011]]"]
---

# Lembke, Parker, Narmour, McAdams 2017, correlati acustici della fusione in diadi e triadi

*Nota dell'agente (13 dic 2026, giro della sera, coda di riserva §11.1).*

## In una frase
Gli autori cercano quali misure acustiche spiegano quanto due o tre strumenti si fondono in un solo timbro, usando i giudizi di due esperimenti d'ascolto (diadi e triadi) e una regressione PLS.

## Tesi / risultato centrale
Due esperimenti. Diadi: 180 stimoli con sei fiati, unisono e terza minore, due altezze (C4, G4), due disposizioni sinistra/destra; 19 ascoltatori (pp. 9–10). Triadi: 20 accordi per quarte (C4, F4, Si♭4) con flauto, oboe, clarinetto, trombone e violoncello arco o pizzicato; 20 ascoltatori (pp. 10–11). Prima delle prove gli autori allineano gli attacchi per la sincronia percepita e pareggiano il volume (p. 8). La regressione parte da 46 (diadi) e 61 (triadi) regressori e arriva a 14 e 15 regressori quasi indipendenti, che spiegano circa il 90% della varianza (pp. 16, 19–21).

Il fattore che domina non è spettrale. Nelle diadi conta soprattutto unisono contro non unisono (91% della varianza, p. 21). Nelle triadi conta la presenza del pizzicato, cioè un attacco impulsivo (85%, pp. 20, 22). Lo spettro viene dopo: centroide dell'inviluppo spettrale e posizione del formante principale. L'oboe, con un formante marcato, si fonde male; corno e trombone si fondono bene (pp. 24–25).

## Cosa citare (e dove nella mia tesi)
- Definizione operativa: "Previous research has defined perceived timbre blend as the auditory fusion of concurrent instrumental sounds, where individual sounds become less distinct." (p. 3). → §5.3, per dire che cosa intendo con "uno": fusione come perdita di distinzione dei suoni singoli.
- Sull'attacco, ripreso da Tardieu e McAdams: "shorter durations and steeper attack slopes lead to reduced blend" (p. 4). → §5.3 e §5.4: l'attacco è uno dei miei descrittori; un attacco ripido separa, uno morbido fonde.
- La gerarchia dei fattori: "With both data sets being dominantly influenced by pitch or temporal features (e.g., attack), spectral descriptors only occur as secondary or even tertiary sources of variation in the modeled blend ratings." (p. 22). → §5.2 e §5.3: un solo descrittore non basta; contano altezza, attacco e poi spettro. Aiuta a leggere la prova P1: con attacchi sincroni manca uno dei fattori che più separano, e lo spazio da solo non ha diviso l'accordo di quattro suoni. Questa lettura è mia, non degli autori.
- La somiglianza aiuta la fusione: "Nevertheless, it does imply that timbral similarity, if not identity, aids blending." (p. 25). → §5.3, come base percettiva della regola: timbri vicini tendono a "uno", timbri lontani a "molti". Da qui il segno di accordo o contraddizione quando lo spazio va nella stessa direzione o in quella opposta.
- Sul descrittore spettrale: l'unione di centroide e frequenza superiore del formante principale è il gruppo più affidabile (p. 25, Conclusion). → §5.4: la mia "brillantezza" (centroide) ha un appoggio, ma il formante principale non è nel mio strumento.
- Sulle relazioni fra suoni: per ogni descrittore gli autori calcolano differenza (Δ), somma (Σ) e, per le triadi, la posizione del valore di mezzo (Ξ) (p. 12). Nelle diadi all'unisono conta la somma, nelle non unisono anche la differenza (pp. 22–23). → §5.2: un esempio chiaro di passaggio dai descrittori di un suono ai rapporti fra suoni.
- Sul compositore: "For the composer, working with blend is not a matter of favoring unison intervals over non-unison intervals, but being able to employ it at individual levels of the musical scene (e.g., melody, accompaniment, or contrasting the two)." (p. 26). → §5.3 e §5.6: fusione e separazione come scelte per livelli della scena, non come valore unico.
- Sul limite dei dati: gli autori avvertono che in contesti musicali più ricchi il peso dei fattori potrebbe cambiare rispetto a "listening experiments employing isolated dyadic or triadic stimuli" (p. 26). → §5.8.
- Lo spazio nello studio: gli strumenti sono simulati "at spatially distinct locations" in una sala di 600 m³ con T30 = 0,4 s (p. 9), e la posizione sinistra/destra entra come regressore (C_position, p. 15). Nei risultati e nelle figure dei regressori finali la posizione non compare. → §5.3: in stereo, con due posizioni speculari, scambiare i lati non pesa sulla fusione. Non è una prova che la distanza nello spazio non conti, perché la distanza fra i due strumenti non varia.

## Metodo riusabile
- Le tre associazioni Δ (differenza), Σ (somma) e Ξ (posizione del valore di mezzo, da −1 a 1) per passare da descrittori del singolo suono a un valore per la coppia o la terna (p. 12). Posso usarle in Python per i rapporti fra oggetti in un mix.
- La PLSR con selezione dei regressori in tre passi (tutti, sopra la mediana, quasi ortogonali con angolo < 22,5°) e convalida incrociata a sei parti, con R² e Q² come limiti alto e basso (pp. 6–8). Utile per non contare due volte descrittori molto correlati.
- La cura degli stimoli: sincronia percepita e volume pareggiati da più persone prima della prova (p. 8). Da imitare nelle mie prove d'ascolto.

## Come si collega al mio lavoro
Riprende e allarga [[tardieu2012]] sull'attacco impulsivo, e usa i descrittori del Timbre Toolbox di [[peeters2011]]. Si legge accanto alla tassonomia dei raggruppamenti orchestrali di [[mcadams2022]] e alla rassegna sull'analisi della scena uditiva di [[siedenburg2026]]. Per il cap. 5 dà la base percettiva al legame fra somiglianza di timbro e fusione, cioè la metà "timbro" della mia regola. Mostra anche che il peso dell'attacco e dell'intervallo supera quello dello spettro, cosa che si accorda con la prova P1.

## Gap / limiti (spazio che lascio io)
- Lo spazio è quasi assente: solo due posizioni stereo speculari in una sala simulata. La distanza fra le sorgenti non varia, quindi lo studio non dice nulla su quanto lo spazio separi.
- Stimoli isolati e brevi (1,2 s per le diadi, 0,85 s per le triadi, pp. 10–11), suoni di campionatore, ascolto in cabina. Gli autori stessi chiedono contesti musicali.
- Le triadi sono solo 20, con un accordo fisso; il contributo dello spettro nelle triadi è il 3% (p. 23).
- Nessun accordo di quattro suoni e nessuna disposizione su più altoparlanti: è lo spazio che lascio io, con la regola distanza di timbro → distanza nello spazio.

## Bibliografia utile da inseguire
Sandell 1995, *Roles for spectral centroid and other factors in determining "blended" instrument pairings in orchestration*, Music Perception 13(2): 209–246; Kendall e Carterette 1993, *Identification and blend of timbres as a basis for orchestration*, Contemporary Music Review 9(1): 51–67; Lembke e McAdams 2015, *The role of spectral-envelope characteristics in perceptual blending of wind-instrument sounds*, Acta Acustica united with Acustica 101(5); Lembke, Levine e McAdams, *Blending between bassoon and horn players*, Music Perception 35(2) (in stampa al momento del manoscritto); Lembke 2015, tesi di dottorato McGill *When timbre blends musically*; Reuter 1996, *Die auditive Diskrimination von Orchesterinstrumenten*; Kendall 2004, *Musical timbre in triadic contexts*, ICMPC 8; Rumsey, Zieliński, Kassier e Bech 2005, *On the relative importance of spatial and timbral fidelities…*, JASA 118(2).
