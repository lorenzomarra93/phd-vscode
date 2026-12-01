---
name: project-granular-max-arbhar
description: "19 nov 2026: idea di un granulatore avanzato in Max ispirato a Instruō Arbhar; differenze con l'Eurorack e legame con l'ICST (grani posizionati dai descrittori); NON deciso"
metadata:
  type: project
---

19 nov 2026, domanda di Lorenzo: costruire in Max/MSP un "Arbhar avanzato" e capire le differenze con il modulo Eurorack.

**Risposta data:** Arbhar = hardware dedicato, stereo, buffer e voci limitati, controllo tattile e CV, stato nei cavi (poco richiamabile). In Max: buffer e voci senza limiti pratici, preset/automazione/registro, analisi per grano (FluCoMa, MuBu/CataRT), uscita multicanale con posizione per grano (mc., ICST AmbiEncoder, spat5). Costi: latenza del vettore, CPU, perdita del gesto (recuperabile con interfaccia DC-coupled tipo Expert Sleepers ES-8/ES-9 o controller MIDI). Motore consigliato: gen~ (scheduling al campione, N voci fisse) + mc. per lo spazio; partire da GrainFlow (Poovey, pacchetto Max mc-based) invece che da zero. Non usare nome/marchio Instruō se distribuito.

**Legame con la ricerca:** se ogni grano riceve la posizione dai descrittori (colore, attacco) diventa uno strumento della regola 1 ICST ([[project-icst-research-proposal]]); precedente Schumacher & Giménez-Comas. Altrimenti va nel parcheggio ([[feedback-focus-gentle]]). Vicino a [[project-benny-vco-m4l]] (gen~ in .amxd da Python) e [[project-flucoma-projects]].

**How to apply:** NON deciso; riproporlo solo se Lorenzo lo riprende o se serve uno strumento dal vivo per l'ICST.

**19 nov, scopo chiarito:** serve per suonare dal vivo in una sonorizzazione di un film muto (non è ICST). Lorenzo ha scaricato GrainFlow 2.1.2 (`~/Documents/viaggio Venezia dei babies/grainflow.maxpack`, MIT, binari universali arm64, Max ≥ 8.5; NON ancora installato nei Packages di Max 9). Analisi: `grainflow.live~` (buffer interno, rec/freeze/overdub, overdubFilters a bande) copre capture/follow/freeze/spray (delayRandom)/pitch (transpose, rateQuantizeSemi)/reverse (direction)/finestre morfabili (envelope 2D); clock dei grani = phasor (dimensione e frequenza insieme; rateSizePhasor~ le separa); trigger rimosso in 2.0 (workaround mc.voiceallocator~) → strike/onset da aggiungere con FluCoMa (fluid.onsetslice~); niente preset/scene → pattrstorage + controller. Readymades utili: looper, scrubber, shuffle, sustain, cloudhopper, grainDelay, harmonize. Domande aperte a Lorenzo: sorgenti, uscita stereo/multicanale, controller, forma (improvvisata o a cue), data e durata del film.
