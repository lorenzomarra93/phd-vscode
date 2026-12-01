---
name: project-tesi-file-master
description: "1 dic 2026: file master della tesi in 'PHD - VScode/TESI /' (cartella con spazio finale), .md + copia .docx via pandoc; capitoli decisi da Lorenzo; automazione quotidiana proposta, NON scelta"
metadata:
  type: project
---
1 dic 2026 Lorenzo ha approvato la scaletta in 8 capitoli con i suoi titoli: 1 Introduzione, 2 Contesto e metodo, 3 Suono e spazio nella musica per film, 4 Suono e scrittura (I3DA), 5 Spazio e morfologia del suono (ICST), 6 Dallo spazio al suono (Greenwich), 7 Discussione, 8 Conclusione.

File master: `/Users/lorenzomarra/Desktop/PHD - VScode/TESI /Tesi_Lorenzo_Marra.md` (attenzione allo spazio finale nel nome della cartella) + `Tesi_Lorenzo_Marra.docx` rigenerato con `pandoc Tesi_Lorenzo_Marra.md -o Tesi_Lorenzo_Marra.docx --toc --toc-depth=1`. Ogni capitolo ha: che cosa afferma, domanda, sezioni previste, materiali già pronti (percorsi), manca, pubblicazione, **Note di lavoro**, **Fonti da vedere**. In fondo: portfolio, appendici, decisioni aperte, registro degli aggiornamenti. Nella cartella c'è anche *The Craft of Research* 4ª ed. (PDF).

Origine: [[project-thesis-writing-plan]] e ricapitolazione del 1 dic in `PhD Tesis/02_avanzamenti/`.

**Automazione proposta il 1 dic (NON scelta):** (1) job locale quotidiano con launchd + `claude -p` (CLI standalone da installare; oggi c'è solo il binario dentro l'estensione VS Code) che legge memoria/log/vault del giorno, fa una ricerca a rotazione per capitolo e scrive un digest in `TESI/aggiornamenti/` + righe in Note di lavoro/Fonti da vedere, mai prosa, con git locale per i diff; (2) attività pianificata nel cloud (/schedule) su un repo GitHub privato, solo ricerca web, con PR da accettare. Consigliata la 1.

**How to apply:** non riscrivere mai il testo che scrive Lorenzo; aggiungere solo nelle sezioni Note di lavoro / Fonti da vedere / Registro, con data e fonte, poi rigenerare il .docx. Vedi [[feedback-ricerche-nella-tesi]].

**1 dic, Lorenzo preferisce il metodo 2** (non sempre apre il computer o ha connessione). Proposto: repo privato nuovo solo testo (TESI + testo di ADM RESEARCH + export delle memorie di ricerca) aggiornato da un push automatico quando il Mac è acceso; agente cloud che scrive solo in `aggiornamenti/` su un ramo con PR, integrazione nel file master fatta in sessione. In attesa delle sue risposte. Vedi [[project-github-adm-research-public]].

**1 dic 2026, metodo 2 in costruzione:** repo PRIVATO https://github.com/lorenzomarra93/phd-vscode con tutta `PHD - VScode/` (senza venv, audio/video, PDF >50 MB, clone WAEnderer). Sincronizzazione oraria: `_automazione/sincronizza.sh` via launchd `~/Library/LaunchAgents/it.lorenzomarra.phd-sync.plist` (log `~/Library/Logs/phd-vscode-sync.log`; copia le note di memoria in `_automazione/contesto/memoria/` escluse quelle in `memoria_esclusa.txt`; pull --rebase prima del push; scarta file >50 MB). Funziona (primo giro 15:01). Istruzioni dell'agente: `_automazione/agente_quotidiano.md` (rotazione per capitolo, digest in `TESI /aggiornamenti/AAAA-MM-GG.md`, PR su ramo, non tocca altri file). Agente cloud NON ancora creato: GitHub non collegato all'account Claude (serve /web-setup o claude.ai/connect-github); proposta cron `0 6 * * *` UTC (7:00 d'inverno, 8:00 d'estate), modello claude-sonnet-5-5, strumenti con WebSearch/WebFetch.

**1 dic, 15:15:** creazione dell agente cloud rifiutata 3 volte con 403 repo_access_denied anche dopo che Lorenzo ha configurato l app GitHub; /web-setup non esiste nell estensione VS Code. Prossimo controllo: phd-vscode compare nel selettore dei repository di https://claude.ai/code? Body pronto (cron 0 6 * * *, env_01Jgvt74rzHE7f6kkBq1jfnH, sonnet-5-5, WebSearch/WebFetch, clear_mcp_connections).

**1 dic, 15:08: AGENTE CLOUD CREATO** "Digest tesi quotidiano" trig_013TGzDJyFgdtdZnWLiEL3CG (https://claude.ai/code/routines/trig_013TGzDJyFgdtdZnWLiEL3CG), cron 0 6 * * * UTC, sonnet-5-5, senza connettori; primo giro di prova lanciato a mano. La causa del 403 era la Claude GitHub App non installata sull account (sistemata da Lorenzo con Correggi). Integrare i digest accettati nel file master in sessione.
