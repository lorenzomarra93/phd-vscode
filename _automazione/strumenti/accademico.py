#!/usr/bin/env python3
"""Strumenti accademici per la tesi: bibliografia verificata, ricerca, accesso aperto.

Solo libreria standard. Fonti: OpenAlex (principale), Semantic Scholar (simili), doi.org.
Nessun dato personale nelle richieste.

Uso (dalla radice del repository):
  python3 _automazione/strumenti/accademico.py aggiungi DOI [--stato da-leggere] [--capitoli 3,5] [--perche "..."]
  python3 _automazione/strumenti/accademico.py importa FILE.bib --stato citata --capitoli 4
  python3 _automazione/strumenti/accademico.py lista [--stato da-leggere]
  python3 _automazione/strumenti/accademico.py stato CHIAVE NUOVO_STATO
  python3 _automazione/strumenti/accademico.py cerca "parole chiave" [--dal 2010] [--n 10]
  python3 _automazione/strumenti/accademico.py citanti DOI [--n 10]
  python3 _automazione/strumenti/accademico.py simili DOI [--n 10]
  python3 _automazione/strumenti/accademico.py aperto DOI
  python3 _automazione/strumenti/accademico.py c'e DOI_o_TITOLO
"""
import argparse, json, re, sys, time, unicodedata, urllib.parse, urllib.request
from datetime import date
from pathlib import Path

RADICE = Path(__file__).resolve().parents[2]
BIB = RADICE / "TESI " / "bibliografia" / "tesi.bib"
UA = {"User-Agent": "phd-thesis-bibliography-tool/1.0"}
STATI = ["da-leggere", "letta", "citata", "scartata"]


# ---------- rete ----------
def get_json(url, tentativi=3):
    for i in range(tentativi):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if e.code == 429 and i < tentativi - 1:
                time.sleep(3 * (i + 1)); continue
            raise
        except Exception:
            if i < tentativi - 1:
                time.sleep(2); continue
            raise


def pulisci_doi(d):
    d = d.strip()
    d = re.sub(r"^(https?://(dx\.)?doi\.org/|doi:)", "", d, flags=re.I)
    return d.lower()


def openalex_doi(doi):
    return get_json("https://api.openalex.org/works/doi:" + urllib.parse.quote(pulisci_doi(doi), safe="/"))


def ricostruisci_abstract(inv):
    if not inv:
        return ""
    pos = {}
    for parola, posti in inv.items():
        for p in posti:
            pos[p] = parola
    return " ".join(pos[k] for k in sorted(pos))


