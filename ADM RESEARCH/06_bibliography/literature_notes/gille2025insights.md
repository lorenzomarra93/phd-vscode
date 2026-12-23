---
title: "Insights through spatial visualization of the compositional decisions regarding auditory perception in a hemispherical loudspeaker array"
authors: "Gille, Jakob"
year: 2025
venue: "Research Catalogue (esposizione di ricerca artistica, pubblicata il 24 set 2025), doi:10.22501/rc.3760606"
citekey: gille2025insights
strand: [compositivo, analitico]
tags: [spatialization-tools, spectral-descriptors, renderer-agnostic]
status: letta
pdf: "https://www.researchcatalogue.net/view/3760606/3760648 (esposizione HTML ad accesso aperto sul Research Catalogue; quattro pagine: Abstract & Introduction, First Experiments, Spatial Analysis & Visualization, Conclusion). Letta per intero il 23 dic 2026. Le immagini e le GIF non sono state viste, solo le didascalie. L'esposizione non ha numeri di pagina: le citazioni rinviano al nome della pagina."
related: ["[[catena2024]]", "[[catena2025]]", "[[smalley1997]]", "[[smalley2007]]", "[[barrett2002]]", "[[kendall2010]]", "[[bruemmer_compperc]]", "[[zotter2019ambisonics]]", "[[MOC_filone_compositivo]]", "[[MOC_filone_analitico]]"]
---

# Gille 2025, che cosa mostra (e che cosa non mostra) l'analisi spaziale di un brano in Ambisonics

*Nota dell'agente (23 dic 2026). Voce `da-leggere` dei capp. 5 e 6 dal 22 dic (mappa del cap. 5, filone 6). Per il cap. 5 serve al §5.8 (D2, dove l'analisi sbaglia; D3, il cambio di sala) e al §5.5; di lato al §5.3. Per il cap. 6 al §6.2.*

## Riferimento completo
Gille, J. (2025). *Insights through spatial visualization of the compositional decisions regarding auditory perception in a hemispherical loudspeaker array*. Research Catalogue, esposizione pubblicata il 24 settembre 2025. https://doi.org/10.22501/rc.3760606.

**Discrepanze interne.** L'abstract parla del brano 'Motion', "composed in 5th order Ambisonics" (pagina Abstract & Introduction). Il testo dice invece "In Motion", "composed in 7th order Ambisonics" (Introduction), e lo ripete altre due volte (First Experiments; Spatial Analysis & Visualization). Vale il testo: 7° ordine, 64 canali, brano di quattordici minuti. Nella versione HTML non ho trovato una bibliografia finale: i rinvii (Bregman 2006, Kendall 2007 e 2010, Smalley 1997 e 2007, Barrett 2002, Catena 2022 e 2024, Zotter et al. 2019) restano fra parentesi quadre nel testo. Autore, titolo, anno e DOI coincidono con `tesi.bib`.

## In una frase
Un compositore analizza tre momenti del proprio brano in Ambisonics di 7° ordine per cupola di altoparlanti, mettendo accanto forma d'onda colorata, sonogramma, spettro delle prime armoniche sferiche e due visualizzatori di energia nello spazio, e annota con il tempo dove gli strumenti mostrano la percezione e dove la tradiscono.

## Tesi / risultato centrale
- **La domanda.** "What insights can be gained from a spatial analysis of an immersive electroacoustic composition?" (Introduction). L'autore la restringe alla psicoacustica della cupola.
- **Gli strumenti.** In Reaper: forma d'onda colorata per frequenza dominante e sonogramma; uno spettro dei canali X, Y, Z del B-format, senza il canale W, perché "the first four channels of an Ambisonics B-Format" contengono già la maggior parte dell'informazione spaziale (First Experiments). Per lo spazio: EnergyVisualizer della suite IEM (preferito a SLDoA di SPARTA, più chiaro) e Hemisphere della suite Blue Ripple, vista dall'alto (First Experiments).
- **Il caso principale: la sinusoide.** All'inizio una sinusoide scende dall'alto e resta a 45°. È difficile da localizzare e "its perceived localisation shifts depending on the listener's seating position." (Spatial Analysis & Visualization). La modulazione d'ampiezza lenta aiuta. "However, it is only when more harmonics are added to the sound that its localisation becomes much sharper." (ivi). Gli strumenti però non lo vedono: "spatial analysis cannot demonstrate these differences and instead depicts the source as much sharper than it actually is." (First Experiments). La didascalia della figura lo ripete: "Adding of overtones leads to sharpening of the source, which is not visible in the spatial analysis." (Spatial Analysis & Visualization).
- **Altri due momenti.** Nella parte centrale (4:40-5:00) campane mosse come un doppio pendolo; il riverbero rende l'immagine più diffusa, e qui il visualizzatore funziona: mostra i giri e la diffusione delle sorgenti lontane (Spatial Analysis & Visualization). Nell'ultima parte (11:40-12:00), campo denso di registrazioni binaurali, campane lontane, sinusoidi in cerchio e uccelli in alto: "As the soundfield is quite dense, spatial distribution helps with auditory stream segregation." (ivi).
- **Conclusione.** Alcuni rapporti percettivi, come la nitidezza della localizzazione e il mascheramento, si vedono solo se gli attributi spaziali sono mostrati accanto allo spettro (Conclusion). Ma "No single analytical tool can fully capture the complexity of spatial perception, and visual representations often fall short of conveying the lived, embodied experience of listening." (Conclusion).

