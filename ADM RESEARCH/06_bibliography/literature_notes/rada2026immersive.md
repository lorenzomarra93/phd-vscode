---
title: "Immersive Music Production in Commercial Contexts: A Qualitative Analysis of Dolby Atmos Workflows"
authors: "Rada, Marcela; Mason, Russell; De Sena, Enzo"
year: 2026
venue: "J. Audio Eng. Soc. 74(5), Article 0263 (2026), doi:10.17743/jaes.2022.0263"
citekey: rada2026immersive
strand: [standard]
tags: [atmos, mixing-practice, ADM, object-based, binaural, renderer-agnostic]
status: letto
pdf: "Manoscritto accettato (Author's Accepted Manuscript, CC BY 4.0) dal repository di Surrey: https://openresearch.surrey.ac.uk/view/delivery/44SUR_INST/12234932380002346/13236551970002346 (scheda: https://openresearch.surrey.ac.uk/esploro/outputs/journalArticle/Immersive-Music-Production-in-Commercial-Contexts/991128353602346). Letto per intero l'11 dic 2026: 18 pagine PDF, cioè una copertina del repository più 17 pagine numerate del manoscritto."
related: ["[[dewey2024practitioners]]", "[[bourbon2023]]", "[[burson_thesis]]", "[[mason2016requirements]]"]
---

# Rada, Mason e De Sena 2026, il lavoro in Dolby Atmos nella musica discografica raccontato da 30 professionisti

*Nota dell'agente (11 dic 2026, giro del pomeriggio, modulo B).*

Nota sulle pagine: ho letto il manoscritto accettato, non la versione impaginata della rivista. Le pagine citate qui sotto sono quelle numerate del manoscritto (1–17), non quelle del fascicolo JAES. Prima di citare in tesi vanno controllate sulla versione pubblicata. Indico anche la sezione.

Nota sul campo: il testo parla **solo di musica discografica** (streaming, etichette, album). Non parla di musica per film. Il cinema compare solo come confronto: Atmos nasce nella post-produzione cinematografica, con flussi "highly standardised around dialogue, effects, and music stems mixed in calibrated theatrical stages" (p. 1, sez. 0). Gli autori dicono che il lavoro immersivo nella musica commerciale è meno studiato "than immersive workflows in film or live sound" (p. 1, sez. 0).

Nota sugli intervistati: 30 interviste semi-strutturate di circa un'ora, aprile–luglio 2024, più tre osservazioni in studio (P6, P7, P8) di 1–3 ore (p. 3, sez. 1.2). Ruoli dalla Tabella 1 (p. 4), contati da me: 18 audio engineer, 5 artisti, 3 ricercatori, 1 compositore, 1 dirigente di etichetta, 1 artist manager, 1 artista/staff di etichetta. L'estrazione del testo scompone la tabella, quindi l'abbinamento ruolo–codice P non è sicuro; i totali sì (fanno 30). Tecnologia usata: quasi tutti Dolby Atmos; pochi Ambisonics, L-Isa, 4DSOUND, Sound Particles, Max (p. 4). Il campione pende verso Regno Unito e Stati Uniti e verso studi ricchi (p. 6, sez. 1.7.1).

## In una frase
Studio qualitativo (interviste e osservazioni) che descrive il lavoro immersivo nella musica commerciale in tre fasi (pre-produzione, produzione, post-produzione) e propone una tassonomia di come si usano letti, oggetti e LFE in Atmos.

## Tesi / risultato centrale
La pratica si sta stabilizzando in una routine: "structured metadata control, restrained spatial motion, and systematic translation checks" (p. 13, sez. 2.4.1). Molti progetti partono ancora dal master stereo approvato: "many productions begin by adapting the stereo master rather than treating space as a primary musical parameter" (p. 2, sez. 0). Gli autori però correggono l'idea che lo spazio sia sempre un ripensamento: il riferimento stereo domina l'approvazione, ma alcuni team pianificano lo spazio presto, con briefing, storyboard e controlli su stem e metadati (p. 13, sez. 3). La post-produzione è dominata dalla traduzione fra impianti: parità con lo stereo, fold-down, confronto fra renderer Dolby e Apple (pp. 10–11, sez. 2.3.4–2.3.5). Lo studio non misura nulla sull'ascolto: "This study does not include listener outcome measures or controlled translation tests." (p. 6, sez. 1.7.1).

## Cosa citare (e dove nella mia tesi)

