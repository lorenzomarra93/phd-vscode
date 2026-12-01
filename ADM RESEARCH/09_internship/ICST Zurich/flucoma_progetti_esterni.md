# FluCoMa nel lavoro di altri: elaborazione dal vivo e spazio (ricerca del 17 ottobre 2026)

Fonte principale: le pagine dei progetti commissionati (https://learn.flucoma.org/explore/), più CDM, NIME, ICMC. Per ogni voce: cosa fa FluCoMa e cosa ne ricaviamo noi.

## Riconoscere e trasformare dal vivo
- **Hans Tutschku, *Sparks* (pianoforte, 8 canali).** `fluid.bufnmf~` impara le basi di ogni altezza da 6000 note di Pianoteq; `fluid.nmfmatch~` riconosce dal vivo le note suonate (circa 80% fino a quattro note). Le attivazioni diventano dati simbolici in bach.roll, poi moduli di trasformazione: accelerazioni delle ripetizioni (cage.agogics), un delay "testardo", un affettatore che risuona gli attacchi in un altro ordine. Gli errori del riconoscimento sono usati come caso guidato. *Per noi:* un ponte audio → simbolo → spazio, che collega il ramo partitura→spazio (I3DA) al suono dal vivo.
- **Alex Harker, *Drift Shadow* (oboe).** Un classificatore (`fluid.mlpclassifier~`, ricompilato per dare anche la confidenza) riconosce quale multifonico suona l'oboista, ogni 40 ms. Il riconoscimento comanda congelamenti spettrali, di parziali e granulari. La partitura diventa un insieme di diteggiature fra cui l'esecutore sceglie. *Per noi:* classificare il gesto dello strumento e usare la confidenza come soglia, con "sconosciuto" come esito possibile.
- **Rodrigo Constanzo, *Kaizo Snare*, SP-Tools e Data Knot.** Analisi solo sull'attacco, in una finestra di 512 campioni (11,6 ms). Il kd-tree trova il campione più vicino (loudness, centroide, piattezza) in corpora di metalli, gong e crotali. Poi wavefolder, robot a solenoide, granulazione dopo HPSS. Data Knot (pacchetto Max gratuito, v1.0, ottobre 2025) riunisce attacchi a bassa latenza, descrittori, classificazione e corpus; a NIME 2026 una rete neurale calcola dove la bacchetta colpisce la pelle. *Per noi:* il modello più pronto per il dal vivo; Data Knot si installa dal Package Manager.
- **Lauren Sarah Hayes, *Moon via Spirit*.** Gli eventi della sintesi a pulsar (`fluid.ampslice~`) fanno partire frammenti di voce tagliati per novità, ordinati per statistiche dell'altezza. Esito imprevedibile e in ritardo, voluto: fragilità dell'improvvisazione.
- **Leafcutter John, *Line Crossing*.** Partitura grafica stocastica; ciò che l'esecutore suona è registrato, analizzato (punti più forti, banda mel più forte) e rimandato da 16 voci (loop a velocità diverse, affettatore, tabella d'onda, delay). Lo spettro dell'uscita si riequilibra nel tempo. *Per noi:* la partitura come guscio che l'esecutore riempie.

## Imparare una corrispondenza (timbro → parametri)
- **Eldridge e Kiefer, Feedback Cello.** 20 MFCC del violoncello → piccola rete (`fluid.mlpregressor~`) → 3 controlli (spring reverb, ring modulator, phaser) via MIDI. Rete poco addestrata apposta: più sorpresa. Il circuito è chiuso (l'elaborazione torna nel violoncello e cambia l'analisi): "deterministico ma imprevedibile".
- **Ted Moore, *quartet*.** Descrittori dal vivo (violoncello, flauto, percussioni, pianoforte) → rete → parametri di una sintesi FM. Altri livelli: sintesi concatenativa offline con kd-tree, 700 dimensioni ridotte a 11 (PCA) e ordinate con UMAP, video guidato via OSC. Idea: ogni traduzione deforma la fonte.
- **Sam Pluta, *Neural Duo* (con Peter Evans).** Joystick o pad a 2–4 dimensioni → reti → sintesi da 16 a più di 50 parametri; 4–10 punti di addestramento per mappa, ne scarta molte e ne tiene un repertorio da cambiare in concerto. È lo stesso metodo del nostro progetto 3 (codice per esempi), su un altro bersaglio.
- **Pierre Alexandre Tremblay, *Newsfeed*.** Voce tagliata per novità, k-means su frammenti consecutivi, ogni frammento suonato con il suo vicino: un parlato sfocato ma coerente. Una rete porta gli MFCC di un pianto di neonato sui parametri di una sintesi caotica. "Pochi dati" danno risultati più musicali di 10.000 punti.

## Suonare insieme, corpus condivisi
- **Raw Green Rust (Rawlinson, Green, Murray-Rust).** Tre esecutori in Ableton con clock condiviso. *Regulatory Capture* impara le caratteristiche di dieci minuti di audio (32 bande mel, PCA, k-means sferico con k = 200), segmenta e fa riaffiorare frammenti passati simili a ciò che si suona ora. UniSSON (Unity) mostra loudness, altezza, forma spettrale e attacchi come notazione dal vivo, 24 volte al secondo.
- **Gerard Roma:** interfacce guidate dai dati nel live coding.

