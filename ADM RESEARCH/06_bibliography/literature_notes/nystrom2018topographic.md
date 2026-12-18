---
title: "Topographic Synthesis: Parameter Distribution in Spatial Texture"
authors: "Nyström, E."
year: 2018
venue: "Proceedings of the 2018 International Computer Music Conference (ICMC), Daegu, pp. 117–122. ISBN 0-9845274-7-8"
citekey: ""          # senza DOI, non in tesi.bib; chiave proposta (nystrom2018topographic)
strand: [compositivo, percettivo]
tags: [spatialization-tools, renderer-agnostic, diffusion]
status: letto
pdf: "versione accettata su City Research Online: https://openaccess.city.ac.uk/id/eprint/20687/ (file 'Topographic Synthesis.pdf', 7 pp.: 1 di copertina + 6 di testo). Le pagine portano i numeri stampati degli atti (117–122); uso quelli. Letto per intero il 12 dic 2026. DOI: nessuno trovato con accademico.py (cerca e c'e)."
related: ["[[nystrom2017]]", "[[MOC_filone_compositivo]]", "[[smalley2007]]", "[[smalley1997]]", "[[kendall2010]]", "[[truax1998]]", "[[topper2002]]", "[[rossetti2020]]", "[[roads2001]]", "[[carpentier2016]]"]
---

# Nyström 2018, la sintesi topografica

*Nota del giro del pomeriggio, 12 dic 2026. Letto per intero (pp. 117–122, versione accettata, City Research Online). Senza DOI, non in tesi.bib. La nota [[nystrom2017]] copre già il vocabolario della tessitura spaziale (texton, tipi di moto, integrazione e deviazione nel tempo): qui riporto solo ciò che questo testo aggiunge, cioè il metodo e gli strumenti.*

## In una frase
Nyström presenta un insieme di classi SuperCollider (Param e Pparam) che generano, con un solo gesto, un vettore di valori diversi per ogni canale di un sistema multicanale; ogni canale ha la sua istanza di sintesi, e la tessitura spaziale nasce dalle differenze fra i canali.

## Tesi / risultato centrale
Lo spazio non si aggiunge al suono: si sintetizza insieme a lui. "Because of this distributed synthesis approach, composing spatial behaviour is the same as composing morphology. The absence of this space-sound duality is the reason why this paper will avoid classifying the approaches as ‘spatialisation’ – since this term seems to imply that space is an added rather than intrinsic dimension of sound." (p. 117). La morfologia diventa anche "an instantaneous difference in spatially distributed simultaneous sound" (abstract, p. 117). Il metodo ha tre passi (p. 118): progettare un processo di sintesi a un canale; assegnarne un'istanza a ogni altoparlante; distribuire i parametri fra i canali nello spazio e nel tempo.

## Che cosa aggiunge rispetto a Nyström 2017
- **Istantaneo ed evolutivo** (p. 118). Una tessitura ha sempre una struttura spaziale che non dipende dal tempo: per esempio un'inclinazione spettrale, acuto da un lato e grave dall'altro. Se l'inclinazione gira intorno a chi ascolta, nasce un "cerchio evolutivo". In sintesi: "in spatial texture, evolutive processes interpolate between instantaneous spatial configurations." (p. 118).
- **Una regola pratica su fusione e separazione** (p. 118). "microtemporal deviations (among for instance particles or modulations) among channels cause strong spatial segregation within a texture, in that the texture will be anchored in the loudspeaker sources. Conversely, the more similar, synchronic, or coinciding, micro-level properties are, the more the texture will integrate." Le differenze di spettro invece separano meno: "Spectral differences will create a more fused perspectival field, in that locations will not be articulated, but distributed difference is clearly perceived." (p. 118). E: "harmonic relationships will promote spectral integration." (p. 118).
- **Perché il tempo separa più dello spettro**: "Temporal properties have a stronger capacity for perspectival differentiation than spectral properties, because transients are easily localised." (p. 118). A p. 119 lo lega all'effetto di precedenza: le differenze di spettro permettono di "spatially distribute the timbre of the texture without introducing noticeable gaps."
- **Non è decorrelazione** (p. 118). La decorrelazione (Kendall 1995) parte da un segnale e lo differenzia. Qui si parte da canali diversi e si integra o si separa: "we begin at the different channels, and synthesise a texture by integrating and segregating sonic properties by structuring relative parameter data."
- **Gli strumenti** (pp. 119–121). Inviluppi istantanei: ParamPeak (un picco di valori su un canale), ParamPeakWarp (picco asimmetrico vicino ai bordi), ParamCurve (una curva da minimo a massimo), ParamLatPairs e ParamField (fronte-retro e destra-sinistra per coppie o griglie), ParamDeviation (scarto stocastico). Processi non lineari: ParamCells e ParamCellFunc (automi cellulari continui), ParamFeed (retroazione di dati fra canali vicini; una manopola sola muove tutti i canali in modo non lineare). Con i Pattern (Pparam e Pseg) i valori si interpolano nel tempo (p. 121). Codice: github.com/postnature/parameter-distribution.
- **Il "timbral panning"**: "If the peak position of the above envelopes is moved continuously over time a sort of timbral panning will be achieved." (p. 120). Con ParamCurve, passare da una curva piatta a una ripida porta la tessitura dall'integrazione alla separazione: "the texture expands and contracts" (p. 120).

