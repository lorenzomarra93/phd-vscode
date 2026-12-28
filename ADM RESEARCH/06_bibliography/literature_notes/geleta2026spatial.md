---
title: "Spatial DJ: Spatial Audio Control for Arbitrary Loudspeaker Layouts"
authors: "Geleta, Anastasia; Geleta, Margarita"
year: 2026
venue: "Preprint arXiv:2611.00657v1 [cs.SD], 31 ottobre 2026 (AVINCE, San Francisco; UC Berkeley). DOI 10.48550/arxiv.2611.00657. Non ancora pubblicato in rivista o atti"
citekey: geleta2026spatial
doi: "10.48550/arxiv.2611.00657"
strand: [compositivo, percettivo]
tags: [object-based, renderer-agnostic, spatialization-tools, perceptual-eval, mixing-practice]
status: letto
pdf: "arXiv, accesso aperto: https://arxiv.org/pdf/2611.00657 (scaricato il 28 dic 2026, 22 pp.). Letto per intero, compresa l'appendice A con il questionario (pp. 21-22); bibliografia scorsa. Il PDF non ha numeri di pagina stampati: le pagine citate sono quelle del PDF."
related: ["[[peters2011current]]", "[[lossius2009]]", "[[pulkki1997vbap]]", "[[bargum2022spatial]]", "[[mathew2017]]", "[[herre2015mpegh]]", "[[MOC_filone_compositivo]]", "[[MOC_percettivo]]"]
---

# Geleta e Geleta 2026, Spatial DJ: la sala come dato che cambia

