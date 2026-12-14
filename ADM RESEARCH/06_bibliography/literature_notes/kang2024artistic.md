---
title: "Artistic approach to the WFS system"
authors: "Kang, J. Y."
year: 2024
venue: "Musica/Tecnologia 17, pp. 27–45, Firenze University Press, doi:10.36253/music_tec-15195. Il piede del PDF dice 'Musica/Tecnologia, 17 (2023)' e '© 2023'; in `tesi.bib` l'anno è 2024 (probabile data di uscita online, da OpenAlex)."
citekey: kang2024artistic
strand: [compositivo, percettivo]
tags: [spatialization-tools, diffusion, phantom-imaging, renderer-agnostic]
status: letto
pdf: "PDF aperto dell'editore: https://oajournals.fupress.net/index.php/mt/article/download/15195/13889 (13 pagine PDF). Letto per intero il 14 dic 2026, pp. 27–45 con note e bibliografia. Le pagine sotto sono quelle della rivista, stampate sul PDF."
related: ["[[baalman2008wfs]]", "[[spatial_comp_techniques]]", "[[barrett2002]]", "[[otondo2008]]", "[[smalley2007]]", "[[zotter2019ambisonics]]", "[[MOC_filone_compositivo]]", "[[MOC_percettivo]]"]
---

# Kang 2024, la WFS come strumento musicale

*Nota dell'agente (14 dic 2026, pomeriggio). Letto per intero (pp. 27–45). È una riflessione d'artista, senza misure né test d'ascolto. Serve a §2.1 e §2.6 (WFS, diffusione contro spazializzazione), alla practice review di §2.4, a §6.2 (la WFS come strumento con una voce propria) e a §4.8 (che cosa la WFS rende meglio del 7.1.4, e con quali limiti).*

## In una frase
Una compositrice che lavora con la WFS dal 2006 descrive che cosa il sistema offre e impone a chi compone: vicinanza fisica, chiarezza delle masse, Doppler, granulazione, acustiche sovrapposte, uso dal vivo.

## Tesi / risultato centrale
Kang tratta il sistema WFS come uno strumento: bisogna studiarne le possibilità come si studia un violino (pp. 27, 35). La WFS ricostruisce fisicamente il fronte d'onda, dà una zona d'ascolto più larga e localizza meglio delle tecniche a immagine fantasma (pp. 28–29). Ha però limiti: aliasing spaziale, sorgenti dentro l'array meno precise, acustica della sala, solo piano orizzontale (pp. 29–30, 39). Kang trasforma questi "difetti" in materiale: il Doppler, che il software non permette di togliere, e la granulazione delle sorgenti velocissime diventano gesti propri dello strumento (pp. 35–36). Esempi dai suoi brani (*Hu-tn Gut*, *Madang*, *The Voice*) mostrano masse sonore, stanze dentro stanze e controllo con sensori. Conclusione: la WFS non dà l'immagine più realistica, ma obbliga a usare ogni parametro dello spazio (p. 44).

## Cosa citare (e dove nella mia tesi)
- "Unlike common spatial audio techniques such as Stereophonic panning, Vector Based Amplitude panning (VBAP) and Ambisonics where an impression of sound moving from one side to the other is achieved as a psychoacoustic phantom image and requires for the audience to sit at a sweet spot in order to perceive the trajectory, WFS enables sounds to be physically reconstructed within loudspeaker arrays as a wave field." (pp. 28–29) → §2.1 e §4.8.
- "It offers a larger sweet zone for the audience to observe the spatial images relative from where they are seated. WFS offers improved localization and movement perception compared to other spatial audio techniques, but it does not fully replicate the way we perceive sound in reality." (p. 29) → §4.8: conferma, con riserva.
- "due to the closely located small loudspeakers, spatial-aliasing happens above certain frequencies. (Baalman, 2010)" (p. 30) → §4.8: il limite tecnico. Nota: il Baalman 2010 di Kang è l'articolo di *Organised Sound* (`baalman2010spatial`), non il libro VDM (`baalman_wfs`).
- Le sorgenti dentro l'array sono meno precise di quelle fuori; a Kang avevano consigliato di non usarle troppo, ma per lei si sentono bene e danno la pressione sul corpo (pp. 30–31, parafrasi). → §4.8.
- "The WFS system suggests 2-dimensional hearing experience of sound." (p. 39) L'altezza nasce solo dall'acustica della sala e dalla psicoacustica (p. 40, parafrasi). → §4.8: la WFS non ha la dimensione verticale del 7.1.4.
- "A well-known problem with conventional multichannel systems is the broken spatiality outside of the sweet spot." (p. 28) Chi compone calibra in studio; in sala solo una piccola zona ha l'immagine voluta (p. 28, parafrasi). → §4.8 e §2.1.
- "The resulting sounds are specific to the design of the software, and accordingly, there cannot be a generalization to what every WFS system technically offers." (p. 30) → §2.1: il suono dipende dal renderer.
- WFSCollider può rendere il brano per altri impianti multicanale: "When it renders, the new version does not use the WFS calculation but VBAP. The spatial images are therefore not experienced exactly the same" (p. 31). → §2.6 e §4.8: lo stesso brano su renderer diversi cambia immagine.
- "Every single sound that goes into the timeline on your score must have its physical location or a spatial behavior, which comes with distance, speed, and variations of those." (p. 32) → §2.4 e cap. 4: ogni evento della partitura porta con sé una decisione spaziale.
- "the WFS system gives more clarity in listening to each sound source than conventional multichannel setup in which they may mask each other" (p. 33) → §2.1 e §6.2: masse polifoniche più leggibili.
- Distanza al posto del livello: la vicinanza permette di variare la dinamica avvicinando il suono invece di alzarlo (pp. 32–33, parafrasi, con Barrett 2002). → §6.2.
- "the spectral components of sound and its transformation are strongly dependent on and bound to the spatial parameters, where the speed becomes a fundamental parameter for such a radical and unpredictable morph of sound." (p. 36) → §6.2 (e cap. 5): lo spazio cambia il timbro.
- Diffusione contro spazializzazione: "Although one of the significant differences is in the deterministic character of the two traditions, they require completely different practices." (p. 39) Le onde piane possono simulare la diffusione o convivere con la spazializzazione (p. 39, parafrasi). → §2.6.
- "Mapping between musical parameters and spatial parameters can also be implemented in this platform. By doing so, one does not think of the music and space separately but together." (p. 43) → §2.4 e cap. 4: un'apertura verso le regole, solo accennata.
- "A spatial audio system such as the WFS system is an instrument with a unique voice" (p. 44) → §6.2.
- "The WFS system does not give you the most realistic sonic image like in reality" (p. 44) → §4.8.

