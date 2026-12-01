"""Confronta l'analisi di timbro_spazio.py con gli eventi veri di genera_eventi_prova.py (26 novembre 2026).

Uso: python prova_qualita_eventi.py CARTELLA   (contiene eventi_veri.csv e analisi_eventi.csv)
"""
import csv, sys
import numpy as np

D = sys.argv[1]
veri = list(csv.DictReader(open(D + "/eventi_veri.csv")))
an = list(csv.DictReader([l for l in open(D + "/analisi_eventi.csv") if not l.startswith("#")]))
nomi = {int(r["traccia"]): r["nome"] for r in veri}
print("traccia             eventi  attacco          brill.           rumor.           densita'         dinamica         (mediana [min-max]; f0 trovate)")
for k in sorted(nomi):
    v = [r for r in veri if int(r["traccia"]) == k]
    a = [r for r in an if int(r["traccia"]) == k]

    def med(c):
        x = [float(r[c]) for r in a if r[c] != ""]
        return f"{np.median(x):.2f}[{min(x):.2f}-{max(x):.2f}]" if x else "      —      "
    f0 = sorted({round(float(r["f0_hz"])) for r in a if r["f0_hz"] != ""})
    print(f"{k} {nomi[k]:15s} {len(v):2d}/{len(a):2d}  {med('q_attacco')} {med('q_brillantezza')} {med('q_rumorosita')} {med('q_densita')} {med('q_dinamica')}  f0={f0}")
err = []
for k in nomi:
    v = [float(r["inizio_s"]) for r in veri if int(r["traccia"]) == k]
    a = [float(r["inizio_s"]) for r in an if int(r["traccia"]) == k]
    err += [min(abs(t - x) for x in a) for t in v if a]
print("errore sugli attacchi (s): mediana %.3f, massimo %.3f" % (np.median(err), max(err)))
