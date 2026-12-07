"""Estrae i file contenuti in un dispositivo Max for Live congelato (.amxd, contenitore mx@c).

Uso:  python3 -I estrai_amxd.py "GR-Motion 1.1.amxd" cartella_di_uscita
Scrive la patch principale, gli script .js e i motori .gendsp; per ogni .gendsp
scrive anche il codice dei codebox in un file .txt accanto.
"""
import json
import os
import struct
import sys


def estrai(percorso, uscita):
    d = open(percorso, "rb").read()
    base = d.find(b"mx@c")
    j = d.find(b"dlst")
    if base < 0 or j < 0:
        sys.exit("non è un dispositivo congelato (mx@c / dlst assenti)")
    fine = j + struct.unpack(">I", d[j + 4:j + 8])[0]
    p = j + 8
    os.makedirs(uscita, exist_ok=True)
    while p < fine:
        lun = struct.unpack(">I", d[p + 4:p + 8])[0]
        q, e, voce = p + 8, p + lun, {}
        while q < e:
            t = d[q:q + 4].decode()
            l = struct.unpack(">I", d[q + 4:q + 8])[0]
            voce[t] = d[q + 8:q + l]
            q += l
        nome = voce["fnam"].rstrip(b"\0").decode()
        sz = struct.unpack(">I", voce["sz32"])[0]
        of = struct.unpack(">I", voce["of32"])[0]
        dati = d[base + of:base + of + sz]
        open(os.path.join(uscita, nome), "wb").write(dati)
        print(f"{nome}\t{voce['type'].decode()}\t{sz}")
        if nome.endswith(".gendsp"):
            g = json.loads(dati.decode("utf-8", "replace").rstrip("\0"))
            codici = [b["box"]["code"] for b in g["patcher"]["boxes"] if b["box"].get("maxclass") == "codebox"]
            if codici:
                open(os.path.join(uscita, nome + ".txt"), "w").write("\n\n".join(codici))
        p = e


if __name__ == "__main__":
    estrai(sys.argv[1], sys.argv[2])
