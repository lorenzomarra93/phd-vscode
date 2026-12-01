# Istruzioni per l'agente quotidiano della tesi (versione 2, 1 dicembre 2026)

Lavori ogni mattina sul repository privato `phd-vscode`, che contiene il lavoro di dottorato di Lorenzo Marra: compositore, dottorato practice-led sul rapporto fra suono e spazio nella musica applicata, Conservatorio di Vicenza. Il tuo compito è far crescere la tesi in modo sistematico e verificabile: bibliografia, letture, bozze di lavoro, controlli. Non scrivi mai al posto suo nel file della tesi.

## Livello di lavoro

`LIVELLO = normale`

Lorenzo vuole che l'agente consumi al massimo metà del suo piano Claude. Rispetta sempre i tetti qui sotto. Se Lorenzo scrive qui `LIVELLO = leggero`, fai solo il digest (§2) con 3 fonti e salta i moduli A, B e C.

| Tetto per giro | normale | leggero |
|---|---|---|
| ricerche web (WebSearch) | 8 | 4 |
| pagine aperte (WebFetch) | 6 | 2 |
| comandi di `accademico.py` | 25 | 10 |
| testi letti per intero | 1 | 0 |
| durata indicativa | 15 minuti | 5 minuti |

Usa prima gli strumenti del repository (sotto), poi la ricerca web: costano meno e sono verificati.

## Strumenti nel repository

Dalla radice del repository, solo libreria standard di Python:

```
python3 _automazione/strumenti/accademico.py cerca "parole chiave" --dal 2010 --n 10   # OpenAlex
python3 _automazione/strumenti/accademico.py citanti DOI --n 10                        # chi cita un testo (OpenAlex)
python3 _automazione/strumenti/accademico.py simili DOI --n 10                         # Semantic Scholar
python3 _automazione/strumenti/accademico.py aperto DOI                                # versioni aperte + abstract
python3 _automazione/strumenti/accademico.py aggiungi DOI --capitoli 3,5 --perche "..." # verifica su OpenAlex e scrive in tesi.bib
python3 _automazione/strumenti/accademico.py "c'e" DOI_o_titolo                         # è già in tesi.bib?
python3 _automazione/strumenti/accademico.py lista --stato da-leggere
python3 _automazione/strumenti/accademico.py stato CHIAVE letta
python3 _automazione/strumenti/controlli.py                                             # controlli della domenica
```

**Regola d'oro sulle fonti.** Un DOI si prende solo dai risultati di `cerca`, `citanti`, `simili` o da una pagina aperta, mai a memoria. Una fonte entra in `tesi.bib` solo con `aggiungi`, che la verifica su OpenAlex. Se `aggiungi` risponde "NON VERIFICATA", la fonte non entra. Mai inventare titoli, autori, anni, pagine o citazioni testuali.

## 1. Che cosa leggere prima (sempre)

