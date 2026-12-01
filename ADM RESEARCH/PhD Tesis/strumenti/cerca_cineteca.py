"""Cerca titoli nel catalogo film della Cineteca di Bologna e riporta i formati delle copie.
Uso: python3 cerca_cineteca.py film_candidati.txt   (righe "Titolo|anno")
Usa la stessa richiesta del sito (admin-ajax, azione archivio_audiovisivo_apply_filters).
"""
import json, re, html, subprocess, sys, time
def post(q):
    r=subprocess.run(["curl","-sS","-A","Mozilla/5.0","--max-time","30","-X","POST","https://cinetecadibologna.it/archivi/wp-admin/admin-ajax.php",
      "-F","action=archivio_audiovisivo_apply_filters","-F","archive_page_id=280","-F","catalogo=film","-F","pag=1","-F","navigation=load-more",
      "-F",f"filters_query=cerca={q}","-F","filters=filter_search","-F",f"cerca={q}"],capture_output=True,text=True)
    try: return json.loads(r.stdout)["items"]
    except Exception: return ""
def detail(fid):
    r=subprocess.run(["curl","-sSL","-A","Mozilla/5.0","--max-time","30",f"https://cinetecadibologna.it/archivi/archivio/archivio-audiovisivi/catalogo-film/film/?film={fid}"],capture_output=True,text=True)
    t=re.sub(r"<[^>]+>","\n",r.stdout); t=html.unescape(t)
    L=[l.strip() for l in t.split("\n") if l.strip()]
    fm=[L[i+1] for i,l in enumerate(L) if l=="Formato" and i+1<len(L)]
    return fm
cands=[l.strip() for l in open(sys.argv[1]) if l.strip()]
for c in cands:
    title,year=c.split("|")
    items=post(title)
    found=[]
    for m in re.finditer(r'film=(\d+)\\?"[^<]*<h1[^>]*>([^<]*)<.*?Anno di produzione:<\\?/span>(\d{4})',items,re.S):
        fid,t,y=m.groups()
        if y==year: found.append((fid,html.unescape(t)))
    if not found:
        print(f"{title} ({year}): NON TROVATO"); continue
    for fid,t in found[:2]:
        fm=detail(fid)
        print(f"{title} ({year}): {t} -> {', '.join(fm) if fm else 'formato non indicato'}")
    time.sleep(0.5)
