#!/usr/bin/env python3
"""Controlli automatici sul file della tesi. Scrive la parte automatica di TESI /salute_della_tesi.md.

Uso (dalla radice del repository):  python3 _automazione/strumenti/controlli.py
Nessuna rete: legge solo TESI /Tesi_Lorenzo_Marra.md e TESI /bibliografia/tesi.bib.
"""
import re, sys, unicodedata
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from accademico import leggi_bib, cognome  # noqa: E402

RADICE = Path(__file__).resolve().parents[2]
TESI = RADICE / "TESI " / "Tesi_Lorenzo_Marra.md"
SALUTE = RADICE / "TESI " / "salute_della_tesi.md"
INIZIO, FINE = "<!-- CONTROLLI AUTOMATICI: INIZIO -->", "<!-- CONTROLLI AUTOMATICI: FINE -->"
OBIETTIVI = {1: 5000, 2: 8000, 3: 8000, 4: 8000, 5: 10000, 6: 8000, 7: 7000, 8: 3000}
SPIE = [(r"—", "trattino lungo"), (r"\bin questo capitolo\b", "anticipazione"), (r"\bcome vedremo\b", "anticipazione"),
        (r"\bvedremo\b", "anticipazione"), (r"\bè importante notare\b", "formula vuota"), (r"\bnon è un caso\b", "formula vuota"),
        (r"\bviene (?:effettuat|realizzat|svolt)\w*", "passivo da evitare"), (r"\bal fine di\b", "formula pesante")]


def piatto(s):
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()


def capitoli(testo):
    parti = re.split(r"(?m)^# (\d)\. ", testo)
    out = {}
    for i in range(1, len(parti) - 1, 2):
        n = int(parti[i]); corpo = parti[i + 1]
        corpo = re.split(r"(?m)^# (?!\d)", corpo)[0]          # fino alla prossima sezione non numerata
        prosa = corpo.split("## Scheda di lavoro")[0]          # solo il testo, non la scheda
        out[n] = (corpo, prosa)
    return out


def parole(prosa):
    righe = [r for r in prosa.split("\n")[1:]
             if not r.startswith(("- `", "|", ">", "![", "$$")) and not re.fullmatch(r"\*\*[^*]+\*\*\s*", r)]
    return len(re.findall(r"\b\w+\b", "\n".join(righe)))


def citazioni(prosa):
    pat = re.compile(r"\b([A-ZÀ-Ý][\w'’\-]+)(?:\s+(?:e|and|&)\s+[A-ZÀ-Ý][\w'’\-]+|\s+et al\.)?,?\s+\(?((?:19|20)\d{2})[a-z]?\b")
    escludi = {"Battuta", "Tabella", "Figura", "ITU", "BS", "Nuendo", "Dolby", "Atmos", "Max", "Dodici", "Marra"}
    return {(m.group(1), m.group(2)) for m in pat.finditer(prosa) if m.group(1) not in escludi and not m.group(1).isupper()}


def main():
    testo = TESI.read_text(encoding="utf-8")
    voci = leggi_bib()
    indice_bib = {(piatto(cognome(a.split(" and ")[0])), v.get("year", "")) for v in voci for a in [v.get("author", "")] if a}
    caps = capitoli(testo)
    r = [INIZIO, f"## Controlli automatici ({date.today().isoformat()})", "",
         "| Cap. | Parole di testo | Obiettivo | % |", "|---|---|---|---|"]
    tot = 0
    for n in sorted(caps):
        w = parole(caps[n][1]) if "## " + str(n) + "." in caps[n][1] else 0
        tot += w
        r.append(f"| {n} | {w} | {OBIETTIVI.get(n, 0)} | {round(100 * w / OBIETTIVI.get(n, 1))} % |")
    r += [f"| tot. | {tot} | {sum(OBIETTIVI.values())} | {round(100 * tot / sum(OBIETTIVI.values()))} % |", ""]

    mancanti, spie = [], []
    for n, (_, prosa) in sorted(caps.items()):
        for nome, anno in sorted(citazioni(prosa)):
            if (piatto(nome), anno) not in indice_bib:
                mancanti.append(f"cap. {n}: {nome} {anno}")
        for pat, etichetta in SPIE:
            k = len(re.findall(pat, prosa, re.I))
            if k:
                spie.append(f"cap. {n}: {etichetta} «{pat.strip(chr(92)+'b')}» × {k}")
    stati = {}
    for v in voci:
        stati[v.get("stato", "?")] = stati.get(v.get("stato", "?"), 0) + 1
    r += [f"**Bibliografia** (`bibliografia/tesi.bib`): {len(voci)} voci; " + ", ".join(f"{k} {v}" for k, v in sorted(stati.items())) + ".", ""]
    r += ["**Citazioni nel testo senza voce in tesi.bib** (da controllare: il riconoscimento è approssimativo):", ""]
    r += [f"- {m}" for m in mancanti] or ["- nessuna"]
    r += ["", "**Segni di stile da rivedere** (KISS, niente anticipazioni, niente trattini lunghi):", ""]
    r += [f"- {s}" for s in spie] or ["- nessuno"]
    r += ["", FINE]
    blocco = "\n".join(r)
    if SALUTE.exists():
        vecchio = SALUTE.read_text(encoding="utf-8")
        if INIZIO in vecchio:
            nuovo = re.sub(re.escape(INIZIO) + r".*?" + re.escape(FINE), blocco, vecchio, flags=re.S)
        else:
            nuovo = vecchio.rstrip() + "\n\n" + blocco + "\n"
    else:
        nuovo = "# Salute della tesi\n\nAggiornato ogni domenica dall'agente. La parte fra i commenti è automatica (`controlli.py`); sotto, il valutatore esterno.\n\n" + blocco + "\n\n## Valutatore esterno\n\n*Ancora nessuna lettura.*\n"
    SALUTE.write_text(nuovo, encoding="utf-8")
    print(blocco)


if __name__ == "__main__":
    main()
