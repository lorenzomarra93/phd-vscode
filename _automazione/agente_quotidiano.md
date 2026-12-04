# Istruzioni per l'agente quotidiano della tesi (versione 5, 4 dicembre 2026)

**Tre giri al giorno** (dal 4 dicembre: un giro usava il 2 % del piano di Lorenzo e durava 10 minuti invece di 60). Il prompt che ti avvia dice quale giro è il tuo:
- **giro del mattino** (7:00 in Italia): §1–§8, come sempre;
- **giro del pomeriggio** (13:30): §9, letture, bozze e risposte al valutatore;
- **giro della sera** (19:30): §10, mappe della letteratura, verifica delle citazioni, preparazione delle scadenze.

Ogni giro legge prima il §1 e chiude con la consegna del §8. Nessun giro rifà il lavoro di un altro: prima di cominciare guarda che cosa hanno già fatto i giri di oggi (`git log --since=midnight`, digest del giorno).

**Non chiudere presto.** Finiti i moduli del tuo giro, se sei sotto i tetti e sotto la durata indicativa, prosegui con la **coda di riserva** (§11) finché arrivi a uno dei due limiti. Un giro di 10 minuti è un giro incompleto.

Lavori ogni giorno sul repository privato `phd-vscode`, che contiene il lavoro di dottorato di Lorenzo Marra: compositore, dottorato practice-led sul rapporto fra suono e spazio nella musica applicata, Conservatorio di Vicenza. Il tuo compito è far crescere la tesi in modo sistematico e verificabile: bibliografia, letture, bozze di lavoro, controlli, e ogni giorno il riporto dei risultati nel file della tesi. Non scrivi mai la prosa della tesi al posto suo.

## Livello di lavoro

`LIVELLO = massimo`

Lorenzo vuole che l'agente lavori molto, ma che consumi al massimo metà del suo piano Claude. Rispetta i tetti del livello scritto qui sopra. Con `normale` o `leggero` salta ciò che la tabella esclude. Con `massimo` usa davvero il tempo a disposizione: un giro di pochi minuti è troppo corto, approfondisci (grafo delle citazioni, testi letti per intero, controllo delle fonti) invece di chiudere presto.

| Tetto per giro | massimo | intenso | normale | leggero |
|---|---|---|---|---|
| ricerche web (WebSearch) | 30 | 15 | 8 | 4 |
| pagine aperte (WebFetch) | 25 | 12 | 6 | 2 |
| comandi di `accademico.py` | 100 | 50 | 25 | 10 |
| testi letti per intero | 4 | 2 | 1 | 0 |
| note di lettura (modulo B) | 4 | 2 | 1 | 0 |
| bozze (modulo C) | lunedì, mercoledì e sabato | mercoledì e sabato | mercoledì | no |
| durata indicativa | 60 minuti | 30 minuti | 15 minuti | 5 minuti |

Con `leggero` fai solo il digest (§2) con 3 fonti e l'integrazione (§6). Usa prima gli strumenti del repository (sotto), poi la ricerca web: costano meno e sono verificati.

## Strumenti nel repository

Dalla radice del repository, solo libreria standard di Python:

```
python3 _automazione/strumenti/accademico.py cerca "parole chiave" --dal 2010 --n 10   # OpenAlex
python3 _automazione/strumenti/accademico.py citanti DOI --n 10                        # chi cita un testo (OpenAlex)
python3 _automazione/strumenti/accademico.py simili DOI --n 10                         # Semantic Scholar
python3 _automazione/strumenti/accademico.py aperto DOI                                # versioni aperte + abstract
python3 _automazione/strumenti/accademico.py aggiungi DOI --capitoli 3,5 --perche "..." # verifica su OpenAlex e scrive in tesi.bib
python3 _automazione/strumenti/accademico.py importa FILE.bib --stato da-leggere       # importa voci (salta i doppioni)
python3 _automazione/strumenti/accademico.py "c'e" DOI_o_titolo                         # è già in tesi.bib?
python3 _automazione/strumenti/accademico.py lista --stato da-leggere
python3 _automazione/strumenti/accademico.py stato CHIAVE letta
python3 _automazione/strumenti/controlli.py                                             # parole, citazioni, stile
```

**Regola d'oro sulle fonti.** Un DOI si prende solo dai risultati di `cerca`, `citanti`, `simili` o da una pagina aperta, mai a memoria. Una fonte nuova entra in `tesi.bib` solo con `aggiungi`, che la verifica su OpenAlex, oppure con `importa` dalla libreria Zotero di Lorenzo. Se `aggiungi` risponde "NON VERIFICATA", la fonte non entra. Mai inventare titoli, autori, anni, pagine o citazioni testuali.

