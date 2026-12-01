---
title: "Holophonic Sound in IRCAM's Concert Hall: Technological and Aesthetic Practices"
authors: "Carpentier, Thibaut; Barrett, Natasha; Gottfried, Rama; Noisternig, Markus"
year: 2016
source: "Computer Music Journal 40(4): 14–34, doi:10.1162/COMJ_a_00383 (HAL hal-01461711)"
status: letto
tags: [HDLA, WFS, HOA, Spat, Gottfried, Barrett, spatial-timbre, portabilita, ICST]
---

# Carpentier, Barrett, Gottfried, Noisternig 2016

*Letto il 3 ottobre 2026. Coautore Rama Gottfried, interlocutore a ICST.*

## Contenuto
- **Espro (IRCAM)**: sala ad acustica variabile (prismi girevoli, riverbero 0,6–3+ s). Tre approcci di riproduzione: percettivo (stereo, VBAP; sweet spot), binaurale (solo cuffia), olofonico (WFS e HOA; area ampia). L'Espro sceglie l'olofonico.
- **Impianto**: 280 altoparlanti in quattro file orizzontali a 2,2 m (WFS, HOA 2D; aliasing ~1 kHz davanti e dietro) + 75 per HOA 3D (emisfero virtuale proiettato su sala cuboide, fino al nono ordine) + 8 sub. Cinque computer (4 WFS + 1 HOA), MADI, matrice 512×512, latenza 1,5 ms, controllo OSC. Software Spat (HOA qualunque ordine, decoder energy-preserving, dual-band max-rE, NFC-HOA, WFS con sorgenti focalizzate e direttive).
- **Barrett, *Hidden Values***: spazio "tangibile"; acusmatico per evitare l'effetto ventriloquo; spazio sincronizzato con timbro e dinamica; tre tecniche di immagine (decorrelazione, multi-microfono, granuli); test in cieco informali: 7° ordine 3D ≈ 9°, 4° sfocato; studio piccolo vs sala grande (24 m vs 5 m): riscalare per sala testato e abbandonato per complessità; sei livelli e sei decoder (Tab. 1).
- **Gottfried, *Fluoresce*** (violoncello + WFS/HOA): uso "improprio" di WFS (ritardi fino a 10 s, *focus delay*), HOA a ordine basso per bande, gruppi di sorgenti e boids; **timbre space ⇄ spatial timbre**: affinità fra trame timbriche e comportamenti spaziali, descritte con lo spazio delle trame di Huron. Critica alle DAW (spazio come curve separate di parametri, staccate dal suono); notazione SVG → OSC.
- **Conclusioni**: da suoni-punti a suoni-immagini; servono strumenti di scrittura di alto livello e percettivi; portabilità fra sale HDLA senza procedura; ADM (BS.2076) citato come formato aperto.

## Per la tesi e per Zurigo
1. Pensiero di Gottfried in sintesi: base per il primo incontro a ICST.
2. Spatial timbre = precedente diretto della TSF e delle regole morfologia → spazio; differenza: affinità a orecchio vs regole esplicite salvate come metadati.
3. *Fluoresce* = modello dell'étude di Zurigo.
4. Portabilità fra sale = domanda aperta del paper = domanda di ricerca layout-aware; loro stessi indicano l'ADM.
5. Barrett: test in cieco con colleghi ≈ livello 2 della validazione; il riscalare per sala, abbandonato a mano, è ciò che le regole layout-aware automatizzano.
6. Critica alle DAW come gancio per le regole come forma di scrittura.

## Riletto il 26 ottobre 2026 (parte di Barrett, per la masterclass del 30 ottobre)
- Spazio, timbro e dinamica sincronizzati a mano, "spatial and spectral development embodied within each sound": è ciò che le regole formalizzano.
- **Riscalare per sala:** stem + dati di controllo separati, scalati per sala, provato e abbandonato (100 immagini × 5–10 punti, troppo complesso); poi le differenze accettate come "feature", con l'espressione che si conserva. Ipotesi contraria alla portabilità calcolata. Inserito nel paper §2.5.
- **NFC-HOA:** la distanza assoluta non è usabile musicalmente (3 m ≈ 6 m), conta il contrasto. Conferma le regole relazionali.
- **Esecutori tolti per l'effetto ventriloquo** (Radeau & Bertelson 1974): da recuperare come fonte per lo scostamento suono–immagine di Greenwich.
- **Ibrido Eigenmike:** sorgenti estratte con beamforming, ricodificate al settimo ordine insieme agli spot; nella Tab. 1 sei livelli e sei decoder. È un modello per Salento (bed + oggetti).
- Riferimenti non in Zotero: Barrett 2010 (Kernel Expansion, Ambisonics Symposium), 2015 (NIME), 2016 (CMJ 40/4: 1–12).
