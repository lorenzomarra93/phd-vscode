---
title: "MPEG-H Audio for Improving Accessibility in Broadcasting and Streaming"
authors: "Simon, Christian; Torcoli, Matteo; Paulus, Jouni"
year: 2019
venue: "Preprint arXiv:1909.11549v1 [eess.AS], 25 settembre 2019. Fraunhofer IIS e International Audio Laboratories, Erlangen. doi:10.48550/arxiv.1909.11549"
citekey: simon2019mpeg
strand: [standard]
tags: [object-based, ADM, renderer-agnostic, mixing-practice]
status: letta
pdf: "https://arxiv.org/pdf/1909.11549 (arXiv, versione 1); scaricato il 2 gen 2027. 11 pagine PDF: testo pp. 1-6, tabella 1 p. 7, appendici A e B pp. 8-10, bibliografia pp. 10-11. La p. 1 non ha numero stampato; dalla p. 2 il numero stampato coincide con quello del PDF. Testo estratto con pdftotext. Letto per intero, tabella e appendici comprese; le figure solo nelle didascalie."
related: ["[[torcoli2021dialog]]", "[[herre2015mpegh]]", "[[perumal2026diegetic]]", "[[dienstfrey2016myth]]", "[[MOC_standard_tecnici]]"]
---

# Simon, Torcoli e Paulus 2019: l'oggetto audio come strumento di accessibilità

*Nota dell'agente (2 gen 2027, giro della sera, coda di riserva). Voce `da-leggere` dei cap. 1 e 7, aggiunta il 15 dic 2026. Per §1.1 e §7.4; di lato §2.2 e §3.6.*

**Metadati.** Autori, titolo, anno e DOI corrispondono a `tesi.bib`. Sul PDF il primo autore è "Christian Simon", senza l'iniziale M. È un preprint: il testo non dice dove è stato pubblicato. Torcoli et al. 2021 lo citano ancora come "arXiv:1909.11549" ([[torcoli2021dialog]], p. 11).

## In una frase
Un articolo breve di Fraunhofer: elenca le barriere di accessibilità della televisione e dello streaming, spiega l'audio a oggetti di MPEG-H e mostra con due flussi di lavoro (Dialog+ e audiodescrizione) che l'accessibilità richiede pochi cambi alla produzione.

## Tesi / risultato centrale
Il contenuto di oggi è un prodotto unico per tutti: "the audio-visual content is predominantly produced and delivered as a one-size-fits-all product, which cannot satisfy the diverse needs of a heterogeneous audience" (p. 1). Molte barriere (udito, lingua, vista, lettura, cognizione) passano dall'audio (p. 3). L'audio a oggetti le riduce perché manda i componenti separati con i loro metadati. Gli autori lo definiscono così: "In this context, an audio object represents a component of the audio mix delivered separately to the receiver and to which metadata have been added" (p. 3). Ne seguono tre funzioni: suono immersivo, resa su impianti diversi da un solo flusso, interazione dell'ascoltatore (p. 3). Il mix non è più fisso: "These features are revolutionary with respect to traditional (or legacy) audio, where immutable audio mixes are produced and delivered to the consumer" (p. 3). La tabella 1 (p. 7) collega ogni barriera a una soluzione. Le appendici descrivono i metadati (preset, loudness, guadagno e DRC, posizione; p. 8) e due flussi di lavoro pratici (pp. 8-10).

