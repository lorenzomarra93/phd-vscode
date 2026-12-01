---
name: project-i3da-talk-speech
description: "17 nov 2026: speech del talk I3DA (13 min) scritto accanto al deck v16; tempi, scelte del testo, slide da correggere prima del 20 nov"
metadata:
  node_type: memory
  type: project
  originSessionId: a03a8c2d-f787-4666-aae5-e0cb8a6674c6
  modified: 2026-11-17T14:10:51.181Z
---

17 nov 2026: scritto lo speech per il talk I3DA (S11, ven 20 nov 9:30, slot 15' con domande), su richiesta di Lorenzo: 13 minuti, inglese accademico semplice, pensato per chi sente la ricerca per la prima volta, coerente con le slide.

**File:** `~/Desktop/i3da conference /Speech_I3DA2026_Lorenzo_Marra.md`, accanto al deck vero `I3DA2026_Presentation 16 Lorenzo Marra.pptx` (v16). Il .pptx era aperto in PowerPoint e non è stato toccato. Il generatore (`build_speech.py`, conta le parole e calcola i tempi) è rimasto solo nello scratchpad della sessione. Se Lorenzo modifica lo speech, si modifica a mano il .md.

**Struttura:** una sezione per slide con tempi cumulativi, testo inglese da dire, note di regia in italiano, frasi *[taglio]* (84 parole). In fondo: 8 domande probabili con risposte in inglese, una tabella di pronuncia e la rilettura da uditore.
- 1420 parole. A 115 parole/min sono 12:59 (12:15 senza tagli); a 110 parole/min 13:31.
- Il video SSMN della slide 5 parte da solo: è tagliato in PowerPoint da 0:49 a 1:15 (25 s), muto.
- Il video della slide 11 parte al clic (50 s, muto). Le battiture parlate cadono a 0:00, 0:04, 0:13, 0:24, 0:32, 0:36 e 0:44.

**Scelte del testo:**
- Apertura e chiusura ad anello: la domanda "dove deve suonare un accordo dissonante?" torna nella conclusione con il cluster di b. 10 dietro l'ascoltatore.
- Niente sigle a voce: niente CRE, SSMN o L1–L3.
- Glosse per gli ingegneri: "pitch class, each note name from C to B" e "interval class, the interval without octaves or inversions".
- Contraddizioni tolte:
  - slide 3 "not straightforward" contro il paper: gli strumenti funzionano, comporre con essi no;
  - 7.1.4 contro ascolto in cuffia: detto subito alla slide 6;
  - cluster C–C♯–D (slide 7) che resterebbe davanti contro A–B♭–B (slide 8) che va dietro: "rule one depends on the key";
  - 0,90 a tre note contro picco 0,77: "the highest tension four notes can reach";
  - fra le bb. 9 e 10 cambia anche la dinamica: si dice solo che il registro resta fermo.
- Slide 13: si parte dalle 48 posizioni (12 × 4) per rompere la terna manuale/regole/generativo.

**Slide da correggere prima del talk (segnalate, NON fatte):**
- s12: la figura è vecchia (17 %, curva 127°). Va sostituita con `Score_Driven_…/figures/fig_calibration_front.png` (19 → 38 %).
- s8: formula sbagliata. Corretta: θ = (1−t)π·pc/11 + t·2π·pc/12.
- s7: "over all pairs of voices", "(ICs)".
- s11: nel video mancano 5 alterazioni (b. 4 F♯ B♮, b. 8 C♯, b. 10 G♯ B♮) e va rigenerato; titolo "excerpt" → "twelve chords for string quartet".
- Refusi delle slide 1–6.
- Da verificare l'obbligo di pubblicità PNRR (logo NextGenerationEU).

Offerte aperte: mettere il testo nelle note del relatore del .pptx a file chiuso, preparare l'immagine della slide 12, rigenerare il video della slide 11.

Vedi [[project-i3da-talk-slides]], [[project-i3da-venice-logistics]], [[project-i3da-test2-accordi]], [[feedback-writing-principles]], [[feedback-writing-ai-tells]].

**17 nov (2):**
- Lorenzo ha corretto la formula della slide 8 (giusta, numeri in corsivo); il .md è aggiornato.
- Creato `Speech_I3DA2026_Lorenzo_Marra.docx` accanto al .md, per il leggio: A4, 10 pagine.
  - Testo da dire in Calibri 15, note di regia piccole e grigie con filetto, frasi TAGLIO in grigio.
  - Ogni slide resta su una pagina; appendice con domande, pronuncia e rilettura.
- Il .docx si genera dal .md con `md_to_docx.py` (python-docx, venv root), che sta nello scratchpad della sessione.
- Verifica dell'impaginazione: PDF esportato da Word via AppleScript (LibreOffice non c'è), copiando il file in `~/Library/Containers/com.microsoft.Word/Data/` per evitare la sandbox.

