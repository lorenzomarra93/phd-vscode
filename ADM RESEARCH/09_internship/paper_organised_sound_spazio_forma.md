# Paper Organised Sound — suono, spazio, forma

Deliverable unico dei due visiting (ZHdK + Greenwich). Prima elaborazione: 7 agosto 2026.
Si riprende dopo metà agosto. Correlati: `ICST_Zurich.md`, `dossier_Greenwich_CentreSoundImage.md`, `piano_mobilita_2026-2027.md`.

---

## Perché "forma" e non "spazio"

Lo spazio come parametro compositivo è terreno battuto: proposto a Organised Sound, la risposta è che l'ha già detto Smalley nel 2007. La forma è dove il discorso si è fermato.

Organised Sound non è una rivista tecnica ma una rivista di pensiero sulla pratica elettroacustica. Un paper ingegneristico non passa; un paper che usa un sistema tecnico per risolvere un problema **teorico** sì. L'inquadramento va costruito su quello.

## Stato dell'arte

Riferimenti da verificare nelle citazioni esatte:

- **Smalley**, *Space-form and the acousmatic image*, Organised Sound 12/1 (2007) — il riferimento canonico. Lo spazio come dimensione portante della forma.
- **Barrett**, *Spatio-musical composition strategies*, Organised Sound 7/3 (2002).
- **Normandeau**, *Timbre spatialisation: the medium is the space*, Organised Sound 14/3 (2009).
- **Emmerson**, **Kendall** — ascolto e spazio.

Hanno tutti la stessa forma: **o si descrive la forma spaziale fenomenologicamente e a posteriori, o si mappa localmente evento per evento**. Smalley dà un vocabolario per dire cosa si sente quando la forma spaziale c'è già; Normandeau dà una tecnica di mappatura puntuale. Nessuno chiede se la mappatura locale *produca* forma.

## Il gap, come domanda

> Nella spazializzazione rule-based lo spazio è per costruzione una funzione della struttura musicale. Allora come può essere *form-bearing*, come sostiene la tradizione, e non semplicemente la proiezione di una forma decisa altrove?

Non è una lacuna bibliografica, è un paradosso. Se le posizioni derivano deterministicamente dalla partitura, lo spazio non articola forma: la ripete in un'altra dimensione. Eppure da Smalley in poi si afferma che lo spazio *è* portante. Le due cose non stanno insieme.

## La tesi

**La divergenza fra forma spaziale e forma musicale non nasce dalle regole. Nasce dalle parti con stato e dalle operazioni globali della pipeline.**

Due meccanismi, entrambi già implementati nel motore:

1. **Mantenimento della posizione durante le pause.** Un oggetto silente conserva la collocazione: la traccia spaziale sopravvive all'evento musicale che l'ha generata. Lo spazio ha una persistenza che la partitura non ha.
2. **Calibrazione globale.** Unica operazione valutata sull'intero pezzo anziché sull'evento — e non neutra: sul case study I3DA ha compresso l'asse orizzontale del 21% (fattore 0.790). È un'operazione di forma, non di evento.

Formula sintetica: **regole locali e deterministiche, forma spaziale globale ed emergente.**

Il vantaggio è che la tesi è specifica, falsificabile e dimostrabile con il motore che esiste già — non richiede di costruire nulla di nuovo sul lato tecnico.

## Il contributo metodologico

Quello che rende il lavoro pubblicabile come ricerca e non come saggio: **un metodo per misurare se una spazializzazione è form-bearing o form-following.**

Oggi l'analisi della forma spaziale in musica elettroacustica è interamente qualitativa — ascolto e vocabolario derivato da Smalley. I metadati ADM sono invece dati.

Procedura:
1. Estrarre descrittori nel tempo dalla timeline ADM: larghezza di scena, traiettoria del centroide, dispersione fra oggetti, tasso di cambiamento.
2. Individuare i confini che questi descrittori marcano.
3. Confrontarli con i confini formali della partitura / del materiale sonoro.
4. **Dove divergono, lo spazio porta forma propria.**

Unisce le due metà già esistenti del dottorato: l'analisi dei metadati ADM (lavoro TSF) e la generazione (CRE).

## Perché servono entrambi i visiting

Stesso motore, due front-end. Il confronto **è** lo strumento di ricerca.

| | ZHdK / ICST | Greenwich / CSI |
|---|---|---|
| Ingresso | simbolico (partitura) | morfologico (suono) |
| Regime | eventi discreti | continuo |
| Contesto locale | SSMN, unica notazione simbolica per lo spazio | spettromorfologia |
| Forma spaziale attesa | punteggiata, delimitata dagli eventi | gestuale, continua |

Se la forma spaziale è reale deve comportarsi diversamente sotto i due regimi. Se invece i descrittori si comportano allo stesso modo, si è scoperto qualcosa di più forte sulla natura del mapping.

**Nessun altro può fare questo confronto**, perché nessuno ha un motore con due front-end. È il vantaggio strutturale del progetto, e la ragione per cui i due visiting non sono due esperienze ma un unico esperimento.

## Rischi

1. **Tradizione fenomenologica di OS.** Un argomento basato su descrittori può leggersi come riduttivo. Porre i descrittori come *evidenza* della space-form, mai come sostituto dell'ascolto. "Misuro quello che Smalley descriveva" passa; "sostituisco l'ascolto con le metriche" viene bocciato.
2. **Risultato negativo.** Se i descrittori si limitano a seguire la partitura, la conclusione è "lo spazio segue la forma": pubblicabile ma debole. Mitigazione: puntare fin dall'inizio sui meccanismi con stato, dove la divergenza è prevista.
3. **Serve un pezzo sostanziale per regime**, non esempi giocattolo. È lavoro compositivo vero ed è il costo reale — va pianificato *dentro* le residenze, non dopo.
4. **Caveat percettivo.** I descrittori sono geometrici, non percettivi — stesso problema del main comment 4 della review I3DA. Sta diventando ricorrente: forse va affrontato una volta sola e per bene, invece di attenuare le affermazioni in ogni paper.

## Da fare al rientro

- [ ] Cercare le call per numeri tematici di Organised Sound — cambierebbero l'inquadramento
- [ ] Verificare le citazioni esatte di Smalley, Barrett, Normandeau
- [ ] Decidere quali descrittori spaziali usare e su quale base
- [ ] Pianificare i due pezzi dentro il calendario delle residenze