## Cosa citare (e dove nella mia tesi)
Citazioni copiate dal testo estratto e ricontrollate con una ricerca esatta, pagina per pagina.
- "In this context, an audio object represents a component of the audio mix delivered separately to the receiver and to which metadata have been added" (p. 3) → §1.1 e §2.2: una definizione breve e industriale dell'oggetto audio. L'oggetto è un pezzo del mix, non una voce della partitura.
- "These features are revolutionary with respect to traditional (or legacy) audio, where immutable audio mixes are produced and delivered to the consumer" (p. 3) → §1.1: anche per l'industria il mix finito e immutabile è il limite da superare. La tesi sposta la stessa domanda più a monte: non chi cambia il mix alla fine, ma chi decide lo spazio nella scrittura.
- "The objects and presets are labeled and the allowed interactivity ranges are defined at this stage." (p. 4) → §7.4: i metadati non registrano solo una posizione, ma anche i limiti entro cui la posizione può cambiare. È un tipo di decisione spaziale da archiviare (un intervallo, non un punto).
- "Full control over the authoring process allows defining how the content may be modified in the playback." (p. 6) → §7.4 e §1.1: il produttore scrive delle regole per la riproduzione. Lettura dell'agente: è una forma minima di regola spaziale, vicina al tema B (progettare le regole è comporre), ma qui la regola serve l'accessibilità, non la forma.
- "with position interactivity the AD voice-over can be placed at a rear speaker of a surround speaker setup, making the AD speaker “whispers into the ear” of the listener, while the full film mix stays at its normal position." (p. 8) → §3.6 e §6.4: l'unico uso della posizione con un senso narrativo in tutto l'articolo. La voce che descrive sta dietro, il film resta davanti. Gli intervalli d'esempio sono ±180° in orizzontale e 0-30° in verticale (p. 10).
- "The background audio, often referred to as international tape (IT), gets attenuated in an aesthetically pleasing way every time the voice-over is active" (p. 9) → §1.1 e §3.6: la musica qui non è un oggetto. Sta dentro lo sfondo ("IT"), che si abbassa sotto la voce. È un esempio chiaro di come la pratica a oggetti tratta la musica come un blocco unico.
- "Opposed to the traditional production flow, the gain is applied first during playback in the end-user’s device and not during the mixing process." (p. 10) → §7.4: la curva di volume del mix diventa metadato. Il gesto del mixer si conserva come dato e non si "cuoce" nel suono.
- "The advantage of an OBA system is that the downmixes do not need to be done channel-based during the authoring and transmitted individually, but they are taken care by the rendering engine in the playback device." (p. 8) → §7.3 (tema D): la resa su impianti diversi è delegata al ricevitore. È l'idea di indipendenza dall'impianto nella sua forma industriale.

## Metodo riusabile
- La tabella 1 (p. 7) come modello di tabella a colonne fisse (contesto, barriera, causa, chi è coinvolto, soluzione). Può servire al §1.3 nella forma filone, lacuna, contributo.
- L'elenco dei tipi di metadati dell'appendice A (preset ed etichette, loudness, guadagno e DRC, posizione con intervalli; p. 8) come lista di controllo per il §7.4: che cosa dei metadati ADM della pipeline è una decisione e che cosa è solo un valore tecnico.

## Come si collega al mio lavoro
L'articolo mostra l'audio a oggetti visto da chi trasmette. L'oggetto nasce per separare la voce dal resto e lasciare la scelta all'ascoltatore. Lo spazio entra solo come posizione regolabile della voce (p. 8) e come resa automatica su impianti diversi (p. 8). La musica non è mai un oggetto: è "background music" che copre la voce (p. 2) o sfondo da abbassare (p. 9). Questo conferma il paradosso del §1.1: l'audio a oggetti è già nelle televisioni, ma la musica ci entra come un blocco, non come una scena. Va con [[perumal2026diegetic]] (la musica esclusa per metodo dalle ricerche sull'audio a oggetti) e con [[dienstfrey2016myth]] sul dialogo al centro. Il seguito sul campo è [[torcoli2021dialog]]. Per la parte tecnica di MPEG-H c'è [[herre2015mpegh]] in [[MOC_standard_tecnici]].

## Gap / limiti (spazio che lascio io)
- Articolo di posizione di un'azienda che sviluppa MPEG-H: nessun dato, nessun test con ascoltatori.
- Nessuna parola sulla musica come insieme di oggetti, sulla composizione o sulla forma.
- Lo spazio è posizione regolabile e resa automatica; non c'è alcuna idea di spazio come parametro del racconto, salvo l'esempio della voce "dietro" (p. 8).
- L'interfaccia per l'ascoltatore è lasciata ai costruttori (p. 5): non si sa come il pubblico userebbe davvero le posizioni.

## Bibliografia utile da inseguire
- Ward, Shirley e Francombe 2018, "Accessible object-based audio using hierarchical narrative importance metadata", AES 145th Convention (p. 11): l'importanza narrativa come metadato; vicino al §3.5. In `tesi.bib` c'è `ward2019personalization`.
- Shirley et al. 2017, "Personalized object-based audio for hearing impaired TV viewers", *JAES* 65: 293-303 (p. 11).
- Füg et al. 2014, "Design, coding and processing of metadata for object-based interactive audio", AES 137th Convention (p. 11): per il §7.4.
- Torcoli et al. 2019, "Background ducking to produce esthetically pleasing audio for TV with clear speech", AES 146th Convention (p. 11).
- Herre et al. 2014, "MPEG-H Audio - The new standard for universal spatial / 3D audio coding", *JAES* 62: 821-830 (p. 11).

## Note dell'agente (2 gen 2027)
Letto per intero. Sedici stringhe cercate con una ricerca esatta sul testo estratto, pagina per pagina, con gli a capo normalizzati: tutte trovate alla pagina indicata. Le citazioni della nota sono fra queste. La lettura dei metadati come "regole" e il legame con il tema B sono miei; l'articolo non parla di composizione.
