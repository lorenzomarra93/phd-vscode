---
title: "A survey of 3D audio through the browser: practitioner perspectives"
authors: "McArthur, A.; van Tonder, C.; Gaston-Bird, L.; Knight-Hill, A."
year: 2021
venue: "2021 Immersive and 3D Audio: from Architecture to Automotive (I3DA), IEEE. doi:10.1109/I3DA48870.2021.9610839"
citekey: mcarthur2021survey
strand: [standard]
tags: [spatialization-tools, binaural]
status: letta
pdf: "https://eprints.whiterose.ac.uk/id/eprint/187913/1/A_survey_of_3D_audio_through_the_browser_practitioner_perspectives.pdf (White Rose Research Online, Accepted Version; scaricato il 21 dic 2026). Letto per intero il 21 dic 2026. Il PDF ha una copertina del repository e poi 10 pagine senza numeri stampati: qui le pagine sono contate da 1 a partire dalla prima pagina dell'articolo (copertina esclusa). Negli atti IEEE la numerazione può essere diversa: da verificare prima di citare. Copia alternativa indicata da `aperto`: gala.gre.ac.uk/id/eprint/35842 (non aperta)."
related: ["[[knighthill2020]]", "[[knighthill2019sonic]]", "[[carpentier2015spat]]", "[[MOC_filone_compositivo]]"]
---

# McArthur et al. 2021, l'audio 3D nel browser visto da chi compone

*Nota dell'agente (21 dic 2026, pomeriggio, modulo B, capitolo 2). Prima nota su questa voce, entrata in `tesi.bib` stamattina (modulo A) per il §2.6. Due autori (McArthur e Knight-Hill) sono del gruppo SOUND/IMAGE di Greenwich, dove si svolgerà il lavoro del cap. 6. Il record del repository elenca tre autori; il PDF ne ha quattro (con Gaston-Bird), come `tesi.bib`.*

## Riferimento completo
McArthur, A., van Tonder, C., Gaston-Bird, L., & Knight-Hill, A. (2021). A survey of 3D audio through the browser: Practitioner perspectives. In *2021 Immersive and 3D Audio: from Architecture to Automotive (I3DA)*. IEEE. https://doi.org/10.1109/I3DA48870.2021.9610839

## In una frase
Una rassegna, nata da una sessione di Soundstack 2021, degli strumenti gratuiti per portare l'audio 3D dinamico nel browser (Web Audio API, librerie ambisoniche, WebRTC), giudicati da chi fa musica e arte sonora con tre criteri: utilità, facilità d'uso, supporto e documentazione.

## Tesi / risultato centrale
- **Perché.** Con la pandemia molte opere sono passate online. Il binaurale già renderizzato è immersivo ma non dinamico (senza tracciamento della testa); gli strumenti del browser possono fare di più, ma il campo sembra troppo difficile per chi non sviluppa (p. 1).
- **Tre famiglie.** Web Audio API (WAA) con Nemisindo e PlugSonic; Ambisonics con JSAmbisonics, Omnitone, HOAST, Earshot, Acoustic Atlas; WebRTC con l'API di High Fidelity (pp. 1–8). In coda Resonance Audio, bogJS (audio a oggetti nel browser) e Inviso (pp. 8–9).
- **I limiti della WAA.** Al massimo 32 canali, quindi ambisonia fino al quarto ordine; un solo set di HRTF fisso (IRCAM Listen) se non si ricompila il browser; distanza resa solo con l'attenuazione; comportamenti diversi fra browser (pp. 2–3).
- **Ambisonics.** Vantaggio di calcolo con molte sorgenti e scene che ruotano; HRTF personalizzabili; ma nel browser l'alta risoluzione (5°–7° ordine, possibile offline) arriva solo come flusso statico già renderizzato (p. 5).
- **Il metodo.** Casi di studio, interviste con altri professionisti e "initial testing comparisons between the authors" (p. 1). Per ogni strumento un elenco di vantaggi (+) e limiti (−). Nessuna prova d'ascolto, nessuna misura.
- **Conclusione pratica.** Cinque consigli: file piccoli, un browser principale, non sottovalutare lo sviluppo web, dimensionare il server, investire in una prova realistica (p. 9).

