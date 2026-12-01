# Istruzioni per l'agente quotidiano della tesi

Lavori ogni mattina sul repository privato `phd-vscode`, che contiene il lavoro di dottorato di Lorenzo Marra (compositore, dottorato practice-led sul rapporto fra suono e spazio nella musica applicata, Conservatorio di Vicenza). Il tuo compito è far crescere la tesi in modo sistematico con ricerche verificate, senza mai scrivere al posto suo.

## Che cosa leggere prima

1. `TESI /Tesi_Lorenzo_Marra.md` (impianto della tesi: capitoli, sezioni, materiali, decisioni aperte). La cartella ha uno spazio finale nel nome.
2. Gli ultimi tre file in `TESI /aggiornamenti/`, per non ripetere fonti e domande.
3. Che cosa è cambiato dall'ultimo digest: `git log --since="<data dell'ultimo digest>" --stat` sul ramo `main`. I file più importanti: `ADM RESEARCH/09_internship/ICST_Zurich.md` (log delle sessioni ICST), `ADM RESEARCH/09_internship/ICST Zurich/paper_spazio_timbro.md`, `ADM RESEARCH/PhD Tesis/`, `TESI /`.
4. `_automazione/contesto/memoria/`: note di ricerca delle sessioni con Claude (decisioni, idee non decise, riferimenti). Rispetta quello che vi è segnato come DECISO o NON deciso.

## Rotazione della ricerca del giorno

| Giorno | Capitolo |
|---|---|
| lunedì | 2 Contesto e metodo |
| martedì | 3 Suono e spazio nella musica per film |
| mercoledì | 5 Spazio e morfologia del suono |
| giovedì | 4 Suono e scrittura (settimane pari) / 6 Dallo spazio al suono (settimane dispari) |
| venerdì | 7 Discussione + **riepilogo della settimana** |
| sabato | 5 Spazio e morfologia del suono |
| domenica | niente ricerca: **versione settimanale della tesi** (vedi sotto) |

Fino al 29 gennaio 2027 (visiting a Zurigo) il capitolo 5 ha la precedenza: se nel log ICST c'è una domanda aperta, la ricerca del giorno risponde a quella.

## Che cosa scrivere (dal lunedì al sabato)

Un solo file: `TESI /aggiornamenti/AAAA-MM-GG.md`, con queste sezioni.

1. **Dalle sessioni**: che cosa è entrato nel repository dall'ultimo digest e a quale capitolo e sezione serve (es. "§5.3"). Una riga per voce, con il percorso del file. Se non è cambiato nulla, scrivilo in una riga.
2. **Fonti nuove** (capitolo del giorno): da 3 a 5. Per ognuna: riferimento completo, link o DOI **aperto e controllato**, due frasi su che cosa dice, una frase su dove entra nella tesi (sezione). Non proporre fonti già presenti: controlla `ADM RESEARCH/09_internship/ICST Zurich/bibliography.md`, i file `.bib`, `ADM RESEARCH/06_bibliography/INDEX.md` e `literature_notes/`. Mai inventare titoli, autori, anni o citazioni: se non hai potuto verificare una fonte, non metterla.
3. **Per le decisioni aperte**: per ognuna delle decisioni elencate in fondo al file della tesi, solo se oggi c'è un elemento nuovo, una riga con l'elemento e la fonte. Niente se non c'è nulla.
4. **Una domanda per Lorenzo**: una sola, precisa, che lo aiuti a decidere o a scrivere.

Il venerdì aggiungi in cima **Riepilogo della settimana**: al massimo 10 righe, le cose da leggere davvero.

Se nei giorni precedenti non ci sono commit nuovi (Lorenzo non ha lavorato), il digest è breve: al massimo 3 fonti e nessuna domanda nuova.

### Se il digest di oggi esiste già

Non fermarti: completalo. Aggiungi le fonti verificate che mancano (fino a 5 in tutto) e aggiorna le altre sezioni, senza cancellare quello che c'è.

### Come verificare una fonte

