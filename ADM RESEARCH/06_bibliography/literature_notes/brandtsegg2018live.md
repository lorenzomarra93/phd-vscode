---
title: "Live Convolution with Time-Varying Filters"
authors: "Brandtsegg, Ø.; Saue, S.; Lazzarini, V."
year: 2018
venue: "Applied Sciences 8(1): 103 (2018), MDPI, doi:10.3390/app8010103"
citekey: brandtsegg2018live
strand: [compositivo, standard]
tags: [spatialization-tools]
status: letto
pdf: "https://www.mdpi.com/2076-3417/8/1/103/pdf?version=1516010616 (rivista ad accesso aperto, PDF dell'editore, 29 pagine). Letto per intero l'11 dic 2026; le sezioni matematiche (2–5) lette per il senso, senza rifare i conti. Le pagine sotto sono quelle stampate (\"n of 29\")."
related: ["[[barrett2002_annotazioni]]", "[[saladin2017]]", "[[tuite2025antiphonal]]", "[[MOC_filone_compositivo]]"]
---

# Brandtsegg, Saue e Lazzarini 2018, la convoluzione dal vivo

*Nota dell'agente (11 dic 2026, giro della sera, coda di riserva).* Tag: `spatialization-tools`, perché il testo presenta due strumenti software (opcode Csound e plugin VST). Non è un testo sullo spazio: la sala compare solo di lato. Lo strand `standard` è una scelta di comodo per la parte di elaborazione del segnale.

## In una frase
Due metodi per cambiare la risposta all'impulso di una convoluzione mentre il suono scorre, senza artefatti, usati per far suonare un musicista "attraverso" il suono di un altro.

## Tesi / risultato centrale
Di solito la risposta all'impulso (IR) è fissa: per cambiarla si ferma il processo, e "the time-invariant nature of the impulse response (IR) has inhibited a parametric modulation of the process" (p. 1). Il primo metodo sostituisce i coefficienti del filtro uno per uno, nel momento giusto: il risultato è uguale alla somma di due convoluzioni separate, ma costa come una sola (pp. 4–7). Il secondo metodo ("time-varying convolution") aggiorna il filtro di continuo con un secondo segnale dal vivo; è una sintesi incrociata che "tends to emphasise their common components and suppress the ones that are absent in one of them" (p. 10). Gli strumenti sono due opcode Csound (`liveconv`, `tvconv`) e due plugin VST fatti con Cabbage (pp. 16–20). La parte artistica viene dal progetto norvegese "Cross-adaptive processing as musical intervention" e non ha verifiche quantitative: "there is not a quantifiable verification of test results" (p. 20).

## Cosa citare (e dove nella mia tesi)
- L'IR come ambiente dell'altro: la registrazione presa durante la stessa esecuzione diventa "the acoustic environment in which the other musician can perform" (p. 3). → §6.2: lo "spazio" in cui si suona non è un luogo misurato ma un suono vivo. Lettura dell'agente: è un caso limite della freccia spazio → suono, in cui il luogo è sostituito da un altro strumento.
- La convoluzione conserva tutto il suono che fa da filtro: "Convolution has the added feature that preserves the full spectrotemporal structure of the modulation sound." (p. 2). → §6.2, per spiegare perché la convoluzione imprime un luogo (o un suono) nello spettro e nel tempo, e non solo nell'equalizzazione.
- La IR di una sala come caso particolare: se il segnale congelato è "a genuine impulse response, say of a given space, this will work as an ordinary linear time-invariant (LTI) convolution operation" (p. 11). Lo stesso schema permette di passare da un filtro fisso all'altro senza salti (p. 11). → §6.2 e proposta Klavierautomat (condizione C): una tecnica per cambiare la sala nel corso di un brano o di un cue. Lettura dell'agente, il testo non lo prova su risposte all'impulso di sale.
- La lunghezza dell'IR fa la forma: "varying the duration of the IR is also an effective way of creating distinctly different sections in an improvisation, and thus can be used to shape formal aspect of the music" (p. 23). → §6.2 e cap. 5: un parametro del "luogo" che diventa forma, la stessa direzione dell'ipotesi del cap. 6.
- Due ruoli: "The performer recording the IR will have significant control over the spectral and temporal texture generated, while the musician playing through the filter will have control over the timing and energy flow." (p. 22). → §6.2: chi fa lo spazio decide timbro e tessitura, chi ci suona dentro decide tempo ed energia. Lettura dell'agente: è una divisione utile anche per luogo e brano.
- La sala vera come problema: con l'impianto in concerto "the room (and the sound system) where the performance happens is convolved with itself, effectively multiplying the feedback potential of the system" (p. 24). Qui bisogna evitare proprio ciò che di solito un musicista cerca, cioè "play things that resonate well in the performance space" (p. 24). → §6.1 e §6.5: un caso in cui la sala entra nel suono come rischio (innesco), non come materiale. Da leggere accanto a Lucier e Neuhaus in [[saladin2017]].

## Metodo riusabile
- Gli opcode `liveconv` e `tvconv` sono in Csound; i plugin sono aperti (rif. [48] del testo). Possono servire per la condizione C della proposta Klavierautomat o per prove di convoluzione con sale diverse in tempo reale.
- Lunghezza tipica del filtro nei loro esperimenti: "typically 65,536 samples in our experiments, 1.4 s at a sampling rate of 44.1 kHz" (p. 24). Il congelamento del filtro avviene solo ai confini del blocco, per evitare clic (p. 24).
- Contro il ritorno: piccolo spostamento di frequenza in uscita (modulazione a banda laterale unica), che si sente come una leggera stonatura (p. 22).

## Come si collega al mio lavoro
Nella mappa del cap. 6 Brandtsegg è l'unico strumento per la convoluzione come gesto compositivo, accanto al testo d'autore di Barrett 2002 (sottolineature di Lorenzo a p. 314, [[barrett2002_annotazioni]]). La lettura ridimensiona il ruolo: il testo parla di convoluzione fra due musicisti, non di luoghi. Serve al §6.2 come tecnica (cambiare la sala senza artefatti) e come contrasto: qui lo "spazio" è un suono che cambia, mentre in [[tuite2025antiphonal]] è un edificio vero.

## Gap / limiti (spazio che lascio io)
- Niente spazio fisico: nessuna IR di sala usata negli esperimenti, nessuna spazializzazione, nessuna immagine.
- Nessuna valutazione d'ascolto: solo riflessioni sulle sessioni (San Diego, Los Angeles, Oslo, Trondheim, pp. 23–25).
- Restano aperti i picchi estremi quando i due spettri si sovrappongono e la grande dinamica dell'uscita (p. 26).
- Per la tesi resta da fare: usare la sostituzione senza artefatti con IR di sale misurate e chiedersi se il cambio di sala, scritto nel tempo, diventa forma.

## Bibliografia utile da inseguire
- L'articolo di conferenza precedente, scritto da due degli autori, sulla sostituzione dell'IR (rif. [8] del testo; autori e titolo da controllare nella lista).
- Jot, "Larchel" (così nel testo) e Warusfel, commutazione dei filtri ad alta frequenza nel rendering binaurale (rif. [17]).
- Gli usi compositivi della convoluzione come trasformazione del timbro (rif. [3–5, 26, 27]) e quelli performativi (rif. [28–30]); da controllare sul testo quali autori sono.
