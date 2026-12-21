---
title: "Virtual Sound Source Positioning Using Vector Base Amplitude Panning"
authors: "Pulkki, V."
year: 1997
venue: "Journal of the Audio Engineering Society 45(6): 456–466"
citekey: pulkki_vbap
strand: [standard, percettivo]
tags: [spatialization-tools, phantom-imaging]
status: da-leggere
pdf: "nessuna copia aperta raggiunta. AES E-Library (aes.org, elibrary id 7853): 403. Ristampa con permesso AES nella tesi di dottorato di Pulkki 2001 (aaltodoc.aalto.fi; CORE 80701351): CORE con Cloudflare, aaltodoc con errore 500. Blocchi non aggirati."
related: ["[[lossius2009]]", "[[zotter2019ambisonics]]", "[[barry2026]]", "[[schacher2018]]", "[[wolstanholme2023]]"]
---

# Pulkki 1997: VBAP

*Nota del giro del pomeriggio, 12 dic 2026. Solo metadati: non ho letto né il testo né l'abstract. La pagina AES ha risposto 403. La ristampa nella tesi di Pulkki (2001, Helsinki University of Technology), che secondo il repository di Aalto contiene questo articolo con il permesso dell'AES, non era raggiungibile (CORE con Cloudflare, aaltodoc con errore 500). Rivista, volume, numero e pagine (JAES 45(6), 456–466, giugno 1997) coincidono fra `tesi.bib` e la scheda AES nei risultati di ricerca.*

*Nota dell'agente (21 dic 2026, pomeriggio, modulo B): nuovo tentativo sulla copia CORE della tesi di Pulkki 2001 (https://core.ac.uk/download/pdf/80701351.pdf): 403, pagina anti-robot, non aggirata. Testo ancora non letto; la nota resta `da-leggere`.*

## In una frase
L'articolo che introduce il vector base amplitude panning (VBAP): una sorgente virtuale viene resa con guadagni d'ampiezza su coppie (in 2D) o terne (in 3D) di altoparlanti. Questa è conoscenza comune del campo, non una lettura del testo.

## Tesi / risultato centrale
Non letto. Nessuna citazione testuale possibile.

## Cosa citare (e dove nella mia tesi)
- Solo come riferimento d'origine del VBAP, senza pagine né frasi.
- Per affermazioni precise sul VBAP (direzione delle immagini fantasma, limiti fuori dal centro) meglio fonti già lette: [[zotter2019ambisonics]] (cap. 2, vettore energia) e [[lossius2009]].

## Dove entra nella tesi
- **Cap. 4.** Il testo del capitolo non cita Pulkki. La citazione sta nel paper I3DA (Marra 2026, `main.tex`, r. 248–253): "vector-base amplitude panning~\cite{pulkki_vbap}, distance-based amplitude panning (DBAP), Wave Field Synthesis and Ambisonic encoding provide loudspeaker-agnostic positioning machinery on top of which higher-level spatial logic can be authored". Nel cap. 4 entrerebbe nel §4.1 (le vie del controllo dello spazio) o nel §4.8 (limiti dell'impianto), accanto a Lossius 2009, Baalman 2010 e Zotter e Frank 2019. Oggi i "Riferimenti del capitolo" non elencano Pulkki 1997.
- **§2.6** (strumenti e resa) e **§5** (le sale ICST, dove si usa VBAP con Spat~, vedi [[wolstanholme2023]]).

## Verifica della citazione nel cap. 4 (paper I3DA)
**Da precisare.** Il testo non è letto, quindi la frase non è controllata sulla fonte. Due punti da guardare:
1. "Loudspeaker-agnostic": il contenuto (la direzione) non dipende dall'impianto, ma i guadagni del VBAP si calcolano dalle direzioni degli altoparlanti di quell'impianto. Secondo [[lossius2009]] (p. 1 di quel testo) VBAP e Ambisonics chiedono un ascoltatore al centro di un cerchio o di una sfera di altoparlanti. Meglio scrivere "indipendente dalla disposizione nel contenuto, non nella resa".
2. [[barry2026]] mostra che, in un downmix 7.1 → 5.1 con VBAP, una sorgente a 90° scivola verso il centro: un appoggio al limite del §4.8, ma da quel testo, non da Pulkki.

## Metodo riusabile
— (da rivedere dopo la lettura: le formule dei guadagni servirebbero per calcolare la direzione prevista delle posizioni del motore sul 7.1.4, come suggerisce [[zotter2019ambisonics]]).

## Come si collega al mio lavoro
VBAP è uno dei "substrati" di resa sotto il motore a regole: le regole scrivono posizioni, il renderer le traduce in guadagni. È anche l'algoritmo più comune nelle sale con cupola dove lavora il cap. 5.

## Gap / limiti (spazio che lascio io)
VBAP risolve dove mettere una sorgente, non perché metterla lì. Il motore del cap. 4 lavora sopra, sul perché.

## Bibliografia utile da inseguire
- Pulkki 2001, tesi di dottorato *Spatial sound generation and perception by amplitude panning techniques* (Aalto; contiene la ristampa di questo articolo). Da scaricare da un browser.
- Pulkki 2002, *Compensating displacement of amplitude-panned virtual sources* (PDF aperto su legacy.spa.aalto.fi, non letto).
- Zotter e Frank 2019, cap. 3, *Amplitude panning using vector bases* (Springer, aperto).
