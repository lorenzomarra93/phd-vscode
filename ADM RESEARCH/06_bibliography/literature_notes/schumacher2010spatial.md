---
title: "Spatial Sound Synthesis in Computer-Aided Composition"
authors: "Schumacher, Marlon; Bresson, Jean"
year: 2010
venue: "Organised Sound 15(3): 271–289, Cambridge University Press, DOI 10.1017/s1355771810000300"
citekey: schumacher_bresson_cac
strand: [compositivo, standard]
tags: [spatialization-tools, rules-as-composition, renderer-agnostic, spectral-descriptors]
status: letto
pdf: "08_paper_i3da_2026/bibliography PAPER I3DA/schumacher_2010_os.pdf (manoscritto degli autori, file Word 'OSSchuma-incErrata3', 19 pagine con errata incorporata; in fondo a p. 1 riporta 'Organised Sound 15(3): 271-289'). Le pagine citate sono del manoscritto (ms. p.), non della rivista. `aperto` non trova copie aperte; la tesi di Schumacher 2016 sta in 06_bibliography/tesi_ircam/schumacher.pdf."
related: ["[[bresson2011representation]]", "[[garcia2015]]", "[[peters2012]]", "[[lossius2009]]", "[[schwarz2007]]", "[[harley1998spatiality]]", "[[schacher2018]]", "[[MOC_filone_compositivo]]", "[[MOC_standard_tecnici]]"]
---

# Schumacher e Bresson 2010, sintesi spaziale in OpenMusic (OMPrisma)

*Nota dell'agente (17 dic 2026, pomeriggio). Letto per intero il manoscritto degli autori già presente nel repository (19 pagine, appendice e bibliografia comprese). Le pagine sono quelle del manoscritto: le pagine della rivista (271–289) non si possono ricavare dal file. Nessun WebFetch o WebSearch usato.*

## In una frase
Gli autori presentano OMPrisma, una libreria di OpenMusic che tratta la spazializzazione come un caso della sintesi del suono: i parametri spaziali diventano materiale musicale, calcolato e trasformato da programmi.

## Tesi / risultato centrale
La spazializzazione di solito resta fuori dalla composizione assistita e "remains isolated in the corresponding compositional models and applications" (ms. p. 2). OMPrisma la porta dentro. Ogni processo è una matrice: le colonne sono le sorgenti (o i parziali, o i grani), le righe i parametri. La matrice genera una partitura Csound (ms. pp. 4–5). La descrizione della scena è separata dal rendering: la stessa scena si rende con panning 5.0, VBAP o Ambisonics di ordine alto (fig. 3, ms. p. 7). Con la funzione `chroma-prisma` uno strumento di sintesi e uno di spazializzazione si fondono in un'unica classe: ogni componente del suono riceve la sua posizione (ms. pp. 12–14). Gli autori chiamano questo "spatial sound synthesis" (ms. p. 11).

## Cosa citare (e dove nella mia tesi)
- "A more sensible solution is to provide a programmable abstraction layer which separates the spatial sound scene description from its rendering" (ms. p. 5). Per §2.6 e §7.4: la scena spaziale scritta una volta e resa su sistemi diversi. È lo stesso principio dell'audio a oggetti, nel 2010 e dentro un ambiente compositivo.
- "all classes share a structured interface complying with current specifications of the Spatial Sound Description Interchange Format (SpatDIF, Peters et al. 2007)" (ms. p. 8). Per §7.4: i parametri sono ordinati in gruppi (lettore del file, posizione, parametri del renderer, distanza, riverbero). Le stesse matrici si possono scrivere "into external interchange format files" (ms. p. 6). I parametri della sala si importano e si esportano come file (ms. p. 7).
- "the integration of spatialisation tools into environments for computer-aided composition allows spatialisation to be treated as a structural parameter, and enables complex relationships with other musical dimensions" (ms. p. 16). Per §2.3 e §4.1: lo spazio come parametro strutturale legato ad altre dimensioni musicali.
- Esempio della fig. 8 (ms. p. 14): da una partitura in notazione comune, per ogni accordo si calcola la fondamentale virtuale. "This fundamental frequency is first converted into a pitch-class value and then rescaled and interpreted as azimuth angle" (ms. p. 14). L'altezza media dell'accordo dà l'elevazione; le note dell'accordo si dispongono con piccole perturbazioni intorno al centro. Per §4.1: è un precedente diretto di una regola che va dall'armonia allo spazio.
- Esempio della fig. 9 (ms. pp. 14–15): un assolo di tabla viene diviso in colpi con il rilevamento dei transitori. La fondamentale e il centroide spettrale di ciascun colpo diventano azimut ed elevazione; la durata decide la distanza dal centro e il riverbero. I parametri spaziali "are controlled exclusively via data which is extracted from the soundfile itself" (ms. p. 15). Per §2.3 e §5.x: descrittori del suono che decidono la posizione.
- Nella sintesi granulare ogni grano ha la sua posizione, "often controlled stochastically (rather than literally)" (ms. p. 15). Gli autori lo dicono della pratica granulare in generale, con rinvio a McLeran et al. 2008 e Wilson 2008.

