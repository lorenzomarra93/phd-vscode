---
title: "Interval and Ratio Scaling of Spectral Audio Descriptors"
authors: "Kazazis, Savvas; Depalle, Philippe; McAdams, Stephen"
year: 2022
venue: "Frontiers in Psychology 13: 835401, pubblicato il 30 marzo 2022 (sezione Perception Science); doi:10.3389/fpsyg.2022.835401. Schulich School of Music, McGill University, Montréal."
citekey: kazazis2022interval
strand: [percettivo, analitico]
tags: [spectral-descriptors, perceptual-eval]
status: letto
pdf: "https://www.frontiersin.org/articles/10.3389/fpsyg.2022.835401/pdf (Frontiers, versione editoriale, CC BY); scaricato il 2 gen 2027. 24 pagine PDF (testo pp. 1-23, bibliografia pp. 23-24). L'articolo ha solo il numero 835401: le pagine citate sono quelle del PDF, che coincidono con i numeri stampati in fondo a ogni pagina. Testo estratto con pdftotext. Letto per intero, bibliografia compresa; formule e figure solo nel testo che le commenta. Gli stimoli sono nel materiale supplementare, non scaricato."
related: ["[[kazazis2021ordinal]]", "[[peeters2011]]", "[[liu2022comparison]]", "[[MOC_percettivo]]"]
---

# Kazazis, Depalle e McAdams 2022: quanto è lungo un passo di centroide

*Nota dell'agente (2 gen 2027, giro del mattino). Per §5.2 e §5.4. Voce `da-leggere` del cap. 5, aggiunta il 13 dic 2026.*

**Metadati.** Titolo, rivista, volume, anno e DOI corrispondono a `tesi.bib`. Due precisazioni. Il campo `pages` ha la forma `835401--835401`: basta il numero d'articolo `835401`. In `tesi.bib` il terzo autore è "Stephen E. McAdams"; l'articolo stampa "Stephen McAdams" (p. 1). Non è un errore, ma conviene uniformare con le altre voci di McAdams.

## In una frase
Due esperimenti costruiscono scale percettive a intervalli e a rapporti per sei descrittori spettrali (centroide, spread, skewness, rapporto dispari/pari, deviazione spettrale, pendenza), con suoni sintetici in cui ogni descrittore cambia da solo.

## Tesi / risultato centrale
Nel primo esperimento 25 musicisti ascoltano cinque suoni in fila e spostano cinque segni sullo schermo per mostrare quanto sono distanti (pp. 4, 7). Le mediane crescono con il descrittore: chi ascolta sa stimare gli intervalli. L'affidabilità però cambia molto con la spaziatura degli stimoli (p. 13). Nel secondo esperimento 20 musicisti dividono un continuo in quattro parti uguali con bisezioni successive (pp. 14-15). Qui l'affidabilità è eccellente per tutti i descrittori (p. 15).

Quasi tutte le scale sono funzioni di potenza, ma con forme diverse: ogni descrittore ha la sua scala (p. 20). La skewness è l'eccezione: un polinomio, con giudizi asimmetrici fra valori negativi e positivi (pp. 20, 23). Le scale dipendono dalla fondamentale o dal centroide a cui il descrittore si presenta (p. 13). Per questo gli autori danno scale separate per f0 di 120, 300 e 720 Hz, e per centroidi di 1.640, 5.600 e 7.800 Hz (pp. 4-6, 22).

Per il centroide la scala finale è f(x) = −34,61·x^−0,1621 + 21,2985, con zero a 20 Hz e valore 10 a 1 kHz (formula 20, p. 15). Mio calcolo dalla formula: 2 kHz vale circa 11,2, 4 kHz circa 12,3, 8 kHz circa 13,2. Ogni ottava di centroide vale poco più di un'unità, e un po' meno salendo. Il campo provato va da 1,64 a 9,56 kHz (tabella 1, p. 5); sotto e sopra la scala è estrapolata.

## Cosa citare (e dove nella mia tesi)
Citazioni copiate dal testo estratto e ricontrollate con una ricerca esatta, pagina per pagina; pagine del PDF (uguali a quelle stampate).
- "indicating that each descriptor is perceived on a different psychophysical scale" (p. 20) → §5.2 e §5.4: una distanza di timbro fatta sommando descrittori grezzi mette insieme unità che l'orecchio non pesa allo stesso modo. Argomento per portare ogni descrittore su una scala percettiva prima di calcolare la distanza.
- "the listeners’ perceptions of these features depend on the spectral location at which each feature is presented in terms either of fundamental frequency or of spectral centroid" (p. 13) → §5.2 e §5.8: lo stesso salto di descrittore vale diverso nel grave e nell'acuto. La regola di §5.3 deve tenerne conto, o dirlo fra i limiti (§5.9).
- "it is difficult to make absolute judgments on timbral attributes" (p. 4) → §5.7: nell'ascolto con i colleghi conviene chiedere confronti e ordinamenti, non giudizi assoluti.
- "the psychophysical scaling of audio features presented in this study is a prerequisite and essential step before one starts to study timbre as a phenomenon that emerges from a combination of audio features" (p. 23) → §5.1 e §5.9: la combinazione dei descrittori in un solo timbro resta un passo non fatto. Lo spazio timbrico non è ancora una geometria data.
- "the derived scales should be used with caution, as their validity remains speculative before conducting any further experiments" (p. 23), detto per f0 e centroidi fuori dal campo provato → §5.9.

