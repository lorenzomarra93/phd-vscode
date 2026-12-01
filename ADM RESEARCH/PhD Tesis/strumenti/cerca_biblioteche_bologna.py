"""Cerca film nel catalogo delle biblioteche di Bologna (OPAC Sebina, sol.unibo.it) e dice se una copia è in Salaborsa.
Uso: python3 cerca_biblioteche_bologna.py lista.txt   (righe "Titolo|anno")
Il formato letto dalla scheda è indicativo (DVD, Blu-ray, Dolby/DTS): controllare la scheda.
"""
import re, html, subprocess, sys, urllib.parse
def get(url):
    return subprocess.run(["curl","-sSL","-A","Mozilla/5.0","--max-time","40",url],capture_output=True,text=True).stdout
def text(h):
    h=re.sub(r"<script.*?</script>|<style.*?</style>","",h,flags=re.S)
    return [l.strip() for l in html.unescape(re.sub(r"<[^>]+>","\n",h)).split("\n") if l.strip()]
for line in open(sys.argv[1]):
    if not line.strip(): continue
    title,year=line.strip().split("|")
    h=get("https://sol.unibo.it/SebinaOpac/query/"+urllib.parse.quote(f"TI:{title}"))
    docs=re.split(r'class="[^"]*documento" id="listadocumenti_',h)[1:]
    out=[]
    for d in docs:
        if "tdoc-MV" not in d: continue
        idm=re.search(r'data-idopac="([^"]+)"',d)
        tm=re.search(r'titolo[^>]*>\s*<a[^>]*>\s*([^<]+?)\s*</a>',d,re.S)
        ym=re.search(r'meta-annopubblicazione">\s*(\d{4})',d)
        locs=[html.unescape(x).strip() for x in re.findall(r'title="Premi qui[^"]*">\s*([^<]+?)\s*</a>',d)]
        sal=any("Salaborsa" in l for l in locs)
        out.append((idm.group(1) if idm else "?", html.unescape(tm.group(1)) if tm else "?", ym.group(1) if ym else "?", sal, len(locs)))
    hits=[o for o in out if o[1].lower().startswith(title.lower()[:12].lower()) or title.lower() in o[1].lower()]
    if not hits:
        print(f"{title} ({year}): nessun video trovato"); continue
    for idv,t,y,sal,n in hits[:4]:
        det=" ".join(text(get(f"https://sol.unibo.it/SebinaOpac/resource/{idv}")))
        fmt=", ".join(sorted(set(m.group(0) for m in re.finditer(r"(Blu-?ray|DVD[- ]?Video|DVD|4K|Ultra HD|Dolby[^;,.]{0,25}|DTS[^;,.]{0,20}|5\.1|7\.1|Atmos)",det,re.I))))[:160]
        print(f"{title} ({year}): {t} [{y}] Salaborsa: {'SÌ' if sal else 'no'} (in {n} biblioteche) | {fmt}")