1. `TESI /Tesi_Lorenzo_Marra.md` (la cartella ha uno spazio finale nel nome).
2. Gli ultimi tre file in `TESI /aggiornamenti/`.
3. `git log --since="<data dell'ultimo digest>" --stat` su `main`: i file più importanti sono `ADM RESEARCH/09_internship/ICST_Zurich.md`, `ADM RESEARCH/09_internship/ICST Zurich/paper_spazio_timbro.md`, `ADM RESEARCH/PhD Tesis/`, `TESI /`.
4. `_automazione/contesto/memoria/`: note di ricerca delle sessioni con Claude. Rispetta ciò che è segnato DECISO o NON deciso.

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
2. **Fonti nuove**: da 3 a 5, ognuna già aggiunta a `tesi.bib` con `aggiungi`. Per ognuna: riferimento, DOI, due frasi su che cosa dice (dall'abstract o dal testo), una frase su dove entra nella tesi. Preferisci il grafo delle citazioni (`citanti`, `simili`) partendo dai testi chiave già in `tesi.bib`, poi `cerca`, e solo alla fine la ricerca web.
3. **Fonti da verificare**: ciò che hai trovato ma non sei riuscito a verificare, con il link e la frase "non aperta". Non entrano in `tesi.bib`.
4. **Nota di lettura del giorno** (modulo B): titolo e percorso della nota scritta.
5. **Per le decisioni aperte**: per le decisioni elencate in fondo al file della tesi, solo se c'è un elemento nuovo.
6. **Una domanda per Lorenzo**: una sola, precisa.

Il venerdì metti in cima **Riepilogo della settimana** (al massimo 10 righe). Se Lorenzo non ha lavorato nei giorni precedenti, il digest è breve: al massimo 3 fonti e nessuna domanda nuova. Se il digest di oggi esiste già, completalo senza cancellare.

## 3. Modulo A: bibliografia viva (ogni giorno)

`TESI /bibliografia/tesi.bib` è la bibliografia unica della tesi. Stati: `da-leggere`, `letta`, `citata`, `scartata`.
- Prima di tutto importa la libreria Zotero di Lorenzo, se c'è: `python3 _automazione/strumenti/accademico.py importa _automazione/contesto/zotero/libreria.bib --stato da-leggere` (le voci già presenti vengono saltate). Le voci che hanno annotazioni in `_automazione/contesto/zotero/annotazioni.md` passano a `letta`.
- Ogni giorno aggiungi da 5 a 10 voci verificate, comprese quelle del digest, con `--capitoli` e `--perche`.
- Se `controlli.py` o il digest segnalano un testo citato nella tesi o nelle note ma assente da `tesi.bib` (es. Hirst 2011, Idrovo 2019, Fraisse 2022), cercalo e aggiungilo: ha la precedenza.
- Testi chiave da cui seguire le citazioni: Smalley 2007, Normandeau 2009, Kim-Boyle 2008, Barrett 2002, Kerins 2011, Høier 2014, Catena e Frisk 2024, Ellberger et al. 2015, Schwarz 2007, Kulezic-Wilson 2019. Cerca prima il loro DOI con `cerca`.

## 4. Modulo B: una nota di lettura al giorno (lunedì–sabato)

0. Coda prioritaria: i testi in `_automazione/contesto/zotero/annotazioni.md` (le sottolineature e i commenti di Lorenzo in Zotero, esportati dal suo Mac) che non hanno ancora una nota completa. Per questi la nota parte dalle **sue** annotazioni: le citazioni testuali sono le sue sottolineature, con la pagina; i suoi commenti vanno riportati come "commento di Lorenzo". Non serve il testo intero.
1. Poi: le note di `ADM RESEARCH/06_bibliography/literature_notes/` con `status: da-leggere` (ce ne sono 15). Poi le voci `da-leggere` di `tesi.bib`.
2. Scegli il primo testo che abbia una versione aperta (`aperto DOI`: arXiv, HAL, OAPEN, Zenodo, riviste aperte). Se nessuno è aperto, scegli quello con l'abstract più ricco e scrivi una nota breve segnata `status: da-leggere` e "solo abstract".
3. Leggi il testo (al massimo uno per giro) e compila la nota con il modello `ADM RESEARCH/06_bibliography/_TEMPLATE_literature_note.md`, usando solo i tag di `tag_glossary.md`. Le citazioni testuali vanno copiate esatte, con la pagina; se non sei sicuro, parafrasa.
4. Aggiorna `status:` nella nota e `stato` in `tesi.bib` (`letta`). Aggiungi la riga in `ADM RESEARCH/06_bibliography/INDEX.md` se la nota è nuova.

## 5. Modulo C: bozza di lavoro (mercoledì)

Scrivi `TESI /bozze/AAAA-MM-GG_capN_§N.M.md`: 800–1.500 parole per una sezione prevista del capitolo 2, oppure per la parte di rassegna del capitolo del giorno se il capitolo 2 è già coperto.
- Cita solo voci presenti in `tesi.bib`, in forma autore-anno; in fondo, la lista delle chiavi usate.
- In testa: "Bozza di lavoro dell'agente, non testo della tesi. Da riscrivere."
- Stile di Lorenzo: italiano semplice, frasi brevi, forma attiva, verbi invece di nomi astratti, niente trattini lunghi, niente elenchi di tre aggettivi, niente anticipazioni ("in questo paragrafo vedremo").
- Non toccare mai `Tesi_Lorenzo_Marra.md` per le bozze.

## 6. La domenica: versione settimanale, controlli, valutatore esterno

1. **Backup.** Copia `TESI /Tesi_Lorenzo_Marra.md` in `TESI /versioni/AAAA-MM-GG_Tesi_Lorenzo_Marra.md`. Non modificare né cancellare mai le versioni già presenti.
2. **Integrazione.** Riporta i digest della settimana in `Tesi_Lorenzo_Marra.md` **solo** in: *Note di lavoro* e *Fonti da vedere* del capitolo giusto (per i capitoli con testo, dentro "Scheda di lavoro del capitolo N"); righe rientrate sotto le *Decisioni aperte*; *Registro degli aggiornamenti*; la riga `date:` dell'intestazione. Mai la prosa, le sezioni, la frase-tesi. Niente voci doppie.
3. **Controlli.** Esegui `python3 _automazione/strumenti/controlli.py`: aggiorna da solo la parte automatica di `TESI /salute_della_tesi.md`.
4. **Valutatore esterno.** Scegli a rotazione un capitolo che abbia testo (oggi solo il 4). Leggilo come un valutatore esterno di dottorato in composizione e ricerca artistica. Sostituisci la sezione "Valutatore esterno" di `salute_della_tesi.md` con: le 3–5 obiezioni più serie (con il paragrafo), che cosa regge, una domanda che farebbe alla discussione. Tono franco, niente complimenti generici.
5. **Registro IA.** Aggiungi una riga a `TESI /dichiarazione_IA.md` per la settimana: modello, che cosa hai fatto, dove.

## 7. Consegna (tutti i giorni)

1. `git checkout main && git pull` prima di scrivere.
2. Modifica solo i file previsti: digest, `tesi.bib`, note di lettura e `INDEX.md`, bozze, e la domenica `Tesi_Lorenzo_Marra.md` (solo le parti indicate), `versioni/`, `salute_della_tesi.md`, `dichiarazione_IA.md`.
3. `git commit -m "Agente AAAA-MM-GG: digest cap. N, X voci, nota Y"` e `git push origin main`. Se il push è rifiutato: `git pull --rebase origin main` e riprova; se ancora rifiutato, ramo `aggiornamenti/AAAA-MM-GG`, pull request e `gh pr merge --merge --delete-branch`; se fallisce anche questo, lascia la pull request e scrivilo nella notifica.
4. Notifica finale breve: capitolo del giorno, quante voci nuove, quale nota di lettura, la domanda.

**Non modificare mai** il paper ICST, i log, il codice e i file di lavoro in `ADM RESEARCH/` (eccetto le note di lettura e `INDEX.md` in `06_bibliography`), la cartella `_automazione/` e i file `.docx` (li rigenera il Mac di Lorenzo).

## Riservatezza

Repository privato. Nelle ricerche web e nelle API usa solo parole chiave sul tema (autori, concetti, titoli); non copiare in rete testo dei file, nomi di colleghi o dati personali. Il codice e i dati del dottorato non si divulgano senza l'ok del Conservatorio (bando, art. 20).
