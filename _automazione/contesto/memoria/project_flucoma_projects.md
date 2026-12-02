---
name: project-flucoma-projects
description: 17 ott 2026, tre progetti FluCoMa dal vivo proposti per timbro-spazio-forma (distinzione dal vivo, novità→stati di scena, codice per esempi); non decisi
metadata:
  type: project
---
FluCoMa 1.0.10 è installato in ~/Documents/FluidCorpusManipulation (Max 9). Il 17 ottobre 2026 ho proposto tre progetti in Max, nessuno ancora deciso:
1. **Distinzione dal vivo.** Due strati mono (ContinuuMini o flauto + stem) → spectralshape~/loudness~/pitch~/hpss~ → standardize~ → distanza → angoli → OSC `/icst/ambi/sourceindex/aed`. Include il confronto dei descrittori FluCoMa con quelli Python sullo stesso file. Misura la soglia di fusione (paper §4.9).
2. **Novità → stati di scena.** noveltyfeature~/noveltyslice~ fanno passare fra 3–4 stati composti, con soglia, inerzia e contraddizione. Lavora su H3 e D1.
3. **Codice per esempi.** Il compositore colloca 6–10 frammenti; knnregressor~/mlpregressor~ impara timbro→posizione. È il controllo di H1; variante kmeans~ per le famiglie.

FluCoMa non ha sharpness né roughness: dal vivo si usano centroide e piattezza.

**Why:** FluCoMa era stato messo da parte per l'esplorazione e il dal vivo (quaderno §12.2). La pipeline principale resta Reaper + Python ([[project-icst-space-sound-paper]]).

**How to apply:**
- Ordine consigliato 1→2→3.
- Il punto 1 si costruisce sul lavoro dell'overlay Haken ([[project-eaganmatrix-overlay]]).
- Dettagli in quaderno space-sound_research.md §32, ICST_Zurich.md §38, paper §4.9 (ref tremblay2021).

**Flauto dal vivo, latenza (17 ott, stima):**
- La posizione segue il suono di ~10–25 ms senza levigatura; la levigatura è una scelta compositiva.
- In sala il flauto acustico diretto domina la localizzazione (effetto di precedenza): conviene spazializzare il suono trasformato o strati derivati.
- Proposta una patch di prova con test a clic. Dettagli in quaderno §33.2.

**17 ott, prima patch costruita:** `Max/flauto_spazio/` (make_patch.py, flauto_spazio.js, LEGGIMI.md).
- **Ingresso:** adc 1+2 sommati.
- **Attacco** con ampfeature~ (soglie 3/12 dB): davanti; il suono tenuto va dietro.
- **Altezza** con pitch~ in MIDI, da 60 a 96, su un'elevazione da −20° a +60°.
- **OSC:** `/icst/ambi/sourceindex/aed` sulla porta 9001, 127.0.0.1.
- **Audio:** passa da Reaper all'AmbiEncoder.

Logica testata con osascript; soglie verificate su flute.wav. DA PROVARE in Max da Lorenzo.

Prossimo passo: due strati con transients~.

## Dettaglio spostato dall'indice MEMORY.md (11 nov 2026)
17 ott: tre proposte dal vivo (distinzione, novità→stati di scena, codice per esempi); ordine 1→2→3, non decise

**2 dic 2026, Harker *Drift Shadow* e modulare dal vivo a fine gennaio (NON deciso, ICST_Zurich §98):** tecnica utile = mlpregressor su one-hot con soglia di confidenza (stati riconosciuti, "sconosciuto" sotto soglia), versione dal vivo delle Categorie v1.2 e del progetto 2. Valutazione data: sì solo se il live SOSTITUISCE lo studio di gennaio ([[project-icst-plan-dec-jan]]); costo = portare la regola da REAPER a Max (basi: colore in comune, flauto_spazio). Domanda aperta: esiste un concerto a fine gennaio? Prima la prova aggregazione/separazione ([[project-icst-aggregazione-separazione]]).