## Cosa citare (e dove nella mia tesi)
- "composing spatial behaviour is the same as composing morphology" e il rifiuto della parola "spatialisation" (p. 117) → §5.1: il timbro e lo spazio come una sola cosa da costruire. È la stessa mossa del titolo del §5.1, detta da un compositore.
- La regola pratica sulla microtemporalità e lo spettro (p. 118) → §5.3, "uno o molti": un appoggio compositivo alla P1 più preciso di quello di [[nystrom2017]], perché distingue fra differenze nel tempo (separano) e differenze nello spettro (si sentono ma non si localizzano).
- "A key aspect of listening here is the liminal territories between ‘one’ and ‘many’ (textures/sounds)." (p. 118), con il rimando a Kendall 2010 (SOURCE ed ENSEMBLE). → §5.3: lo stesso "uno o molti" della tesi, con le stesse parole.
- Il "timbral panning" (p. 120) → §5.4: un caso in cui un parametro del timbro si muove fra i canali. È il rovescio dello strumento *timbro e spazio*: Nyström sposta un valore di timbro lungo i canali; lo strumento della tesi ricava le distanze nello spazio dalle distanze di timbro fra suoni diversi.
- La critica all'approccio illusionistico (p. 117): la ricerca si occupa di "positioning, moving, or spreading of images in space in a precise and robust manner", e il campo degli altoparlanti è trattato come neutro. → §5.1 e §2.1, accanto alla critica dello spazio "aggiunto" dopo.
- Il bypass del codifica/decodifica, a proposito di Gottfried: "This bypasses the encode/decode duality present in much multichannel music, where a definitive version of a sound or work is adapted to a format, as instead the system itself is fundamentally linked to the agency of composition." (p. 117). → §7.3, tema D. È la posizione opposta all'indipendenza dall'impianto.

## Metodo riusabile
L'idea di un vettore di valori per canale, generato da una funzione con pochi argomenti, è vicina a ciò che fa lo strumento della tesi con le posizioni. Si può riprendere ParamCurve come controllo: una sola manopola che va da integrazione (curva piatta) a separazione (curva ripida). La regola "tempo separa, spettro fonde" (p. 118) si può usare come ipotesi da verificare negli ascolti del §5.7.

## Come si collega al mio lavoro
Completa [[nystrom2017]] sul lato tecnico. Si lega a [[kendall2010]] (SOURCE ed ENSEMBLE), a [[truax1998]] e [[topper2002]] (sintesi e granulazione distribuite sui canali), a [[rossetti2020]] (lo spettro aperto nello spazio), a [[smalley2007]] (circumspace, spazio spettrale). Il rimando [2] del testo, legato al nome di Rama Gottfried, punta in bibliografia a Carpentier et al. 2016 ([[carpentier2016]]).

*Lettura dell'agente.* Il testo dice che gli strumenti sono "agnostic to spatial layouts" (p. 117), ma la discussione mostra il contrario. Un ParamPeak che scorre è liscio nel Cube di Virginia Tech (64 canali fitti) e fa "audible ‘bumps’" su impianti con altoparlanti a qualche metro (p. 122). Una ParamCurve che gira intorno a una sala rettangolare entra in tensione con gli angoli (p. 122). Per il §7.3 è un esempio chiaro: la regola è indipendente dall'impianto, l'ascolto no. Lo stesso vale per il suono che "resists collapsing due to precedence effect, since the signal is different in all channels" (p. 122): qui la robustezza viene dalla differenza fra i canali, non da un renderer.

## Gap / limiti (spazio che lascio io)
Nessuna prova d'ascolto: le regole su fusione e separazione sono osservazioni d'autore. Lavora solo con altoparlanti discreti (point-source) e con suoni di sintesi; non c'è audio a oggetti né renderer. La distribuzione dei parametri è decisa dal compositore o da un processo (stocastico, cellulare), non da un'analisi del suono. Non c'è un rapporto fra suoni diversi: ogni tessitura è un solo processo copiato sui canali. La tesi ricava lo spazio dai rapporti di timbro fra voci diverse e scrive regole esplicite.

## Bibliografia utile da inseguire
Kendall 1995, "The Decorrelation of Audio Signals and its Impact on Spatial Imagery", *Computer Music Journal* 19(4); Kendall 2010, *Organised Sound* 15(3) (SOURCE ed ENSEMBLE); Hagan 2017, *Computer Music Journal* 41(1) (la "mimetic spatialisation"); Nyström 2015, "Low-Level Topology of Spatial Texture", ICMC; Collins 2008, "Errant Sound Synthesis", ICMC (SLUGens); Carpentier et al. 2016, *Computer Music Journal* 40(4).

## Per la tesi
- §5.1: lo spazio come morfologia e il rifiuto di "spatialisation" (p. 117).
- §5.3: la regola tempo/spettro su fusione e separazione e i territori fra "uno" e "molti" (p. 118).
- §5.4: il "timbral panning" (p. 120) come contrasto con lo strumento *timbro e spazio*.
- §7.3: "agnostic to spatial layouts" (p. 117) contro i "bumps" e gli angoli della sala (p. 122).