### Su §4.8 (WFS che rende la direzione "molto meglio" del 7.1.4)
Kang conferma in parte e precisa. Conferma: la WFS localizza meglio e segue meglio il movimento rispetto a stereo, VBAP e Ambisonics, con una zona d'ascolto più ampia (pp. 28–29). Precisa in cinque punti: (1) è un giudizio d'ascolto, non una misura; (2) aliasing spaziale sopra una certa frequenza (p. 30); (3) le sorgenti dentro l'array si localizzano peggio di quelle fuori (p. 30); (4) l'acustica della sala crea differenze con l'ascolto quotidiano (pp. 29, 39); (5) il sistema è a 2 dimensioni (p. 39), quindi rende meglio la direzione sul piano, non l'altezza. Attenzione: Kang mette Ambisonics fra le tecniche a immagine fantasma con sweet spot (pp. 28–29). La frase di §4.8 accosta invece cupole ambisoniche e WFS. Conviene distinguerle o citare Kang solo per la WFS.

## Metodo riusabile
Non c'è un metodo formale. C'è un atteggiamento utile: trattare i limiti del renderer (Doppler, aliasing, acustica) come caratteri dello strumento e scegliere materiali e gesti in funzione di essi (p. 35). Da Kang anche una pratica didattica: comporre a lungo sulla simulazione stereo, non sempre sull'impianto, per non legare l'immaginazione a ciò che si è appena ascoltato (p. 31, parafrasi).

## Come si collega al mio lavoro
- Per la practice review di §2.4 è una testimonianza di pratica WFS di prima mano, accanto a [[baalman2008wfs]] e [[barrett2002]].
- Per §2.6 dà una formulazione chiara della differenza fra diffusione e spazializzazione programmata, e mostra che il rendering verso VBAP cambia le immagini (p. 31): un argomento a favore del controllo layout per layout, legato al tema `renderer-agnostic`.
- Per §6.2 l'idea dello spazio che trasforma il timbro (Doppler, granulazione per velocità, p. 36) è vicina al percorso "dallo spazio al suono".
- Per §4.8 offre una conferma qualitativa con limiti espliciti. Per il dato quantitativo resta [[baalman2008wfs]] o [[zotter2019ambisonics]].

## Gap / limiti (spazio che lascio io)
- Lo spazio è deciso a mano: traiettorie disegnate col mouse, partiture grafiche, sensori (pp. 30, 37–38, 42). Non deriva da regole. La mappatura fra parametri musicali e spaziali è solo nominata in una frase (p. 43), senza esempi.
- Non parte da una partitura simbolica ma da file audio e sintesi dentro WFSCollider. Non c'è un passaggio da notazione a scena.
- Non usa ADM né formati object-based scambiabili; il trasferimento ad altri impianti passa da un rendering VBAP interno al software (p. 31).
- Nessuna misura né test d'ascolto: tutte le affermazioni percettive sono esperienza personale e dei suoi studenti (pp. 29, 40).
- Non parla di cinema né di musica applicata.
- Problemi del testo: a p. 33 compare un paragrafo in prima persona che sembra un appunto rimasto per errore ("I hope it is clear what I mean. I would like to start a post doc research about this..."). Zvonar è citato come 1999 nel testo (p. 39) e come 2008 in bibliografia (p. 45). Barrett è scritto "Barret" (pp. 37, 38, 45).

## Bibliografia utile da inseguire
Baalman 2010, *Spatial Composition Techniques and Sound Spatialisation Technologies*, Organised Sound (`baalman2010spatial`, nota [[spatial_comp_techniques]] ancora da leggere); Barrett 2002, *Spatio-musical composition strategies*, Organised Sound; Austin e Smalley 2000, *Sound Diffusion in Composition and Performance*, Computer Music Journal 24(2), pp. 10–21; Otondo 2007, intervista a Natasha Barrett, Computer Music Journal 31(2), pp. 10–19; Berkhout 1988, *A Holographic Approach to Acoustic Control*, JAES 36(12), pp. 977–995; Kang 2021, *Sound spatialization in live electronic music* (Research Catalogue); materiali audio/video dei brani: doi:10.5281/zenodo.10252898 (note 3–5).
