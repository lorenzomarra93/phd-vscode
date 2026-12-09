---
title: "DBAP – Distance-Based Amplitude Panning"
authors: "Lossius, T.; Baltazar, P.; de la Hogue, T."
year: 2009
venue: "Proceedings of the International Computer Music Conference (ICMC 2009), Montréal"
citekey: lossius_dbap
strand: [standard, compositivo]
tags: [spatialization-tools, renderer-agnostic, diffusion]
status: letto
pdf: "versione rivista dagli autori (14 apr 2011, corregge le eq. 3–6 e 9–10) ospitata da Jamoma: https://www.jamoma.org/publications/attachments/icmc2009-dbap-rev1.pdf (4 pp.). La copia degli atti ICMC su quod.lib.umich.edu chiede una verifica anti-bot e non è stata letta. Pagine citate come pagine del PDF (1–4). Letto per intero il 9 dic 2026."
related: ["[[MOC_standard_tecnici]]", "[[MOC_filone_compositivo]]", "[[yang2023]]"]
---

# Lossius et al. 2009, panning senza punto d'ascolto

*Nota dell'agente (9 dic 2026, giro del pomeriggio). Voce `citata` di `tesi.bib`, capitolo 4. Letta per il §4.4–4.5 (neutralità della regola rispetto alla resa, calibrazione) e il §2.6.*

## In una frase
DBAP estende il panning a intensità costante da due altoparlanti a un insieme qualsiasi: ogni altoparlante suona con un'ampiezza che cala con la sua distanza dalla sorgente virtuale, senza ipotesi sulla forma dell'impianto né sulla posizione di chi ascolta.

## Tesi / risultato centrale
VBAP e ambisonics chiedono un ascoltatore al centro di un cerchio o di una sfera di altoparlanti; per concerti, teatro e installazioni questo spesso non va (p. 1). DBAP parte dalle posizioni reali degli altoparlanti (p. 1). Due ipotesi: intensità totale costante, Σ v_i² = 1 (eq. 2, p. 2), e tutti gli altoparlanti sempre attivi, con v_i = k / d_i^a (eq. 3, p. 2). L'esponente a viene dal decadimento R in dB per raddoppio di distanza, a = R / (20 log10 2) (eq. 4, p. 2): R = 6 dB è la legge del campo libero, in sale chiuse R vale di solito 3–5 dB (p. 2). k normalizza (eq. 5, p. 2).

Tre aggiunte. Lo "spatial blur" r_s aggiunge una distanza fissa e impedisce che la sorgente stia tutta in un solo altoparlante (eq. 8, p. 2). Le sorgenti fuori dall'impianto vengono proiettate sul bordo dell'inviluppo convesso, e la distanza dal bordo resta disponibile per attenuazione, filtro d'aria, Doppler o riverbero (sez. 2.3, p. 2). I pesi per altoparlante w_i limitano una sorgente a un sottoinsieme (eq. 9–10, pp. 2–3). Implementazione in Max/MSP e come modulo Jamoma, intercambiabile con VBAP, ambisonics e ViMiC secondo SpatDIF (sez. 3.1, p. 3). Nessuna prova d'ascolto.

## Cosa citare (e dove nella mia tesi)
- "Distance-based amplitude panning (DBAP) offers an alternative panning-based spatialization method where no assumptions are made concerning the layout of the speaker array nor the position of the listener." (abstract, p. 1). → §2.6, §4.4: una tecnica di resa che non presuppone un impianto standard.
- "Distance-based amplitude panning (DBAP) is a matrix-based spatialization technique that takes the actual positions of the speakers in space as the point of departure, while making no assumptions as to where the listeners are situated." (p. 1). → §4.4.
- "A rolloff of R = 6 dB equals the inverse distance law for sound propagating in a free field. For closed or semi-closed environments R will generally be lower, in the range 3-5 dB, and depend on reflections and reverberation" (p. 2). → §4.5: il parametro di resa si regola sulla sala, non sulla partitura.
- Sullo spatial blur: "Practical experience indicates that there is a limit to the amount of blur that can be applied, or the precedence effect [5] will come into play, causing the perceived direction of the source to gravitate towards the speaker(s) closest to the listener." (p. 2). → §4.5, §4.8: la posizione percepita dipende da dove sta chi ascolta; base solo empirica.
- "This permits a spatial orchestration to be prepared or composed prior to performance, and then adjusted to the specific room used for performance." (p. 3, sui pesi con un acusmonium). → §4.4–4.5: la stessa divisione fra scrittura e calibrazione che la tesi fa fra regola e resa.
- "The Jamoma module implementation makes DBAP available with an interface similar to other Jamoma modules for rendering spatial sound, enabling various techniques to be interchanged and compared." (p. 4). → §4.4: la tecnica di resa come modulo intercambiabile sotto una stessa descrizione della scena.

## Metodo riusabile
DBAP è un renderer semplice da scrivere (eq. 1–5 e 8, p. 2) e funziona con qualsiasi impianto. Si può usare come seconda resa, accanto a VBAP o a quella di Atmos, per mostrare che le posizioni date dalle regole restano le stesse e cambia solo la resa. Il decadimento R e lo spatial blur sono parametri di calibrazione della sala, distinti dalle costanti di L1.

## Come si collega al mio lavoro
La tesi dice che le regole decidono posizioni nello spazio e che la tecnica di resa è un passo dopo. DBAP è l'esempio più chiaro di resa che prende solo le coordinate della sorgente e degli altoparlanti: le regole possono restare uguali e il renderer cambiare. La sezione sui pesi (p. 3) lega la tecnica alla tradizione della diffusione su acusmonio ([[MOC_filone_compositivo]]). Con [[yang2023]]: Lossius parte da una posizione data, Yang e von Coler ricavano la distribuzione dalle proprietà del segnale.

## Gap / limiti (spazio che lascio io)
Nessuna valutazione percettiva: tutto si basa su "practical experience" (p. 2). Modello discusso in 2D, il 3D è solo annunciato (p. 1, p. 4). Inviluppo convesso e pesi non ancora combinati (p. 4). Nessun legame fra materiale musicale e posizione: la posizione arriva da fuori. La versione letta è la revisione del 2011, con le equazioni corrette; le equazioni degli atti originali possono essere diverse.

## Bibliografia utile da inseguire
Pulkki 1997 (VBAP) e 1999 (diffusione uniforme delle sorgenti); Peters 2008 (SpatDIF); Peters et al. 2008 (ViMiC); Lossius 2008 (suono spaziale in installazione, ICMC); Sundstrom 2021, arXiv 2109.08704 (correzioni a DBAP per sorgenti fuori dall'impianto).

## Per la tesi
- §4.4: DBAP come prova che la regola può essere neutrale rispetto alla resa: prende solo coordinate e posizioni reali degli altoparlanti (pp. 1–2).
- §4.5: decadimento R (3–5 dB in sala, p. 2) e spatial blur (p. 2) sono parametri di calibrazione della sala; i pesi permettono di scrivere prima e adattare alla sala dopo (p. 3).
- §2.6: fra le tecniche di resa, DBAP è quella senza punto d'ascolto privilegiato, usata per concerti e installazioni (p. 1).
- §4.8: la direzione percepita può cambiare con la posizione di chi ascolta (effetto di precedenza, p. 2); DBAP non lo misura.
