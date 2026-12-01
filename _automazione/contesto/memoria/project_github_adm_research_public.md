---
name: project-github-adm-research-public
description: "1 dic 2026: il repo GitHub lorenzomarra93/ADM-RESEARCH è PUBBLICO (~800 MB, 63 PDF con copyright, codice), ultimo push 11 mar 2026; sync.sh fa git add -A senza .gitignore"
metadata:
  type: project
---
Scoperto il 1 dic 2026 mentre si valutava il metodo 2 (cloud) per la tesi ([[project-tesi-file-master]]). `ADM RESEARCH/` è un repo git con origin https://github.com/lorenzomarra93/ADM-RESEARCH.git, **visibilità public** (API GitHub: private False, size ~796 MB, 0 fork), ultimo push 11 mar 2026, 410 file tracciati fra cui 63 PDF della bibliografia (libri e articoli con copyright) e le pipeline Python. Nessun `.gitignore`; `sync.sh` fa `git add -A` + push: lanciato oggi caricherebbe .venv (1 GB), PDF oltre 100 MB (Fiorini 144 MB, Zotero .dmg 170 MB, rifiutati da GitHub) e tutto il resto (152 file nuovi o modificati). `gh` non è installato.

Cartella intera: 4,4 GB; solo testo (md, py, tex, bib, csv, lua, js, txt) 18 MB.

**Why:** copyright dei PDF ridistribuiti in pubblico; bando art. 20 (software, dati e know-how non divulgati senza ok del Conservatorio).
**How to apply:** detto a Lorenzo di rendere privato il repo (Settings → General → Danger Zone → Change visibility) e di non lanciare sync.sh così com'è; non cambiare visibilità né fare push senza sua conferma. Per il metodo 2 proposto un repo privato nuovo, solo testo, con lista bianca. Stato da verificare alla ripresa.

**1 dic 2026, dopo:** Lorenzo dice di aver eliminato i repo, ma alle 15 l'API li mostrava ancora pubblici (ADM-RESEARCH e Lorenzo-Marra-Phd-Research, vuoto): da verificare dopo il login gh. Vecchia `.git` di ADM RESEARCH spostata in `~/Backup/ADM-RESEARCH-git-2026-03`. Nuovo repo git locale nella radice `PHD - VScode/` (main, commit f5589ce, 1.602 file, ~1 GB; .gitignore: venv, pyc, audio/video, dmg, 4 PDF >50 MB, clone WAEnderer). `gh` 2.106 installato con brew; in attesa di `gh auth login` di Lorenzo per creare il repo PRIVATO `phd-vscode`, poi push automatico orario (launchd) e agente cloud alle 7:00. `ADM RESEARCH/sync.sh` ora agirebbe sul repo nuovo: da sostituire.

**1 dic 2026, 15:00:** dopo `gh auth login` risultavano ancora esistenti e pubblici: resi PRIVATI con `gh repo edit` (Lorenzo voleva eliminarli; per eliminarli serve `gh auth refresh -s delete_repo` o il sito). Vecchio sync.sh resta in ADM RESEARCH ma NON va usato (sostituito da _automazione/sincronizza.sh).
