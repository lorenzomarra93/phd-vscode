"""Nomi in codice e ordine d'ascolto per la prova aggregazione / separazione (2 dic 2026).
Uso: python chiave.py  -> scrive chiave_SEGRETA.csv (versione -> codice) e ordine_ascolto.csv (solo codici).
Non aprire chiave_SEGRETA.csv prima di aver compilato la scheda d'ascolto."""
import csv, random, string
from pathlib import Path
QUI = Path(__file__).parent
QUALITA = ["brillantezza", "rumorosita", "attacco", "densita"]
VERSIONI = ["regola+", "regola-", "caso+", "caso-"]
r = random.SystemRandom()
codici = r.sample(["".join(t) for t in __import__("itertools").product(string.ascii_uppercase, repeat=3)], 16)
righe = [(q, v, c) for (q, v), c in zip([(q, v) for q in QUALITA for v in VERSIONI], codici)]
with open(QUI / "chiave_SEGRETA.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["qualita", "versione", "codice", "file_render"])
    for q, v, c in righe: w.writerow([q, v, c, f"render/{c}.wav"])
ordine = [c for _, _, c in righe]; r.shuffle(ordine)
with open(QUI / "ordine_ascolto.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["n", "codice"])
    for i, c in enumerate(ordine, 1): w.writerow([i, c])
print("scritti chiave_SEGRETA.csv e ordine_ascolto.csv")
