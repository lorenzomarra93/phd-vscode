# ICST AmbiPlugins 4.0.0: materiale raccolto

Raccolta dell'11 novembre 2026, dopo l'incontro del 10 novembre con Johannes Schütt (ICST), che ha mostrato i plugin, ha dato la versione 4 e ha detto che il mio lavoro potrebbe esistere dentro il nuovo modulo **Animator**.

## Da dove cominciare

| File | Contenuto |
|---|---|
| `01_analisi_plugin_v4.md` | l'analisi: pacchetto, architettura, Multi-AmbiEncoder_64, Animator, limiti, punti di contatto con la mia pipeline, domande per Johannes |
| `02_animator_formato_XML.md` | il formato dei file di scena dell'Animator, attributo per attributo |
| `esempi/scena_esempio_animator.xml` | una scena di due gruppi scritta a mano dal codice; **importazione verificata** nel plugin l'11 nov 2026 |
| `documentazione_web/11_animator.md` | la guida ufficiale dell'Animator |

## Cartelle

| Cartella | Contenuto | Origine |
|---|---|---|
| `documentazione_web/` | 22 pagine di ambisonics.ch convertite in testo: novità 4.0, encoder, **Animator**, Motion Map, Kristall, decoder, MultiDecoder, OSC, scorciatoie, buone pratiche | https://ambisonics.ch/icst-ambisonics-plugins/ |
| `documentazione_web/immagini_animator/` | 7 schermate annotate dell'Animator | stessa pagina |
| `documentazione_web/immagini_encoder/` | 6 schermate delle novità 4.0 dell'encoder | pagina *ICST Encoders* |
| `wiki_github/` | la wiki tecnica (ferma alla 3.0): formule della codifica di distanza, parametri | github.com/schweizerweb/icst-ambisonics-plugins/wiki |
| `sorgente_4.0.0/` | codice sorgente al tag `4.0.0` (commit `27fd2f3`), senza cronologia git, senza JUCE, senza gli script d'installazione | github.com/schweizerweb/icst-ambisonics-plugins |
| `installer_macOS/` | readme e indice dell'installer, template Reaper di tracce e progetti | `ICST_AmbiPlugins_macOS_4.0.0.pkg` |
| `preset_installati/` | copia di `~/Library/ICST AmbiEncoder/` (scene, codifica di distanza, OSC in e out) | il Mac |

Il pacchetto `.pkg` (55 MB) non è copiato qui: resta in `~/Downloads` e si riscarica da GitHub.

## File del sorgente da leggere per primi

- `Encoder/Source/PluginProcessor.cpp`: la catena audio.
- `Encoder/Source/TimelineModel.h`: il modello dati dell'Animator e l'XML.
- `Encoder/Source/AnimatorMath.h`: tutta la matematica dei movimenti e delle azioni.
- `Encoder/Source/AnimatorEngine.cpp`: il motore.
- `Common/AmbiDataSet.cpp`, `Common/AmbiGroup.cpp`: sorgenti, gruppi, rotazione e stretch.
- `Common/AudioParams.h`: i parametri host.
- `Resources/xml/osc_syntax.xml`: la sintassi OSC.

## Collegamenti

- Download: https://github.com/schweizerweb/icst-ambisonics-plugins/releases/tag/4.0.0
- Documentazione: https://ambisonics.ch/icst-ambisonics-plugins/
- Animator: https://ambisonics.ch/icst-ambisonics-plugins/11_animator/
- Sintassi OSC: https://ambisonics.ch/post/osc-syntax-for-the-icst-ambiencoder-plugin/
- Motion Map (script Lua): https://ambisonics.ch/downloads/ICST_Ambi_Motion_Map_Bundle.zip

I video della guida dell'Animator non sono scaricati. Stanno in `https://ambisonics.ch/icst-ambisonics-plugins/11_animator/` con questi nomi: `AT-DEM-V01-Load-Demo.mp4`, `AT-MOV-V01-MoveTo.mp4`, `AT-MOV-V01-Movement-Types-Tour.mp4`, `AT-MOV-P01-Circle-Playback.mp4`, `AT-MOV-P02-Spiral-Playback.mp4`, `AT-MOV-B03-Spiral-RadiusChange-minus2.0.mp4`, `AT-MOV-V02-Spiral-Palindrome-Speed-Curve.mp4`, `AT-MOV-V03-Spline-Waypoints-Stretch.mp4`, `AT-ACT-V01-Rotation-X.mp4`, `AT-ACT-V01-Rotation-X-Absolute.mp4`, `AT-ACT-V02-Rotation-Y.mp4`, `AT-ACT-V03-Rotation-Z.mp4`, `AT-ACT-V04-Stretch-Grow-Shrink.mp4`, `AT-ACT-V05-Jitter.mp4`, `AT-UI-07-Werkzeugleiste.mp4`.

## Cosa resta da fare

- ~~Importare `esempi/scena_esempio_animator.xml`.~~ Fatto l'11 nov 2026: si carica, i clip sono al posto giusto, la validazione passa.
- Far suonare l'esempio e controllare all'ascolto e nel radar: i tre spostamenti di 250 ms, l'apertura da 0,05 a 1,5, il cerchio con rotazione e jitter.
- Caricare la demo (*File → Load Demo*), esportarla e confrontarla con l'esempio per i campi che l'esempio non usa.
- Chiedere a Johannes che cosa intende con "dentro l'Animator" (domande in `01_analisi_plugin_v4.md` §9).
