# Il paper I3DA in Word (2 novembre 2026)

Due file da aprire in Word, generati dai `.tex` con `../i3da edit 1 Novembre - materiali/tex2word.py`:

| File | Che cos'è | Commenti Word |
|---|---|---|
| `i3da edit 1 Novembre.docx` | la versione nuova, **quella su cui lavorare** | 56, autore *Nota* (Spiegazione / Funzionamento / Difesa) |
| `i3da v1 commentato.docx` | il paper inviato, testo invariato | 48, autore *Revisore*, *Critico*, *Medio* o *Minore* (Word dà un colore per autore) |

Che cosa c'è e che cosa no:

- numeri di sezioni, figure, tabelle, equazioni e citazioni come nel PDF (presi dalla compilazione);
- le equazioni sono equazioni di Word, modificabili; il numero `(1)` sta dentro l'equazione;
- le due figure TikZ sono immagini: si modificano solo nel `.tex`;
- il testo `\dacompletare{}` è in rosso grassetto (stile *Da completare*);
- impaginazione a una colonna: il conteggio delle pagine vale solo nel PDF.

## Come lavorare

1. **Revisioni → Rileva modifiche** acceso prima di scrivere. Così al ritorno ogni modifica è leggibile e si può accettare o rifiutare.
2. Rispondi ai commenti, risolvili o cancellali; aggiungine di tuoi per le domande.
3. Per una citazione nuova scrivi la chiave bibtex o autore e anno, per esempio `[barrett_spatiomusical]` o `[Barrett 2002]`.
4. Con Claude for Word: tieni acceso Rileva modifiche, così anche le sue modifiche restano revisioni. Non chiedergli di "risolvere i commenti": le Note spiegano il testo, non chiedono modifiche.

## Ritorno su LaTeX

Quando hai finito, chiedi a Claude Code di riportare le modifiche. Il `.docx` non si riconverte in blocco, perché si perderebbero le etichette, le figure TikZ e i comandi. Le modifiche si leggono dal confronto con la copia in `_base (non modificare)/` e si applicano al `.tex` paragrafo per paragrafo. Poi si ricompila con `tectonic`, che ora funziona anche in locale. `mappa_new.json` e `mappa_old.json` riportano i numeri del PDF alle etichette e alle chiavi bibtex.

Non rilanciare `tex2word.py` dopo aver lavorato in Word: si ferma da solo se il `.docx` è stato modificato.

In `_base (non modificare)/` ci sono anche i PDF compilati: il paper nuovo con le note, senza le note (8 pagine) e il vecchio commentato.