**§3.7 (il render descrive il mix, non l'intenzione; casa non è sala)**
- Il master stereo viene prima: "The approved stereo master is typically the first official mix of a song" e spesso esce prima della versione Atmos (p. 2, sez. 0). → §3.7 e §4.1: lo spazio si decide dopo, su un mix già chiuso.
- Lo stesso file ADM suona diverso in cuffia a seconda della piattaforma: i mixer riferiscono "platform/OS updates and differing head-related transfer functions (HRTFs) or headtracking/loudness settings that change the headphone render of the same Audio Definition Model (ADM)" (p. 2, sez. 0). → §3.7 e §7.3: il file non garantisce l'ascolto.
- "The Dolby Atmos Renderer and Apple's Spatial Audio renderer apply different interpretations of these metadata." (p. 2, sez. 0). → §3.7, "renderer divergence".
- Differenze riferite fra Dolby binaurale e Apple Spatial Audio "in width, centre energy, and level mapping as objects leave the front wall" (p. 11, sez. 2.4). P16: "I finish the binaural, then go into Apple Spatial and see what collapses or narrows." (p. 11, Q107). 20 partecipanti su 30 descrivono problemi di questo tipo, raggruppati per area (p. 11).
- Un dato concreto: "Coming off about ten percent from the front wall can yield a 1 dB gain in the 2.0 re-render; mapping a 1 kHz tone front-to-back proved it." (P15, p. 10, Q94). → §3.7: la posizione cambia il livello nel render ridotto.
- Nessuno documenta i renderer: "Dolby does not provide public technical documentation describing how its renderer derives binaural output from ADM file metadata" e non ci sono pubblicazioni Apple equivalenti (p. 14, sez. 3). Quindi la conoscenza "relies on practitioner experience and industry observation rather than published technical specifications" (p. 14). → §3.7 e §7.3: nemmeno chi mixa sa che cosa farà il renderer.
- Tassonomia letti/oggetti (p. 10, sez. 2.3.4; Tabella 3, p. 11): bed-dominant (7.1.2), ibrido letto più oggetti, solo oggetti con letto muto, "object-bed" personalizzato (banco fisso di oggetti che imita un letto). Citazione forte: "The bed in all my mixes is silent . . . it's not an appropriate tool for music use." (P10, p. 11, Q80). Un'altra mostra che la scelta dipende anche da chi riceve il file: "We always send to a 9.1.6 object-bed so bus processing survives and the label still sees object usage." (P19, p. 11, Q82). → §3.7: letti e oggetti come politica di consegna, non solo come scelta spaziale.
- LFE: alcuni lo filtrano intorno a 100–120 Hz con limitatore, altri lo evitano "to make translation to headphones more consistent" (p. 10, sez. 2.3.4). P22: "I used too much LFE at first . . . the way it translates to binaural is completely rubbish." (p. 11, Q138).
- Ancore e gerarchia: le ancore sono "the few elements that stay fixed (typically lead vocal, kick, snare, bass) in the front L/R or discrete centre" (p. 8, sez. 2.1). Il movimento va quasi tutto nello sfondo (riverberi, effetti, ambienze) (p. 8). → §3.7: conferma dal lato della pratica il fronte forte e il movimento confinato agli elementi secondari (vedi [[bourbon2023]]).
- Limite dichiarato: lo studio "does not report on the specific repercussions of bed- and object-based mixing across different binaural renderers or playback-system scales" (p. 10, sez. 2.3.4). → §3.7: nessuno ha ancora misurato il passaggio sala/casa per la musica; resta spazio.

**§4.1 (lo spazio arriva tardi: in quale fase si decide)**
- 15 partecipanti su 30 descrivono la pre-produzione "as a decisive phase" che allinea intenzione creativa e fattibilità tecnica (p. 8, sez. 2.1). 17 su 30 trattano composizione e registrazione "as spatial tasks from the outset" (p. 8, sez. 2.2). → §4.1: circa metà del campione dice di decidere lo spazio presto; l'altra metà no, o non ne parla.
- P25: "I start by asking why there's music at all, what feeling it should evoke; is it about distance, or showcasing spatial sound?" (p. 8, Q6). "Spatial mixing influences orchestration more than composition itself" (P25, p. 8, Q26). → §4.1: lo spazio tocca l'orchestrazione più della scrittura.
- La ridondanza microfonica come "spatial insurance": "If we record guitar with 7 mics but use only 2 in the stereo mix, the remaining mics can be positioned in the Dolby Atmos mix" (P17, pp. 8–9, Q50). → §4.1: si registra per tenere aperte decisioni spaziali da prendere dopo.
- Il render si rimanda alla fine per motivi di latenza: P8, "I ignore the Atmos renderer and work natively in 7.1.4; latency is unmanageable otherwise." (p. 9, Q61). Nell'osservazione di P8 "Atmos rendering was undertaken as the last step" (p. 11). → §4.1: anche quando lo spazio è pensato presto, il render arriva tardi.
- "Spatial storyboards" compaiono nell'abstract (p. 1) e nella conclusione come mappe di "anchors, hierarchy, and risk points" (p. 14, sez. 4). Il testo non descrive il formato di uno storyboard e non ne mostra un esempio. → §3.7 e §4.1: si può citare il termine, non un modello.
- Processo di post-produzione: "place first, process second" (p. 10, sez. 2.3.5). Fasi: organizzazione dei file, template, scelta letti/oggetti e LFE, posizionamento, controlli di traduzione, QC, render in più formati, "typically ADM, binaural, 5.1, and 7.1" (p. 9, sez. 2.3).

**§7.3 (ascolto che dipende dall'impianto)**
- Tre modi di controllare il mix: prevalenza altoparlanti con approvazione in cuffia, prevalenza cuffia con passaggio finale in sala, ciclo ibrido fra altoparlanti calibrati, Dolby binaurale, Apple Spatial Audio e re-render stereo (p. 13, sez. 3). → §7.3.
- Controlli su dispositivi di consumo: "Consumer checks on soundbars, cars, and common headphones informed small adjustments before approval." (p. 10, sez. 2.3.5).
- Parità stereo come obiettivo numerico: mix immersivo ridotto a 2.0 contro master stereo, "targeting ±0.5–1.0 LU" (p. 10, sez. 2.3.4); "micro-trim" tipicamente ≤ 1 dB (p. 10, sez. 2.3.5). → §7.3: il riferimento finale resta lo stereo.
- Mancano catene di riferimento stabili: "a fixed, documented digital audio workstation (DAW)→renderer→playback device→headphone/speaker chain with consistent versions, settings, and calibration" (p. 2, sez. 0).

**§7.4 (metadati, "metadata policies")**
- Il riferimento "one-map": 6 partecipanti su 30 fissano (i) ID/nomi degli oggetti e posizioni previste, (ii) tag di distanza binaurale per oggetto (Off/near/mid/far), (iii) politica di routing/letto, (iv) la coppia encoder–decoder per il QC (pp. 9–10, sez. 2.3.3). Serve a mantenere "alignment between audio and metadata from the DAW through the renderer to the final ADM deliverable" (p. 10). → §7.4: è una "metadata policy" scritta. Registra posizioni e impostazioni, non il perché delle scelte. È lo stesso vuoto del livello tecnico in [[mason2016requirements]].
- Future-proofing: "consistent object numbering, structured metadata policies, and archiving strategies that anticipated multiple playback formats" (p. 13, sez. 2.4.1); ID di oggetto lasciati liberi per impianti con più altoparlanti in altezza (p. 10). → §7.4: l'archivio come preoccupazione pratica dei mixer.
- Limiti degli strumenti: Logic ha impostazioni binaurali fisse e va regolato oggetto per oggetto (P16, p. 9, Q74).

## Metodo riusabile
Analisi del contenuto convenzionale (induttiva) con NVivo, classi comuni, speciali e teoriche, triangolazione fra interviste e osservazioni, saturazione dei codici (pp. 5–6, sez. 1.4 e 1.7). Le domande dell'intervista sono nei materiali supplementari su Zenodo (doi:10.5281/zenodo.18394669, p. 3, nota 1). Se nella tesi servono interviste a mixer di film, si possono riusare i sei temi dell'intervista (p. 3) adattandoli al cinema.

## Come si collega al mio lavoro
È la fonte più vicina, lato musica discografica, al quadro del §3.7: chi decide lo spazio, quando, e che cosa resta nel file. Conferma tre punti. Primo: il master stereo e le esigenze di traduzione guidano molte scelte spaziali. Secondo: il render dipende dalla piattaforma e i renderer non sono documentati, quindi il file ADM descrive il mix ma non garantisce l'ascolto (§7.3). Terzo: le "metadata policies" dei mixer registrano il *come* (posizioni, tag, routing), non l'intenzione (§7.4). Va letta accanto a [[dewey2024practitioners]] (sondaggio fra mixer, citato dagli autori come rif. [12]) e a [[bourbon2023]] (rif. [2]). Per il film resta [[burson_thesis]]: Rada et al. non coprono il cinema. Che le "metadata policies" non contengano l'intenzione è una lettura nostra, non una tesi degli autori.

## Gap / limiti (spazio che lascio io)
- Solo musica commerciale; niente film, niente musica per immagini.
- Solo dichiarazioni dei professionisti; nessuna misura di ascolto, nessun test di traduzione (p. 6). Nessun confronto fra renderer (p. 15, sez. 4).
- Gli storyboard spaziali sono nominati ma non descritti.
- Mastering e QC di distribuzione coperti male per mancanza di esperti nel campione (p. 6, sez. 1.7.1).
- Il quadro è "format-agnostic" nelle domande, ma di fatto quasi tutto Atmos (p. 1, sez. 0; p. 13, sez. 3).

## Bibliografia utile da inseguire
Rada, Mason e De Sena 2025, AES 158ª Convention, paper 10229 (versione da convegno, rif. [13]); King e Theriault 2023, "LFE – Friend or Foe?", AES 154ª, rif. [34]; King, Theriault e Massenburg 2023, canale centrale nella musica immersiva, AES 155ª, rif. [36]; Bresler 2021 su "Blinding Lights" in Atmos, J. Popular Music Studies, rif. [5]; McGarry et al. 2017 su workflow e metadati nella produzione musicale, CSCW, rif. [21]; Universal Music Group 2024, "Dolby Atmos Audio Best Practices", rif. [10].
