---
title: "Sustainability of Live Electronics Music: Exploring the Challenges of Technological Obsolescence through a Case Study"
authors: "Tedesco, Davide; Zavagna, Paolo"
year: 2026
venue: "Proceedings of the Sonic Practices Conference 2026, Stockholm, pp. 13-18. Senza DOI (OpenAlex lo registra senza DOI)."
citekey: tedesco2026sustainability   # provvisoria: senza DOI, non in tesi.bib
strand: [compositivo, standard]
tags: [spatialization-tools, diffusion]
status: letto
pdf: "https://www.ludvigelblaus.com/spcle-schedule/papers/tedesco_sustainability-of-live-electronics_SPC26.pdf (PDF degli atti, CC BY 3.0; scaricato il 25 dic 2026). Letto per intero il 25 dic 2026, bibliografia scorsa. Le pagine citate sono quelle stampate (pp. 13-18)."
related: ["[[bosma2005documentation]]", "[[boutard2020]]", "[[lemouton2020]]", "[[fantozzi2017tape]]", "[[mason2016requirements]]"]
---

# Tedesco e Zavagna 2026, rifare il live electronics di un'opera del 1996

*Nota dell'agente (25 dic 2026, giro del pomeriggio, modulo B). Senza DOI, non in tesi.bib. Serve al §7.4: un caso recente di ricostruzione in cui la parte spaziale (il sistema MiniTRAILS, la matrice di uscita) va ritrovata negli archivi e riscritta con strumenti aperti.*

## In una frase
Gli autori propongono un modello in tre tempi (passato, presente, futuro) per rendere eseguibile un brano con live electronics quando le macchine originali non ci sono più, e lo provano su *Il Giudizio Universale* di Claudio Ambrosini (1996), rifatto in Pure Data con Git.

## Tesi / risultato centrale
Le istruzioni del compositore sono di solito astratte, le soluzioni dei primi esecutori sono concrete. Più le istruzioni sono generiche, più l'ambiente di esecuzione resta all'interprete: "the more generic the composer’s instructions are, the more the concrete solutions for realising the performance environment (understood as the set of all the actors involved in the performance, whether human, machinic, or documentary) will be left to the discretion of the live electronics’ interpreter." (p. 13). La proposta separa due strati. Uno astratto, che descrive le elaborazioni senza legarle a macchine precise. Uno di prassi esecutiva, che cambia nel tempo (p. 14 e p. 17). La ricostruzione non copia le macchine del 1996: "This reconstruction was not conceived as a literal emulation of the original hardware and software configuration, but rather as a functional re-interpretation of it." (p. 17).

## Cosa citare (e dove nella mia tesi)
- "an abstract, process-oriented way of representing the electronic elaborations, concerned with documenting the compositional and technological intentions independently of any specific hardware or software, coexists with a performance-practice layer, which is necessarily subject to change over time" (p. 17) → §7.4: è la stessa divisione che la tesi fa fra la scena scritta nei metadati e la sua resa su un impianto. Qui viene dal live electronics, non dall'audio a oggetti.
- Su Nono: "every single performance – especially of the works with live electronics – was subject to revision, determined by numerous factors, among which the performance space should certainly be mentioned, at the very least [30]." (p. 14) → §7.4: la sala cambia il brano a ogni esecuzione. Archiviare lo spazio vuol dire archiviare anche queste revisioni, non una sola versione.
- Sul sistema di spazializzazione MiniTRAILS di Tempo Reale, nota 3: "designed specifically for the demands of theatrical productions requiring precise, repeatable spatial movement of sound sources." (p. 15) → §7.4: un esempio storico di movimento spaziale scritto per essere ripetuto. Gli script ora sono aperti nel repository dell'opera.
- Nota 5, sui preset dei due processori di effetti: "The presets for both of the processors were never found in the archived documentation of all the visited archives." (p. 15) → §7.4: un caso concreto di decisione sonora persa perché stava solo dentro una macchina.
- Sulla matrice di uscita in Pure Data: in prova serve a cambiare in fretta il legame fra sorgenti, processi e altoparlanti; in concerto resta ferma, "keeping the routing fixed, once validated in rehearsal." (p. 16) → §7.4: la decisione spaziale si prende in sala e poi si congela. Va registrata in quel momento.

## Metodo riusabile
Git per tenere la storia di tutti i materiali dell'esecuzione (p. 15). Prove di regressione automatiche sul modello Reality Check di Puckette: si confronta l'uscita di una patch con un'uscita di riferimento salvata (p. 16). Per la tesi si potrebbe fare lo stesso con una scena ADM: rendere la scena, salvare l'uscita, ripetere dopo ogni modifica del renderer. Oggi però anche gli autori provano tutto a mano: "At present, testing is performed manually through repeated rehearsal sessions" (p. 16).

## Come si collega al mio lavoro
Si aggancia al filone archivistico del §7.4 ([[boutard2020]], [[lemouton2020]], [[fantozzi2017tape]]) e alla proposta di Bosma di descrivere le patch in modo generico ([[bosma2005documentation]]). Conferma un punto della tesi: lo strato che si conserva è quello indipendente dalle macchine. Nel live electronics è un modello astratto da scrivere a mano; in una scena a oggetti è già scritto nei metadati.

## Gap / limiti (spazio che lascio io)
Testo breve, circa cinque pagine senza la bibliografia. Il modello è descritto, non formalizzato: non dice come si scrive lo strato astratto né in quale formato. La parte spaziale è nominata (MiniTRAILS, modulo di spazializzazione, matrice di uscita) ma non analizzata: non si dice che cosa faceva lo spazio nell'opera, né come lo si è ricostruito. Mancano ascolti di confronto fra la versione del 1996 e quella nuova. La tesi fa il passo che qui manca: tratta la decisione spaziale come dato da registrare e confrontare.

## Bibliografia utile da inseguire
Bernardini e Vidolin 2005, "Sustainable Live Electroacoustic Music" (eContact! 8.3); Wetzel 2006 (Organised Sound 11); Fiordelmondo et al. 2026 (Musica/Tecnologia 20, doi:10.36253/music_tec-16867 secondo OpenAlex); Puckette 2024, "Reality Check" (ICMC); Tedesco 2026 sulla catena elettroacustica dell'opera (Musica/Tecnologia 20, in stampa); Tedesco e Zavagna 2026, panoramica sulla sostenibilità (CIM 2026, accettato); Battier 2004 (Organised Sound 9.1); Roth 2023 su *Mikrophonie I* (Contemporary Music Review 42.1).
