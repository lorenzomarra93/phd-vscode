# Immersive Sound Volume II — The Design and Practice of Binaural and Multi-Channel Experiences

Roginska A., Geluso P. (a cura di), Routledge. DOI base: 10.4324/9780429297526
Studiato: giugno 2026. Testo completo ricercabile: `../../06_bibliography/Immersive.Sound.Volume.II.../immersive_sound_vol2_text.txt` (marcatori `[[ ChNN ]]`).

Volume practitioner-centered: filosofie, processi creativi e workflow di chi produce esperienze immersive. Compagno pratico del Vol. I (fondamenti scientifici).

---

## Rilevanza per la ricerca (TSF / musica per film / metadati)

### Capitoli primari

**Ch. 21 — Schatz, Cinematic sound immersion** ⭐ per il focus film
Prospettiva di un re-recording mixer hollywoodiano. Punti utili:
- *Oblivion* (2013) primo film mixato nativamente object-based — data di riferimento per la periodizzazione.
- Il **dialogo è l'ancora** del soundtrack immersivo: tutto il resto (musica, ambience, FX) si colloca attorno. Conferma il vincolo di produzione che la TSF deve incorporare per il cinema narrativo.
- Sulla **musica nel mix immersivo**: surround + "a bit of height" per qualità sferica; elementi orchestrali ancorati a speaker specifici per larghezza e dettaglio. È la pratica corrente: spazializzazione della musica decisa al mixaggio, non in scrittura → conferma il gap che la ricerca colma (cfr. Dobos 2024).
- **Divergence/mono-izing**: propagare lo stesso segnale su molti speaker appiattisce e crea problemi di fase; meglio layer di suoni simili distribuiti. Vincolo tecnico-percettivo rilevante per regole compositive spaziali.
- Down-mix translation: meno speaker occupa un suono, meglio traduce su sistemi piccoli. Vincolo per la portabilità delle scelte spaziali.
- L'immersione non dipende dal numero di canali ma dalla risposta emotiva (esempio Hitchcock/The Birds in mono).

**Ch. 8 — Jot, Carpentier, Warusfel, Creating and distributing immersive audio experiences** ⭐ per la metodologia metadati
- Dicotomia **aesthetics-driven** (musica/cinema, lineare) vs **physics-driven** (gaming/XR, interattivo). La TSF è un terzo asse: **structure-driven**.
- **IRCAM Spat / Spat_OPer**: controllo tramite attributi percettivi di alto livello, derivazione automatica dei parametri DSP. Precedente architetturale chiave: separazione tra livello di controllo compositivo e realizzazione tecnica.
- **Acoustic Objects**: estensione dei formati object-based verso interoperabilità lineare/interattivo, sostituzione di oggetti riverberanti, navigazione 6DoF in scene registrate. Direzione di evoluzione di ADM da monitorare.
- Cita ADM (Füg et al. 2016) come formato aperto per produzione e archiviazione — supporto bibliografico diretto al fondamento metodologico della pipeline.
- Limiti documentati dei formati lineari: oggetti a distanza fissa, bed di riverbero non separabile, nessuna directivity. Utile per discutere i confini dell'analisi ADM.

**Ch. 22 — Reichman, Make the loudspeakers disappear** ⭐ caso di studio bed vs object
- *Become Desert* (John Luther Adams): "the physical array of the instruments is a fundamental compositional element of this music" — staging come elemento compositivo in partitura, citazione autorevole per il quadro teorico.
- Evidenza empirica **bed vs object**: object = localizzazione precisa ma artefatti timbrici dal renderer; bed = panning vago ma timbro naturale. Direttamente collegato al test object/bed della pipeline (report anno 1, §2.4) — qui la conferma percettiva dal lato produzione.
- **Decorrelazione**: stereo reverb + size parameter → "dead space"; servono riverberi immersivi decorrelati. **Bass symmetry** come requisito dei formati immersivi moderni.

**Ch. 1 — Boren, History of immersive sound experiences** ⭐ per lo stato dell'arte storico
- Distinzione **static vs dynamic spatialization**; excursus Berlioz→Ives→Brant→Stockhausen.
- Tesi centrale: con Brant lo spazio serviva la coerenza armonica, con Stockhausen la serialità — *"space had still not yet been used as a primary dimension of musical composition itself"* (Boren & Musick 2018). Legittimazione diretta della domanda di ricerca TSF.
- **Barrett 2002**: consonanza/dissonanza/cadenza spaziale (coerenza con le aspettative fisiche del mondo). **Smalley 2007**: archetipi gravitazionali. Candidati a regolarità percettive formalizzabili (indici della pipeline / regole compositive).
- Chiusura: le "regole" della teoria musicale emersero dalla pratica; auspicio di *"a new language of spatial motives, expectation, and innovation"*.

