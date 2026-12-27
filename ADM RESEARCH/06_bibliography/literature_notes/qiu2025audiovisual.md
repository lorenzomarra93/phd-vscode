---
title: "Audiovisual Matching of Room Acoustics in Virtual Reality"
authors: "Qiu, Lisha"
year: 2025
venue: "Tesi di master (Master's Programme in Computer, Communication and Information Sciences, indirizzo Acoustics and Audio Technology), Aalto University; relatore Tapio Lokki, guida Nils Meyer-Kahlen; 30 set 2025, 46+1 pp. Senza DOI (accademico.py cerca, 27 dic 2026: OpenAlex non dà DOI), quindi non in tesi.bib"
citekey: qiu2025audiovisual
strand: [percettivo]
tags: [binaural, perceptual-eval]
status: letto
pdf: "https://aaltodoc.aalto.fi/bitstreams/71fa4d68-62c4-465d-a606-285d164fe05f/download (Aaltodoc, CC BY-NC-SA 4.0; scaricato il 27 dic 2026; 47 pp.). Letto per intero, dall'abstract al cap. 5; bibliografia scorsa (pp. 43-46). Le pagine citate sono quelle stampate, che coincidono con le pagine del PDF."
related: ["[[maempel2017virtual]]", "[[knighthill2019sonic]]", "[[knighthill2020]]", "[[kuusinen2011perception]]"]
---

# Qiu 2025, abbinare la sala che si vede alla sala che si sente

*Nota dell'agente (27 dic 2026, pomeriggio). Serve al §6.4 (l'immagine come vincolo) e di lato al §6.2 (il luogo impresso nel suono con le risposte all'impulso) e al §5.8 (D3, che cosa cambia fra le sale).*

## In una frase
Tesi di master del gruppo di Lokki ad Aalto: 19 stanze misurate con risposte all'impulso spaziali e foto a 360 gradi, riprodotte in un visore con audio binaurale di terzo ordine; 20 ascoltatori scelgono fra quattro versioni quella che corrisponde a una stanza vista, sentita o vista e sentita.

## Tesi / risultato centrale
Il riferimento sonoro conta molto più dell'immagine. Dall'abstract: "matching performance improves significantly when acoustic references are available." (p. 3), mentre "relying solely on V-to-A information leads to substantially poorer performance" (p. 3). Le medie di risposte giuste (caso 25%) sono: solo immagine → suono 0,46; suono → suono 0,63; immagine e suono → suono 0,67; suono → immagine 0,51 (Tabella 1, p. 36). Secondo l'autrice, "auditory references provide a perceptually stable baseline for reverberation- and space-related judgments, whereas visual references lead to weaker and less reliable judgments." (p. 37). Aggiungere l'immagine al suono non cambia molto: "visual information added on top of an auditory reference does not substantially modify the listener’s perceptual strategy." (p. 37). Con la PCA sui parametri delle stanze, la prima componente spiega il 71,4% (p. 38) ed è l'asse "’Reverberance versus Clarity.’" (p. 38); è questa componente, e non la seconda, che si lega alla confusione fra stanze (p. 38).

## Cosa citare (e dove nella mia tesi)
- **In VR si giudica su un'attesa.** "In VR, users can only compare an acoustics rendering to the visual scene, and make judgments based on expectations of the acoustics of the environment." (p. 8). → §6.4: con un'immagine, chi ascolta confronta il suono con la sala che si aspetta, non con una sala vera. È il vincolo dell'immagine detto in termini di percezione.
- **L'immagine sola aiuta poco a scegliere la sala.** Solo immagine → suono: 0,46 di risposte giuste contro 0,63 con un riferimento sonoro (p. 36); la differenza è significativa dopo la correzione di Holm (p = 0,0154; immagine e suono contro sola immagine p = 0,0018; Tabella 2, p. 37). → §6.4: l'immagine fissa un quadro largo ma non una sala precisa. Il compositore ha margine nel riverbero anche quando la sala si vede.
- **Grandezza dall'occhio, distanza dall'orecchio.** Nella rassegna, per lo studio di Maempel: "the perception of room size primarily relied on visual information, while the perception of sound source distance mainly depended on auditory cues." (p. 13). → §6.4, con [[maempel2017virtual]]: divide il lavoro fra immagine e suono. La distanza resta al suono anche quando l'immagine c'è.
- **Che cosa usano gli ascoltatori.** "Time-related indicators, such as reverberation time, echo and delay, are the most frequently cited factors" (p. 35); poi distanza e rapporto fra suono diretto e riverbero (p. 35). → §6.2 e §5.8: le stesse grandezze che una risposta all'impulso porta nel suono quando si convolve un luogo.
- **Chi emette il suono conta poco.** Cambiare la sorgente vista (altoparlante o avatar) pesa poco: "the perceptual impact of sound-source identity (avatar vs. loudspeaker) is weak compared with the influence of modality structure." (p. 37). → §6.4: su questo punto la tesi si contraddice (vedi i limiti); va citata con cautela.
- **Una pista per il suono non vocale.** "Transient signals such as footsteps may more effectively convey the early reflection and reverberation time information of space" (p. 42). È un'ipotesi, non un risultato. → §6.4: nella musica applicata i suoni brevi (passi, colpi, attacchi) potrebbero dire la sala meglio della voce. Utile come domanda per il lavoro di Greenwich.

## Metodo riusabile
- La catena di misura e resa (pp. 19-25): microfono SoundField in formato B a 1,65 m, due altoparlanti a 2 m (uno davanti, uno di lato), tre sweep da 5 s; SDM per stimare le direzioni; risposta portata al terzo ordine Ambisonics; convoluzione in tempo reale con mcfx e decodifica binaurale con AmbiBIN di SPARTA, con il tracciamento della testa via OSC. È una catena vicina a quella che servirà nel cap. 6 per imprimere un luogo nel suono.
- Il compito a quattro scelte forzate (4AFC) con riferimento e bersaglio da direzioni diverse (pp. 28-30): un modo semplice per chiedere "è la stessa sala?" senza chiedere un giudizio di gusto. Si può adattare al §5.7 o a D3 (§5.8).
- La PCA sui parametri ISO 3382 per bande d'ottava (T20, EDT, C80, DRR) e il confronto fra distanza acustica e distanza percepita (pp. 37-41).

## Come si collega al mio lavoro
Il cap. 6 chiede che cosa cambia quando c'è un'immagine. Questa tesi dà una risposta dal lato della percezione: l'immagine di una stanza non basta a scegliere il suono di quella stanza. Chi guarda si fa un'attesa (p. 8), ma l'attesa è larga. Per il §6.4 ne viene un argomento: il vincolo dell'immagine è forte sulla direzione e sul fronte, debole sulla sala. Lascia spazio a un riverbero composto, anche diverso dalla sala che si vede, purché resti dentro l'attesa. È un punto vicino a [[knighthill2019sonic]] (le risposte all'impulso del set) e a [[knighthill2020]] (lo spazio audiovisivo come spazio unico). Per il §6.2 la catena di misura mostra come un luogo entra nel suono con la SRIR. Per il §5.8 (D3) i risultati dicono che le sale si separano lungo un asse solo, riverbero contro chiarezza; con [[kuusinen2011perception]] è il secondo lavoro del gruppo di Lokki nelle note.