*Nota dell'agente (28 dic 2026, pomeriggio). Serve al §2.6 (strumenti e dati) e al §2.2 (l'audio a oggetti); di lato al §6.1 (il luogo) e al §5.7 (le prove d'ascolto).*

## In una frase
Un sistema che rileva con un visore AR (Apple Vision Pro) dove stanno gli altoparlanti di una sala qualsiasi e poi lascia muovere gli oggetti sonori con le mani, ascoltando quell'impianto e non le cuffie; con una prova tecnica, un ascolto con 18 persone e quattro impianti diversi.

## Tesi / risultato centrale
La promessa dell'audio a oggetti ha un punto cieco: "Object-based spatial audio promises render-anywhere playback, yet deploying it in a new venue still requires two tasks that are rarely addressed together" (p. 1). I due compiti sono rilevare la geometria degli altoparlanti e controllare la scena mentre si ascolta l'impianto vero. Anche un renderer flessibile non basta: "layout-flexible rendering does not obviate the need for layout acquisition" (p. 3). La risposta degli autori: "Spatial DJ treats the loudspeaker layout as a varying system input rather than a fixed assumption." (p. 15). La resa è semplice: guadagni per altoparlante con un nucleo gaussiano sulla distanza e normalizzazione a potenza costante, più oggetti "ambient" sparsi su tutti gli altoparlanti (pp. 6-7). La calibrazione sbaglia di poco (errore mediano 5,51 cm, p. 8) e la latenza è bassa (mediana 8,07 ms, p. 10). Nell'ascolto le orbite di un oggetto puntiforme danno più immersione della versione diffusa (stima 4,06 contro 6,18-6,51 su sette, p. 13).

## Cosa citare (e dove nella mia tesi)
- **Ascoltare nella sala, non solo prevedere.** Chi ascolta non sente la traiettoria scritta: "it was not a bijective mapping with the programmed source trajectory" (p. 12). Da qui gli autori concludono che "creators may need to hear how a trajectory is realized through the actual loudspeaker geometry rather than relying solely on their expectations." (p. 16). → §2.6 e §2.2: una scena a oggetti va ascoltata sull'impianto di arrivo. È un argomento per le prove sui diversi impianti del §5.7.
- **Comporre lo spazio è più che collocare.** "Spatial composition encompasses considerably more than just positioning audio objects in an environment" (p. 4); gli autori vogliono studiare la resa come configurazione "rather than treating geometric source position alone as determinative of listener experience." (p. 5). → §2.1 e §2.6: anche in un lavoro di ingegneria si ammette che la posizione da sola non dice l'esperienza. Utile come appoggio esterno per la domanda della tesi.
- **Uno strato spaziale cambia come si sente l'altro.** "vocal focus ratings were highest when the instrumental audio object followed an orbit while the vocal layer remained diffuse" (p. 16). → §2.3 e §2.6: lo spazio di uno strato agisce sulla percezione di un altro strato. È un dato a favore di regole che leggono le relazioni fra le parti, non solo le parti una per una.
- **Più movimento non vuol dire meglio.** "increasing spatial complexity does not automatically translate into an experiential advantage." (p. 16). Un ascoltatore dice: "with two moving objects, you could get dizzy" (p. 14). Gli autori propongono: "Temporal duration of spatial effects may be an important authoring parameter for a future study." (p. 16). → §2.5 e cap. 4: la durata di un gesto spaziale come parametro da scrivere nelle regole.
- **Il problema pratico già noto.** Citano Peters et al.: "insufficient venue calibration time and the technical complexity of multichannel reproduction often lead creators to under-utilize the available spatial features." (p. 15). → §2.6, con [[peters2011current]].
- **Gli strumenti XR restano in cuffia.** "the majority of XR-based sound design research focuses on head-tracked binaural playback over headphones, rather than reproduction over physical loudspeakers." (p. 4). → §2.6, vicino a [[bargum2022spatial]].

## Metodo riusabile
- La calibrazione con riferimento misurato (pp. 8-9): posizioni vere misurate col laser tre volte, dieci calibrazioni per due operatori, errore euclideo e per asse con intervalli bootstrap. Un modo semplice di dire quanto è affidabile una geometria rilevata.
- La latenza scomposta in rete e motore audio con tre istanti di tempo (pp. 9-10).
- La prova d'ascolto (pp. 11-14): quattro condizioni (tutto diffuso, voce in orbita, strumenti in orbita, tutti e due), stems separati con Demucs, misure ripetute, schemi bilanciati, sei scale Likert a sette punti, modello misto con il partecipante come effetto casuale e confronti di Tukey. Si può adattare al §5.7 per confrontare versioni regola/mano/caso.
- Il parametro "spread" che passa con continuità da sorgente puntiforme ad ambiente (pp. 7, 10-11): un modo esplicito di scrivere il grado di localizzazione.

## Come si collega al mio lavoro
La tesi scrive lo spazio come metadati e lo affida a renderer diversi. Spatial DJ guarda lo stesso problema dal lato della sala: l'audio a oggetti promette la resa ovunque, ma la sala va rilevata e ascoltata (pp. 1, 3). È un buon controcanto al §2.2, che presenta l'ADM come indipendente dall'impianto, e al §6.1, dove il luogo entra nel suono. Per il §2.6 è un esempio recente di strumento che usa OSC per spedire lo stato degli oggetti (circa 30 Hz, p. 5), come ADM-OSC. La resa per distanza ricorda DBAP ([[lossius2009]]), che gli autori citano (p. 3). Il risultato sulla voce (p. 16) tocca il §2.3: lo spazio di un timbro cambia come si sente un altro timbro.

## Gap / limiti (spazio che lascio io)
- Le traiettorie della prova sono fisse e scelte a mano; la scrittura libera non è valutata: "However, the authoring capability was not directly evaluated in our listener study" (p. 16).
- Solo orbite ellittiche contro diffusione. Nessuna regola che leghi il movimento al contenuto, al timbro o alla forma del brano.
- Brani di 30 secondi, solo pop, house, hip hop e techno (p. 11). Niente musica applicata, niente immagine.
- Gli impianti diversi provano solo che il flusso di lavoro si ripete: "They do not establish perceptual equivalence across those systems" (p. 15).
- Il confronto principale è fra una versione diffusa e una in movimento: che il movimento piaccia di più è un risultato atteso. Diciotto partecipanti, reclutati a palla di neve (p. 11).
- Preprint, non ancora revisionato. Resa ADM o metadati standard non usati.

## Bibliografia utile da inseguire
- Peters, Marentakis e McAdams 2011, *Computer Music Journal* (rif. [40]): nota [[peters2011current]].
- Gelineck e Overholt 2015, Audio Mostly (rif. [19]): "object-based 3D audio production lacks control metaphors" (p. 4); già in `tesi.bib` come `gelineck2015haptic`.
- Herre et al. 2015, MPEG-H (rif. [23]): nota [[herre2015mpegh]].
- Woodard, Geleta et al. 2025, AudioMiXR (rif. [57]; Margarita Geleta è fra gli autori): già in `tesi.bib` come `woodard2025audiomixr`.
- Engeln et al. 2025, Audio Mostly, traiettorie 3D in immersione (rif. [13]).
- Deacon e Barthet 2023, scelte di progetto per l'audio interattivo in VR (rif. [8]).
- Seefeldt et al., Dolby FlexConnect (rif. [48]).
- Anderson e Thorogood 2026, *Virtual Reality*, altoparlanti contro binaurale in XR (rif. [1]).

## Note dell'agente (28 dic 2026, pomeriggio)
Letta per intero dal PDF di arXiv (testo estratto con pdftotext). Tutte le citazioni sono state controllate sul testo estratto, con la pagina del PDF. Era una voce `da-leggere` di `tesi.bib` del cap. 2 (capitoli 2,6).