## Metodo riusabile
La catena a strati ripresa da Peters et al. 2009: scrittura nel programma, descrizione nella matrice, interpretazione con `synthesize`, rendering in Csound, decodifica nel Multiplayer (ms. p. 16). Può servire come griglia per descrivere dove sta la regola nel mio flusso, e dove l'ADM la perde. Utile anche la distinzione tra classi "discrete" e "continuous", presa da Harley 1998: movimento a passi oppure movimento continuo (ms. p. 6).

## Come si collega al mio lavoro
È il vicino più stretto della "via per regole" del §4.1 (vedi `TESI /mappe/cap4_mappa.md`). È anche la base di [[bresson2011representation]], che salva queste scene in SDIF e le passa in OSC secondo SpatDIF. Sul piano dei descrittori sta accanto a [[schwarz2007]] e a Einbond e Schwarz 2010. Sul piano dei formati sta accanto a [[peters2012]].

**Che cosa regge.** Regge che lo spazio si può comporre per regole dentro un ambiente simbolico, che la scena si separa dal renderer, e che i descrittori di un suono possono guidarne la posizione. Regge anche un precedente in cui l'armonia di una partitura decide la posizione (fig. 8).

**Che cosa non regge.** Non è uno studio percettivo: nessuna prova d'ascolto. Non dice se le regole si sentono. Non è un'analisi di opere: cita un solo brano, *Cognitive Consonance* di C. Trapani (Agora 2010, ms. p. 16). La fig. 8 è una dimostrazione tecnica, non una teoria: la fondamentale virtuale va all'azimut per scelta arbitraria, senza un rapporto con la tensione o con la funzione armonica.

## Discrepanze con la tesi e con tesi.bib
- **Titolo del §2.3 e campo `perche` di tesi.bib**: "grani posizionati dai descrittori (Schumacher)". Il testo non dice proprio questo. L'esempio con i descrittori (fig. 9) lavora su colpi di tabla ricavati dai transitori, non su grani. Per i grani gli autori parlano di posizioni di solito stocastiche (ms. p. 15). Formula più fedele: "segmenti di un suono posizionati dai loro descrittori (Schumacher e Bresson 2010)".
- **Bozza del §2.3** (`TESI /bozze/2026-12-05_cap2_§2.3.md`): "strumenti che legano parametri del suono e parametri dello spazio". Regge.
- **Mappa del cap. 4**: dice che Schumacher e Bresson lavorano "su grani e descrittori del suono" e che fra le regole spaziali "Nessuno legge l'armonia". La fig. 8 la contraddice in parte: da ogni accordo si ricavano azimut ed elevazione (ms. p. 14). Il §4.1 deve dirlo. La differenza del cap. 4 resta: qui la mappatura armonia-spazio è un esempio arbitrario, senza tensione, senza verifica e senza analisi.
- **tesi.bib**: metadati coerenti con il manoscritto (autori, titolo, rivista, 15(3), pp. 271–289, 2010). Il DOI ha la "s" minuscola (`10.1017/s1355771810000300`); i DOI non distinguono maiuscole, quindi va bene. In tesi.bib manca `bresson2011representation`, a cui questa nota rinvia.

## Gap / limiti (spazio che lascio io)
OMPrisma dà gli strumenti per scrivere regole, ma non propone regole musicali né le verifica. Non tocca la musica per immagini, l'audio a oggetti di produzione (ADM, Atmos) o la percezione. Lavora in tempo differito, con Csound. La mia tesi ci aggiunge una regola motivata (armonia e tensione verso lo spazio), il suo controllo sull'audio e la questione di come la regola sopravvive allo scambio dei dati (§7.4).

## Bibliografia utile da inseguire
Peters, Lossius, Schacher et al. 2009, "A stratified approach for sound spatialization" (SMC Porto). Pachet e Delerue 1998, MidiSpace. Nouno e Agon 2002, OMSpat. Delerue e Agon 1999, OpenSpace. Topper, Burtner e Serafin 2002, S.O.S. synthesis. Kim-Boyle 2008. Bresson, Agon e Schumacher 2010 (JIM, Rennes). Schumacher e Bresson 2010, "Compositional Control of Periphonic Sound Spatialization" (Ambisonics Symposium). Harley 1994 e 1998.
