---
title: "Informing sound art design in public space through soundscape simulation"
authors: "Fraisse, V.; Schütz, N.; Wanderley, M. M.; Guastavino, C.; Misdariis, N."
year: 2022
venue: "Inter-Noise 2022 (Glasgow)"
citekey: fraisse2022
strand: [percettivo, compositivo]
tags: [perceptual-eval, spatialization-tools]
status: letto
pdf: "PDF non ancora in cartella (allegato in chat il 2026-09-27): FRAISSE_Internoise_2022.pdf"
related: ["[[MOC_percettivo]]", "[[garcia2026]]", "[[skov2026]]"]
---

# Fraisse et al. 2022, simulatore di soundscape per *Niches Acoustiques*

## In una frase
Costruiscono e validano in laboratorio un simulatore HOA che somma a un fondo registrato sul posto dei suoni aggiunti auralizzati, per prototipare un'installazione sonora permanente (Nadine Schütz, *Niches Acoustiques*, parvis del Tribunal de Paris) prima di installarla.

## Tesi / risultato centrale
Si può valutare un intervento sonoro urbano in modo **prospettivo** (prima di costruirlo) invece che retrospettivo. Architettura: (1) fondo = 38 estratti Eigenmike32 (HOA 4° ordine) concatenati a caso con crossfade di 3 s; (2) suoni aggiunti mono → geometria Blender → EVERTims (riflessioni precoci da sorgenti immagine) + FDN (coda) → HOA 4° ordine; decodifica spat~ su cupola da 24 altoparlanti (IRCAM Studio 4), livelli calibrati sui LAeq misurati.
Mancando i dati fisici (RT, assorbimenti), la stanza è tarata **a orecchio** da 4 esperti; un test con N=12 sceglie la taratura. Risultati: E2 peggiore (p<.001), E1/E3/E4 indistinguibili; scelta E4 (media 56/100). Le tarature si distinguono solo sui suoni **impulsivi**, non sui **continui** (interazione F=3.7; continui F<.01, p=.99). Test-retest r=0.57.

## Cosa citare (e dove nella mia tesi)
- Valutazione *prospective* degli interventi sonori → giustifica prototipazione in studio prima del sito (opera Salento, installazioni).
- Gli esperti non trovano una taratura valida per tutte le sorgenti: la resa dello spazio **dipende dalla morfologia del suono** → asse timbro→spazio (Greenwich).
- Solo i transitori rivelano la stanza; i continui no → dato empirico utile contro/accanto alla "trappola dei transitori" di Kim-Boyle.

## Metodo riusabile
- Architettura bed HOA + oggetti mono auralizzati = esattamente quello che serve per Salento (ambisonico + spot mono).
- Domanda singola ben posta per l'ascolto: *"la sorgente sembra provenire dallo stesso spazio del riferimento?"*, scala continua, confronto con riferimento registrato, ripetizione per test-retest.
- Taratura esperta come surrogato di parametri fisici mancanti, poi panel che sceglie.

## Come si collega al mio lavoro
Livelli 2-3 della mia validazione ([[MOC_percettivo]]): qui il panel è di insider IRCAM e comprende uno degli esperti, e lo chiamano comunque "validation" ed "ecologically valid". Esempio di cosa un revisore può contestare, e della regola che mi sono dato (misura = validazione, ascolto = informa le decisioni). Nadine Schütz è a Zurigo (ETH LUS, (((Echora)))): contatto possibile durante il visiting ZHdK.

## Gap / limiti (spazio che lascio io)
- "Validità ecologica" sovradichiarata: nessun confronto con l'ascolto in situ, solo plausibilità della stanza rispetto a un riferimento; N=12 interni.
- Scelta di E4 fatta sulla media, non su una differenza significativa.
- Un solo punto d'ascolto statico (pos. 11) per una piazza che si attraversa.
- Il paper non dice ancora nulla sulla composizione: il legame parametri compositivi → valutazione è rimandato ai test successivi.
- Refusi: tra gli "impulsivi" il testo elenca lo scooter invece del fischietto; il fondo è descritto in §3.2, non §3.1.

## Bibliografia utile da inseguire
Guastavino et al. 2021 (*Designing sound installations in public spaces*, research-creation); Oberman et al. 2020 (virtual soundwalk per sound art); Guastavino et al. 2005 (ecological validity of soundscape reproduction); Tarlao 2022 (tesi, simulatore per urbanisti); Poirier-Quinot et al. 2017 (EVERTims); Fraisse et al. 2022 CFA (campagna di misura).
