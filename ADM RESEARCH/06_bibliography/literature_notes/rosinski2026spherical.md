---
title: "A spherical microphone prototype for multichannel recording: Technological design, artistic applications and compositional implications"
authors: "Rosiński, Adam"
year: 2026
venue: "Organised Sound 31(2): 369-378, doi:10.1017/S1355771825101039"
citekey: rosinski2026spherical
strand: [standard, compositivo]
tags: [spatialization-tools, binaural]
status: letta
pdf: "https://www.cambridge.org/core/services/aop-cambridge-core/content/view/FC3E21558389BC87BAF12F66DB3AF0B1/S1355771825101039a.pdf/div-class-title-a-spherical-microphone-prototype-for-multichannel-recording-technological-design-artistic-applications-and-compositional-implications-div.pdf (accesso aperto, CC BY, PDF dell'editore). Letto per intero il 20 dic 2026, dall'abstract alla bibliografia, con le didascalie delle figure 1-4. Le pagine sono quelle della rivista (369-378)."
related: ["[[kendall2010]]", "[[bates2009composition]]", "[[baalman2010spatial]]", "[[zotter2019ambisonics]]", "[[smalley2007]]", "[[truax_soundscape]]"]
---

# Rosiński 2026, un microfono "sferico" con capsule motorizzate

*Nota dell'agente (20 dic 2026). Serve al §6.2 (il luogo impresso nel suono: la ripresa), poi al §7.x (formati). Il testo descrive un prototipo, non un'opera e non una misura. Va usato con cautela: le promesse sono molte, i dati quasi nulli.*

## Riferimento completo
Rosiński, A. (2026). A spherical microphone prototype for multichannel recording: Technological design, artistic applications and compositional implications. *Organised Sound*, 31(2), 369-378. https://doi.org/10.1017/S1355771825101039

## In una frase
Rosiński (Università di Warmia e Masuria, Olsztyn) presenta un microfono con involucro ellissoidale e dieci capsule a condensatore motorizzate, orientabili e con diagramma polare scelto capsula per capsula, e ne immagina gli usi in composizione, installazione, concerto ibrido e realtà virtuale.

## Tesi / risultato centrale
- **Il bisogno** (pp. 369-370). Le teste artificiali non registrano in multicanale o in HOA; i compositori vorrebbero un solo apparecchio per il binaurale e per l'Ambisonics (p. 370). È "the primary motivation" del prototipo (p. 370).
- **Il confronto con il mercato** (p. 370). Eigenmike EM32, Zylia ZM-1, Soundfield SPS200 e Core Sound TetraMic hanno capsule fisse. Le due novità del prototipo: capsule riorientabili con motori, diagramma polare per capsula (p. 370).
- **La costruzione** (pp. 371-373). Ellissoide di 20 x 10 x 10 cm, scelto "mainly for ergonomic and practical reasons" (p. 371). Dieci capsule su un solo anello all'equatore (p. 371). Ogni capsula si muove da -30° a +30° in orizzontale e in verticale, con motori passo-passo (p. 372). Cardioide o supercardioide, solo a scatti (p. 372). Controllo via USB da Max/MSP, SuperCollider o DAW (p. 373). Uscita analogica su dieci XLR (p. 373).
- **Gli usi** (pp. 374-375). Paesaggi sonori in cui le capsule si girano verso pioggia, uccelli o macchine a intervalli prestabiliti (p. 374); quartetto d'archi con dettagli seguiti in tempo reale (pp. 374-375); installazioni in cui il microfono segue il pubblico con sensori (p. 375); concerti ibridi, Ambisonics in sala e binaurale per chi ascolta da casa (p. 375).
- **La tesi estetica** (p. 375). Il microfono diventa uno strumento: i gesti spaziali si "suonano" durante la ripresa invece che in post-produzione.
- **Limiti dichiarati** (p. 376). La disposizione non segue i modelli ideali dell'HOA; motori e vibrazioni vanno ancora migliorati.
- **Il futuro** (pp. 373-374 e 376). Test acustici completi, prove con artisti, controllo delle capsule con l'apprendimento automatico (fuori dal microfono, nel software).

## Cosa citare (e dove nella mia tesi)
- La ripresa come atto compositivo: in uno spazio riverberante o industriale "the acoustic signature of the environment becomes a compositional parameter" (p. 375) e "spatial gestures can be ‘performed’ directly during the recording" (p. 375) → §6.2 e §6.2: lo spazio entra nel materiale già al microfono. È vicino alla freccia del capitolo, ma resta un'affermazione senza un'opera.
- Lo strumento: "the microphone is not only a recording tool but also a performative instrument in its own right" (p. 375) → §6.2: utile solo come posizione, da mettere a confronto con chi ha davvero registrato (Barrett, Tuite).
- La geometria: "ten condenser capsules are arranged uniformly along a single plane, forming an equatorial ring around the ellipsoid’s surface." (p. 371) e, poco dopo, "the theoretical minimum number of capsules required for second-order ambisonic recording is nine" (p. 371) → §6.2 e §7.x: un esempio di come "Ambisonics" diventa un'etichetta. Lettura dell'agente, da verificare con [[zotter2019ambisonics]]: con le capsule tutte sull'equatore l'altezza si ricava a fatica; il testo non dice come codifica le componenti verticali, né con quale matrice.
- L'ammissione: la disposizione "does not strictly conform to the ideal mathematical models of HOA arrays" (p. 376), mentre la conclusione dice che "the use of second-order ambisonics ensures high-resolution sound field recording" (p. 376) → §7.x: due frasi nella stessa pagina che non stanno insieme.
- La misura che c'è: "Preliminary laboratory measurements indicate that the residual vibration transmitted to the capsules remains below the system’s noise floor during standard operation" (p. 372) → è l'unico dato del testo, ed è senza numeri.
- La pretesa: "no existing solution matches the versatility of this prototype" (p. 376) → da non usare come fatto.

