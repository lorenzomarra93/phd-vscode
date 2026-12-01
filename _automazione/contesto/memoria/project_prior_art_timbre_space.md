---
name: project-prior-art-timbre-space
description: "Come posizionare il lavoro timbro→spazio rispetto a Kim-Boyle 2008 e Normandeau 2009: cosa è già loro e cosa è davvero nostro."
metadata: 
  node_type: memory
  type: project
  originSessionId: ae95cfe4-48ed-4eff-90fb-b35dc820aeba
  modified: 2026-07-27T16:34:07.057Z
---

Letti integralmente 2026-07-27 (PDF in `ADM RESEARCH/09_internship/Greenwich University/bibliography/`).

**La premessa non è nostra.** Normandeau, *Timbre Spatialisation*, Organised Sound 14(3) 2009, scrive già che la spazializzazione non è "added at the end of the composition process" ma "a truly composed spatialisation", e che lo spazio va trattato come parametro musicale al pari di altezza e ritmo (Kupper lo diceva nel 1988). Va **citato per primo** come punto di partenza acquisito: presentarla come tesi propria davanti a chi conosce il paper — e Margetson lo conosce — è un errore evitabile.

**Le due leve a nostro favore.** (a) Kim-Boyle (ICMC 2008) lavora per bin FFT e ammette che l'orecchio ricompone i bin in gestalt, tanto che *"the use of a noise control source is virtually indistinguishable from the use of boids"*: la spazializzazione per bin ha un soffitto percettivo, ed è la motivazione del nostro livello di lavoro scritta da lui. (b) Normandeau, nella sezione sul futuro, elenca fra le ricerche mancanti *"what the perceptual threshold regarding location angle is"*: la nostra domanda sullo scostamento angolare è un problema aperto dichiarato su Organised Sound dalla figura di riferimento del campo.

**I quattro differenziatori reali**: il livello (descrittore e fase d'inviluppo, non bin né banda fissa); l'origine del comportamento spaziale (regola esplicita, non simulazione né mano del compositore); l'uscita (metadati object-based analizzabili dalla nostra stessa pipeline, non instradamento di segnale legato al layout); l'immagine, che nessuno dei due tocca.

**Trappola da conoscere**: Kim-Boyle dice che i transitori si spazializzano peggio dei continui, il che sembra contraddire la nostra ipotesi. Parla però di spazializzazione basata sul ritardo, dove ritardare i bin di un transitorio lo spappola. Con oggetti panned in ampiezza vale la psicoacustica standard. La relazione timbro-localizzabilità **dipende dalla tecnica**, e nessuno l'ha mappata: notarlo è già un contributo.

**How to apply:** formula da usare in call e nei paper: *the timbre-space literature was written before object-based audio existed, and some of what it treats as a perceptual limit is a limit of channel-based output* (Kim-Boyle 2008 e Normandeau 2009 precedono ADM: EBU 2014, ITU 2017). Note complete in `Greenwich University/note_lettura_KimBoyle_Normandeau.md`. Collegato a [[project-greenwich-research-question]] e [[project-visiting-two-axes]].

31 ott: Barrett (masterclass Piacenza) fa nascere la scena dal suono col beamforming (direzione dal campo registrato + forte = vicino): precedente suono→spazio, ma senza regole fra suoni né soglia di fusione, quindi i differenziatori reggono. Vedi [[reference-barrett-piacenza]].

## Dettaglio spostato dall'indice MEMORY.md (11 nov 2026)
Kim-Boyle 2008 e Normandeau 2009: la premessa è già loro, i quattro differenziatori reali, la trappola sui transitori
