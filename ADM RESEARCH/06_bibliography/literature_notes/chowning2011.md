---
title: "Turenas: the realization of a dream"
authors: "Chowning, John"
year: 2011
venue: "Journées d'Informatique Musicale (JIM), Saint-Étienne; HAL hal-03104721"
citekey: chowning2011
strand: [compositivo, percettivo]
tags: [rules-as-composition, narrative-space, spatialization-tools]
status: letto
pdf: "PDF non ancora in cartella (allegato in chat il 2026-09-27): 05_johnturenas2b.pdf"
related: ["[[MOC_filone_compositivo]]", "[[peters2012]]", "[[normandeau2009]]"]
---

# Chowning, Turenas (1972), racconto dell'autore

## In una frase
Chowning ricostruisce gli otto anni (1964–1972) in cui due ricerche, il movimento illusorio del suono su 4 canali e la sintesi FM, confluiscono in *Turenas*.

## Tesi / risultato centrale
- **Spazio (dal 1964).** Sistema su quadrato di 4 altoparlanti: da una traiettoria disegnata o calcolata il programma ricava sei funzioni di controllo (gain dei 4 canali per l'azimut, ampiezza diretta 1/d, ampiezza riverbero 1/√d, Doppler dalla velocità radiale). Riverbero Schroeder. Brevetto USA 3665105 (1972); JAES 1971.
- **Distanza vs dinamica:** se la distanza cresce cala il diretto ma il riverbero resta circa costante; se cala la dinamica calano entrambi. Oltre il raggio d'eco il diretto è mascherato; proposta di **riverbero localizzato** con la distanza (globale da vicino, localizzato con la sorgente da lontano), mai realizzata in software.
- **Osservazioni percettive:** l'azimut dipende molto dalla posizione d'ascolto, la distanza molto meno (cue più robusto); non si seguono più traiettorie simultanee; cambi di direzione bruschi suonano male, le curve bene.
- **FM (1967), scoperta "dell'orecchio"** cercando sorgenti dinamiche per gli esperimenti spaziali. Regola chiave: legare con **una sola funzione** ampiezza e indice di modulazione (sforzo ↔ larghezza di banda) produce timbri credibili (ottoni di Risset).
- ***Sabelithe* (1971):** canone spaziale (percorso ripetuto tre volte) = *Caccia* del Trecento; metamorfosi timbrica FM (rapporto 1:1.414 → 1:1).
- ***Turenas* (1972):** traiettoria di **Lissajous** (x = sin2πt + sin6πt, y = cos3πt + cos7πt), che rallenta da sola prima dei cambi di direzione; Doppler e ampiezza derivati dalla stessa curva ("un pattinatore sul ghiaccio").

## Cosa citare (e dove nella mia tesi)
- *"composing music in spaces that were compositional constructions"* e il sogno di *"compose sound in space that was free of physical constraints and realities, yet would evoke images that were believable"* → capitolo storico, spazio come parametro compositivo.
- Sabelithe come canone spaziale → contrappunto spaziale, forma realizzata nello spazio (paper Organised Sound).
- Azimut fragile / distanza robusta fuori dal centro → caveat psicoacustico e layout-aware.
- "Una funzione, due parametri" (FM) → modello della regola che accoppia più dimensioni.

## Metodo riusabile
Una traiettoria generata da una funzione, da cui si derivano automaticamente tutti i parametri di rendering (azimut, distanza, riverbero, Doppler): è la catena regola → modello di scena → rendering. Il criterio "distanza = diretto giù, riverbero costante" è una regola pronta per lo strato esteso.

## Come si collega al mio lavoro
Primo caso storico in cui sintesi, spazio e forma nascono nello stesso ambiente di calcolo, con regole esplicite. Ma i tre assi sono **paralleli, non derivati**: la curva è una funzione del tempo, il timbro FM è composto a parte; il legame spazio-suono passa dalla fisica simulata (Doppler, distanza). La mia pipeline li deriva dalla musica/dal suono stesso. Prima della standardizzazione a oggetti: tutto è stampato su 4 canali, da cui [[peters2012]] deve ricostruire la traiettoria (argomento *Gesang*).

## Gap / limiti (spazio che lascio io)
Racconto autobiografico, nessuna verifica percettiva formale; spazio non dipendente dal materiale musicale; sistema legato al quadrato di 4 altoparlanti.

## Bibliografia utile da inseguire
Chowning 1971 JAES *The Simulation of Moving Sound Sources*; Chowning 1973 JAES (FM); Pottier 2007 *Analyse de Turenas* e versione interattiva (Musimédiane 6); Jure 2004; Wendt 1961 (raggio d'eco); Schroeder 1962.
