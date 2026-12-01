#!/usr/bin/env python3
"""Esporta dalla libreria Zotero locale (API locale, porta 23119) i dati che servono all'agente nel cloud.

Scrive in _automazione/contesto/zotero/:
  libreria.bib      tutte le voci principali in BibTeX
  annotazioni.md    sottolineature e commenti, raggruppati per testo, con la pagina

Lanciato da sincronizza.sh solo se Zotero è aperto. Solo libreria standard + zotero-cli.
"""
import json, subprocess, sys, urllib.request
from collections import defaultdict
from datetime import datetime
from pathlib import Path

RADICE = Path(__file__).resolve().parents[2]
OUT = RADICE / "_automazione" / "contesto" / "zotero"
API = "http://localhost:23119/api/users/0"
CLI = Path.home() / ".local" / "bin" / "zotero-cli"


def get(url):
    with urllib.request.urlopen(url, timeout=60) as r:
        return r.read().decode("utf-8")


def esporta_bib():
    parti, start = [], 0
    while True:
        blocco = get(f"{API}/items/top?format=bibtex&limit=100&start={start}")
        n = blocco.count("\n@") + (1 if blocco.startswith("@") else 0)
        if n == 0:
            break
        parti.append(blocco.strip())
        if n < 100:
            break
        start += 100
    testo = "\n\n".join(parti) + "\n"
    (OUT / "libreria.bib").write_text(testo, encoding="utf-8")
    return testo.count("\n@") + (1 if testo.startswith("@") else 0)


def esporta_annotazioni():
    r = subprocess.run([str(CLI), "--json", "annotations", "list", "--limit", "10000"],
                       capture_output=True, text=True, timeout=300)
    dati = json.loads(r.stdout).get("data", []) if r.stdout.strip().startswith("{") else []
    per_testo = defaultdict(list)
    for a in dati:
        per_testo[(a.get("parent_title") or "senza titolo", a.get("item_key", ""))].append(a)
    righe = [f"# Annotazioni Zotero di Lorenzo", "",
             f"Esportate il {datetime.now():%Y-%m-%d %H:%M}: {len(dati)} annotazioni su {len(per_testo)} testi. "
             "Sono le sue letture: trattale come fonti primarie per le note di lettura.", ""]
    for (titolo, chiave), lista in sorted(per_testo.items(), key=lambda x: x[0][0].lower()):
        righe += [f"## {titolo}", f"chiave Zotero: `{chiave}`", ""]
        for a in sorted(lista, key=lambda x: (x.get("page_index") or 0)):
            testo = " ".join((a.get("text") or "").split())
            nota = " ".join((a.get("comment") or "").split())
            riga = f"- p. {a.get('page', '?')} [{a.get('type', '')}, {a.get('color_category', '')}]"
            if testo:
                riga += f" «{testo}»"
            if nota:
                riga += f" — commento: {nota}"
            righe.append(riga)
        righe.append("")
    (OUT / "annotazioni.md").write_text("\n".join(righe), encoding="utf-8")
    return len(dati), len(per_testo)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    try:
        n_bib = esporta_bib()
        n_ann, n_testi = esporta_annotazioni()
    except Exception as e:
        print(f"Zotero non raggiungibile o errore: {e}")
        sys.exit(1)
    print(f"Zotero: {n_bib} voci, {n_ann} annotazioni su {n_testi} testi")


if __name__ == "__main__":
    main()