**Ch. 12 — Gospodarek, Warusfel, Roginska, Acoustic and perceptual factors in sound design for XR**
- Riferimenti aggiornati su plausibility, HRTF non individualizzate, latenza percettivamente saliente, 3DoF/6DoF, interazione audiovisiva. Alimenta il capitolo sui limiti percettivi (caveat renderer-dipendente).

### Capitoli secondari (teorico-compositivi)

**Ch. 17 — Schumacher, Perspectives on multi-channel compositions**
- 30+ anni di composizione algoritmica multicanale. *Room Pieces*: moduli + cicli on/off governati da sei numeri primi (17,23,29,31,37,43); posizione spaziale come *"structural aspect, a basis for variation and development"*. Regole spaziali deterministiche senza partitura — parente concettuale del CRE.
- Obiezione *"new wine, new bottles"*: la musica multicanale non deve adattare forme esistenti. Da affrontare esplicitamente in tesi.
- Posizione anti-rendering (point-source, no panning/Ambisonics) — contrasto utile.

**Ch. 18 — Neumann, Spatial sound composition: Concept and practice**
- **De La Motte-Haber (2015)**: *"sound is represented in space"* vs *"space is presented in sound"* — dicotomia da citare per posizionare la ricerca (ramo rappresentazionale).
- Tassonomia **Smalley/Chion/Henriksen**: proprietà spaziali *intrinsic* (magnitudine, forma, densità), *spectral*, *extrinsic* (direzione, distanza, movimento). Le estrinseche sono esattamente ciò che i metadati ADM codificano — ponte diretto tra teoria elettroacustica e analisi quantitativa (estende la tassonomia di Smalley già citata nel report anno 1, §3.4).
- NRSSC (Non-Representational Spatial Sound Composition), site-specificity, aural architecture (Blesser & Salter) — rilevante anche per Book of Waters (opera site-specific, Bagni di Mario).

**Ch. 23 — Goddaer, Music composing for immersive experiences**
- Mapping sinestetico sistematico (qualità del gusto → suono) validato empiricamente con la commissione d'assaggio: precedente di traduzione inter-dominio verificata.
- Ascolto passivo/attivo a doppio strato; approccio space-first ("first I assess the space"). Per musiche applicate/brand experience.

**Altri**: Ch. 4 (Woszczyk — height, acustica, impatto emotivo), Ch. 5 (Lee — definizioni di immersion, "I am there" vs "They are here"), Intro (ciclo intento artistico ↔ vincolo tecnico), Ch. 24/27 (Nipkow, Lindberg — tecniche di ripresa 3D), Ch. 19–20 (teatro immersivo).

---

## Sintesi: cosa porta questo libro alla ricerca

1. **Conferma del gap** (versione practitioner): nei 33 capitoli nessuno collega struttura musicale scritta → parametri spaziali in modo sistematico. Nel cinema (Ch. 21) la spazializzazione della musica resta delegata al mixaggio; nell'arte sonora (Ch. 17–18) ci sono regole ma senza partitura; in IRCAM (Ch. 8) c'è controllo di alto livello ma percettivo, non musicale-strutturale.
2. **Vincoli di produzione cinematografica da incorporare nella TSF**: primato del dialogo, translation/down-mix, divergence e correlazione, bass symmetry. Una teoria compositiva per il film che li ignora non è applicabile.
3. **Ponte teoria↔metadati**: la tassonomia delle proprietà spaziali estrinseche (Henriksen via Neumann) mappa 1:1 sui descrittori della pipeline (posizione, distanza, movimento). Da usare per dare fondamento musicologico agli indici spazio-spettro.
4. **Evidenza bed vs object dal lato percettivo** (Ch. 22) che complementa la validazione tecnica della pipeline (report §2.4).
5. **Citazioni-chiave per il quadro teorico**: Boren ("not yet a primary dimension"), De La Motte-Haber (rappresentare/presentare), Adams via Reichman (staging come elemento compositivo), Barrett (consonanza spaziale).
