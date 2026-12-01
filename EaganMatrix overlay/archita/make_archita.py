"""Archita enarmonico sul ContinuuMini.

Crea:
  griglie_archita.mid   le due griglie di accordatura (posti 80 e 81) come messaggi MIDI da mandare al Mini
  Archita Enarmonico Tri.mid   il preset: doppia WaveBank triangolare + rumore nei filtri, rounding pieno, griglia 80

Griglia 80 (b0 nell'Editor): un tasto = un grado. Il do centrale (nota 60) suona 1/1 = do4,
  i tasti successivi salgono di un grado della scala; 7 tasti fanno un'ottava.
Griglia 81 (b1): le note restano dove sono sulla superficie (posizioni reali in cent);
  il rounding attira il dito al grado più vicino.
Protocollo: HakenMidi.h 10.80 (ccDataL = 38, defFirstTuning = 80, gridToFlash = 101, ccGrid = 51)
e Overlay Developer's Guide §10.
"""
import math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SCL = sys.argv[1] if len(sys.argv) > 1 else "/Users/lorenzomarra/Desktop/Ancient Greek Archytas Enharmonic.scl"
BASE = "/Users/lorenzomarra/Desktop/Haken Editor 1080/Firmware/SysPresets/ContinuuMini/Diatonic Cluster Triangle.mid"
NOISE = 6           # rumore negli ingressi dei filtri: 0.06 (ccMatDecHi = centesimi)
GRID_PRESET = 80


# ------------------------------------------------------------------ scala
def read_scl(path):
    lines = [l.strip() for l in open(path, encoding="latin-1") if not l.strip().startswith("!")]
    lines = [l for l in lines if l != ""]
    desc, n, vals = lines[0], int(lines[1].split()[0]), []
    for l in lines[2:2 + n]:
        tok = l.split()[0]
        if "." in tok:
            vals.append(float(tok))
        elif "/" in tok:
            a, b = tok.split("/")
            vals.append(1200 * math.log2(int(a) / int(b)))
        else:
            vals.append(1200 * math.log2(int(tok)))
    return desc, vals


desc, steps = read_scl(SCL)
period = steps[-1]
degrees = [0.0] + steps[:-1]          # cent di ogni grado dentro il periodo
N = len(degrees)


def pitch(k):
    """Nota (in semitoni MIDI con frazione) del grado k contato dal do centrale."""
    o, d = divmod(k, N)
    return 60 + (o * period + degrees[d]) / 100


def enc(v):
    n = int(math.floor(v))
    r = int(round((v - n) * 16384))
    if r >= 16384:
        n, r = n + 1, 0
    return [n & 127, (r >> 7) & 127, r & 127]


# griglia 80: un tasto per grado
g80 = [(60 + k, pitch(k)) for k in range(-80, 80) if 0.5 < pitch(k) < 128 and 0 <= 60 + k <= 127]
# griglia 81: posizioni reali (from = to)
g81 = [(pitch(k), pitch(k)) for k in range(-80, 80) if 0.5 < pitch(k) < 128]
for g in (g80, g81):
    assert len(g) <= 128 and all(g[i][0] < g[i + 1][0] for i in range(len(g) - 1))


def grid_msgs(slot, pts):
    m = [[0xBF, 109, slot]]
    for f, t in pts:
        for b in enc(f) + enc(t):
            m.append([0xBF, 38, b])
    m += [[0xBF, 38, 0]] * 6           # fine griglia
    m.append([0xBF, 109, 101])         # gridToFlash
    return m


GRID_MSGS = grid_msgs(80, g80) + grid_msgs(81, g81)


# ------------------------------------------------------------------ SMF
def vlq(v):
    out = [v & 127]
    v >>= 7
    while v:
        out.insert(0, (v & 127) | 128)
        v >>= 7
    return bytes(out)


