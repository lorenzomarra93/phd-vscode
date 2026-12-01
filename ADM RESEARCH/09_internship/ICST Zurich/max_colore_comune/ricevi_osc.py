"""Stampa i messaggi OSC che arrivano dalla patch (26 novembre 2026). Uso: python ricevi_osc.py [porta 9001]

Nessuna libreria esterna: legge indirizzo e argomenti float/int dei messaggi OSC semplici.
"""
import socket
import struct
import sys


def stringa(b, i):
    j = b.index(b"\0", i)
    s = b[i:j].decode("utf-8", "replace")
    return s, (j + 4) & ~3


def leggi(b):
    indirizzo, i = stringa(b, 0)
    tipi, i = stringa(b, i)
    args = []
    for t in tipi[1:]:
        if t == "f":
            args.append(round(struct.unpack(">f", b[i:i + 4])[0], 3)); i += 4
        elif t == "i":
            args.append(struct.unpack(">i", b[i:i + 4])[0]); i += 4
        elif t == "s":
            s, i = stringa(b, i); args.append(s)
    return indirizzo, args


porta = int(sys.argv[1]) if len(sys.argv) > 1 else 9001
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.bind(("127.0.0.1", porta))
print(f"in ascolto su 127.0.0.1:{porta} (Ctrl+C per uscire)")
ultimi = {}
while True:
    dati, _ = s.recvfrom(4096)
    try:
        a, v = leggi(dati)
    except Exception:
        continue
    ultimi[a] = v[0] if v else None
    if a.endswith("/34"):                         # una riga per giro completo
        print("  ".join(f"{k.split('/')[1][:3]}{k[-2:]} {ultimi[k]:.2f}" for k in sorted(ultimi)))
