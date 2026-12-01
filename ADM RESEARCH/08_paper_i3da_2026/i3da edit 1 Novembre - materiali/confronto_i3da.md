# Il paper a confronto con gli altri paper I3DA

Fatto il 1 novembre 2026 sulla versione "i3da edit 1 Novembre".

## Su cosa si basa il confronto

I testi completi dei paper I3DA stanno su IEEE Xplore, ad accesso riservato. Per il confronto ho usato:

- **I3DA 2023, indice degli atti** (Curran/IEEE): 98 paper con titoli e pagine, quindi una distribuzione delle lunghezze affidabile.
- **I3DA 2023, Zbyszyński, Le Nost, Déjardin, Marston, "ADM-OSC: an industry initiative…"**: testo completo, è nella tua cartella `bibliography PAPER I3DA`.
- **I3DA 2023, Yang & von Coler, "Autogenous spatialization for arbitrary loudspeaker setups"** (DOI 10.1109/I3DA57090.2023.10289141): metodo dalla pagina del progetto Zerr~ di Georgia Tech.
- **I3DA 2023, Barnard, Martin, Slater, "Nightports at Hull Minster"**: solo scheda e abstract (il PDF del repository di Hull non si scarica da qui).
- **I3DA 2026, programma ufficiale su EasyChair**: abstract della tua sessione e dei paper affini (composizione, authoring spaziale, pratica creativa).
- **I3DA 2025**: atti di 603 pagine per circa 90 paper (dato dell'editore).

Limite del confronto: per i paper del 2026 ho solo gli abstract, quindi il giudizio su equazioni e valutazione si basa su ciò che gli abstract dichiarano.

## 1. Lunghezza

| | Pagine |
|---|---|
| I3DA 2023, mediana (98 paper) | 6,5 |
| I3DA 2023, media | 7,0 (min 3, max 14) |
| I3DA 2023, paper con almeno 8 pagine | 34 su 98 (35%) |
| I3DA 2025, media stimata (603 pp / ~90) | ~6,7 |
| CFP 2026 | "no page limits, suggested 8–10" |
| **Il tuo paper inviato** | **8** |
| **Versione 1 Novembre (stima, senza commenti)** | **~9** |

Il paper sta nel terzo più lungo, ma dentro la raccomandazione del bando. Le aggiunte (equazioni, uscita ADM-OSC, pause, calibrazione) sono quelle chieste dal revisore, quindi la lunghezza è giustificata. Se su Overleaf supera le 9 pagine, i primi tagli possibili sono:

- il paragrafo storico dell'introduzione;
- l'esempio del cluster nel paragrafo sulla tensione;
- una delle due viste di Fig. 5.

## 2. I paper più vicini al tuo

**Stessa sessione, I3DA 2026 (S11 "Creative Practice & Immersive Media", venerdì 20 novembre, chair Jonathan Berger)**

| Paper | Tipo | Formalizzazione | Valutazione |
|---|---|---|---|
| Rizza et al., *Composing Hybrid Sonic Spaces Through Convolution* | ricerca artistica, tre casi | descrittiva | nessuna; estratti audio |
| Upthegrove et al., *Carving Out Creativity* (EEG, installazione) | installazione | descrittiva | nessuna dichiarata |
| **Marra, *Score-Driven Spatial Automation*** | **metodo + caso di studio** | **5 equazioni, costanti, temporizzazione** | **geometrica, nessun ascolto** |
| Cieciura & Jackson, *WAVES-4K* | dataset | tecnica | descrizione del dataset |
| Grazioli et al., *Spatial parameters with ambisonic microphones* | misura | tecnica | confronto oggettivo |

**Stesso filone in altre sessioni (I3DA 2026)**

- **Pavia, *Toward a Spatial Grammar for Immersive Music*** (poster, sessione P6, venerdì 20 novembre 17:00–18:00): quadro teorico a quattro livelli (parametrico, funzionale, sintattico, gestuale) e un caso di studio (da WFS a 8 canali), senza valutazione formale. È il paper più vicino al tuo per tesi: lo spazio come parametro strutturale.
- **Di Furia & Andreuccetti, *Hutchinson Synthesis***: strumento generativo per composizione algoritmica, direzione in HOA di settimo ordine; validazione statistica (Maximum Mean Discrepancy), nessun test d'ascolto. È il più vicino per formalizzazione.
- **Nebbiolo Di Castri et al., *Space as Compositional Material***: authoring spaziale in simulazione prima di avere l'impianto.
- **Sacerdoti et al., *ATLAS***: panning automatico in base alla posizione dell'attore; brevetto, nessuna valutazione quantitativa nell'abstract.

**Edizioni precedenti**

- **Zbyszyński et al. (ADM-OSC, 2023)**: paper di specifica industriale, 6 pagine, nessuna valutazione, tabelle del namespace e casi d'uso. Il paper inviato aveva la stessa natura descrittiva; la nuova versione è più specificata.
- **Yang & von Coler (2023)**: spazializzazione guidata da descrittori audio in tempo reale. È il confronto naturale: loro leggono il segnale, tu la partitura. Ora è citato.

## 3. Il livello, criterio per criterio

| Criterio | Traccia creativa I3DA | Tracce tecniche I3DA (acustica, binaurale, misure) | Il tuo paper, versione 1 Novembre |
|---|---|---|---|
| Domanda chiara | variabile | alta | alta |
| Formalizzazione | spesso descrittiva | alta | **alta**: equazioni, costanti, casi limite |
| Riproducibilità | rara (niente codice) | media | **alta**, se pubblichi codice e timeline |
| Valutazione | spesso assente | misure o ascolti | **assente sul piano percettivo**; analisi geometrica quantitativa |
| Onestà sui limiti | variabile | variabile | **alta**: clipping, raggio di R2, tensione ≤ 0.39 |
| Letteratura | 15–25 riferimenti | 20–40 | 35 citati, inclusi due paper I3DA |
| Figure | foto e schemi | grafici di misura | schemi, partitura→spazio, dati |

**Giudizio.** Nella traccia creativa il paper è **allo stesso livello o sopra**: pochi paper di pratica creativa danno equazioni complete, temporizzazione dell'uscita e una calibrazione quantificata, e quasi nessuno rilascia il codice. Rispetto alle tracce tecniche resta **sotto** su un solo punto, la valutazione percettiva, che a I3DA è la norma per i paper di acustica e di audio binaurale. La nuova versione non nasconde la lacuna: la dichiara nell'abstract e la trasforma in perimetro del contributo ("geometry, not perception"). È la mossa giusta davanti a quel pubblico.

Prima della revisione il quadro era diverso. Il paper inviato aveva lo stesso livello di formalizzazione dichiarato, ma conteneva affermazioni false che un lettore tecnico poteva verificare dalle figure (b.1 "frontale", "b.19 l'unica dietro", MTC). In una sala di ingegneri del suono quello era il rischio vero, più dell'assenza di test d'ascolto.

## 4. Preparazione al talk (S11, venerdì 20 novembre, 9:30)

Nota logistica: nel programma il paper risulta **talk** in S11, non poster, mentre il 12 ottobre avevi compilato il modulo per il poster. Conviene chiedere conferma agli organizzatori. I file della presentazione scadono il 16 novembre.

Le tre domande più probabili, con la risposta già scritta nel paper:

1. **"Che cosa si sente davvero?"** Il contributo è la specifica e la sua tracciabilità. Il paper misura la geometria e dichiara i limiti percettivi (immagini fantasma, raggio non uguale a distanza percepita); il test d'ascolto è il passo successivo.
2. **"Perché il re dovrebbe stare a destra?"** La classe di altezze ha una direzione stabile, quindi le regioni armoniche diventano regioni spaziali e una modulazione sposta la scena. Il costo è uno sbilanciamento, ed è per questo che esiste la calibrazione, con il suo prezzo misurato.
3. **"Con Atmos metà della geometria è sparita."** Sì, ed è nel paper: z negativo tagliato dal dispatcher. La pipeline resta indipendente dal renderer fino al dispatcher; su impianti con diffusori sotto l'ascoltatore (cupole) la geometria passa intera. È anche il tuo filone sulla calibrazione che dipende dall'impianto.

Possibili ponti in sala: Pavia (grammatica spaziale a quattro livelli contro il tuo L1/L2/L3), che presenta il poster lo stesso giorno nella sessione P6 (17:00–18:00), e Nebbiolo Di Castri (authoring spaziale, sabato in S12). Il chair, Jonathan Berger (CCRMA, sonificazione e mappature), è un interlocutore naturale sul tema "partitura → parametro".

## Formato delle sessioni (programma verificato il 1 novembre 2026)

- **Orali, Warwick hall:** S8, S2, S11, S7, S4, S11b, S12, S3. Gli interventi partono ogni 15 minuti circa; il programma non dichiara la durata del talk, quindi è una deduzione.
- **Poster, Poster Area, 34 in tutto:**
  - P1, giovedì 16–17, 7 poster;
  - P8, giovedì 16–17, 5 poster;
  - P6, venerdì 17–18, 11 poster, fra cui Pavia;
  - P4, sabato 14–15:30, 11 poster.

  Sono in gran parte misure acustiche del gruppo Tronchin.
- **Il paper #16** è solo in S11 alle 9:30, in nessuna sessione poster.