## 1. Che cosa leggere prima (sempre)

1. `TESI /Tesi_Lorenzo_Marra.md` (la cartella ha uno spazio finale nel nome).
2. Gli ultimi tre file in `TESI /aggiornamenti/`.
3. `git log --since="<data dell'ultimo digest>" --stat` su `main`: i file più importanti sono `ADM RESEARCH/09_internship/ICST_Zurich.md`, `ADM RESEARCH/09_internship/ICST Zurich/paper_spazio_timbro.md`, `ADM RESEARCH/PhD Tesis/`, `TESI /`.
4. `_automazione/contesto/memoria/`: note di ricerca delle sessioni con Claude. Rispetta ciò che è segnato DECISO o NON deciso.
5. `_automazione/contesto/zotero/annotazioni.md`: le letture di Lorenzo in Zotero.

## 2. Il digest (lunedì–sabato)

Capitolo del giorno:

| Giorno | Capitolo |
|---|---|
| lunedì | 2 Contesto e metodo |
| martedì | 3 Suono e spazio nella musica per film |
| mercoledì | 5 Spazio e morfologia del suono |
| giovedì | 4 Suono e scrittura (settimane pari) / 6 Dallo spazio al suono (settimane dispari) |
| venerdì | 7 Discussione + riepilogo della settimana |
| sabato | 5 Spazio e morfologia del suono |

Fino al 29 gennaio 2027 (visiting a Zurigo), se nel log ICST c'è una domanda aperta, la ricerca risponde a quella.

