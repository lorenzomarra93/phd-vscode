---
title: "Local consonance and the relationship between timbre and scale"
authors: "Sethares, W. A."
year: 1993
venue: "Journal of the Acoustical Society of America 94(3), Pt. 1: 1218–1228"
citekey: sethares_consonance
strand: [percettivo, compositivo]
tags: [spectral-descriptors, rules-as-composition]
status: letto
pdf: "scansione JASA ospitata dall'autore: https://sethares.engr.wisc.edu/paperspdf/consonance.pdf (11 pp., pagine della rivista 1218–1228, solo immagini, letta a vista pagina per pagina). Letto per intero il 9 dic 2026."
related: ["[[MOC_percettivo]]", "[[MOC_filone_compositivo]]"]
---

# Sethares 1993, la dissonanza dipende dal timbro

*Nota dell'agente (9 dic 2026, giro del pomeriggio). Voce `citata` di `tesi.bib`, capitolo 4. Letta per l'obiezione del valutatore 9/12-1 (§4.3: la tensione t come media sulle coppie).*

## In una frase
Sethares mette in formula le curve di Plomp e Levelt, calcola la dissonanza di un suono complesso come somma delle dissonanze fra tutte le coppie di parziali, e mostra che gli intervalli consonanti dipendono dallo spettro: a ogni timbro la sua scala, e a ogni scala i suoi timbri.

## Tesi / risultato centrale
La dissonanza fra due sinusoidi è un modello a due esponenziali della loro differenza di frequenza, d(x) = e^(−ax) − e^(−bx), con a = 3,5 e b = 5,75 (eq. 1, p. 1219). La differenza di frequenza viene scalata secondo la frequenza più bassa, così la curva si sposta e si allarga con il registro (eq. 2–3, p. 1219; d* = 0,24, s1 = 0,021, s2 = 19, p. 1220). Il peso di ogni coppia è il prodotto delle due ampiezze (eq. 4, p. 1220). La dissonanza di un timbro è la somma su tutte le coppie di parziali (eq. 5, p. 1220). Quella di un intervallo somma la dissonanza interna delle due note e quella di tutte le coppie incrociate (eq. 6, p. 1220).

Gli intervalli consonanti cadono nei minimi locali della curva di dissonanza, cioè dove le parziali di due note coincidono (principio di consonanza locale, p. 1220; teoremi 2 e 4, pp. 1221–1222). Con un timbro armonico i minimi cadono sui rapporti giusti 1:1, 2:1, 3:2, 4:3, 5:4, 5:3 (p. 1220, tab. I). Con timbri stirati o compressi l'ottava vera diventa dissonante e la "pseudo-ottava" consonante (p. 1223, fig. 7). Seguono una scala per la trave libera (p. 1223), una per un timbro FM (p. 1224) e, al contrario, la ricerca di timbri adatti a una scala data con un algoritmo genetico (pp. 1224–1225) o con timbri "indotti" dalla scala a 10 note uguali (pp. 1225–1226). Le prove d'ascolto sono solo informali (p. 1227).

## Cosa citare (e dove nella mia tesi)
- "Assuming that the total dissonance between two complex tones is the sum of the dissonances of all the sinusoidal components leads to the curve in Fig. 3 (see Ref. 4 for an alternate method of combining the sinusoidal dissonance curves)." (p. 1218). → §4.3, obiezione 9/12-1. Il rimando 4 è Kameoka e Kuriyagawa (JASA 45).
- "The dissonance of any timbre F can be calculated as the sum of the dissonances of all pairs of partials" (p. 1220), seguito dall'eq. 5. → §4.3, obiezione 9/12-1.
- "Thus Eq. (5) can be used directly to calculate the dissonance between intervals (and chords) as well as the dissonance of isolated timbres." (p. 1220). → §4.3: la stessa somma vale anche per gli accordi.
- "The form of Eq. (4) ensures that softer components contribute less to the total dissonance measure than those with larger amplitudes." (p. 1220). → §4.3: nella misura di Sethares la dinamica pesa sulla dissonanza; nella tesi tensione (R1) e dinamica (R2) sono separate.
- "all dissonance curves are normalized so that the largest value occurs at unity." (didascalia fig. 3, p. 1219). → §4.3: la normalizzazione riguarda il grafico di una curva, non la misura; non è una media sulle coppie.
- "Note that the shape of the dissonance curve is highly dependent on the frequencies (and amplitudes) of the components of the timbre." (p. 1220). → §4.3, §4.8: una tabella fissa di pesi per classe d'intervallo presuppone un timbro armonico.
- "A tuba and a piccolo may play together without fear of dissonance." (p. 1226). Il teorema 1 dice che la dissonanza cala quando l'intervallo cresce molto (p. 1220). → §4.3: per Sethares il registro conta, per le classi d'intervallo no.
- "Thus qualitatively, dissonance calculations using harmonic timbres agree with musical experience and expectations." (p. 1220). → §4.3: giustifica una tabella di pesi solo per timbri armonici.
- "Such informal tests cannot be taken too seriously" (p. 1227). → §4.8: anche il modello di riferimento non ha una validazione percettiva propria.

