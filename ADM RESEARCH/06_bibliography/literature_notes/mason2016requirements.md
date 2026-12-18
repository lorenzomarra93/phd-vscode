---
title: "D4.1: Requirements for Representation, Archiving and Provision of Object-based Audio"
authors: "Mason, Andrew; Meier, Michael; Füg, Simone; Silzle, Andreas"
year: 2016
venue: "Progetto ORPHEUS (H2020, GA 687645), deliverable D4.1, v1.4, 17 giugno 2016, Zenodo, doi:10.5281/zenodo.845333"
citekey: mason2016requirements
strand: [standard]
tags: [ADM, object-based, renderer-agnostic]
status: letto
pdf: "https://zenodo.org/record/845334/files/Orpheus-D4.1_Requirements%20for%20representation%2C%20archiving%20and%20provision%20of%20object-based%20audio.pdf (accesso aperto, CC BY-NC-ND 3.0). Letto per intero l'11 dic 2026, 30 pagine"
related: ["[[lemouton2020]]", "[[boutard2020]]", "[[cross2023]]"]
---

# Mason et al. 2016, requisiti ORPHEUS per rappresentare, archiviare e distribuire l'audio a oggetti

*Nota dell'agente (11 dic 2026, giro del mattino, modulo B).*

Nota sugli autori: il frontespizio indica Andreas Silzle (Fraunhofer) come curatore principale ("Lead editor") e Mason (BBC), Meier (IRT), Füg e Silzle come autori (p. 1). La chiave `mason2016requirements` segue l'ordine degli autori. Il testo è un rapporto di progetto, non un articolo con revisione paritaria.

## In una frase
Il rapporto elenca i requisiti per i formati di file e di streaming dell'audio a oggetti nella catena di una radio (dalla registrazione all'ascoltatore) e indica ADM in BW64 come scelta di base, anche per l'archivio.

## Tesi / risultato centrale
Senza metadati non c'è audio a oggetti: "The transport of metadata therefore is crucial for representation, archiving and provision of object-based audio." (p. 11). ADM è il modello più completo e aperto (pp. 11–13). Per l'archivio il rapporto chiede un formato aperto, non proprietario, stabile e "self-documenting" (p. 16), file non compressi a 24 bit (p. 16), e che audio e metadati stiano insieme in un pacchetto di conservazione (p. 16). La combinazione BW64 più ADM (chunk `chna` e `axml`) è giudicata la più adatta (p. 17). Il file d'archivio è il formato principale da cui derivano le versioni ridotte per la distribuzione (p. 25). Le conclusioni sono una sola frase: i requisiti servono a scegliere i formati del progetto (p. 29).

## Cosa citare (e dove nella mia tesi)
- "The transport of metadata therefore is crucial for representation, archiving and provision of object-based audio." (p. 11). → §7.4: nell'audio a oggetti la scena spaziale vive nei metadati. Archiviare la scena vuol dire archiviare i metadati.
- Requisiti del file d'archivio: "An archive file should be self-documenting and self-containing" (p. 16). Tra i metadati tecnici elenca impostazioni delle macchine, "technical adjustments applied to the audio", proprietà e "description of any signal processing" (p. 16). → §7.4: la lista copre il *come* tecnico, non il *perché*. Nessuna voce prevede le intenzioni o le regole del compositore. È il punto dove entra il registro delle decisioni (§5.5) e il livello concettuale di Boutard ([[boutard2020]]).
- "Audio essence and object-based metadata should be part of a larger preservation file/package" (p. 16). → §7.4: il pacchetto c'è già come idea. Io propongo di metterci dentro anche le regole e il registro, accanto al file ADM.
- Il sistema d'archivio dovrebbe "provide a mechanism for version control of files" (p. 16). → §5.5 e §7.4: le versioni regola, mano e caso del protocollo sono una forma di questo controllo di versione, ma applicato alle decisioni.
- "The archiving file can be seen as a kind of master format, containing the overall superset of audio data" (p. 25). → §7.4: il file ADM della pipeline del cap. 4 è il master; i render binaurali o 7.1.4 sono sottoinsiemi.
- La descrizione della scena non deve fissare l'impianto: "The reproduction system itself should not be specified in the scene description." (p. 15). → §7.3, tema D: è la promessa dell'indipendenza dall'impianto, scritta come requisito di formato.
- Elenco dei parametri ADM degli oggetti: posizione, guadagno, estensione, divergenza, diffusione, `channelLock`, `jumpPosition` con `interpolationLength`, `screenEdgeLock`, `zoneExclusion`, `screenRef`, `importance` (pp. 11–12). → §2.6: una fonte breve per dire che cosa la pipeline scrive e che cosa lascia al renderer.
- Il contenuto d'archivio esistente è quasi tutto a canali: "the majority of archived and pre-produced content is not object-based but channel-based" (p. 28). → §7.4 e §3.2: i film del corpus sono a canali (5.1, 7.1); l'analisi del cap. 3 lavora su render, non su oggetti.

## Metodo riusabile
Nessun metodo empirico. La lista dei requisiti d'archivio (pp. 15–16: formato, file, audio e oggetti, sistema) si può usare come griglia per descrivere che cosa la tesi deposita: per ogni requisito, se il pacchetto della tesi lo soddisfa e che cosa aggiunge (regole, registro, render di riferimento).

## Come si collega al mio lavoro
È la voce "audio a oggetti" della seconda lacuna del cap. 7 (mappa dell'8 dic sera): l'archivio della musica elettroacustica ([[lemouton2020]], [[boutard2020]]) e l'archivio dell'audio a oggetti non si citano a vicenda. Questo rapporto lo conferma dall'altro lato. Parla di archivio solo in termini di broadcast: qualità, formati aperti, metadati tecnici, integrità, versioni. Non nomina compositori, opere o prassi esecutiva. Lemouton e Boutard, al contrario, parlano di opere e di sapere degli esecutori ma non di ADM. Per il §7.4 la mossa è unire i due lati: i metadati ADM sono già una notazione della parte spaziale (come i pentagrammi di [[cross2023]]), e il pacchetto di conservazione chiesto qui (p. 16) è il posto naturale per il registro delle decisioni.

## Gap / limiti (spazio che lascio io)
- I requisiti d'archivio sono tecnici. Non c'è il livello concettuale: chi ha deciso, con quale regola, con quali correzioni a mano.
- È un documento del 2016, scritto prima delle versioni successive di ADM (serial ADM è citato come "under development", p. 20) e prima della diffusione di Atmos nella musica. Va citato come testimonianza dei requisiti di allora, non come stato dell'arte.
- Il contesto è la radio pubblica (BBC, BR, IRT): personalizzazione, lingue, sport. Il cinema e la musica d'arte restano fuori.
- Gran parte del testo (sez. 4–5) riguarda lo streaming e le reti audio su IP (AVB, AES67, Ravenna) e non serve alla tesi.

## Bibliografia utile da inseguire
ITU-R BS.2076 (ADM), BS.2088 (BW64) e il rapporto BS.2388 sulle linee guida d'uso (p. 11, rif. [1], [3], [4]); EBU Tech 3364 (rif. [2]); Füg et al. 2014, metadati per l'audio a oggetti interattivo, 137ª AES Convention (rif. [12]).
