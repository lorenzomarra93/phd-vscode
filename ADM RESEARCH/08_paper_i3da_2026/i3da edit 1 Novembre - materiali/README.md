# Materiali della versione "i3da edit 1 Novembre"

Lavoro del 1 novembre 2026 sulla camera-ready del paper I3DA 2026 n. 16. Il paper originale (`../paper.tex`) è intatto.

## Le tre cartelle

| Cartella | Cosa contiene | Su Overleaf |
|---|---|---|
| `../i3da edit 1 Novembre/` | **la nuova versione**: `.tex`, `references.bib`, `figures/` | carica `i3da edit 1 Novembre.zip` come nuovo progetto |
| `../i3da v1 commentato/` | **il paper inviato con i problemi come commenti** (testo invariato) | carica `i3da v1 commentato.zip` |
| questa | dati corretti, script, verifiche | non serve caricarla |

Su Overleaf i commenti nativi (barra "Review") non si possono creare da un file. Per questo ho usato riquadri colorati nel PDF (pacchetto `todonotes`), visibili anche nell'editor come comandi:

- **paper nuovo:** `\nota{...}`, in blu, uno per paragrafo, con Spiegazione / Funzionamento / Difesa. Si spengono tutti con `\notefalse` in cima al file;
- **paper vecchio:** `\revisore` in azzurro, `\critico` in rosso, `\medio` in arancio, `\minore` in giallo, più l'elenco dei commenti con le pagine all'inizio.

## File di questa cartella

- `verifica_revisore.md`: ogni commento del revisore confrontato con tutto il paper nuovo, fragilità residue, lista delle cose da fare prima del 4 dicembre.
- `confronto_i3da.md`: confronto con gli altri paper I3DA (lunghezze, sessione S11, giudizio, domande probabili al talk).
- `dati_corretti/`: timeline grezza, timeline calibrata e tabella dei descrittori, rigenerate con la pipeline corretta. Sono la fonte di tutti i numeri del paper nuovo.
- `patch_pipeline.diff`: due correzioni al codice del repository (`03_parameter_space_mapping_pipeline`), **non ancora applicate**:
  1. `converter.parse(..., forceSource=True)`: senza, la cache di music21 sposta il diminuendo di b. 25 all'inizio e altera le dinamiche degli eventi 2–6;
  2. indice di fase fisso per strumento in R1 (`phase_indices`): senza, una pausa reindicizza le voci.

  Verificato: con la patch l'output del caso di studio è identico byte per byte a `dati_corretti/`, in esecuzioni ripetute. Si applica con `git apply` oppure a mano: sono poche righe.
- `make_figures.py`: rigenera le quattro figure PNG del paper nuovo dai dati corretti e dalle pagine della partitura (`page1.png`, `page2.png`, renderizzate dal PDF della partitura).
- `inserisci_note.py`: il testo dei commenti per paragrafo del paper nuovo, nel caso tu voglia modificarli e reinserirli.
- `commenta_vecchio.py`: genera il paper vecchio commentato a partire da `paper.tex`.
- `lint_tex.py`: controlli statici sul LaTeX: graffe, ambienti, `\ref`, `\cite`, figure, caratteri speciali, Unicode. Dal 2 novembre c'è anche il compilatore: `tectonic "i3da edit 1 Novembre.tex"` (Homebrew) compila entrambi i paper senza errori.
- `tex2word.py` + `word_comments.lua`: generano i due `.docx` in `../i3da Word/`, con i riquadri come commenti Word veri. Vedi `../i3da Word/README.md`.

## Riprodurre tutto

```
cd "ADM RESEARCH/03_parameter_space_mapping_pipeline"
git apply "../08_paper_i3da_2026/i3da edit 1 Novembre - materiali/patch_pipeline.diff"   # oppure a mano
python scripts/run_paper_pipeline.py "data/musicxml/quartetto archi i3da.musicxml" --output outputs/q_raw.csv --descriptors outputs/q_desc.csv
python scripts/run_paper_pipeline.py "data/musicxml/quartetto archi i3da.musicxml" --output outputs/q_cal.csv --descriptors outputs/q_desc2.csv --calibrate-x
# confronto: deve coincidere con dati_corretti/
cd "../08_paper_i3da_2026/i3da edit 1 Novembre - materiali" && python make_figures.py
```

Attenzione: i CSV "canonici" in `outputs/` del repository (29 maggio) vengono dalla lettura con la cache e hanno le dinamiche sbagliate negli eventi 2–6.
