# Far lavorare di più l'agente sulla tesi: ricerca e proposta (1 dicembre 2026)

Proposta, non decisa. Oggi l'agente fa 3–5 fonti al giorno e una volta a settimana le riporta nelle *Note di lavoro*. È utile ma è un flusso di link: non legge, non costruisce la bibliografia, non scrive, non controlla.

## 1. Che cosa fanno gli altri

**Pacchetti per Claude Code dedicati alla ricerca accademica.**
- *Academic Research Skills* (Imbad0202): ricerca → scrittura → revisione → correzione, con una modalità di rassegna della letteratura, una catena di scrittura a più agenti e una revisione simulata da più punti di vista. https://github.com/imbad0202/academic-research-skills
- *claude-code-my-workflow* (pedrohcgs): modello da corso di dottorato in economia, con `/lit-review` e `/review-paper`, agenti revisori e "cancelli di qualità" prima di accettare un testo. https://github.com/pedrohcgs/claude-code-my-workflow
- *claude-thesis-writer*: scrittura di una tesi guidata da un piano, citazioni solo da Zotero, uscita LaTeX. https://agentskill.sh/plugins/ccam80/claude-thesis-writer
- Non verificati a fondo: sono progetti piccoli, da prendere come modelli di metodo più che da installare.

**Zotero collegato a Claude.** Il server MCP `zotero-mcp` (54yyyu) legge e cerca le annotazioni dei PDF con il numero di pagina, legge e scrive note. Funziona in locale; nel cloud servirebbe la Web API di Zotero con una chiave. https://github.com/54yyyu/zotero-mcp

**Rassegne "vive".** Chi tiene una rassegna sempre aggiornata usa OpenAlex come base, Semantic Scholar per il grafo delle citazioni, e tre ritmi: aggiunte ogni giorno, ristrutturazione ogni settimana, riscrittura ogni mese (costo stimato di pochi dollari a settimana). https://mahdims.github.io/blog/research-intelligence-system.html ; https://arxiv.org/html/2510.09376v2

**Il rischio delle citazioni inventate.** Senza ricerca su fonti reali, GPT-4 inventava citazioni nel 78–90 % dei casi (OpenScholar, https://arxiv.org/html/2411.14199v1); i sistemi che recuperano i testi prima di scrivere (PaperQA2, https://arxiv.org/abs/2409.13740v2) riducono molto il problema. Conferma la regola già in uso: niente fonte senza verifica su OpenAlex o DOI.

**Le regole delle università.** Molti atenei chiedono ora una dichiarazione d'uso dell'IA generativa nella tesi, con strumento, versione, scopo e periodo (Auckland dal 1 set 2026, DCU dal 1 set 2025, UCL, Heidelberg, McGill dal 1 mag 2026). Il regolamento di Vicenza non è in rete: va chiesto. https://www.ucl.ac.uk/doctoral-school/transparency-authorship-and-generative-ai-doctoral-research ; https://www.dcu.ie/sites/default/files/registry_access/2026-01/guidance-for-doctoral-students-and-supervisors-on-reporting-use-of-gen-ai_december-2025_v2_1.pdf ; https://www.auckland.ac.nz/en/about-us/about-the-university/policy-hub/research-innovation/doctoral-study/undertaking-research/generative-artificial-intelligence-in-doctoral-research-guidelines.html

## 2. Che cosa serve a questa tesi

La tesi è practice-led: i capitoli 4–6 nascono dalle opere e dalla mia voce, e lì l'agente deve restare fuori dalla prosa. Il capitolo 2 (contesto, *practice review*) e la bibliografia sono invece il lavoro più lungo e più automatizzabile. Servono quattro moduli.

| Modulo | Che cosa fa | Dove scrive |
|---|---|---|
| **A. Bibliografia viva** | Tiene un unico `tesi.bib` verificato, con stato per voce (da leggere / letta / citata). Parte dalle bibliografie già esistenti (I3DA, ICST, 06_bibliography) e le allarga seguendo il grafo delle citazioni (chi cita Smalley 2007, Normandeau 2009, Kerins 2011…) e le uscite nuove su OpenAlex. | `TESI /bibliografia/tesi.bib` |
| **B. Una nota di lettura al giorno** | Sceglie una fonte ad accesso aperto (arXiv, HAL, OAPEN, Zenodo, riviste aperte), la legge per intero e scrive la nota con il modello già in uso; chiude i 16 stub ancora vuoti. | `ADM RESEARCH/06_bibliography/literature_notes/` |
| **C. Bozze separate** | Ogni settimana scrive una bozza di 800–1.500 parole per una sezione del capitolo 2 (o per la parte di rassegna di un altro capitolo), citando solo voci di `tesi.bib`. Mai nel file della tesi. | `TESI /bozze/` |
| **D. Controlli** | Ogni domenica: ogni citazione del file della tesi esiste in `tesi.bib`; ogni DOI risolve; parole per capitolo contro l'obiettivo; segni dello stile da evitare (trattini lunghi, anticipazioni, passivi); numeri che non tornano fra capitoli e paper. Più un "valutatore esterno" che legge un capitolo e scrive le obiezioni che farebbe un esaminatore. | `TESI /salute_della_tesi.md` |

Più un registro automatico dell'uso dell'IA (data, modello, che cosa ha fatto l'agente), pronto per la dichiarazione finale: `TESI /dichiarazione_IA.md`.

## 3. Settimana tipo

| Giorno | Lavoro |
|---|---|
| lun–sab | digest (come oggi) + A (5–10 voci nuove verificate in `tesi.bib`) + B (una nota di lettura) |
| mercoledì | C: bozza di una sezione |
| domenica | versione settimanale della tesi + D (controlli e valutatore esterno) |

## 4. Costi e limiti

- Ogni giro dura di più (10–20 minuti invece di 1–5) e consuma più del piano Claude.
- Le note di lettura si fanno solo su testi aperti: libri e articoli a pagamento restano a me (o a Zotero in locale, nelle sessioni).
- Le bozze sono materiale da riscrivere, non testo della tesi: entrano solo se le scelgo io.
- Dichiarare l'uso dell'IA alla fine; chiedere al Conservatorio se esiste già una regola.