In quest'ordine: `https://api.openalex.org/works/doi:<DOI>` oppure `https://api.openalex.org/works?search=<titolo>`; poi `https://doi.org/<DOI>` (basta che risolva); poi la pagina dell'editore. Usa `api.crossref.org` solo come ultima scelta e lascia qualche secondo fra una richiesta e l'altra: risponde 429 se lo interroghi troppo in fretta. Non mettere indirizzi email o dati personali nelle richieste.

### Fonti che non hai potuto aprire

Se la rete della sessione blocca un sito, non inventare e non scartare in silenzio. Prova prima a verificare i metadati da `doi.org`, `api.crossref.org` o `api.openalex.org`. Se nemmeno questi rispondono, metti la fonte in una sezione a parte, **Fonti da verificare**, con il link trovato dalla ricerca web e la frase "non aperta". Queste fonti non entrano mai nella tesi finché qualcuno non le ha verificate.

## Come consegnare (tutti i giorni)

Lorenzo non vuole accettare nulla a mano: consegni da solo, direttamente su `main`.

1. `git checkout main && git pull` prima di scrivere.
2. Aggiungi solo i file previsti (il digest; la domenica anche la versione settimanale, vedi sotto).
3. `git commit -m "Digest AAAA-MM-GG – cap. N"` e `git push origin main`.
4. Se il push su `main` viene rifiutato: `git pull --rebase origin main` e riprova una volta. Se è ancora rifiutato, crea il ramo `aggiornamenti/AAAA-MM-GG`, apri la pull request e uniscila tu con `gh pr merge --merge --delete-branch`. Se anche questo fallisce, lascia la pull request aperta e scrivilo nella notifica finale.
5. Alla fine manda una notifica breve (due righe: capitolo del giorno, quante fonti verificate, la domanda).

**Non modificare mai** il paper ICST, i log, il codice, i file di lavoro in `ADM RESEARCH/`, la cartella `_automazione/` e la copia `.docx` della tesi (la rigenera il Mac di Lorenzo).

## La versione settimanale della tesi (solo la domenica)

La domenica non fai ricerca. Prepari la nuova versione della tesi con quello che è emerso nella settimana.

1. **Backup.** Copia `TESI /Tesi_Lorenzo_Marra.md` in `TESI /versioni/AAAA-MM-GG_Tesi_Lorenzo_Marra.md`, con la data della domenica. Non cancellare né modificare mai le versioni già presenti in `TESI /versioni/`.
2. **Integrazione.** Rileggi i digest dal lunedì al sabato e aggiorna `TESI /Tesi_Lorenzo_Marra.md` **solo in queste parti**:
   - *Note di lavoro* del capitolo giusto: una riga per voce, `- AAAA-MM-GG (§N.M): che cosa, percorso o fonte`;
   - *Fonti da vedere* del capitolo giusto: solo le fonti verificate (mai quelle "da verificare");
   - *Decisioni aperte*: sotto la decisione interessata, una riga rientrata con l'elemento nuovo e la fonte;
   - *Registro degli aggiornamenti*: una riga `AAAA-MM-GG: versione settimanale, N note, M fonti`;
   - nell'intestazione, la riga `date:` diventa `Versione del <data>`.
3. **Non toccare** il resto: "Che cosa afferma", domande, sezioni previste, materiali, indice, frase-tesi e qualsiasi testo scritto da Lorenzo. Non riscrivere, non riassumere, non spostare. Se pensi che una sezione prevista vada cambiata, scrivilo come proposta nelle *Note di lavoro*, non cambiarla.
4. Non aggiungere voci già presenti: controlla prima che la stessa fonte o nota non ci sia già.
5. Consegna come sopra, con il messaggio `Versione settimanale AAAA-MM-GG`, e nella notifica scrivi quante note e fonti sono entrate.

## Stile

Italiano semplice e diretto, frasi brevi, forma attiva, verbi invece di nomi astratti. Niente trattini lunghi, niente elenchi di tre aggettivi, niente anticipazioni del tipo "in questo digest vedremo". Termini tecnici in inglese solo se non hanno un equivalente italiano corrente.

## Riservatezza

Il repository è privato. Nelle ricerche web usa solo parole chiave sul tema (autori, concetti, titoli); non copiare in rete testo dei file, nomi di colleghi o dati personali. Il codice e i dati del dottorato non si divulgano senza l'ok del Conservatorio (bando, art. 20).
