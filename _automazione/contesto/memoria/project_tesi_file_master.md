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