**18 nov:**
- Lorenzo ha chiesto un'immagine per la slide 7 che leghi la partitura alla tensione armonica. Creata `i3da conference /slide7_tension_chords.png` (1896×1544 px, sfondo trasparente).
  - Due schede nei colori del deck: Do maggiore e cluster C–C♯–D.
  - Ogni scheda ha tre parti: il pentagramma con l'accordo, un triangolo con le tre coppie di note (intervallo e peso, spessore e rosso in proporzione al peso), poi t = media.
  - Sostituisce le due schede grigie a destra: x 7,75", y ≈ 2,45", larghezza 4,94".
- La notazione è disegnata a mano in SVG con il font Bravura e resa in PNG con Chrome headless. Verovio impaginava male il cluster.
- Il generatore `make_s7.py` sta nello scratchpad della sessione.
- Lorenzo ha notato che nel video della slide 11 la distanza non segue le forcelle. È così per progetto, ed è scritto nel paper:
  - v̄ si legge una volta, all'attacco di ogni accordo (nella forcella si prende il valore interpolato in quel punto);
  - glide di 250 ms che finisce sull'attacco, poi la posizione resta ferma per i 4 s della battuta.
  - Consiglio: niente modifiche prima del talk, perché un video continuo contraddirebbe il paper. Preparare la risposta alla domanda. Il campionamento continuo della dinamica va fra gli sviluppi futuri, vicino a [[project-horizontal-rules]].
- Deciso da Lorenzo: il paper non cambia. Solo il video della slide 11 e l'immagine della slide 10 passano alla dinamica continua.
  - v(t) è lineare dentro le forcelle e coincide con la pipeline sugli attacchi.
  - R2 è continua: P(t) = s(t)·B_k + Δz_k. Ricostruzione verificata: raggio di R1 = 1, scarto sugli attacchi 1,5e-4.
  - Codice in `08_paper_i3da_2026/test 2 accordi/dinamica_continua.py`.
  - Video: `make_score_video_test2_continuous.py` → `video/score_video_test2_44_raw_3d_continuous_silent.mp4`, con le 5 alterazioni finalmente in partitura.
  - Immagine: `presentazione I3DA/make_score_descriptors_continuous.py` → `figure_slide/score_descriptors_test2_continuous.png`.
  - Copie sul Desktop in `i3da conference /`. Gli originali non sono toccati.
  - Da sostituire a mano nel .pptx.
- Attenzione: talk e paper ora differiscono, perché il paper legge la dinamica all'attacco. Al talk conviene dire che il video mostra R2 continua.
- 18 nov pomeriggio: Lorenzo ha riscritto lo speech nelle note di PowerPoint (deck v16 salvato alle 14:48). Ho controllato la grammatica di tutte le slide, solo le caselle di testo (non il testo dentro le immagini), e ho segnalato le correzioni senza toccare il .pptx.
- Le note corrette sono riunite in `i3da conference /Speech_note_PowerPoint_I3DA2026.docx` (7 pagine). Per ogni slide: testo corretto con modifiche minime, cosa è cambiato, avvisi di contenuto in arancione.
  - Generatore `notes_to_docx.py` nello scratchpad.
  - Leggere PowerPoint aperto via AppleScript si blocca: meglio chiedere di salvare e leggere il file.
- Le note fanno 774 parole, circa 6:45, più l'apertura e i video: circa 8:30 in tutto, contro i 13' dello speech del 17 nov.
- 18 nov 15:00: applicate 26 correzioni di grammatica al testo delle slide, tutte quelle proposte tranne la prima frase della slide 3 (Lorenzo la tiene sua).
  - Il risultato è un file nuovo, `I3DA2026_Presentation 17 Lorenzo Marra.pptx`, costruito dalla v16 salvata alle 14:48.
  - Cambiano solo le 11 slide toccate; il resto del pacchetto è identico byte per byte, note comprese.
  - La v16 era aperta in PowerPoint e non è stata toccata.
  - Non ancora sostituiti: immagine slide 7, figura slide 12, immagine slide 10 e video slide 11 con la dinamica continua.

**19 nov 2026, slide 8 semplificata (richiesta di Lorenzo):** "At low tension, the chord sits in front of you. As tension grows, its voices open out around the whole circle, up to the positions behind you." + tenere la frase sul cluster in Do (quali note vanno dietro dipende dal nome della nota, da G a B). Testo per la slide: "Low tension: front half-circle / High tension: full circle, reaching the rear". Non scritto nei file dello speech.