def read_smf(path):
    b = open(path, "rb").read()
    assert b[:4] == b"MThd"
    fmt, ntr, div = int.from_bytes(b[8:10], "big"), int.from_bytes(b[10:12], "big"), int.from_bytes(b[12:14], "big")
    i, evs = 14, []
    while i < len(b):
        tag, ln = b[i:i + 4], int.from_bytes(b[i + 4:i + 8], "big")
        d = b[i + 8:i + 8 + ln]
        i += 8 + ln
        if tag != b"MTrk":
            continue
        j, rs = 0, None
        while j < len(d):
            dt = 0
            while True:
                c = d[j]; j += 1; dt = (dt << 7) | (c & 127)
                if c < 128:
                    break
            st = d[j]
            if st == 0xFF:
                t = d[j + 1]; j += 2
                l = 0
                while True:
                    c = d[j]; j += 1; l = (l << 7) | (c & 127)
                    if c < 128:
                        break
                evs.append([dt, bytes([0xFF, t]) + vlq(l) + d[j:j + l]]); j += l
                continue
            if st & 128:
                rs = st; j += 1
            n = 1 if (rs & 0xF0) in (0xC0, 0xD0) else 2
            evs.append([dt, bytes([rs]) + d[j:j + n]]); j += n
    return fmt, div, evs


def write_smf(path, div, evs):
    trk = b"".join(vlq(dt) + e for dt, e in evs)
    open(path, "wb").write(b"MThd" + (6).to_bytes(4, "big") + (0).to_bytes(2, "big") + (1).to_bytes(2, "big")
                           + div.to_bytes(2, "big") + b"MTrk" + len(trk).to_bytes(4, "big") + trk)


def cc(n, v, ch=16):
    return bytes([0xB0 | (ch - 1), n, v])


# ------------------------------------------------------------------ griglie come file MIDI
evs = [[0, bytes(m)] for m in GRID_MSGS]
for e in evs[1:]:
    e[0] = 2
evs.append([10, b"\xff\x2f\x00"])
write_smf(os.path.join(HERE, "griglie_archita.mid"), 960, evs)

# ------------------------------------------------------------------ preset
fmt, div, evs = read_smf(BASE)
out, text_done = [], False
k = 0
while k < len(evs):
    dt, e = evs[k]
    # testo di controllo (stream 1): autore
    if e == cc(56, 1) and not text_done:
        out.append([dt, e]); k += 1
        raw = []
        while k < len(evs) and evs[k][1][0] == 0xAF:
            raw += list(evs[k][1][1:]); k += 1
        txt = bytes(x for x in raw if x).decode("latin-1")
        txt = txt.replace("A=E.Eagan", "A=E.Eagan+L.Marra")
        data = list(txt.encode("latin-1"))
        pad = len(raw) - len(bytes(x for x in raw if x))
        data += [0] * max(pad, 1)
        if len(data) % 2:
            data.append(0)
        for a in range(0, len(data), 2):
            out.append([2, bytes([0xAF, data[a], data[a + 1]])])
        text_done = True
        continue
    out.append([dt, e])
    if e == cc(96, 20):                                   # dopo i parametri del preset
        out += [[2, cc(25, 127)], [2, cc(28, 127)], [2, cc(51, GRID_PRESET)]]
    if e == cc(45, 126):                                  # inizio matrice: riga del rumore
        out += [[2, cc(40, 0)],
                [2, cc(41, 21)], [2, cc(43, NOISE)], [2, cc(44, 49)],
                [2, cc(41, 24)], [2, cc(43, NOISE)], [2, cc(44, 49)]]
    k += 1
assert text_done
write_smf(os.path.join(HERE, "Archita Enarmonico Tri.mid"), div, out)

# ------------------------------------------------------------------ riepilogo
print(desc, "|", N, "gradi, periodo", round(period, 2), "cent")
print("gradi (cent):", [round(c, 2) for c in degrees])
print("griglia 80:", len(g80), "punti, da nota", g80[0][0], "a", g80[-1][0])
print("griglia 81:", len(g81), "punti")
print("ContinuuMini (52-80) con griglia 80:")
for nn in (52, 59, 60, 61, 62, 63, 64, 65, 66, 67, 80):
    t = dict(g80)[nn]
    print(f"  tasto {nn}: nota {t:.3f} = {440 * 2 ** ((t - 69) / 12):.1f} Hz")
print("messaggi griglie:", len(GRID_MSGS), "| preset:", len(evs), "->", len(out), "eventi")
