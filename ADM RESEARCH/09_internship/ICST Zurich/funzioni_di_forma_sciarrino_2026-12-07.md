# Funzioni di forma dalle figure di Sciarrino (7 dicembre 2026)

Proposta, **non decisa**. Nasce da una prova del plugin v2.2 in REAPER. Lorenzo osserva che l'unico effetto è avvicinare o allontanare le sorgenti dal centro del gruppo, che l'altezza non si usa mai, e chiede se si possono pensare funzioni di forma come le figure di Sciarrino.

Fonte: S. Sciarrino, *Le figure della musica da Beethoven a oggi*, Ricordi 1998. È una scansione: il testo OCR completo sta in `06_bibliography/06.1_musicological_sources/sciarrino-le-figure-della-musica_OCR.txt`. Le pagine citate sono quelle del libro, cioè la pagina del PDF più 3.

---

## 1. Perché oggi il plugin sa solo respirare

La regola fissa solo **quanto** distano due sorgenti: distanza obiettivo = base × (1 − R(2w − 1)). Il risolutore cerca poi la disposizione più vicina alla base che rispetta quelle distanze. Le distanze non cambiano se il gruppo ruota o trasla, quindi la soluzione più economica è sempre la stessa: allargare o stringere attorno al baricentro. A questa regola mancano quattro cose:

1. **dove**: nessuna direzione e nessuna regione privilegiata. La quota Z passa così com'è dalla base e la muove solo il carrier;
2. **quando**: la regola non ha memoria e ogni istante si calcola da solo;
3. **chi**: le sorgenti sono tutte pari, nessuna ne genera o ne attira un'altra;
4. **quanto è pieno lo spazio**: non c'è una grandezza del gruppo intero che cresca o cali nel tempo.

Per Sciarrino "la forma è la disposizione dei raggruppamenti" (p. 19). Le sue figure sono proprio queste quattro cose: un raggruppamento che cresce (accumulazione e moltiplicazione), un evento che ne genera altri (little bang), un raggruppamento che si trasforma o si spegne (trasformazioni genetiche), un raggruppamento estraneo che irrompe (finestre).

## 2. L'aggancio che c'è già

Sciarrino distingue le due crescite con il criterio che il plugin già misura: "Mentre i processi di accumulazione si basano sulla diversità degli elementi accumulati, i processi di moltiplicazione si basano più su una somiglianza degli elementi" (p. 27). L'accumulazione è caotica ed eterogenea, accelera, va verso un apice o un'esplosione. La moltiplicazione è ordinata e omogenea, dilata il tempo, "la musica sembra galleggiare nello spazio".

L'affinità *w* può quindi decidere **quale figura** si forma, e non solo a che distanza stanno due suoni. È il passo da regola locale a funzione di forma.

