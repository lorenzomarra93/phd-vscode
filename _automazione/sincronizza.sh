#!/bin/zsh
# Sincronizza la cartella "PHD - VScode" con il repository privato GitHub phd-vscode.
# Lanciato ogni ora da launchd (~/Library/LaunchAgents/it.lorenzomarra.phd-sync.plist).
# Log: ~/Library/Logs/phd-vscode-sync.log

export PATH="/opt/homebrew/bin:/usr/bin:/bin:/usr/sbin:/sbin"
REPO="/Users/lorenzomarra/Desktop/PHD - VScode"
LOG="$HOME/Library/Logs/phd-vscode-sync.log"
LIMITE=$((50 * 1024 * 1024))   # 50 MB

log() { print -r -- "$(date '+%Y-%m-%d %H:%M:%S') $*" >> "$LOG"; }

cd "$REPO" || { log "ERRORE: cartella non raggiungibile"; exit 1; }

# Un'altra operazione git in corso: si salta questo giro.
if [[ -e .git/index.lock || -d .git/rebase-merge || -d .git/rebase-apply ]]; then
  log "salto: operazione git in corso"; exit 0
fi

# Copia delle note di ricerca della memoria di Claude (senza quelle personali),
# così l'agente nel cloud sa che cosa è successo nelle sessioni.
MEM="$HOME/.claude/projects/-Users-lorenzomarra-Desktop-PHD---VScode/memory/"
if [[ -d "$MEM" ]]; then
  mkdir -p _automazione/contesto/memoria
  rsync -a --delete --delete-excluded \
    --exclude-from="$REPO/_automazione/memoria_esclusa.txt" \
    --include='*.md' --exclude='*' \
    "$MEM" _automazione/contesto/memoria/ 2>>"$LOG"
fi

# Zotero (solo se è aperto): libreria e annotazioni per l'agente nel cloud.
if [[ "$(curl -s -m 3 -o /dev/null -w '%{http_code}' 'http://localhost:23119/api/users/0/items?limit=1')" == "200" ]]; then
  python3 "$REPO/_automazione/strumenti/zotero_esporta.py" >>"$LOG" 2>&1
fi

# I .docx della tesi li scrive GitHub: se Lorenzo li ha modificati in Word,
# la sua versione va al sicuro in "TESI /modifiche_word/" e il file torna com'era,
# così non nascono conflitti e le modifiche si possono riportare nel .md.
git diff --name-only -z -- 'TESI /*.docx' 'TESI /versioni/*.docx' | while IFS= read -r -d '' f; do
  mkdir -p "TESI /modifiche_word"
  dest="TESI /modifiche_word/${${f:t}%.docx}_$(date '+%Y-%m-%d_%H%M').docx"
  cp -p -- "$f" "$dest" && git checkout -q -- "$f" && log "modifiche Word messe al sicuro: $dest"
done

git add -A 2>>"$LOG"

# Nessun file oltre i 50 MB: si tolgono dal commit e si annotano.
git diff --cached --name-only -z | while IFS= read -r -d '' f; do
  if [[ -f "$f" ]] && (( $(stat -f%z "$f") > LIMITE )); then
    git reset -q -- "$f"
    log "escluso perché oltre 50 MB: $f"
  fi
done

if ! git diff --cached --quiet; then
  n=$(git diff --cached --name-only | wc -l | tr -d ' ')
  git commit -q -m "sincronizzazione automatica: $n file" && log "commit: $n file"
fi

# Senza rete si riprova al giro dopo.
if ! git ls-remote -q origin HEAD >/dev/null 2>&1; then
  log "rete o GitHub non raggiungibili, riprovo più tardi"; exit 0
fi

# Prende le modifiche accettate da GitHub (es. digest dell'agente), poi carica.
if ! git pull -q --rebase --autostash origin main 2>>"$LOG"; then
  git rebase --abort 2>/dev/null
  log "ERRORE: conflitto nel pull, nessun caricamento (serve una sessione con Claude)"
  exit 1
fi

# Le copie Word le rigenera GitHub (.github/workflows/tesi_word.yml) a ogni push dei .md.

if git push -q origin main 2>>"$LOG"; then
  log "caricato su GitHub"
else
  log "ERRORE: push non riuscito"
fi