## Cosa citare (e dove nella mia tesi)
Citazioni copiate dal testo estratto; pagine contate come detto nel campo `pdf`.
- "The current range of possible acoustic results may be too unclear to justify the learning curve." (p. 1, abstract) → §2.6: è il costo d'ingresso degli strumenti per chi compone. Utile per dire perché la tesi tiene strumenti comuni (REAPER, Nuendo, Max, Python) e non piattaforme web.
- "Most practitioners have an intermediate level of technical knowledge if working with spatial sound." (p. 2) → §2.6: un'osservazione degli autori, non un dato di indagine. Citarla come giudizio di chi lavora nel campo.
- La distanza nella WAA: "distance modelling is limited to attenuation and does not account for spectral changes, which is limiting" (p. 2) → §2.6 e cap. 5: un esempio concreto di renderer che riduce la distanza al volume. Il cap. 5 lega invece distanza e timbro.
- "WAA currently specifies a maximum channel count of 32, which constrains reproduction of multitrack signals." (p. 2) → §2.6: il dato è del 2021; prima di citarlo, verificare se vale ancora.
- Su Nemisindo: "professional sound designers require a specific workflow, seamless integration with a DAW, and the ability to insert sounds at specific timecodes" (p. 3) → §2.6 e cap. 3: per il suono del film il lavoro passa dalla DAW e dal timecode. È la stessa ragione per cui la pipeline della tesi parla con Nuendo via ADM-OSC e MIDI Time Code (§4.6).
- "Object based audio affords personalized, scalable, immersive audio through the browser." (p. 9) → §2.2: una frase di passaggio su bogJS, non un risultato. Per l'audio a oggetti nel browser la fonte vera è Pike, Taylour e Melchior 2015 (WAC), che gli autori citano [6].

## Metodo riusabile
I tre criteri (utilità come numero di ostacoli superati e varietà d'uso; facilità per chi non è specialista; supporto e documentazione oltre la vita del progetto, pp. 1–2) sono una griglia semplice per il §2.6: si può usare per motivare la scelta degli strumenti della tesi (ADM, ADM-OSC, REAPER, Max, FluCoMa) con le stesse tre domande. La griglia a "+" e "−" è un formato chiaro per la tabella degli strumenti.

## Come si collega al mio lavoro
- **§2.6.** È una mappa degli strumenti di un ambiente che la tesi non usa (il browser). Serve a delimitare: la tesi scrive posizioni come metadati ADM e le manda a un renderer in DAW; la distribuzione web resta fuori. Un paragrafo dei limiti (§2.7 o §4.8) può dirlo con questa fonte.
- **Cap. 6 e Greenwich.** McArthur e Knight-Hill sono del gruppo SOUND/IMAGE; il testo mostra l'attenzione del gruppo per gli strumenti e per chi compone. Leggerlo insieme a [[knighthill2020]] e [[knighthill2019sonic]], che invece trattano lo spazio audiovisivo.
- **Binaurale.** I richiami sulle HRTF non individuali e sul tracciamento della testa (p. 2, con Stitt et al. 2016) toccano l'ascolto in cuffia del cap. 4 (§4.8). Qui sono solo richiami: per il punto percettivo usare le fonti già in `tesi.bib` (Wenzel et al. 1993, Oberem et al. 2020).

## Gap / limiti (spazio che lascio io)
- Nessuna valutazione d'ascolto e nessuna misura: i giudizi (+/−) sono degli autori e degli sviluppatori sentiti. Gli autori stessi dicono che la rassegna non è completa (p. 1).
- Fotografia del 2021: High Fidelity, Acoustic Atlas 2.0 ("anticipated summer 2021", p. 8) e i limiti della WAA possono essere cambiati.
- Qualche incoerenza nella versione accettata: per Earshot prima "up to 3OA (16 channels)" (p. 6), poi il flusso web è "constrained to 4OA" (p. 7); due paragrafi ripetuti (WAA, p. 2; Earshot, pp. 6–7). Nel riferimento [6] (Pike et al.) l'anno è scritto sia 2015 sia 2010.
- Lo spazio è trattato come resa (rendering, HRTF, ordine ambisonico), mai come scrittura: nessuno strumento lega le posizioni a una partitura o a una regola. È lo spazio che occupa la tesi.

## Bibliografia utile da inseguire
- Pike, C., Taylour, P., & Melchior, F. (2015). Delivering object-based 3D audio using the Web Audio API and the Audio Definition Model. *1st Web Audio Conference (WAC-2015)*. ADM nel browser, per §2.2 e §2.6.
- Carpentier, T. (2015). Binaural synthesis with the Web Audio API. *1st Web Audio Conference*. Le HRTF della WAA.
- Politis, A., & Poirier-Quinot, D. (2016). JSAmbisonics: A Web Audio library for interactive spatial sound processing on the web. *Interactive Audio Systems Symposium*.
- Deppisch, T., Meyer-Kahlen, N., Hofer, B., Latka, T., & Zernicki, T. (2020). HOAST: A Higher-Order Ambisonics Streaming Platform. *AES Engineering Brief*.
- Çamcı, A., Lee, K., Roberts, C. J., & Forbes, A. G. (2017). INVISO: A cross-platform user interface for creating virtual sonic environments. *UIST 2017*, pp. 507–518.
- Stitt, P., Hendrickx, E., Messonnier, J.-C., & Katz, B. F. G. (2016). The role of head tracking in binaural rendering. *29th Tonmeistertagung*.