## Metodo riusabile
L'eq. 6 (p. 1220) si può calcolare direttamente sugli accordi della partitura, con un timbro armonico standard (7 parziali, ampiezze che calano di 0,88 per parziale, fig. 2, p. 1219). Darebbe una "tensione di controllo" che dipende da registro, raddoppi e dinamica, da confrontare con t della tabella 4.1 sugli stessi dodici accordi. Il calcolo è breve e non chiede scelte musicali.

## Come si collega al mio lavoro
La tensione t della tesi è un descrittore simbolico: classi d'intervallo, pesi fissi, media sulle coppie di note. Sethares è un descrittore acustico: coppie di parziali, frequenze vere, somma pesata dalle ampiezze. Le due misure concordano sull'ordine degli intervalli per timbri armonici (p. 1220), ma non sul comportamento con la densità e con il registro. Con [[MOC_percettivo]]: la dissonanza sensoriale è una proprietà dello spettro, non solo dell'intervallo scritto.

## Gap / limiti (spazio che lascio io)
Solo dissonanza sensoriale (asprezza), statica, nessun contesto armonico; l'autore stesso dice che la consonanza "is not the whole story" (p. 1220). Le ampiezze non sono pesate con le curve di Fletcher e Munson (p. 1226). Vale per frequenze e ampiezze "ragionevoli" (p. 1226). Le parziali devono fondersi in un suono unico (p. 1227). Nessuna prova d'ascolto controllata, solo test informali con colleghi e amici (p. 1227). Nessuna parola sullo spazio.

## Bibliografia utile da inseguire
Plomp e Levelt 1965 (JASA 38, `plomp1965tonal`); Kameoka e Kuriyagawa (JASA 45, rif. 4, l'altro modo di combinare le coppie); Sethares, "Relating Timbre and Scale", Exp. Musical Instrum. 9(1), 1993 (rif. 10, versione non matematica); Mathews e Pierce 1980 (timbri non armonici); Pierce 1966.

## Per l'obiezione 9/12-1
- **Esito: Sethares SOMMA, non fa la media.** La dissonanza di un timbro è D_F = ½ Σ_i Σ_j d(f_i, f_j, v_i, v_j) su tutte le coppie di parziali (eq. 5, p. 1220). Quella di un intervallo è D_F(α) = D_F + D_αF + Σ_i Σ_j d(f_i, αf_j, v_i, v_j) (eq. 6, p. 1220). La regola è già detta per due suoni complessi nell'introduzione (p. 1218). Non c'è nessuna divisione per il numero di coppie.
- **La densità fa crescere la dissonanza.** Ogni termine d è non negativo, quindi aggiungere note o parziali aggiunge termini. Sethares non lo scrive come regola sulla densità, ma segue dalla formula; l'eq. 5 vale anche per gli accordi (p. 1220). Il valutatore ha ragione sul modello di Sethares.
- **Le ampiezze moltiplicano.** Peso della coppia v12 = v1·v2 (eq. 4, p. 1220): parziali più forti, più dissonanza.
- **Il registro conta.** La differenza di frequenza è scalata da s = d*/(s1·f1 + s2) (eq. 3, p. 1219): lo stesso intervallo non ha la stessa asprezza in ogni registro (curve per basi diverse, fig. 1, p. 1219). Gli intervalli grandi tendono a zero (teorema 1b, p. 1220; tuba e ottavino, p. 1226). Le classi d'intervallo della tesi, che riducono all'ottava, perdono questa informazione.
- **Il timbro conta.** I minimi, cioè gli intervalli consonanti, dipendono dalle parziali (p. 1220); con timbri non armonici l'ottava può diventare dissonante (p. 1223). Una tabella fissa di pesi vale solo con un timbro armonico implicito.
- **Unica normalizzazione nel testo:** ogni curva è riscalata perché il suo massimo valga 1 (fig. 3, p. 1219). È una scelta di grafico, su una curva in funzione dell'intervallo, non una media sulle coppie.
- **Per le vie della risposta.** La via B (somma con tetto) ha appoggio diretto in Sethares 1993, eq. 5–6, p. 1220. La via C (tenere la media) resta possibile, ma va detta come scelta diversa dalle misure di asprezza, non come loro applicazione. Il rimando di Sethares a un "alternate method" di combinazione (Kameoka e Kuriyagawa, rif. 4, p. 1218) non è stato verificato: da leggere prima di dire che "tutte" le misure sommano.

## Per la tesi
- §4.3: citare l'eq. 5 (p. 1220) per dire con precisione che cosa fa una misura di asprezza, e dichiarare se t la segue (somma) o se ne distacca (media).
- §4.3, §4.8: registro e timbro entrano nella misura di Sethares e non in t; con orchestre e timbri non armonici la tabella 4.1 è un'approssimazione.
- §4.6: l'eq. 6 offre un controllo indipendente sui dodici accordi (vedi "Metodo riusabile").