## Metodo riusabile
- Quasi nulla. Un'idea si può prendere: la direttività del microfono come parametro che cambia nel tempo e si scrive come automazione (p. 373). Nel registro delle decisioni andrebbe annotata come qualunque altra regola: che cosa la guida, quando cambia, che cosa produce all'ascolto.
- La tassonomia dei dispositivi di ripresa (teste con e senza busto, senza padiglioni, ridotte, array poliedrici, array non antropomorfi, p. 371) è un elenco ordinato, utile come promemoria per il §6.2.

## Come si collega al mio lavoro
- **§6.2 (il luogo impresso nel suono: la ripresa).** Il testo dice che lo spazio si decide al microfono, non solo nel renderer. È la stessa domanda del caso Klavierautomat e del Disklavier di Vicenza (distanza registrata contro distanza simulata). Rosiński però non confronta mai il suo microfono con un altro, né con una spazializzazione in software: dice solo che il motore è meglio del software perché evita latenza e artefatti di fase (abstract, p. 369), senza prove.
- **Spazio derivato dal suono.** L'esempio del paesaggio urbano (p. 374) va nella direzione della tesi: le capsule si orientano per far emergere chiacchiere acute o rombo grave, cioè lo spazio segue una proprietà spettrale. Ma la regola resta scelta dal fonico, non ricavata dal suono, e non è descritta.
- **Formati (§7.x).** Il testo dà per scontato che Ambisonics e binaurale escano insieme dallo stesso apparecchio (pp. 370, 375). Non spiega come un ellissoide senza padiglioni produca un segnale binaurale. Per la tesi conta il contrario: il formato di scambio (Ambisonics, ADM) e la resa (altoparlanti, cuffia) vanno tenuti separati e dichiarati.
- **Conservazione.** Una ripresa fatta muovendo motori in tempo reale è anche una ripresa con metadati che cambiano nel tempo. Il testo non dice se le posizioni delle capsule vengono salvate. Senza quel registro la ripresa non si può decodificare di nuovo in modo corretto (lettura dell'agente).

## Gap / limiti (spazio che lascio io)
- Nessuna misura acustica: né risposta in frequenza, né direttività misurata, né confronto con l'Eigenmike o lo Zylia.
- Nessuna prova d'ascolto e nessuna registrazione di esempio; nessuna opera realizzata con il prototipo. Gli usi sono scenari al condizionale.
- Contraddizioni interne: diagrammi solo a scatti fra due tipi (p. 372) e poi "cardioid, supercardioid or hybrid polar responses" (p. 373); "not as a direct competitor to laboratory-standard HOA microphones" (p. 371) e poi uno strumento anche per la ricerca scientifica (p. 376); i sensori sono "potential" (p. 372) e poi seguono il pubblico (p. 375).
- Il titolo dice sferico, l'oggetto è un ellissoide.
- La bibliografia è larga ma usata in modo generico (Smalley, Wishart, Landy citati per idee molto generali). La citazione di Zaunschirm, Frank e Zotter 2020 per un'ampiezza di 15-30° utile alla localizzazione (p. 372) andrebbe controllata sulla fonte.

## Bibliografia utile da inseguire
- Lee, H. e Johnson, D. (2021). 3D Microphone Array Comparison: Objective Measurements. *JAES* 69(11), 871-887, doi:10.17743/jaes.2021.0038. È il confronto misurato che il testo non fa. Per §6.2.
- Zaunschirm, M., Frank, M. e Zotter, F. (2020). Binaural Rendering with Measured Room Responses: First-Order Ambisonic Microphone versus Dummy Head. *Applied Sciences* 10, 1631, doi:10.3390/app10051631. Per §6.2 e §7.x (Ambisonics contro testa artificiale).
- North, K. (2024). The Haptic in Soundscape Composition. *Organised Sound* 29(3), 292-302, doi:10.1017/S135577182400027X. Per §6.2.
- Rafaely, B. (2005). Analysis and Design of Spherical Microphone Arrays. *IEEE Trans. Speech and Audio Processing* 13(1), 135-143, doi:10.1109/TSA.2004.839244. La teoria del campionamento sferico, per controllare l'obiezione sull'anello equatoriale.
(Prima di aggiungere una di queste a `tesi.bib`, cercarla con `accademico.py`.)
