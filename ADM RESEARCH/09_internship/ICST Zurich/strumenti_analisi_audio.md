# Strumenti per analizzare la morfologia timbrica (ricerca del 12 ottobre 2026)

## Quattro famiglie di strumenti
1. **Descrittori classici (librerie):** librosa 0.11 (Python, già installato), Essentia (Python/C++, la copertura più ampia, unica col 100% dei descrittori MPEG-7 nella valutazione DAFx-15; ha anche modelli TensorFlow), Timbre Toolbox e MIRtoolbox (MATLAB, riferimenti storici della ricerca sul timbro), aubio e madmom (attacchi, tempo).
2. **Modelli percettivi (attributi con nome):** AudioCommons Timbral Models (durezza, profondità, brillantezza, ruvidità, calore, *sharpness*, rimbombo, riverbero; prototipo, non più mantenuto, non si installa su Python 3.13); MoSQITo (Python, metriche normalizzate di qualità del suono: loudness ISO 532-1, sharpness DIN 45692, roughness Daniel & Weber ed ECMA 418-2, tonalità ECMA 418-1); Praat/Parselmouth (armonicità, shimmer).
3. **Analisi dell'elettroacustica (orientate all'ascolto, non al calcolo):** Acousmographe (GRM), EAnalysis (Couprie), TIAALS (Clarke, Dufeu, Manning, Huddersfield, in Max), Sonic Visualiser con plugin Vamp. Servono a rappresentare e annotare, non a produrre dati per regole.
4. **Rappresentazioni apprese (reti neurali):** CLAP (LAION, Microsoft), MERT, spazi latenti di autoencoder variazionali (RAVE; Esling et al. 2018, spazi timbrici regolarizzati sui giudizi percettivi).

## Cosa dicono gli studi recenti
**Czedik-Eysenberg & Reuter, DAGA 2025 (Vienna).** 40 suoni di 20 strumenti (Vienna Symphonic Library), 31 ascoltatori, tre attributi; confronto fra Librosa, Essentia, Praat, MIRtoolbox, MATLAB, AudioCommons, PyTimbre, Meyda e CLAP. Correlazioni di Pearson (tutte le altezze / stessa altezza Mi4):
- *Brillantezza* (accordo fra ascoltatori più alto, r medio 0,65): sharpness AudioCommons 0,731 / 0,567; sharpness DIN 45692 (MATLAB) 0,715 / 0,451; centroide spettrale 0,628 / 0,551. L'altezza (F0) arriva a 0,785 ma crolla a parità di nota: la brillantezza dipende molto dal registro.
- *Ruvidità* (accordo 0,33): roughness Vassilakis in scala logaritmica (MIRtoolbox) 0,815 / 0,867, il migliore; AudioCommons 0,671 / 0,711; Dissonance di Essentia 0,669 / 0,736.
- *Percussività* (accordo più basso, 0,21): differenza di loudness fra componente percussiva e armonica dopo la separazione armonico/percussiva (librosa + pyloudnorm) 0,705 / 0,761; pendenza dell'attacco 0,640.
- *CLAP:* correlazioni solo parziali (brillantezza fino a 0,645; ruvidità sotto 0,24).

**Tian, Lattner, Saitis, ISMIR 2025** (*Assessing the Alignment of Audio Representations with Timbre Similarity Ratings*): 3 rappresentazioni di elaborazione del segnale, 12 modelli preaddestrati, 3 di un modello di *sound matching*; per la **somiglianza timbrica** vincono nettamente le "style embeddings" (ispirate al trasferimento di stile delle immagini) estratte da CLAP e dal modello di sound matching.

**Deng, Pardo, Pappas, NeurIPS 2025 workshop:** LAION-CLAP è il più allineato ai giudizi semantici sul timbro (brillante, ruvido, caldo), ma l'allineamento resta limitato.

## Conseguenze per il profilo morfologico
- Per i *singoli attributi* i descrittori classici battono ancora le reti, e si leggono: si sa perché un suono è "brillante".
- Per la *somiglianza globale* fra due suoni (la relazione di distinzione) le rappresentazioni apprese stanno superando i descrittori.
- Limite: gli studi usano note isolate di strumenti; per tessiture elettroniche complesse e suoni che cambiano nel tempo non ci sono validazioni.