## Gap / limiti (spazio che lascio io)
- **Una contraddizione interna.** L'abstract dice che "inconsistent source vision does not significantly undermine perceptual consistency." (p. 3). La conclusione dice il contrario: "the presence of incongruent source visuals (e.g., a loudspeaker paired with an avatar-based acoustic signature) can disrupt perceptual consistency" (p. 42). I dati (0,67 contro 0,63, p = 0,6485, p. 37) sostengono l'abstract. Nel testo della tesi conviene citare il risultato della Tabella 2, non la frase della conclusione.
- Altre sviste: a p. 37 il testo parla di V-to-A contro A-to-A dove la tabella confronta V-to-A e A-to-V; a p. 35 compaiono "17 people (75%)" su 20 e "23 participants".
- Solo voce parlata, sorgente fissa a 2 m, immagini ferme. Nessuna musica, nessun movimento, nessun montaggio.
- I partecipanti sono quasi tutti del laboratorio di acustica (p. 35): ascoltatori esperti.
- L'autrice stessa ammette che l'analisi descrittiva "cannot, by itself, disentangle the effects of the test conditions or isolate the specific acoustic features that participants utilized to identify the room acoustics." (p. 34).
- Nessuna domanda sul senso: si chiede quale sala, non che cosa la sala fa a ciò che si vede. È lo spazio del §6.4.

## Bibliografia utile da inseguire
- Neidhardt, Schneiderwind e Klein 2022, rassegna sull'abbinamento dell'acustica nella realtà aumentata (rif. [4]); già in `tesi.bib` come `neidhardt2022perceptual`.
- Meyer-Kahlen et al. 2025, Forum Acusticum, V-to-A contro AV-to-A (rif. [7]): lo studio da cui la tesi parte.
- Frank e Perinovic 2022, AudioMostly, grandezza della sala, distanza e orientamento in VR (rif. [5]).
- Burnett et al. 2023, I3DA, attese sui parametri acustici in VR (rif. [6]).
- Gil-Carvajal et al. 2016, *Scientific Reports*, ascolto spaziale con segnali di sala incongruenti (rif. [3], DOI dato nel testo: da verificare con `cerca` prima di usarlo).
- Larsson et al. 2007, presenza e integrazione audiovisiva (rif. [2]).
- Tervo et al. 2013, il metodo SDM (rif. [9]).

## Note dell'agente (27 dic 2026, pomeriggio)
Letta per intero dal PDF di Aaltodoc (testo estratto con pdftotext): abstract, cap. 1-5; bibliografia scorsa. Tutte le citazioni sono state controllate sul testo estratto, con la pagina. Nessun DOI (`accademico.py cerca` dà "DOI —"), quindi il testo non entra in `tesi.bib`. Era fra le "Fonti da verificare" del digest del 27 dic 2026 (per il §6.4).