## Cosa citare (e dove nella mia tesi)
Citazioni copiate dal testo HTML; al posto della pagina, il nome della pagina dell'esposizione.
- "spatial analysis cannot demonstrate these differences and instead depicts the source as much sharper than it actually is." (First Experiments) → §5.8 D2: un esempio preciso di dove l'analisi sbaglia. Il visualizzatore misura energia e direzione, non la nitidezza percepita, che dipende dallo spettro del suono.
- "However, it is only when more harmonics are added to the sound that its localisation becomes much sharper." (Spatial Analysis & Visualization) → §5.2 e §5.3: la morfologia del suono decide quanto la sua posizione è leggibile. È un argomento per non trattare la posizione come un valore indipendente dal timbro.
- "its perceived localisation shifts depending on the listener's seating position." (Spatial Analysis & Visualization) → §5.8 D3: la posizione assoluta di un suono povero di armoniche non regge nemmeno fra un posto e l'altro della stessa sala.
- "The subjective nature of perception, the variability of loudspeaker configurations, and the influence of listener position all introduce uncertainties that composers must navigate." (Conclusion) → §5.8 D3 e §5.9: il problema del cambio di sala posto da un compositore, con le stesse tre fonti di incertezza che la tesi incontra nelle sale dell'ICST.
- "Such analysis can help composers to anticipate potential problems arising from different room acoustics or listener positions, ultimately leading to a more consistent and effective listening experience in different venues." (Abstract) → §5.8 D3: è la promessa dell'abstract. Nel testo però non c'è nessun confronto fra sale (vedi i limiti).
- "As the soundfield is quite dense, spatial distribution helps with auditory stream segregation." (Spatial Analysis & Visualization) → §5.3: la separazione nello spazio usata per dividere i flussi in un campo denso. È un'affermazione del compositore, non una misura.

## Metodo riusabile
Due idee per il §5.5. (1) Commenti con il tempo accanto alle figure, che dicono dove lo strumento è affidabile e dove no ("comments with timecodes provide context for the analysis, highlighting its strengths and weaknesses", First Experiments). È vicino al registro delle decisioni della tesi: si può aggiungere un campo "che cosa la figura non mostra". (2) Lo spettro dei soli canali X, Y, Z del B-format come vista rapida di dove sta l'energia per banda (First Experiments). Va preso con cautela: il primo ordine è una vista grossolana di un brano al 7° ordine.

## Come si collega al mio lavoro
È uno dei pochi testi di un compositore che mette accanto analisi spettrale e analisi spaziale dello stesso brano, cioè il ponte che il §5.4 cerca. Si appoggia a [[catena2024]] (perché analizzare e annotare la spazializzazione) e riprende [[smalley2007]] ("space-bearers") e [[barrett2002]] (conflitto fra lo spazio implicito nel suono e la sua posizione nella cupola). Il caso della sinusoide dà un esempio concreto del secondo: lo spazio che il suono porta con sé (qui quasi nessuno) limita la posizione che gli si può dare. Collegare a [[kendall2010]] (schemi spaziali) e a [[bruemmer_compperc]] (scomporre il suono nello spazio contro il mascheramento), che Gille cita. Per gli strumenti di lettura dell'Ambisonics, [[zotter2019ambisonics]].

## Gap / limiti (spazio che lascio io)
- **Posizioni, non rapporti.** L'analisi guarda dove sta l'energia e quanto è nitida ogni sorgente. Non mette mai in rapporto la distanza di timbro fra due suoni con la loro distanza nello spazio. La regola della tesi (distanza di timbro → distanza nello spazio, con il segno) non ha un equivalente qui.
- **Il legame timbro-spazio è dentro un solo suono.** Più armoniche, localizzazione più nitida: riguarda la morfologia di un suono e la sua leggibilità, non la scelta di dove mettere un suono rispetto a un altro.
- **Nessun cambio di sala.** Il testo promette di anticipare i problemi di "different venues" (Abstract) ma analizza un solo render, senza misure in due sale e senza ascoltatori. Le osservazioni sul posto d'ascolto sono dell'autore. La D3 della tesi resta scoperta.
- **Nessun ascolto con altri.** Tutte le affermazioni percettive sono del compositore. Il testo stesso chiede "more perceptual experiments" (Conclusion).
- **Analisi parziale.** I primi tre minuti e una parte densa di un brano di quattordici (Spatial Analysis & Visualization); figure e GIF non ripetibili senza il materiale audio.

## Bibliografia utile da inseguire
- Catena 2022, "Concepts and approaches in analysing spatial sound movements: a link between Mozart and acousmatic music" (citato da Gille senza dati completi; c'è già una nota su Catena 2024 e 2025).
- Kendall 2007, "The Artistic Play of Spatial Organization: Spatial Attributes, Scene Analysis and Auditory Spatial Schemata" (citato senza dati completi).
- Brümmer, sulla scomposizione del materiale sonoro nello spazio (citato nell'abstract senza titolo; vedi [[bruemmer_compperc]]).
- Strumenti: IEM EnergyVisualizer, SPARTA SLDoA, Blue Ripple Hemisphere.
