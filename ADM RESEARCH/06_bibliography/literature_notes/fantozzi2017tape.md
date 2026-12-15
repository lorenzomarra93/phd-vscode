---
title: "Tape music archives: from preservation to access"
authors: "Fantozzi, Carlo; Bressan, Federica; Pretto, Niccolò; Canazza, Sergio"
year: 2017
venue: "International Journal on Digital Libraries 18(3): 233–249, doi:10.1007/s00799-017-0208-8"
citekey: fantozzi2017tape
strand: [standard, compositivo]
tags: [spatialization-tools, binaural]
status: letta
pdf: "https://zenodo.org/record/2604656 (file 2018_fantozziEtAl_JDL.pdf: è la versione pubblicata Springer, con la paginazione della rivista, pp. 233–249). Letto per intero il 15 dic 2026; bibliografia e tabella 7 (risposte numeriche) scorse."
related: ["[[lemouton2020]]", "[[boutard2020]]", "[[mason2016requirements]]", "[[bresson2011representation]]", "[[cross2023]]", "[[kendall2010]]"]
---

# Fantozzi, Bressan, Pretto e Canazza 2017, archivi di musica su nastro

*Nota dell'agente (15 dic 2026, giro della sera, coda di riserva).* Il gruppo del Centro di Sonologia Computazionale di Padova descrive tutto il percorso dell'archivio di musica su nastro: chimica del nastro, trasferimento in digitale, metadati, accesso con due applicazioni (REMIND su tablet, REWIND sul web) e una valutazione con 20 professionisti.

## In una frase
La conservazione della musica su nastro non coincide con la digitalizzazione: bisogna trasmettere anche il supporto, la storia del documento e le tracce del lavoro del compositore, e i metadati sono l'unico modo per farlo quando il supporto non c'è più.

## Tesi / risultato centrale
Nella musica su nastro l'opera e il mezzo sono legati: "the musical works are indissolubly linked to the production systems" (p. 234). Il nastro porta tagli, giunte e annotazioni; la partitura spesso manca; il compositore sfruttava i limiti della macchina (p. 234). Durante il trasferimento "the history of the transmission of the document may be violated, and the documentary unity can be broken" (p. 235); per questo ogni intervento va documentato. I metadati diventano centrali: "Maintaining the reliance on the physical carrier is simply a poor metadata strategy." (p. 238). Il gruppo filma le testine durante il trasferimento, per catturare i segni del lavoro sul nastro (p. 239). L'accesso deve essere fedele in tre dimensioni: audio, interazione con la macchina, metadati e informazioni di contesto (p. 240). Ma la fedeltà va applicata "in a sensible way" (p. 240): per esempio lo studioso deve poter riassegnare le tracce di un nastro quadrifonico alle uscite (p. 241). Nella valutazione, 20 professionisti (8 compositori elettronici, 12 musicologi) giudicano bene REMIND, ma "were eager to compromise fidelity for comfort" (p. 246) e chiedono più metadati sull'attrezzatura e sui difetti.

