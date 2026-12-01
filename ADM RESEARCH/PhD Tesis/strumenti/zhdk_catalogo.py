#!/usr/bin/env python3
"""Ricerca nel catalogo della biblioteca ZHdK (swisscovery, Primo VE) da riga di comando.

Uso:
  python3 zhdk_catalogo.py "spatial composition"            # solo ZHdK
  python3 zhdk_catalogo.py "Smalley spectromorphology" -n 20
  python3 zhdk_catalogo.py "ambisonics" --tutte              # tutte le biblioteche swisscovery
  python3 zhdk_catalogo.py "Barrett" --campo creator         # any | title | creator | sub
"""
import argparse
import json
import urllib.parse
import urllib.request

BASE = "https://zhdk.swisscovery.slsp.ch/primaws/rest/pub"
INST = "41SLSP_ZHK"
VID = "41SLSP_ZHK:ZHDK"


def get(url, token=None):
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {token}"} if token else {})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode()


def pulisci(v):
    # i campi Primo hanno sottocampi tipo "Nome $$Taut$$QNome"
    return [s.split("$$")[0].strip() for s in (v or [])]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("query")
    p.add_argument("-n", type=int, default=10)
    p.add_argument("--campo", default="any")
    p.add_argument("--tutte", action="store_true", help="cerca in tutte le biblioteche swisscovery")
    p.add_argument("--tipo", help="filtra per tipo: books | scores | audios | videos | other ...")
    p.add_argument("--recenti", action="store_true", help="ordina per data invece che per rilevanza")
    a = p.parse_args()

    token = get(f"{BASE}/institution/{INST}/guestJwt?isGuest=true&lang=en&viewId={VID}").strip('"')
    scope = "DN_and_CI" if a.tutte else "MyInstitution"
    params = {
        "inst": INST, "vid": VID, "lang": "en", "limit": a.n, "offset": 0,
        "q": f"{a.campo},contains,{a.query}", "scope": scope, "tab": f"{INST}_{scope}",
        "skipDelivery": "N", "sort": "date_d" if a.recenti else "rank",
        "pcAvailability": "false", "rtaLinks": "true",
    }
    if a.tipo:
        params["qInclude"] = f"facet_rtype,exact,{a.tipo}"
    d = json.loads(get(f"{BASE}/pnxs?{urllib.parse.urlencode(params)}", token))
    print(f"{d['info']['total']} risultati per «{a.query}»\n")
    for x in d.get("docs", []):
        dp = x["pnx"]["display"]
        autori = "; ".join(pulisci(dp.get("creator") or dp.get("contributor")))[:80]
        anno = (dp.get("creationdate") or ["?"])[0]
        tipo = (dp.get("type") or ["?"])[0]
        print(f"- {pulisci(dp.get('title'))[0]}\n  {autori} · {anno} · {tipo}")
        hold = (x.get("delivery") or {}).get("holding") or []
        for h in hold[:3]:
            print(f"  📍 {h.get('libraryCode', '')} {h.get('subLocation', '')} {h.get('callNumber', '')}"
                  f" [{h.get('availabilityStatus', '')}]")
        rid = (x["pnx"]["control"].get("recordid") or [""])[0]
        print(f"  https://zhdk.swisscovery.slsp.ch/discovery/fulldisplay?docid={rid}&vid={VID}\n")


if __name__ == "__main__":
    main()