# ---------- testo ----------
def normalizza(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def cognome(nome):
    nome = nome.strip()
    if "," in nome:
        return nome.split(",")[0].strip()
    return nome.split()[-1] if nome.split() else nome


# ---------- BibTeX ----------
def leggi_bib(path=BIB):
    if not path.exists():
        return []
    testo = path.read_text(encoding="utf-8")
    voci = []
    for blocco in re.split(r"\n(?=@)", "\n" + testo):
        blocco = blocco.strip()
        m = re.match(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", blocco)
        if not m:
            continue
        campi = {}
        for c in ["doi", "title", "author", "year", "stato", "capitoli", "aggiunta", "oa"]:
            mm = re.search(r"\b" + c + r"\s*=\s*[{\"](.*?)[}\"]\s*,?\s*\n", blocco + "\n", re.S | re.I)
            if mm:
                campi[c] = re.sub(r"\s+", " ", re.sub(r"\\[`'^\"~=.uvHc]\s?", "", mm.group(1)).replace("{", "").replace("}", "")).strip()
        voci.append({"tipo": m.group(1), "chiave": m.group(2), "testo": blocco, **campi})
    return voci


def gia_presente(voci, doi=None, titolo=None):
    d = pulisci_doi(doi) if doi else None
    t = normalizza(titolo) if titolo else None
    for v in voci:
        if d and v.get("doi") and pulisci_doi(v["doi"]) == d:
            return v
        if t and v.get("title") and normalizza(v["title"]) == t:
            return v
    return None


def chiave_libera(voci, base):
    esistenti = {v["chiave"] for v in voci}
    if base not in esistenti:
        return base
    for s in "bcdefghijklmnopqrstuvwxyz":
        if base + s not in esistenti:
            return base + s
    return base + str(len(esistenti))


def esc(s):
    return (s or "").replace("{", "").replace("}", "").replace("&", r"\&").strip()


def voce_da_openalex(w, voci, stato, capitoli, perche):
    tipi = {"article": "article", "book": "book", "book-chapter": "incollection",
            "proceedings-article": "inproceedings", "dissertation": "phdthesis",
            "preprint": "misc", "review": "article"}
    tipo = tipi.get(w.get("type"), "misc")
    autori = [a["author"]["display_name"] for a in w.get("authorships", []) if a.get("author")]
    anno = w.get("publication_year") or ""
    primo = normalizza(cognome(autori[0])).replace(" ", "") if autori else "anonimo"
    parola = next((p for p in normalizza(w.get("title", "")).split() if len(p) > 3), "x")
    chiave = chiave_libera(voci, f"{primo}{anno}{parola}")
    fonte = ((w.get("primary_location") or {}).get("source") or {}).get("display_name", "")
    bib = w.get("biblio") or {}
    oa = w.get("best_oa_location") or {}
    oa_url = oa.get("pdf_url") or oa.get("landing_page_url") or ""
    campi = [("author", " and ".join(autori)), ("title", w.get("title", "")), ("year", str(anno))]
    if tipo == "article":
        campi.append(("journal", fonte))
    elif tipo in ("inproceedings", "incollection"):
        campi.append(("booktitle", fonte))
    elif tipo == "book" and fonte:
        campi.append(("publisher", fonte))
    for k_bib, k_oa in [("volume", "volume"), ("number", "issue")]:
        if bib.get(k_oa):
            campi.append((k_bib, bib[k_oa]))
    if bib.get("first_page"):
        campi.append(("pages", bib["first_page"] + ("--" + bib["last_page"] if bib.get("last_page") else "")))
    if w.get("doi"):
        campi.append(("doi", pulisci_doi(w["doi"])))
    campi += [("openalex", w.get("id", "").rsplit("/", 1)[-1]), ("oa", oa_url),
              ("stato", stato), ("capitoli", capitoli), ("aggiunta", date.today().isoformat()),
              ("perche", perche)]
    righe = [f"  {k} = {{{esc(v)}}}," for k, v in campi if v]
    return chiave, f"@{tipo}{{{chiave},\n" + "\n".join(righe) + "\n}"


def scrivi_voce(testo):
    BIB.parent.mkdir(parents=True, exist_ok=True)
    precedente = BIB.read_text(encoding="utf-8") if BIB.exists() else ""
    BIB.write_text(precedente.rstrip() + ("\n\n" if precedente.strip() else "") + testo + "\n", encoding="utf-8")


# ---------- comandi ----------
def cmd_aggiungi(a):
    voci = leggi_bib()
    w = openalex_doi(a.doi)
    if not w:
        print(f"NON VERIFICATA: {a.doi} non trovato su OpenAlex. Non aggiunta."); return 2
    if gia_presente(voci, w.get("doi"), w.get("title")):
        print(f"GIÀ PRESENTE: {w.get('title')}"); return 0
    chiave, testo = voce_da_openalex(w, voci, a.stato, a.capitoli, a.perche)
    scrivi_voce(testo)
    print(f"AGGIUNTA {chiave}: {w.get('title')} ({w.get('publication_year')})")


def cmd_importa(a):
    voci = leggi_bib()
    nuove = leggi_bib(Path(a.file))
    aggiunte = 0
    for v in nuove:
        if gia_presente(voci, v.get("doi"), v.get("title")) or any(x["chiave"] == v["chiave"] for x in voci):
            continue
        testo = v["testo"].rstrip().rstrip("}").rstrip().rstrip(",")
        extra = f",\n  stato = {{{a.stato}}},\n  capitoli = {{{a.capitoli}}},\n  aggiunta = {{{date.today().isoformat()}}},\n  fonte_import = {{{Path(a.file).name}}}\n}}"
        scrivi_voce(testo + extra)
        voci.append(v); aggiunte += 1
    print(f"Importate {aggiunte} voci da {a.file} (saltate {len(nuove) - aggiunte} già presenti).")


def cmd_lista(a):
    voci = leggi_bib()
    for v in voci:
        if a.stato and v.get("stato") != a.stato:
            continue
        print(f"{v['chiave']:<32} {v.get('stato', '?'):<11} {v.get('year', ''):<5} {v.get('title', '')[:70]}")
    print(f"-- {len(voci)} voci in tutto")


def cmd_stato(a):
    if a.nuovo not in STATI:
        print("Stati ammessi:", ", ".join(STATI)); return 2
    testo = BIB.read_text(encoding="utf-8")
    m = re.search(r"(@\w+\{" + re.escape(a.chiave) + r",.*?\n\})", testo, re.S)
    if not m:
        print("Chiave non trovata"); return 2
    blocco = m.group(1)
    if re.search(r"\bstato\s*=", blocco):
        nuovo = re.sub(r"(\bstato\s*=\s*\{)[^}]*(\})", r"\g<1>" + a.nuovo + r"\2", blocco)
    else:
        nuovo = blocco[:-1].rstrip().rstrip(",") + f",\n  stato = {{{a.nuovo}}}\n}}"
    BIB.write_text(testo.replace(blocco, nuovo), encoding="utf-8")
    print(f"{a.chiave}: stato → {a.nuovo}")


def stampa_lavori(lavori, voci):
    n = 0
    for w in lavori:
        if gia_presente(voci, w.get("doi"), w.get("title")):
            continue
        autori = ", ".join(cognome(x["author"]["display_name"]) for x in w.get("authorships", [])[:3] if x.get("author"))
        oa = (w.get("best_oa_location") or {})
        aperto = "aperto" if (w.get("open_access") or {}).get("is_oa") else "chiuso"
        print(f"- {autori} ({w.get('publication_year')}). {w.get('title')}. "
              f"DOI {pulisci_doi(w['doi']) if w.get('doi') else '—'} | citazioni {w.get('cited_by_count', 0)} | {aperto}"
              + (f" | {oa.get('pdf_url') or oa.get('landing_page_url')}" if aperto == "aperto" else ""))
        n += 1
    print(f"-- {n} candidati nuovi (già presenti in tesi.bib esclusi)")


def cmd_cerca(a):
    filtro = f"&filter=from_publication_date:{a.dal}-01-01" if a.dal else ""
    url = f"https://api.openalex.org/works?search={urllib.parse.quote(a.testo)}{filtro}&per-page={a.n}&sort=relevance_score:desc"
    stampa_lavori(get_json(url).get("results", []), leggi_bib())


def cmd_citanti(a):
    w = openalex_doi(a.doi)
    if not w:
        print("DOI non trovato"); return 2
    wid = w["id"].rsplit("/", 1)[-1]
    url = f"https://api.openalex.org/works?filter=cites:{wid}&sort=publication_date:desc&per-page={a.n}"
    print(f"Chi cita: {w.get('title')} ({w.get('publication_year')}), {w.get('cited_by_count')} citazioni in tutto")
    stampa_lavori(get_json(url).get("results", []), leggi_bib())


def cmd_simili(a):
    url = (f"https://api.semanticscholar.org/recommendations/v1/papers/forpaper/DOI:{urllib.parse.quote(pulisci_doi(a.doi), safe='/')}"
           f"?limit={a.n}&fields=title,year,externalIds,authors,citationCount,openAccessPdf")
    try:
        dati = get_json(url) or {}
    except Exception as e:
        print("Semantic Scholar non risponde:", e); return 1
    voci = leggi_bib()
    for p in dati.get("recommendedPapers", []):
        doi = (p.get("externalIds") or {}).get("DOI")
        if gia_presente(voci, doi, p.get("title")):
            continue
        autori = ", ".join(cognome(x["name"]) for x in (p.get("authors") or [])[:3])
        pdf = (p.get("openAccessPdf") or {}).get("url") or ""
        print(f"- {autori} ({p.get('year')}). {p.get('title')}. DOI {doi or '—'} | citazioni {p.get('citationCount')}" + (f" | {pdf}" if pdf else ""))


def cmd_aperto(a):
    w = openalex_doi(a.doi)
    if not w:
        print("DOI non trovato"); return 2
    print(f"{w.get('title')} ({w.get('publication_year')})")
    locs = [w.get("best_oa_location")] + (w.get("locations") or [])
    visti = set()
    for l in locs:
        if not l:
            continue
        for k in ("pdf_url", "landing_page_url"):
            u = l.get(k)
            if u and u not in visti and (l.get("is_oa") or k == "pdf_url"):
                visti.add(u); print(f"{k}: {u}")
    abs_ = ricostruisci_abstract(w.get("abstract_inverted_index"))
    if abs_:
        print("abstract:", abs_[:1500])
    if not visti:
        print("Nessuna versione ad accesso aperto nota.")


def cmd_ce(a):
    voci = leggi_bib()
    q = a.cosa
    v = gia_presente(voci, q if "/" in q else None, None if "/" in q else q)
    if not v and "/" not in q:
        nq = normalizza(q)
        v = next((x for x in voci if nq and nq in normalizza(x.get("title", ""))), None)
    print(f"SÌ: {v['chiave']} ({v.get('stato')})" if v else "NO")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    x = s.add_parser("aggiungi"); x.add_argument("doi"); x.add_argument("--stato", default="da-leggere")
    x.add_argument("--capitoli", default=""); x.add_argument("--perche", default=""); x.set_defaults(f=cmd_aggiungi)
    x = s.add_parser("importa"); x.add_argument("file"); x.add_argument("--stato", default="da-leggere")
    x.add_argument("--capitoli", default=""); x.set_defaults(f=cmd_importa)
    x = s.add_parser("lista"); x.add_argument("--stato"); x.set_defaults(f=cmd_lista)
    x = s.add_parser("stato"); x.add_argument("chiave"); x.add_argument("nuovo"); x.set_defaults(f=cmd_stato)
    x = s.add_parser("cerca"); x.add_argument("testo"); x.add_argument("--dal", type=int); x.add_argument("--n", type=int, default=10); x.set_defaults(f=cmd_cerca)
    x = s.add_parser("citanti"); x.add_argument("doi"); x.add_argument("--n", type=int, default=10); x.set_defaults(f=cmd_citanti)
    x = s.add_parser("simili"); x.add_argument("doi"); x.add_argument("--n", type=int, default=10); x.set_defaults(f=cmd_simili)
    x = s.add_parser("aperto"); x.add_argument("doi"); x.set_defaults(f=cmd_aperto)
    x = s.add_parser("c'e"); x.add_argument("cosa"); x.set_defaults(f=cmd_ce)
    a = p.parse_args()
    sys.exit(a.f(a) or 0)


if __name__ == "__main__":
    main()
