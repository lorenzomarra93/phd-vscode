---
title: "Landschaften – Visualization, Control and Processing of Sounds in 3D Spaces"
authors: "Agger, Savannah; Bresson, Jean; Carpentier, Thibaut"
year: 2017
venue: "International Computer Music Conference (ICMC 2017), Shanghai (secondo la copertina HAL del PDF). 6 pp. senza numeri stampati. Senza DOI, non in tesi.bib. HAL Id hal-01567629, depositato il 25 lug 2017. Articolo ad accesso aperto, CC BY 3.0 (PDF p. 2)."
citekey: agger2017landschaften   # provvisoria: senza DOI, non in tesi.bib
strand: [compositivo]
tags: [spatialization-tools, rules-as-composition, spectral-descriptors]
status: letta
pdf: "https://hal.science/hal-01567629v1/file/landschaften.pdf (HAL; scaricato il 24 dic 2026). Letto per intero il 24 dic 2026, bibliografia compresa. Il PDF ha 7 pagine: PDF p. 1 è la copertina HAL, l'articolo occupa le PDF pp. 2-7 senza numeri stampati. Le pagine citate sono quindi 'PDF p. N'. Le figure non sono state viste, solo le didascalie."
related: ["[[schumacher2010spatial]]", "[[topper2002]]", "[[kimboyle_spectral]]", "[[kendall2010]]", "[[smalley1997]]", "[[carpentier2015spat]]", "[[bresson2011representation]]", "[[einbond2010]]", "[[coler2020user]]", "[[yang2023]]", "[[MOC_filone_compositivo]]"]
---

# Agger, Bresson e Carpentier 2017, il suono come corpo spettrale nello spazio

*Nota dell'agente (24 dic 2026, giro del pomeriggio). Testo nuovo, non ancora in `tesi.bib`. Serve al §4.1 (una formula che ricava lo spazio da un'altra dimensione del suono), al §4.4 (R3: dal registro all'altezza) e al §4.8 (analisi dell'audio al posto della notazione).*

## Riferimento completo
Agger, S., Bresson, J. e Carpentier, T. (2017). Landschaften – Visualization, Control and Processing of Sounds in 3D Spaces. In *Proceedings of the International Computer Music Conference (ICMC 2017)*, Shanghai. HAL: hal-01567629. Senza DOI (nessun DOI nel PDF né in OpenAlex con `cerca`), non in `tesi.bib`. Affiliazioni: University of Birmingham (Agger); UMR STMS, IRCAM/CNRS/UPMC (Bresson, Carpentier) (PDF p. 2). Progetto ANR EFFICACe (PDF p. 6).

**Discrepanze.** Le pagine negli atti ICMC non compaiono nel PDF; non le ho controllate. Alcuni refusi nel testo: "ditribution" e "spatialiation" (PDF p. 6).

## In una frase
Gli strumenti costruiti in OpenMusic per il brano acusmatico multicanale *Landschaften* di Savannah Agger: i parziali di un suono diventano curve in uno spazio 3D (tempo, frequenza, ampiezza) che si possono ruotare e risintetizzare, e poi i suoni vengono filtrati in bande e spazializzati con traiettorie ricavate dal loro contenuto spettrale.

## Tesi / risultato centrale
- **L'idea compositiva.** "The compositional idea derives from sculpting sound objects as 3D models in space, used to control sound synthesis and spatialization, and to connect the spectral and diffusion spaces." (PDF p. 2). Lo "spazio" è doppio: lo spazio spettrale (Smalley) e lo spazio sonoro fisico (PDF p. 2).
- **Contro il punto in movimento.** "Sound spatialization in compositional contexts most often implies positioning/projecting/moving sound elements in a space, typically relying on point-source trajectory paradigms." (PDF p. 2). Qui invece si vuole ascoltare l'oggetto da tutti i lati, come se fosse uno spazio (PDF p. 2).
- **Tre passi** (PDF p. 2): (1) rappresentare, trasformare e risintetizzare in 3D lo spettro di un suono; (2) filtrare in bande prima della spazializzazione; (3) spazializzare su molti altoparlanti, con i gesti nello spazio controllati dalle proprietà interne del suono.
- **Spettro in 3D** (PDF p. 3). Analisi additiva in parziali (libreria OM-PM2, formato SDIF). Ogni parziale è una sequenza di punti tempo × frequenza × ampiezza. Nel visualizzatore 3D si applicano rotazioni e traslazioni, poi i dati tornano parziali e vengono risintetizzati. Variante: punti come eventi MIDI (attacco, altezza, velocity) proiettati di nuovo su un piano-roll (PDF p. 3). Attenzione: questo "3D" è uno spazio di dati, non lo spazio della sala.
- **Filtri e spazio** (PDF pp. 3-4). "One objective of the sound spatialization for Landschaften was to distribute the sonic elements in the concert space according to their spectral content." (PDF p. 3). I filtri in banda decidono insieme la gamma di frequenze e la regione di proiezione (PDF p. 4). Le traiettorie seguono la gamma spettrale, mappata all'elevazione, o altri descrittori variabili nel tempo (PDF p. 4). Resa con SPAT-SCENE (Spat), in tempo reale o fuori tempo reale (PDF p. 4).
- **Conclusione.** Il lavoro ha permesso di esplorare i suoni "as three dimensional spectral bodies in space" (PDF p. 6). Limite dichiarato: i suoni rumorosi danno troppi pseudo-parziali e l'approccio non regge con insiemi di dati molto grandi (PDF p. 6).

