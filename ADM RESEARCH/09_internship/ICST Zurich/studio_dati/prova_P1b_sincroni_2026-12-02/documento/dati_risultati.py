"""Numeri e figura dei risultati della prima sessione (P1 v1.1, prove T01-T20). 2 dicembre 2026.

Uso: "ADM RESEARCH/.venv/bin/python" dati_risultati.py [SCHEDA.csv]      (serve matplotlib)
Scrive risultati_dati.json (letto da crea_risultati.py) e figura_risultati.png.
Usa la chiave, ma nel documento escono solo i totali per disposizione.
"""
import json
import statistics
import sys
from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

QUI = Path(__file__).resolve().parent
PROVA = QUI.parent
sys.path.insert(0, str(PROVA / "analisi"))
from analizza_risposte import (CATEGORIE, PUNTI_T, binom_coda, colonna, leggi, normalizza,  # noqa: E402
                               perm_appaiata)

SCHEDA = Path(sys.argv[1]) if len(sys.argv) > 1 else PROVA / "scheda_risposte_compilata.csv"
LAY = ("C0", "A", "X")
QUAL = ("brillantezza", "rumorosita")
ATTESA = {"A": "con", "X": "contro", "C0": "senza"}

chiave = {r["prova"]: r for r in leggi(str(PROVA / "chiave_SEGRETA.csv"))}
righe = leggi(str(SCHEDA))
pratica = [dict(prova=r["prova"], qs=colonna(r, "qualita").upper(), div=normalizza(colonna(r, "divisione")),
                sep=colonna(r, "separazione"), rapp=colonna(r, "rapporto").lower())
           for r in righe if r["prova"].startswith("PROVA") and colonna(r, "divisione")]
D = []
for r in righe:
    if r["prova"] not in chiave or not colonna(r, "divisione"):
        continue
    k = chiave[r["prova"]]
    s = colonna(r, "separazione")
    D.append(dict(prova=r["prova"], blocco=int(k["blocco"]), q=k["qualita"], lay=k["disposizione"],
                  rot=k["rotazione"], ruolo=k["ruolo"], div=normalizza(colonna(r, "divisione")),
                  sep=int(s) if s.isdigit() else None, rapp=colonna(r, "rapporto").lower(),
                  qs=colonna(r, "qualita").upper()[:1]))


def diff(idx, l1, l2):
    return [idx[(l1, r, u, b)] - idx[(l2, r, u, b)] for r in ("R1", "R2") for u in ("a", "b") for b in (1, 2)
            if (l1, r, u, b) in idx and (l2, r, u, b) in idx]


def test(d, unilaterale):
    if not d:
        return dict(m=None, p=None, n=0, pmin=None)
    m, p = perm_appaiata(d, unilaterale)
    pmin = 1 / 2 ** len(d) if unilaterale else 2 / 2 ** len(d)
    return dict(m=m, p=p, n=len(d), pmin=min(1.0, pmin))


out = dict(n=len(D), n_tot=len(chiave), qualita_ok=sum((d["qs"] == "B") == (d["q"] == "brillantezza") for d in D),
           pratica=pratica, qual={})
for q in QUAL:
    Q = [d for d in D if d["q"] == q]
    per = {}
    for lay in LAY:
        L = [d for d in Q if d["lay"] == lay]
        seps = [d["sep"] for d in L if d["sep"] is not None]
        per[lay] = dict(n=len(L), div=dict(Counter(d["div"] for d in L)), sep=seps,
                        sep_media=statistics.mean(seps) if seps else None,
                        rapp_ok=sum(d["rapp"] == ATTESA[lay] for d in L),
                        rapp=dict(Counter(d["rapp"] for d in L)))
    chiavi = lambda f: {(d["lay"], d["rot"], d["ruolo"], d["blocco"]): f(d) for d in Q}  # noqa: E731
    iT, iV = chiavi(lambda d: PUNTI_T.get(d["div"], 0.0)), chiavi(lambda d: float(d["div"] == "V"))
    iS = {k: v for k, v in chiavi(lambda d: d["sep"]).items() if v is not None}
    AX = [d for d in Q if d["lay"] in ("A", "X")]
    k_ok = sum(d["rapp"] == ATTESA[d["lay"]] for d in AX)
    out["qual"][q] = dict(n=len(Q), per=per,
                          H1=test(diff(iT, "A", "X"), True),
                          H2=dict(S=per["X"]["div"].get("S", 0), V=per["X"]["div"].get("V", 0)),
                          H2b_XA=test(diff(iV, "X", "A"), True), H2b_XC=test(diff(iV, "X", "C0"), True),
                          H3_AC=test(diff(iS, "A", "C0"), True), H3_XC=test(diff(iS, "X", "C0"), False),
                          rapp_AX=dict(ok=k_ok, n=len(AX), p=binom_coda(k_ok, len(AX), 0.5) if AX else None))
