---
title: "Binaspect: A Python Library for Binaural Audio Analysis, Visualization & Feature Generation"
authors: "Barry, D.; Shariat Panah, D.; Ragano, A.; Skoglund, J.; Hines, A."
year: 2026
venue: "AES 160th Convention (Copenhagen), Express Paper 10279"
citekey: barry2026
strand: [analitico, percettivo, standard]
tags: [python-tool, binaural, renderer-agnostic, spatialization-tools, spectral-descriptors]
status: letto
pdf: "AES 2026 papers/Binaspect__A_Python_Library_for_Binaural_Audio_Analysis,_Visualization_&_Feature_Generation.pdf"
related: ["[[MOC_percettivo]]", "[[MOC_filone_analitico]]", "[[MOC_standard_tecnici]]"]
---

# Binaspect

Repo: https://github.com/QxLabIreland/Binaspect — Demo audio: https://tinyurl.com/binaspectdemo

## In una frase
Libreria Python open-source che genera "azimuth maps" (istogrammi ITD e ILR tempo-azimuth) per visualizzare e quantificare come i cue binaurali si degradano lungo codec, renderer e downmix.

## Tesi / risultato centrale
Sorgenti stabili appaiono come cluster netti in azimuth; le degradazioni (codec, FOA vs HOA, VBAP downmix) si manifestano come distribuzioni allargate/spostate. Funziona alla cieca, senza modello di testa.

## Cosa citare (e dove nella mia tesi)
- Esempio downmix **7.1→5.1**: la sorgente a 90° senza canale dedicato viene posizionata virtualmente (VBAP) e **scivola verso il centro** in ITD e ILR → **prova empirica** del mio caveat renderer-agnostic vs salienza layout-dependent.
- ITD affidabile solo < ~1500 Hz (aliasing di fase sopra) → adiacente a cono di confusione/phantom imaging ([[research_psychoacoustic_caveat]]).

## Metodo riusabile
Strumento diretto: dato un mio render ADM, generare azimuth maps per **mostrare** quanto la spazializzazione sopravvive a renderer/codec/layout diversi. Le feature (bILR/ITD spectrogram & histogram) sono esportabili per ML. Tool gemello **Binamix** genera dataset binaurali da layout arbitrari.

## Come si collega al mio lavoro
Ponte tra analitico, percettivo e standard: trasforma il caveat percettivo da affermazione a esperimento. → [[MOC_percettivo]], [[MOC_standard_tecnici]].

## Gap / limiti (spazio che lascio io)
Opera su segnale binaurale a 2 canali (non sui metadati ADM); con molte sorgenti/riverbero gli istogrammi perdono precisione. Non collega nulla alla composizione.

## Bibliografia utile da inseguire
Pulkki (VBAP, 1997); Armstrong et al. (SADIE II HRTF, 2018); Rudzki et al. (Eclipsa binaural renderer, 2025); Narbutt et al. (AMBIQUAL); BINAQUAL (arXiv 2025); IAMF / Google Eclipsa.