## Profilo proposto (versione 1)
| Attributo | Descrittore | Strumento |
|---|---|---|
| brillantezza | sharpness DIN 45692 (+ centroide come controllo) | MoSQITo, librosa |
| ruvidità | roughness (Daniel & Weber; Vassilakis log da implementare) + Dissonance | MoSQITo, Essentia |
| percussività | differenza di loudness percussiva/armonica dopo HPSS | librosa + pyloudnorm |
| rumorosità | piattezza spettrale + armonicità | librosa, Parselmouth |
| intensità | loudness nel tempo (ISO 532-1) | MoSQITo |
| eventi | attacchi e curva di novità | librosa / Essentia |
Somiglianza per la distinzione: distanza sul profilo; in un secondo momento confronto con le style embeddings di CLAP.

## Installazione (verificata con pip, simulazione, Python 3.13 del venv `ADM RESEARCH/.venv`)
Installabili: essentia, mosqito, pyloudnorm, praat-parselmouth. Non installabile: timbral_models (non più mantenuto). Già presenti: librosa 0.11, numpy, scipy, soundfile.

---

## Descrittori o reti? E cosa fa l'IRCAM (12 ottobre)

### L'IRCAM su questo campo
- **Analisi/sintesi (linea dei descrittori):** Timbre Toolbox (Peeters, Giordano, Susini, Misdariis, McAdams, JASA 2011), nata da *ircamdescriptor*; dieci classi di descrittori relativamente indipendenti. Oggi **Partiels** (Pierre Guillot, DAFx 2025): applicazione open source, successore di AudioSculpt, con plugin Vamp IRCAM (SuperVP, PM2 per i parziali, IrcamBeat, **IrcamDescriptors**: centroide, decrescita, roll-off, spread + loudness e sharpness), Crepe, Whisper; esporta JSON, CSV, SDIF; elaborazione in blocco, riga di comando, invio OSC.
- **Percezione e sound design** (Misdariis, Susini): descrittori legati agli spazi timbrici percettivi; Minard, Misdariis, Houix, Susini 2010, categorizzazione di suoni ambientali per profili morfologici (da leggere).
- **ISMM** (Schwarz, Bevilacqua): MuBu e PiPo in Max (descrittori in tempo reale), CataRT e SKataRT (sintesi per corpus nello spazio dei descrittori): la linea di Einbond & Schwarz 2010.
- **ACIDS** (Esling): reti neurali per la sintesi. Spazi timbrici generativi regolarizzati sui giudizi percettivi (DAFx 2018); RAVE (2021); *Continuous descriptor-based control for deep audio synthesis* (Devis, Demerlé, Nabi, Genova, Esling 2023): i descrittori reintrodotti nella rete come manopole di controllo; Demerlé, Esling, Doras, Genova, ISMIR 2024 (struttura e timbro separati, diffusione latente); AFTER (tesi IRCAM).
**Lettura:** all'IRCAM le reti servono a *generare* il suono; per *descrivere* e *controllare* il suono restano i descrittori, e perfino il gruppo neurale li usa come interfaccia ("come una manopola di sintetizzatore").

### Quanto descrittori e quanto reti (proposta: circa 80/20)
| Criterio | Descrittori | Reti (CLAP e simili) |
|---|---|---|
| Leggibilità per compositore e paper | si sa perché due suoni sono simili | scatola chiusa |
| Controllo compositivo (comporre il timbro = comporre lo spazio) | dimensioni prevedibili | difficile prevedere |
| Singoli attributi (brillantezza, ruvidità, percussività) | migliori (DAGA 2025) | parziali |
| Somiglianza globale fra due suoni | discreti | migliori (ISMIR 2025) |
| Risoluzione nel tempo | 25–50 Hz, morfologia | finestre di secondi: niente morfologia fine |
| Suoni elettronici non strumentali | da verificare | addestrate su altri repertori, da verificare |
| Peso per il pacchetto ICST | leggero | modelli pesanti, versioni fragili |
**Decisione proposta:** i descrittori fanno il profilo e guidano tutte le regole; le reti entrano solo come seconda misura di somiglianza per la distinzione, da confrontare con quella dei descrittori. Il confronto stesso è un risultato possibile per il paper.

**Partiels come controllo:** gratuito, dell'IRCAM; serve a vedere le analisi e a confrontare i descrittori Python con gli IrcamDescriptors.