## Cosa citare (e dove nella mia tesi)
Citazioni copiate dal testo estratto; pagine del PDF (nessun numero stampato).
- "Sounds obtained and transformed through the previous processes are spatialized following 3D trajectories precisely determined according to their spectral range (generally determined by the previous stage of band-filtering, and mapped to the elevation of the sounds in the 3D space), or to other time-varying sound descriptors" (PDF p. 4) → §4.4, R3: un precedente diretto della regola "registro → altezza". Qui però la regola legge la banda di frequenza del segnale; nella tesi legge l'altezza media delle note scritte ($\bar p$).
- "derive from the same compositional objective to approach the sound as a spectral body in space, rather than an object projected in a volume." (PDF p. 4) → §4.1: una formula compositiva nel senso della tesi, una dimensione (lo spazio) che nasce da un'altra (lo spettro).
- "Sound spatialization in compositional contexts most often implies positioning/projecting/moving sound elements in a space, typically relying on point-source trajectory paradigms." (PDF p. 2) → §4.1 e §4.4: la critica al punto che si muove. Anche la tesi prende come unità una forma (l'accordo) e non la sorgente singola.
- "a practical necessity in such compositional work, requiring to constantly switch between headphone-monitoring, home studio, studio rehearsal and concert-hall configuration." (PDF p. 6) → §4.6 e §4.8: lo stesso problema del caso di studio, controllato in cuffia ma pensato per una sala. In Landschaften la risposta è cambiare tecnica e impianto dentro SPAT-SCENE; nella tesi sono i metadati ADM, lasciati al renderer.
- "It also suggests connecting this approach to further MIDI- or score-oriented processing and instrumental music composition." (PDF p. 3) → §4.3: gli autori vedono la porta verso la partitura, ma non la aprono.

## Metodo riusabile
Due idee. (1) Un solo stadio che decide due cose insieme: il filtro in banda fissa la gamma di frequenze e la regione dello spazio (PDF p. 4). È la stessa logica di R3, dove il registro decide l'altezza. (2) La replica algoritmica dei controlli: un filtro impostato a mano viene copiato con frequenze di taglio spostate per trattare molti suoni (PDF p. 4, Figura 5). Una mia ipotesi: lo stesso schema servirebbe a esporre L1 (§4.2), con una regola impostata a mano e poi variata in modo sistematico. Inoltre, secondo la didascalia della Figura 6, una sotto-patch "generates for each source two symmetrical trajectories computed from descriptor analyses of the sound." (PDF p. 5). Il contenuto della sotto-patch non è mostrato.

## Come si collega al mio lavoro
È uno dei pochi testi IRCAM in cui lo spazio nasce da una proprietà del suono e non da una curva disegnata. Sta nella linea "lo spazio dal segnale", con [[schumacher2010spatial]], [[topper2002]] e [[kimboyle_spectral]] (citati come [18], [16], [17]), e con [[yang2023]] e [[coler2020user]]. La tesi sta nella linea parallela, "lo spazio dalla partitura". Il confronto più utile è con R3 (§4.4): entrambi mettono l'acuto in alto, ma Landschaften lo fa dalla banda spettrale, la tesi dall'altezza delle note. Il §4.8 scrive che dove la notazione non basta "un'analisi dell'audio potrebbe prendere il posto della notazione": Landschaften è un esempio concreto di quella strada, già percorsa in un'opera. La resa con SPAT-SCENE ([[carpentier2015spat]], Garcia et al. 2017) e i dati SDIF ([[bresson2011representation]]) sono la stessa famiglia di strumenti del §2.6. Lo spazio spettrale viene da [[smalley1997]], la percezione dello spazio da [[kendall2010]].

## Gap / limiti (spazio che lascio io)
- **Nessuna formula.** L'articolo dice che la gamma spettrale va all'elevazione (PDF p. 4) ma non dà la funzione, i valori o un esempio numerico. Non si può rifare.
- **Nessun ascolto valutato.** Nessun test, nessuna misura; il brano è descritto, non analizzato. La frase sulla localizzazione delle trasformazioni (PDF p. 6) è un'osservazione degli autori.
- **Il 3D dei dati non è lo spazio della sala.** Le rotazioni del visualizzatore cambiano lo spettro, non la posizione. Il legame con lo spazio fisico passa solo dai filtri e dai descrittori (PDF p. 4).
- **Un solo brano acusmatico, nessuna partitura.** La tesi chiede che cosa succede quando la regola legge note, dinamiche e registro scritti, prima del suono.
- **Rapporti fra suoni assenti.** Ogni suono è spazializzato dal suo contenuto. Il §4.7 della tesi mostra che dare un posto a ogni suono preso da solo non rappresenta un rapporto; qui il problema non si pone.

## Bibliografia utile da inseguire
- Topper, D., Burtner, M. e Serafin, S. 2002, "Spatio-Operational Spectral (S.O.S) Synthesis", DAFx 2002, Amburgo (nota [[topper2002]]).
- Kim-Boyle, D. 2008, "Spectral Spatialization – An Overview", ICMC 2008, Belfast (nota [[kimboyle_spectral]]).
- Khosravi, P. 2012, *Spectral Spatiality in the Acousmatic Listening Experience*, tesi di dottorato, City University, Londra.
- Bresson, J., Garcia, J., Bouche, D., Carpentier, T. e Schwarz, D. 2017, "Next-generation Computer-aided Composition Environment: A New Implementation of OpenMusic", ICMC 2017, Shanghai.
- Chaudhary, A., Freed, A. e Rowe, L.A. 1998, "OpenSoundEdit", ICMC 1998, Ann Arbor.
