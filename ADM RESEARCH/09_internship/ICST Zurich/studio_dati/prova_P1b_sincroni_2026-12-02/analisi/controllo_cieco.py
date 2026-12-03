"""Controllo a metà prova, senza aprire la chiave (P1 v1.1, 2 dic 2026).

Uso: python controllo_cieco.py SCHEDA.csv

Legge solo le risposte. Dice se il formato è a posto e se le risposte variano, divise per la qualità che
chi ascolta ha scritto (B/R). Non legge disposizioni, rotazioni né ruoli: si può lanciare a metà prova
senza svelare nulla. Dalla chiave prende solo la colonna "qualita", e ne stampa solo il conteggio totale.
Le risposte che variano sono una condizione necessaria perché la prova funzioni, non una prova che funzioni:
se seguono lo spazio lo dice solo analizza_risposte.py, a prova finita.
"""
import statistics
import sys
from collections import Counter

from analizza_risposte import CATEGORIE, QUI, colonna, leggi, normalizza

RAPPORTI = {"con", "contro", "senza", "?"}


def main():
    righe = [r for r in leggi(sys.argv[1]) if r.get("prova", "").startswith("T")]
    fatte = [r for r in righe if colonna(r, "divisione")]
    print(f"Prove T compilate: {len(fatte)} su {len(righe)}\n")
    if not fatte:
        return

    problemi = []
    for r in fatte:
        div_scritta = colonna(r, "divisione")
        if normalizza(div_scritta) == "?" and div_scritta.strip() != "?":
            problemi.append(f"{r['prova']}: divisione '{div_scritta}' non è un codice (conta come ?)")
        sep = colonna(r, "separazione")
        if not (sep.isdigit() and 1 <= int(sep) <= 7):
            problemi.append(f"{r['prova']}: separazione '{sep}' non è un intero da 1 a 7")
        if colonna(r, "rapporto").lower() not in RAPPORTI:
            problemi.append(f"{r['prova']}: rapporto '{colonna(r, 'rapporto')}' non valido")
        if colonna(r, "qualita").upper()[:1] not in ("B", "R"):
            problemi.append(f"{r['prova']}: qualità '{colonna(r, 'qualita')}' non è B o R")
    senza_note = sum(1 for r in fatte if not colonna(r, "note"))
    print("Formato: " + ("a posto" if not problemi else f"{len(problemi)} problemi"))
    for p in problemi:
        print("  - " + p)
    print(f"Prove senza note: {senza_note}\n")

    chiave = {r["prova"]: r["qualita"] for r in leggi(str(QUI.parent / "chiave_SEGRETA.csv"))}
    con_q = [r for r in fatte if colonna(r, "qualita")]
    giuste = sum((colonna(r, "qualita").upper()[:1] == "B") == (chiave.get(r["prova"]) == "brillantezza")
                 for r in con_q)
    print(f"Qualità riconosciuta: {giuste} su {len(con_q)} (solo il totale)\n")

    for q, nome in (("B", "brillantezza (secondo te)"), ("R", "rumorosità (secondo te)")):
        G = [r for r in fatte if colonna(r, "qualita").upper()[:1] == q]
        if not G:
            continue
        div = Counter(normalizza(colonna(r, "divisione")) for r in G)
        sep = [int(colonna(r, "separazione")) for r in G if colonna(r, "separazione").isdigit()]
        rap = Counter(colonna(r, "rapporto").lower() for r in G)
        print(f"## {nome}: {len(G)} prove")
        print("  divisione:  " + "  ".join(f"{c} {div[c]}" for c in CATEGORIE if div[c]))
        if sep:
            dev = statistics.pstdev(sep)
            print(f"  separazione: da {min(sep)} a {max(sep)}, media {statistics.mean(sep):.1f}, "
                  f"deviazione {dev:.2f}  " + " ".join(f"{v}:{sep.count(v)}" for v in range(1, 8) if v in sep))
        print("  rapporto:   " + "  ".join(f"{k} {v}" for k, v in rap.most_common()))
        dominante, n_dom = div.most_common(1)[0]
        if n_dom / len(G) >= 0.9 and (not sep or statistics.pstdev(sep) < 0.5):
            print(f"  -> quasi sempre {dominante} con separazione costante: rischio di tetto o pavimento")
        elif n_dom / len(G) >= 0.9:
            print(f"  -> la divisione è quasi sempre {dominante}, ma la separazione varia: può misurare C1b")
        else:
            print("  -> divisione e separazione variano: condizione necessaria per C1 e C1b")
        print()
    print("Se le risposte seguono le disposizioni lo dice solo analizza_risposte.py, a prova finita.")


if __name__ == "__main__":
    main()
