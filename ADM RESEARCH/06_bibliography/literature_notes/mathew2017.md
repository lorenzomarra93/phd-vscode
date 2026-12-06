---
title: "Survey and Implications for the Design of New 3D Audio Authoring Tools"
authors: "Mathew, Justin D.; Huot, Stéphane; Katz, Brian F. G."
year: 2017
venue: "Journal on Multimodal User Interfaces 11(3): 277–287"
citekey: mathew2017survey
strand: [standard, compositivo]
tags: [spatialization-tools, mixing-practice]
status: letto
pdf: "versione d'autore aperta: https://hal.inria.fr/hal-01517188/document. Letta per intero il 6 dic 2026 (12 pp.). Le pagine sotto sono quelle della versione d'autore (1–12), non della rivista (277–287)."
related: ["[[garcia2015]]", "[[peters2012]]", "[[dobos_spatialcomp]]"]
---

# Mathew, Huot e Katz 2017, come lavora chi produce audio 3D

*Nota dell'agente (6 dic 2026, giro del pomeriggio, coda di riserva §11.1). Voce entrata oggi dai citanti di Garcia et al. 2015. Serve a §2.6 e a §4.1: dà numeri e parole di 48 professionisti sul lavoro manuale dello spazio.*

## In una frase
Un questionario online a 48 professionisti dell'audio spaziale (compositori, fonici, designer, ricercatori) su strumenti, metodi e limiti; ne escono quattro limiti degli strumenti e tre compiti di base (definire lo spazio di resa, creare e manipolare gli oggetti, usare il riscontro).

## Tesi / risultato centrale
Gli strumenti per l'audio 3D sono poco sviluppati e costringono a soluzioni improvvisate: "many of these user interfaces are underdeveloped with limited functionality, forcing users to resort to ad hoc solutions with other tools or programming languages" (p. 1). I partecipanti sono 48, 47 uomini e una donna, il 70,8 % con più di cinque anni di esperienza; il 58,3 % si dichiara compositore (p. 5). Non c'è un metodo comune per comporre le traiettorie: "there is not a consistent method in trajectory composition and edition" (p. 8).

## Cosa citare (e dove nella mia tesi)
- **Il lavoro a mano è lento.** Un partecipante: il "process to define source trajectories is very time consuming and not very intuitive" (P11, p. 8); un altro: le scene dinamiche richiedono di inserire i cambiamenti "in a somewhat unintuitive manner by hand" (P36, p. 8). → §4.1: appoggio con dati alla frase sulla via manuale (obiezione 1/12-6 del valutatore), più solido dell'ipotesi.
- **Le traiettorie si fanno con figure fisse.** Fra le figure predefinite, il cerchio in azimut (64,6 %) e la linea (56,3 %) (p. 8). → §4.1 e §2.1: la geometria della traiettoria è scelta a priori, non ricavata dal materiale musicale.
- **Il quarto limite: lavori spezzati fra strumenti.** "The lack of flexibility in common production systems to integrate advanced rendering, authoring, and editing methods tailored for spatialization causes 3D audio tasks to be complex and tedious" (p. 9). Un partecipante usa le "ICST Ambisonics externals for MaxMSP" per spazializzare e Reaper per montare (p. 9). → §2.6: la pipeline della tesi (Python → ADM → Nuendo/REAPER) nasce dentro questa frammentazione; e l'ICST compare già come strumento di riferimento.
- **Il riscontro visivo non basta.** Limite 2: la resa visiva degli strumenti "not easily comprehensible due to inaccurate visual representations" (p. 7). → §2.5: il metodo della tesi deve dire come si controlla la scena (ascolto, non solo grafico).

## Metodo riusabile
Il questionario in cinque sezioni (professione; strumenti; composizione e montaggio dei parametri spaziali; notazione ed esecuzione; ascolto e controllo), con domande a scelta multipla, scala Likert e risposte libere, aperto tre mesi (p. 4). Il modulo è pubblico (nota 21). Per il cap. 3 (§3.7) può servire come modello di poche domande ai compositori e fonici di film su chi decide lo spazio della musica, accanto a Dewey et al. 2024.

## Come si collega al mio lavoro
La tesi sostiene che lo spazio, nella pratica, si decide tardi e a mano. Mathew et al. mostrano il lato degli strumenti: chi spazializza disegna traiettorie con figure fisse o automazioni, e lo fa lentamente. Il motore del cap. 4 propone il contrario: lo spazio ricavato dalla partitura, una regola invece di un disegno. Si lega a [[garcia2015]] (lo stesso problema visto dall'IRCAM, con quattro compositori), a [[peters2012]] e a [[dobos_spatialcomp]].

## Gap / limiti (spazio che lascio io)
Campione piccolo e quasi tutto maschile, reclutato in ambienti accademici; la musica per film è una piccola parte dei progetti (figura 2, p. 6). Lo studio guarda gli strumenti, non la musica: nessuna domanda sul rapporto fra spazio e materiale musicale. I risultati sono percentuali descrittive senza analisi statistica.

## Bibliografia utile da inseguire
Peters, Marentakis e McAdams 2011, *Current technologies and compositional practices for spatialization*, Computer Music Journal 35(1): 10–27 (in `tesi.bib` come `peters2011current`); Geier, Ahrens e Spors 2010, *Object-based audio reproduction and the audio scene description format*, Organised Sound 15: 219–227; Mathew, Huot e Blum 2014, *A morphological analysis of audio-objects and their control methods for 3D audio*, NIME 2014: 415–420; Gelineck e Korsgaard 2015, *An exploratory evaluation of user interfaces for 3D audio mixing*, AES 138th Convention.