## Cosa citare (e dove nella mia tesi)
- "Metadata are key because they are the only way to retrieve and give a correct interpretation of data that lacks physical existence." (p. 238). → §7.4: un file ADM è nato digitale, non ha un nastro dietro. I metadati e il registro delle decisioni sono tutto quello che resta della scena spaziale.
- "Maintaining the reliance on the physical carrier is simply a poor metadata strategy." (p. 238). → §7.4: l'equivalente nel mio lavoro è affidarsi allo studio, all'impianto o alla memoria di chi ha mixato. Il registro delle decisioni serve a non dipendere da questi.
- La registrazione video è consigliata dove "the line between the artifact (carrier) and the content is blurred (e.g., tape music compositions, where the audio on the tape is almost as important as the evidence of the compositional process introduced by the composer himself on the tape, like splits, text)." (p. 239). → §7.4 e §7.5: anche qui il processo conta quanto il risultato. Nella tesi la traccia del processo sono le regole e le loro correzioni (sbozzatura e rifinitura), non le giunte.
- Fra i principi della conservazione, "a careful documentation of all measures employed and of each manipulation applied (ensure reversibility)" (p. 235). → §7.4: il registro delle correzioni alle regole ha la stessa funzione; permette di tornare a una versione precedente della scena.
- La distinzione fra "metadata" (informazione ricavabile dal segnale) e "contextual information" (materiali di contorno, come le annotazioni sul supporto) (p. 240). → §7.4: le posizioni ADM stanno vicino ai primi; le regole e le loro ragioni sono "contextual information". I requisiti ORPHEUS ([[mason2016requirements]]) coprono solo la prima metà.
- Alcuni documenti quadrifonici hanno subito "notable errors during transfer" per documentazione mancante (p. 241). → §7.4: lo spazio è la parte che si perde per prima quando mancano i metadati.
- REMIND rende la scena quadrifonica su due canali in cuffia con quattro indizi (ITD, ILD, intensità, rapporto diretto/riverbero) (p. 242). → §7.3: anche l'archivio ascolta lo spazio attraverso un altro impianto. La scena salvata è indipendente dall'impianto, il suo ascolto no.

## Metodo riusabile
Due idee. (1) Le tre famiglie di metadati per ogni documento: informazioni generali, informazioni sul contenuto audio e sul trasferimento, descrizione del supporto originale (p. 240). Si possono adattare al corpus annotato del §7.4: identità della scena, dati tecnici del render (layout, renderer, versione), regole e decisioni. (2) Un file XML per documento, in una cartella con i media (p. 242): un modello semplice per pubblicare il corpus.

## Come si collega al mio lavoro
È la voce del filone 4 della mappa del cap. 7 che viene dall'Italia e dal lato degli ingegneri. Dice con [[lemouton2020]] che il sapere su come suona un'opera elettroacustica rischia di perdersi, e con [[boutard2020]] che la conservazione va oltre il bit. Aggiunge due cose: il legame stretto fra opera e macchina, e il principio che i metadati devono bastare quando il supporto non c'è. Per il §7.4 il passaggio è diretto. Nella musica su nastro il processo compositivo resta inciso sul supporto; nell'audio a oggetti non c'è supporto, quindi il processo resta solo se qualcuno lo scrive. Il registro delle decisioni e i metadati ADM sono questa scrittura. Come [[bresson2011representation]] e [[mason2016requirements]], il testo salva il risultato e il contesto, non la regola che ha prodotto il risultato.

## Gap / limiti (spazio che lascio io)
- Lo spazio compare solo come numero di tracce (da 1 a 24) e come quadrifonia da riassegnare (pp. 240–242). Nessuna parola su posizioni, traiettorie o intenzioni spaziali.
- Solo supporti analogici e loro copie: nessun documento nato digitale, nessun audio a oggetti.
- Le intenzioni del compositore entrano solo come tracce fisiche (giunte, scritte), non come regole o ragioni. Qui la tesi aggiunge il registro delle decisioni spaziali come archivio del processo.
- La valutazione riguarda l'interfaccia (14 domande), non la qualità del trasferimento o dell'ascolto.

## Bibliografia utile da inseguire
DOI letti nella bibliografia del testo, da verificare con `aggiungi` prima dell'uso: Bonardi e Barthélemy 2008, conservare il live electronics (10.1145/1367080.1367086, già fra le voci "ancora fuori" della mappa del cap. 7); Bressan e Canazza 2013, approccio sistemico alla conservazione dei documenti audio (10.1155/2013/489515); Canazza e Dattolo 2009, modello ipermediale per l'informazione nei documenti audio (*JNMR* 38(4), 10.1080/09298210903388947); Canazza, Fantozzi e Pretto 2015, accesso alla musica su nastro da mobile (10.1145/2808200). Senza DOI: Storm 1980 sugli standard di ri-registrazione; Novati e Dack 2012 sullo Studio di Fonologia.