## Metodo riusabile
- La formula 20 (p. 15) per convertire il centroide in unità percettive: si può mettere nello strumento di §5.4 al posto del centroide in Hz o del suo logaritmo. Con la cautela di p. 23 fuori da 1,64-9,56 kHz.
- La bisezione progressiva (pp. 14-15) come prova rapida per §5.7: chiedere a un collega il suono "a metà" fra due estremi. Dà più coerenza della stima diretta degli intervalli (pp. 13, 15).
- Il metodo di Torgerson per unire scale misurate su campi che si sovrappongono (p. 15), se lo strumento ha scale diverse per registri diversi.
- La lista delle scelte di progetto che falliscono (due esperimenti pilota con stima di grandezza, pp. 3-4): utile per non ripeterle.

## Come si collega al mio lavoro
Il §5.2 usa i descrittori per arrivare ai rapporti fra suoni. Il §5.4 costruisce lo strumento che misura la distanza di timbro. Kazazis et al. danno il pezzo che manca fra le due cose: quanto vale un passo di descrittore per chi ascolta. Senza questa conversione una distanza di 500 Hz di centroide pesa uguale a 1 kHz e a 8 kHz. Per l'orecchio non è così.

Il testo però si ferma a un descrittore per volta. Non dice come pesare centroide, spread e pendenza insieme, né come il timbro nasce dalla loro combinazione. Lo dicono gli autori (p. 23). Non parla di rapporti fra due suoni che suonano insieme, né di fusione. Non parla di spazio: tutti gli stimoli sono in cuffia, diotici, in cabina audiometrica (p. 7). La tesi fa il passo successivo: usa la distanza di timbro fra due parti per decidere la loro distanza nello spazio (§5.3) e la verifica nelle sale ICST (§5.6, §5.8). Nessuna di queste due cose è nel testo.

Va con [[kazazis2021ordinal]] (le scale ordinali degli stessi autori, anche per i descrittori temporali), [[peeters2011]] (le definizioni dei descrittori) e [[liu2022comparison]] (descrittori e fusione in coppie reali) in [[MOC_percettivo]].

## Gap / limiti (spazio che lascio io)
- Suoni sintetici stazionari di 600 ms, tutti armonici (p. 7). Niente attacco, niente evoluzione nel tempo, niente rumore.
- Solo descrittori spettrali; quelli temporali sono nello studio del 2021 (p. 2).
- Ascolto in cuffia, diotico (p. 7): nessuna posizione, nessuna sala.
- Partecipanti musicisti di McGill, 25 e 20 (pp. 4, 14).
- Tendenza al centro della scala nel primo esperimento (p. 13): i valori estremi sono sottostimati.
- Scale valide solo nel campo provato; fuori, estrapolate (p. 23).
- Nessun rapporto fra suoni, nessuna scrittura: il testo non ricava lo spazio dai rapporti di timbro.

## Bibliografia utile da inseguire
- Kazazis, Depalle e McAdams 2021, scale ordinali dei descrittori (nota [[kazazis2021ordinal]]).
- Almeida, Schubert, Smith e Wolfe 2017, "Brightness scaling of periodic tones" (in `tesi.bib` come `almeida2017brightness`, da leggere): scala a rapporti della brillantezza, ma su 1,46 ottave e a 500 Hz (p. 2).
- Caclin, McAdams, Smith e Winsberg 2005, studio di conferma con suoni sintetici (in `tesi.bib` come `caclin2005acoustic`, da leggere).
- Schubert e Wolfe 2006, "Does timbral brightness scale with frequency and spectral centroid?", *Acta Acustica united with Acustica* 92: 820-825: brillantezza, f0 e centroide (p. 22).
- Krimphoff, McAdams e Winsberg 1994 (in `tesi.bib` come `krimphoff1994caracterisation`): l'inizio dei descrittori per lo spazio timbrico (p. 2).

## Note dell'agente (2 gen 2027)
Letto per intero. Otto stringhe cercate con una ricerca esatta sul testo estratto, pagina per pagina, con a capo e trattini normalizzati: tutte trovate alla pagina indicata. Le citazioni della nota sono fra queste. I valori della scala del centroide a 2, 4 e 8 kHz sono miei, calcolati dalla formula 20; non sono nel testo. I numeri dei partecipanti e dei campi di prova sono parafrasati dalle pp. 4-7 e 14-15.