## Strumenti per il nostro flusso di lavoro
- **ReaCoMa 2.0** (https://github.com/ReaCoMa/ReaCoMa-2.0): gli algoritmi FluCoMa dentro Reaper (taglio, ordinamento per descrittori).
- **python-flucoma** (https://github.com/jamesb93/python-flucoma) e **FTIS** (James Bradbury): Python chiama gli strumenti FluCoMa da riga di comando. Risolverebbe il rischio del quaderno §12.2: stessi algoritmi in Python (offline) e in Max (dal vivo). Da valutare contro librosa/MoSQITo: FluCoMa non ha sharpness né roughness.

## Spazio: il precedente più vicino
- **Aaron Einbond, *Cosmologies* (pianoforte ed elettronica 3D, IRCAM).** Descrittori del pianoforte dal vivo → sintesi da corpus → i suoni trovati prendono i diagrammi di radiazione misurati di strumenti acustici, resi in HOA; poi la stessa idea sull'IKO. Strumenti IRCAM (Spat5, MuBu, OM), non FluCoMa. Einbond, Bresson, Schwarz & Carpentier, ICMC 2021, 148–153. *Differenza da noi:* lì lo spazio imita la radiazione di uno strumento (modello fisico); da noi lo spazio è un codice di relazioni fra suoni, composto (paper §4.1).
- In nessuno dei progetti FluCoMa trovati l'analisi muove lo spazio con regole fra suoni: lo spazio, quando c'è, è fisso o ornamentale. È la conferma del vuoto indicato nel paper (§2.7), almeno nel mondo FluCoMa.

## Fonti
- https://learn.flucoma.org/explore/ (tutschku, harker, constanzo, hayes, burton, eldridge-kiefer, moore, pluta, tremblay, raw-green-rust, roma, bradbury)
- https://cdm.link/data-knot-for-max-machine-learning-as-musicians-want-it/
- https://nime.org/proceedings/2026/nime2026_music_11.pdf
- https://nime.org/proc_music/nime2021_music_22/
- https://openaccess.city.ac.uk/id/eprint/26295/

## Elaborazione e sintesi del suono, senza spazio (19 ottobre)
FluCoMa non ha oscillatori: la sintesi nasce da scomposizione e risintesi, da ibridi fra suoni, da corpus di frammenti e da reti che pilotano sintetizzatori esterni.
- **Scomporre e trattare gli strati:** `hpss` (armonico / percussivo / residuo), `sines` (sinusoidi + residuo che si somma a zero con l'originale), `transients` (algoritmo di de-clicking: estrae i transitori, lascia il suono "senza attacco"), `nmf` (k componenti con spettro e attivazioni). Ogni strato si elabora a parte e si rimonta.
- **Ibridi:** `audiotransport` (morph con trasporto ottimo); `bufnmfcross~` (ricostruisce un suono bersaglio con gli spettri di un suono sorgente: mosaico audio via NMF, Driedger et al. 2015 "Let it Bee"); `nmfmorph~` (NMF + trasporto ottimo fra le basi di due suoni, dal vivo); `nmffilter~` (separazione dal vivo su basi imparate prima).
- **Tagliare, ordinare, rimontare:** `onsetslice`, `noveltyslice`, `ampslice`, `transientslice`; in Reaper ReaCoMa taglia gli item e li ordina per descrittore.
- **Corpus e sintesi concatenativa:** analisi dei frammenti, ricerca del più vicino, mappe 2D (UMAP + plotter) da suonare navigando (Constanzo, Moore, Raw Green Rust).
- **Reti come mappe:** `mlpregressor~` da pochi controlli o da descrittori a molti parametri di un sintetizzatore (Pluta, Eldridge e Kiefer, Moore, Tremblay); 4–10 esempi bastano.
- **Proposte per Lorenzo:** (1) anatomia di un suono: strati di un'esecuzione al violoncello o al Continuum trattati separatamente; (2) mosaico NMF: una frase strumentale ricostruita con crepitii di fuoco o registrazioni di ulivi (Salento, trasferimento fisico non semantico); (3) mappa 2D di registrazioni sul campo tagliate per novità, suonata col ContinuuMini; (4) rete che porta i gesti del ContinuuMini su molti parametri di un sintetizzatore in Max o delle macro dell'EaganMatrix; (5) morph col trasporto ottimo.
- **Link verificati (19 ottobre).** Moore, *quartet*: https://learn.flucoma.org/explore/moore/ (articolo di Jacob Hart "Levels of Translation"; la rete è addestrata sui suoni della sintesi FM stessa, descrittori → parametri, quindi poi imita il timbro dell'audio in ingresso; paper di Moore: https://www.tedmooremusic.com/uploads/2/2/9/2/22928834/minor_field_paper_moore_01_210526_114250.pdf). Eldridge e Kiefer, Feedback Cell / *FeedbackFeedforward*: https://learn.flucoma.org/explore/eldridge-kiefer/ (MFCC a 20 bande in SuperCollider → rete → 3 valori MIDI per spring reverb, ring modulator, phaser nel modulare di Kiefer; filtri passa-basso sulle uscite; rete leggera e poco addestrata = più sorpresa); progetto: https://www.feedbackcell.info/; paper NIME 2017 *Self-resonating feedback cello*.