(QUI / "risultati_dati.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))

# ---- figura ---------------------------------------------------------------------------------------
COL = {"M": "#257de0", "S": "#f47230", "V": "#00b894", "3A": "#f2a600", "3B": "#ee7fac", "4": "#008a17",
       "?": "#9a9a9a"}
NOME = {"M": "M massa", "S": "S simili insieme", "V": "V gruppi misti", "3A": "3a", "3B": "3b", "4": "4 voci",
        "?": "? non so"}
RIGA = {"C0": "un punto (C0)", "A": "accordo (A)", "X": "contraddizione (X)"}
TESTO, SECONDARIO, GRIGLIA = "#1a1a1a", "#5f5f5f", "#e3e3e3"
plt.rcParams.update({"font.family": "Helvetica", "font.size": 8.5, "axes.edgecolor": GRIGLIA,
                     "axes.labelcolor": SECONDARIO, "xtick.color": SECONDARIO, "ytick.color": TESTO})
usate = [c for c in CATEGORIE if any(out["qual"][q]["per"][l]["div"].get(c) for q in QUAL for l in LAY)]
fig, ax = plt.subplots(2, 2, figsize=(6.5, 4.3), gridspec_kw=dict(height_ratios=[1, 1.05], hspace=0.62,
                                                                   wspace=0.12))
for j, q in enumerate(QUAL):
    a = ax[0, j]
    for i, lay in enumerate(reversed(LAY)):
        x = 0
        per = out["qual"][q]["per"][lay]
        for c in usate:
            v = per["div"].get(c, 0)
            if not v:
                continue
            a.barh(i, v, left=x, height=0.62, color=COL[c], edgecolor="white", linewidth=1.6)
            a.text(x + v / 2, i, f"{c} {v}", ha="center", va="center", color=TESTO, fontsize=8)
            x += v
        a.text(x + 0.12, i, f"n = {per['n']}", va="center", color=SECONDARIO, fontsize=7.5)
    a.set_xlim(0, 5.2)
    a.set_yticks(range(3))
    a.set_yticklabels([RIGA[l] for l in reversed(LAY)] if j == 0 else [])
    a.set_xlabel("prove")
    a.set_title(("Brillantezza" if q == "brillantezza" else "Rumorosità") + f" · divisione ({out['qual'][q]['n']} prove)",
                loc="left", fontsize=9, color=TESTO, fontweight="bold")
    a.tick_params(length=0)
    for s in ("top", "right", "left"):
        a.spines[s].set_visible(False)
    a.xaxis.grid(True, color=GRIGLIA, linewidth=0.6)
    a.set_axisbelow(True)

    b = ax[1, j]
    for i, lay in enumerate(reversed(LAY)):
        per = out["qual"][q]["per"][lay]
        conta = Counter()
        for v in per["sep"]:
            off = (conta[v] - (per["sep"].count(v) - 1) / 2) * 0.21
            conta[v] += 1
            b.plot(v, i + off, "o", ms=6.5, color="#9aa7b8", mec="white", mew=1.2, zorder=3)
        if per["sep_media"] is not None:
            b.plot([per["sep_media"]] * 2, [i - 0.33, i + 0.33], color=TESTO, lw=2, zorder=4,
                   solid_capstyle="round")
            b.text(per["sep_media"], i + 0.42, f"{per['sep_media']:.1f}".replace(".", ","), ha="center",
                   va="bottom", fontsize=7.5, color=TESTO)
    b.set_xlim(0.5, 7.5)
    b.set_ylim(-0.6, 2.75)
    b.set_xticks(range(1, 8))
    b.set_yticks(range(3))
    b.set_yticklabels([RIGA[l] for l in reversed(LAY)] if j == 0 else [])
    b.set_xlabel("separazione (1 una massa · 7 quattro voci)")
    b.set_title("separazione: prove (punti) e media (tratto)", loc="left", fontsize=8.5, color=TESTO)
    b.tick_params(length=0)
    for s in ("top", "right", "left"):
        b.spines[s].set_visible(False)
    b.xaxis.grid(True, color=GRIGLIA, linewidth=0.6)
    b.set_axisbelow(True)
maniglie = [plt.Rectangle((0, 0), 1, 1, color=COL[c]) for c in usate]
fig.legend(maniglie, [NOME[c] for c in usate], loc="upper center", ncol=len(usate), frameon=False,
           bbox_to_anchor=(0.55, 1.01), fontsize=8, handlelength=1.1, columnspacing=1.4)
fig.savefig(QUI / "figura_risultati.png", dpi=220, bbox_inches="tight", facecolor="white")
print(json.dumps({q: {l: (out["qual"][q]["per"][l]["n"]) for l in LAY} for q in QUAL}), out["n"], out["qualita_ok"])