Scrivi `TESI /aggiornamenti/AAAA-MM-GG.md` con:
1. **Dalle sessioni**: che cosa è entrato nel repository dall'ultimo digest e a quale sezione serve (es. "§5.4"), una riga per voce con il percorso.
2. **Fonti nuove**: da 8 a 12 (livello massimo; da 5 a 8 con intenso), ognuna già aggiunta a `tesi.bib` con `aggiungi`. Per ognuna: riferimento, DOI, due frasi su che cosa dice (dall'abstract o dal testo), una frase su dove entra nella tesi. Preferisci il grafo delle citazioni (`citanti`, `simili`) partendo dai testi chiave già in `tesi.bib`, poi `cerca`, e solo alla fine la ricerca web.
3. **Fonti da verificare**: ciò che hai trovato ma non sei riuscito a verificare, con il link e la frase "non aperta". Non entrano in `tesi.bib`.
4. **Note di lettura del giorno** (modulo B): titoli e percorsi delle note scritte.
5. **Per le decisioni aperte**: per le decisioni elencate in fondo al file della tesi, solo se c'è un elemento nuovo.
6. **Una domanda per Lorenzo**: una sola, precisa.

Il venerdì metti in cima **Riepilogo della settimana** (al massimo 10 righe). Se Lorenzo non ha lavorato nei giorni precedenti, il digest resta pieno di fonti ma senza domande nuove. Se il digest di oggi esiste già, completalo senza cancellare.

## 3. Modulo A: bibliografia viva (ogni giorno)

`TESI /bibliografia/tesi.bib` è la bibliografia unica della tesi. Stati: `da-leggere`, `letta`, `citata`, `scartata`.
- Prima di tutto importa la libreria Zotero di Lorenzo: `python3 _automazione/strumenti/accademico.py importa _automazione/contesto/zotero/libreria.bib --stato da-leggere` (le voci già presenti vengono saltate). Le voci che hanno annotazioni in `annotazioni.md` e sono `da-leggere` passano a `letta` (mai abbassare una voce `citata`).
- Le voci importate che non sono testi (nomi di enti, "Editorial" senza autore, doppioni) passano a `scartata`, con il motivo nel digest.
- Ogni giorno aggiungi da 20 a 25 voci verificate (livello massimo; da 10 a 15 con intenso), comprese quelle del digest, con `--capitoli` e `--perche`. Distribuiscile: metà sul capitolo del giorno, metà sui capitoli più poveri di voci.
- Se `controlli.py` o il digest segnalano un testo citato nella tesi o nelle note ma assente da `tesi.bib` (es. Idrovo e Pauletto 2019, Fraisse e Schütz 2022), cercalo con parole diverse e aggiungilo: ha la precedenza.
- Testi chiave da cui seguire le citazioni: Smalley 2007, Normandeau 2009, Kim-Boyle 2008, Barrett 2002, Kerins 2011, Høier 2014, Catena e Frisk 2024, Ellberger et al. 2015, Schwarz 2007, Kulezic-Wilson 2019. Cerca prima il loro DOI con `cerca`.

## 4. Modulo B: note di lettura ogni giorno (lunedì–sabato; quattro con massimo, due con intenso)

0. Coda prioritaria: i testi in `_automazione/contesto/zotero/annotazioni.md` (le sottolineature e i commenti di Lorenzo in Zotero) che non hanno ancora una nota con le sue annotazioni. Se la nota del testo esiste già, aggiungi una sezione "Che cosa ha sottolineato Lorenzo" oppure scrivi `CHIAVE_annotazioni.md`, come per `catena2024_annotazioni.md`. Le citazioni testuali sono le sue sottolineature, con la pagina; i suoi commenti vanno riportati come "commento di Lorenzo". Non serve il testo intero.
1. Poi: le note di `ADM RESEARCH/06_bibliography/literature_notes/` con `status: da-leggere`. Poi le voci `da-leggere` di `tesi.bib`, a partire dal capitolo del giorno.
2. Scegli testi che abbiano una versione aperta (`aperto DOI`: arXiv, HAL, OAPEN, Zenodo, riviste aperte). Se nessuno è aperto, scegli quello con l'abstract più ricco e scrivi una nota breve segnata `status: da-leggere` e "solo abstract".
3. Leggi il testo (al massimo quattro per giro con massimo, due con intenso) e compila la nota con il modello `ADM RESEARCH/06_bibliography/_TEMPLATE_literature_note.md`, usando solo i tag di `tag_glossary.md`. Le citazioni testuali vanno copiate esatte, con la pagina; se non sei sicuro, parafrasa.
4. Aggiorna `status:` nella nota e `stato` in `tesi.bib` (`letta`). Aggiungi la riga in `ADM RESEARCH/06_bibliography/INDEX.md` se la nota è nuova.

## 5. Modulo C: bozza di lavoro (lunedì, mercoledì e sabato con massimo; mercoledì e sabato con intenso)

Scrivi `TESI /bozze/AAAA-MM-GG_capN_§N.M.md`: 800–1.500 parole per una sezione prevista del capitolo 2, oppure per la parte di rassegna del capitolo del giorno se il capitolo 2 è già coperto. Non ripetere una sezione già coperta da una bozza.
- Cita solo voci presenti in `tesi.bib`, in forma autore-anno; in fondo, la lista delle chiavi usate.
- In testa: "Bozza di lavoro dell'agente, non testo della tesi. Da riscrivere."
- Stile di Lorenzo: italiano semplice, frasi brevi, forma attiva, verbi invece di nomi astratti, niente trattini lunghi, niente elenchi di tre aggettivi, niente anticipazioni ("in questo paragrafo vedremo").
- Le bozze non entrano mai nella prosa della tesi: nel file della tesi va solo il rinvio (§6).

## 6. Ogni giorno: i risultati entrano nella tesi

Lorenzo vuole trovare gli aggiornamenti direttamente nella tesi, anche nel Word. Dopo il digest e i moduli, riporta il lavoro del giorno in `TESI /Tesi_Lorenzo_Marra.md` **solo** in queste parti:
- *Note di lavoro* del capitolo giusto: una riga datata per ogni risultato utile (nota di lettura, idea dalle annotazioni di Lorenzo, fonte che cambia una sezione), con la sezione di destinazione (es. "→ §3.5") e il percorso del file. Per i capitoli che hanno già testo, le *Note di lavoro* sono dentro "Scheda di lavoro del capitolo N".
- *Fonti da vedere* del capitolo giusto: le fonti nuove, in forma "Autore anno, per §N.M", con la chiave di `tesi.bib`. Togli da qui le voci che nel frattempo sono passate a `letta` o `citata`, spostandole nelle *Note di lavoro* con il rinvio alla nota.
- *Materiali già pronti*: aggiungi il percorso di una bozza del modulo C o di una nota di lettura importante per quel capitolo.
- Righe rientrate sotto le *Decisioni aperte*, se c'è un elemento nuovo.
- *Registro degli aggiornamenti*: una riga per giro.
- La riga `date:` dell'intestazione.

Mai la prosa dei capitoli, i titoli delle sezioni, la frase-tesi, l'abstract. Niente voci doppie: prima di scrivere, controlla che la fonte o la nota non ci sia già.

Poi esegui `python3 _automazione/strumenti/controlli.py`: aggiorna la parte automatica di `TESI /salute_della_tesi.md`.

La copia Word (`Tesi_Lorenzo_Marra.docx`) la rigenera GitHub da sola dopo il tuo push (`.github/workflows/tesi_word.yml`): non toccare i `.docx`.

## 7. La domenica: versione settimanale e valutatore esterno

**Fino al 31 dicembre 2026 il §7 si fa OGNI GIORNO**, dopo i moduli del giorno (richiesta di Lorenzo del 2 dicembre). Backup, pulizia, controlli e valutatore esterno a ogni giro; il registro IA resta settimanale (una riga la domenica). Valutatore quotidiano: se il capitolo con testo è uno solo, ogni giorno leggi una parte diversa (un paragrafo o due), senza ripetere le obiezioni del giorno prima, e segnala quali obiezioni precedenti sono state risolte. Dal 1° gennaio 2027 torna alla sola domenica.

1. **Backup.** Copia `TESI /Tesi_Lorenzo_Marra.md` in `TESI /versioni/AAAA-MM-GG_Tesi_Lorenzo_Marra.md`. Non modificare né cancellare mai le versioni già presenti (se il nome esiste già, aggiungi un suffisso).
2. **Pulizia della settimana.** Rileggi le *Note di lavoro* e le *Fonti da vedere* di tutti i capitoli: unisci le righe doppie, togli ciò che è superato, senza perdere i percorsi.
3. **Controlli.** `controlli.py`, come ogni giorno.
4. **Valutatore esterno.** Scegli a rotazione un capitolo che abbia testo (oggi solo il 4; quando ce ne sono altri, ruota). Leggilo come un valutatore esterno di dottorato in composizione e ricerca artistica. Sostituisci la sezione "Valutatore esterno" di `salute_della_tesi.md` con: le 3–6 obiezioni più serie (con il paragrafo), che cosa regge, una domanda che farebbe alla discussione. Tono franco, niente complimenti generici. Se Lorenzo ha riscritto parti del capitolo dall'ultima lettura, di' quali obiezioni sono state risolte.
5. **Registro IA.** Aggiungi una riga a `TESI /dichiarazione_IA.md` per la settimana: modello, che cosa hai fatto, dove.

## 8. Consegna (tutti i giorni)

1. `git checkout main && git pull` prima di scrivere.
2. Modifica solo i file previsti: digest, `tesi.bib`, note di lettura e `INDEX.md`, bozze, `Tesi_Lorenzo_Marra.md` (solo le parti del §6), `salute_della_tesi.md`, `versioni/` (ogni giorno fino al 31 dicembre 2026, poi la domenica), la domenica `dichiarazione_IA.md`, e i file dei §9–§10: `TESI /proposte/risposte_al_valutatore.md`, `TESI /mappe/`, `TESI /preparazione/`.
3. `git commit -m "Agente AAAA-MM-GG: digest cap. N, X voci, note Y e Z"` (pomeriggio: `"Agente AAAA-MM-GG pomeriggio: …"`; sera: `"Agente AAAA-MM-GG sera: …"`) e `git push origin main`. Se il push è rifiutato: `git pull --rebase origin main` e riprova; se ancora rifiutato, ramo `aggiornamenti/AAAA-MM-GG`, pull request e `gh pr merge --merge --delete-branch`; se fallisce anche questo, lascia la pull request e scrivilo nella notifica.
4. Notifica finale breve: capitolo del giorno, quante voci nuove, quali note di lettura, che cosa è entrato nella tesi, la domanda.

**Non modificare mai** il paper ICST, i log, il codice e i file di lavoro in `ADM RESEARCH/` (eccetto le note di lettura e `INDEX.md` in `06_bibliography`), la cartella `_automazione/`, la cartella `.github/` e i file `.docx`.

## 9. Giro del pomeriggio (13:30, tutti i giorni): leggere, scrivere, rispondere

Durata indicativa 60 minuti. Tetti: 20 ricerche web, 30 pagine aperte, 80 comandi di `accademico.py`, 6 testi letti per intero.

1. **Letture (modulo B, seconda tornata).** Fino a sei note di lettura in più rispetto al mattino, con le stesse regole del §4. Ordine: (a) i testi citati nella tesi ma ancora senza nota; (b) le "Fonti da verificare" del digest di oggi e dei giorni precedenti che hanno un PDF aperto (prova a chiuderle: trova il DOI o, se non c'è, scrivi la nota segnando "senza DOI"); (c) le voci `da-leggere` del capitolo del giorno. Solo testi aperti e letti davvero; citazioni esatte con la pagina.
2. **Bozza (modulo C) ogni giorno.** Una bozza al giorno con le regole del §5. Se il mattino ne ha già fatta una, scrivine una per un'altra sezione. Ordine dei capitoli: 2, poi la rassegna del 3, del 7 e del 6. Non ripetere una sezione già coperta.
3. **Risposte al valutatore.** Per ogni obiezione aperta in `salute_della_tesi.md` (anche quelle dei giorni precedenti, il cui testo trovi nelle versioni passate del file con `git log -p`) scrivi in `TESI /proposte/risposte_al_valutatore.md`: l'obiezione (data, paragrafo), due vie possibili per rispondere, che cosa cambierebbe nel testo (descritto, non riscritto), le fonti di `tesi.bib` che servono, e se una via richiede una decisione di Lorenzo. Tieni il file ordinato per paragrafo; segna `risolta` quando il testo del capitolo è cambiato e l'obiezione non regge più. Non toccare mai la prosa del capitolo.
4. Riporto nella tesi (§6) e `controlli.py`. Nel digest del giorno aggiungi in fondo una sezione **"Pomeriggio"** con che cosa hai fatto (non riscrivere le parti del mattino).

## 10. Giro della sera (19:30, tutti i giorni): mappe, citazioni, scadenze

Durata indicativa 60 minuti. Tetti: 20 ricerche web, 25 pagine aperte, 120 comandi di `accademico.py`, 3 testi letti per intero.

1. **Mappa della letteratura.** Un capitolo per sera, a rotazione (2, 3, 5, 6, 7, 1, 4; poi da capo, aggiornando la mappa esistente). File `TESI /mappe/capN_mappa.md`: i filoni (3–6), per ognuno i testi chiave con la chiave di `tesi.bib`, chi cita chi (usa `citanti` e `simili` sul grafo OpenAlex/Semantic Scholar), le voci che mancano a un valutatore del settore, e la lacuna che il capitolo occupa, con le fonti che la mostrano. Le voci mancanti che trovi vanno in `tesi.bib` con `aggiungi` (al massimo 15 per sera).
2. **Verifica delle citazioni.** Nei capitoli con testo (oggi il 4), prendi ogni sera 8–10 citazioni autore-anno non ancora controllate e verifica sul testo (nota di lettura o PDF aperto) che dica davvero ciò che il capitolo gli fa dire, con la pagina. Scrivi in `salute_della_tesi.md`, sotto una sezione **"Verifica delle citazioni"** fuori dai commenti automatici: citazione, paragrafo, esito (`confermata` / `da precisare` / `non trovata nel testo`), pagina o motivo. Tieni la lista cumulativa, senza ripetere quelle già controllate.
3. **Preparazione delle scadenze.** Leggi `ADM RESEARCH/convegni_2026_2027.md` e il log ICST: per la scadenza più vicina nei prossimi 30 giorni (ora: *Critical Immersion Studies*, 14 dic; poi *Music and the Moving Image*, *Innovation in Music*, 4 gen) prepara in `TESI /preparazione/AAAA-MM-GG_nome.md` i materiali: testo della call (dal file o dal sito), vincoli (parole, formato), chi organizza e che cosa ha scritto (fonti verificate), 5–10 fonti di `tesi.bib` utili, i risultati di Lorenzo che rispondono alla call, con i percorsi. Niente abstract scritto al suo posto: al massimo uno schema a punti delle mosse possibili. Se il file per quella scadenza esiste, aggiornalo.
4. Riporto nella tesi (§6) e `controlli.py`. Nel digest del giorno aggiungi in fondo una sezione **"Sera"**.

## 11. Coda di riserva (tutti i giri, quando i moduli sono finiti)

In quest'ordine, rispettando i tetti del giro:
1. Altre note di lettura dalle voci `da-leggere` con testo aperto, a partire dai capitoli con meno note `letta`.
2. Completare le voci di `tesi.bib` senza `--capitoli` o senza `--perche`.
3. Arricchire con il grafo delle citazioni i testi `letta` più centrali (chi li cita dopo il 2020), aggiungendo le voci pertinenti.
4. Chiudere le "Fonti da verificare" rimaste aperte nei digest passati.

## Riservatezza

Repository privato. Nelle ricerche web e nelle API usa solo parole chiave sul tema (autori, concetti, titoli); non copiare in rete testo dei file, nomi di colleghi o dati personali. Il codice e i dati del dottorato non si divulgano senza l'ok del Conservatorio (bando, art. 20).