Tutte e cinque le figure sono anche modi di muoversi sull'asse della ricerca, "uno o molti". Sciarrino lo dice dell'accumulazione: "oscilliamo tra l'aggregazione di più suoni e la sintesi (o fusione) in un solo suono" (p. 29). Le funzioni non cambiano la domanda dello studio: sono i "modi di aprire" del 19 ottobre (lento, improvviso, dall'interno, richiusura, sosta sul bordo), questa volta con un nome e una regola.

## 3. Cinque funzioni

Ogni funzione ha tre parti: che cosa la fa partire (descrittori ed eventi già misurati), che gesto fa nello spazio, e quale stato tiene nel tempo.

### F-A Accumulazione: diversità che riempie e investe
- **Parte** quando la diversità del gruppo (1 − *w* media) è alta e la densità degli attacchi cresce.
- **Gesto.** Una grandezza del gruppo, il *riempimento*, sale con la diversità accumulata. Le sorgenti nuove entrano nel punto più vuoto: "man mano che la pioggia cade si riducono gli spazi asciutti" (p. 28), e il gruppo viene da lontano verso chi ascolta: la musica "in principio vien da lontano, ma presto cresce abbattendosi violentemente su di noi" (p. 29). Le posizioni sono irregolari.
- **Altezza.** È l'ultima regione che si riempie. L'apice coincide con lo zenit occupato.
- **Rovescio**, la *rarefazione* ("un processo di accumulazione al contrario", p. 79): il riempimento cala e lo spazio si svuota.

### F-M Moltiplicazione: somiglianza che galleggia
- **Parte** quando le sorgenti attive sono molto simili (*w* alta).
- **Gesto.** Le sorgenti prendono una figura regolare, per esempio un anello a passo angolare uguale, che gira piano in canone (ogni voce in ritardo sulla precedente). Movimenti lenti, nessun avvicinamento a chi ascolta.
- **Altezza.** L'anello si solleva su un piano. È il "galleggiare nello spazio" preso alla lettera.
- **Misura.** La regolarità del passo angolare separa F-M da F-A anche nei dati: stesso riempimento, ordine contro caos.
- GR-Motion con quattro flussi dallo stesso campione e Distance ± chiuso produce già materiale da moltiplicazione. Aprire Distance ± lo spinge verso l'accumulazione (`GR-Motion/analisi_GR-Motion_2026-12-07.md` §5).

### F-B Little bang: un evento genera la sua scia
- **Parte** con un attacco forte e breve dopo una zona statica. Sciarrino lo descrive come "un evento imprevisto" in "momenti di massima stasi" (pp. 67–68). Si misura come forza dell'attacco × contrasto con i secondi precedenti.
- **Gesto.** Il bang prende un posto fermo, basso e vicino. I suoni più deboli che seguono entro pochi secondi "sembrano gravitare nell'orbita dell'evento di peso maggiore" (p. 68): il raggio dell'orbita cresce con la distanza di timbro dal bang, quindi la regola 1 diventa gravitazione. La scia "tende a distendersi, a sfrangiarsi" (p. 68): la larghezza cresce con la rumorosità.
- **Altezza.** Sciarrino scrive che la componente più leggera "sembra levitare al seguito di quella più pesante" (p. 68). La scia sale nel tempo e il bang resta in basso.
- Riprende la *scia* del 3 dicembre (§108) e le dà una causa.

### F-G Trasformazione: chi si spegne passa nel colore affine
- **Parte** quando una sorgente sta per finire (calo d'energia, fine dell'evento).
- **Gesto.** Prima di sparire la sorgente migra verso la sorgente rimasta più simile a lei e vi si fonde. Il modello è *Kontra-Punkte*: gli strumenti tacciono uno dopo l'altro dentro "il monocromo del pianoforte", e "c'è chi si perpetua nel colore affine, come il clarinetto basso nel clarinetto" (pp. 79–80). Il gruppo si contrae verso un solo suono: da molti a uno.
- **Respiro.** Sciarrino riconosce nell'alternanza di zone dense e rarefatte "il respiro della materia" (p. 80). Qui il movimento verso il centro e lontano dal centro che il plugin già fa trova il suo posto, non più come regola ma come respiro guidato dalla densità degli attacchi.
- **Altezza.** Nessun ruolo proprio.

### F-F Finestra: l'estraneo irrompe e poi si assimila
- **Parte** quando un suono ha una distanza di timbro dal gruppo sopra una soglia.
- **Gesto.** Il suono non entra nella scena ma arriva da un altrove: sopra o dietro, lontano, con più riverbero, cioè un altro spazio, come la tromba di *Leonora n. 3* dal cortile. A ogni ritorno si avvicina, finché entra nel gruppo. Il principio è di Sciarrino: "qualora l'elemento estraneo si presentasse più volte, diviene principio di coerenza" (p. 113). L'esempio è la *Ottava* di Beethoven: un tema "sentito prima come un sussurro in lontananza" che "salta in primo piano, adesso vicinissimo" (pp. 115–116). L'interruzione è un taglio, non uno scivolamento: il gruppo salta.
- **Altezza.** È la regione dell'altrove.
- **Limite della regola.** Sciarrino chiede che l'interruzione "non deve giungere prevedibile e deve apparire casuale" (p. 140). Il dove e il quando del taglio li sceglie il compositore. Nel protocollo la finestra è un intervento della mano (motivo M4, scelta formale), e corrisponde alla proposta del 4 dicembre: deriva lenta interrotta da due o tre discontinuità scelte prima.

## 4. Il ruolo dell'altezza

| Funzione | Che cosa fa la quota |
|---|---|
| Accumulazione | ultima regione da riempire, l'apice |
| Moltiplicazione | piano sollevato su cui l'anello galleggia |
| Little bang | la scia leggera sale, il bang resta in basso |
| Finestra | l'altrove da cui arriva l'estraneo |

Alla base, livello 1: più brillante = più alto. Ha un fondamento percettivo: i suoni acuti e brillanti si sentono più in alto (Pratt 1930; Roffler e Butler 1968), quindi la quota assegnata e quella percepita vanno nella stessa direzione.

**Cautela.** Negli impianti la localizzazione verticale è debole e cambia da persona a persona; regge sui suoni con energia sopra i 4–5 kHz. La quota funziona per scie rumorose e grani brillanti, poco per suoni scuri e tenuti. Va verificata sulla cupola, non in cuffia.

**Onestà.** Sciarrino parla di spazio *mentale* (p. 60): "Non intendo lo spazio reale". Il passo verso lo spazio fisico è di Lorenzo. Gli unici esempi di spazio reale nel libro sono *Gruppen*, "la prima partitura che inghiotta lo spazio reale" (p. 29), e le finestre.

## 5. Come entrerebbe nel plugin

La funzione di forma è uno strato sopra la regola 1, non al suo posto:

1. La regola 1 resta: decide le distanze relative, ovvero la forma della costellazione.
2. La funzione di forma decide dove sta il gruppo, quanto è aperto, la quota, e chi orbita attorno a chi. Usa dati che il plugin ha già: affinità *w*, eventi con attacco, dinamica (LUFS), rumorosità, brillantezza.
3. Una corsia nuova, **Figura**, sceglie la funzione nel tempo, automatizzabile come Regola dalla v2.2. In alternativa la sceglie la misura stessa: *w* alta porta verso F-M, bassa verso F-A.

Nel piano dic–gen lo strumento è congelato e la v2 entra negli schizzi solo con una riga nel blocco 10. Quindi non tutte e cinque le funzioni subito.

## 6. Proposta di ordine

1. **F-B little bang**, il primo da provare. È locale (un attacco e i secondi che seguono), usa l'altezza in modo chiaro, si sente subito e si verifica con l'ascolto ("la scia appartiene al bang?").
2. **F-A/F-M come una sola funzione** guidata da *w*. È la più forte per la tesi perché la misura decide la figura, ma chiede una grandezza di gruppo nuova (riempimento) e un criterio di regolarità.
3. **F-G** per il finale dell'étude: da molti a uno.
4. **F-F** a mano, negli schizzi, senza codice.

Prima di scrivere codice: uno schizzo di 30–60 s con le quattro tracce di GR-Motion, F-B fatta a mano nelle corsie (bang in basso e davanti, scia che sale e si allarga). Se regge all'ascolto, diventa codice (v2.3) con la sua riga nel registro.

## Riferimenti
- Sciarrino, S. (1998). *Le figure della musica da Beethoven a oggi*. Ricordi.
- Pratt, C. C. (1930). The spatial character of high and low tones. *Journal of Experimental Psychology*, 13(3), 278–285.
- Roffler, S. K., e Butler, R. A. (1968). Factors that influence the localization of sound in the vertical plane. *JASA*, 43(6), 1255–1259.
