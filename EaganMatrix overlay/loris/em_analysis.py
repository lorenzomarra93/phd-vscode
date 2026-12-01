"""Lettura e scrittura delle analisi additive EaganMatrix (file "nome-AnalysisN.mid" di Loris Synth).

Formato ricostruito il 13 ottobre 2026 da HakenMidi.h 10.80 e dai 6 file gratuiti di Loris Synth
(tutti verificati: CRC corretto, ricodifica identica al byte).

File MIDI (formato 0, 480 tick per semiminima), canale 16:
  cc109 18 (startData) -> 16 byte di intestazione -> pausa -> 131072 byte di dati -> cc109 20 (endDataDownload)
Due byte per messaggio dData 0xA8..0xAB. ATTENZIONE: il bit 0 dello status porta il bit alto del
SECONDO byte e il bit 1 quello del PRIMO (il commento di HakenMidi.h dice il contrario).
Intestazione (big endian): slot 1..40 | 0x40 yy mm dd | lunghezza 131088 | CRC.
CRC: crc = 0xAA5555AA; per ogni parola a 32 bit big endian dei dati: crc ^= w; crc = rotl(crc, 1).
Dati: 512 fette x 256 byte:
  [0:64]    ampiezza log 7 bit per parziale  amp = (exp(v * 0.08122942468) - 1) / 65536; v >= 0x80 = fase, ampiezza 0
  [64:128]  rumorosità log 7 bit, stesse unità dell'ampiezza
  [128:256] 64 frequenze log a 16 bit big endian  nn = v * 0.002746582 - 43.234424 (numero di nota MIDI)
"""
import datetime
import numpy as np

N_FRAMES, N_PART, FRAME_BYTES = 512, 64, 256
DATA_BYTES = N_FRAMES * FRAME_BYTES
CRC_SEED = 0xAA5555AA
TICKS_PER_QN = 480


# ------------------------------------------------------------------ MIDI di basso livello
def _read_track(path):
    b = open(path, "rb").read()
    assert b[:4] == b"MThd"
    i, events = 14, []
    while i < len(b):
        tag, ln = b[i:i + 4], int.from_bytes(b[i + 4:i + 8], "big")
        d, i = b[i + 8:i + 8 + ln], i + 8 + ln
        if tag != b"MTrk":
            continue
        j, rs = 0, None
        while j < len(d):
            dt = 0
            while True:
                c = d[j]; j += 1; dt = (dt << 7) | (c & 0x7F)
                if c < 0x80:
                    break
            st = d[j]
            if st == 0xFF:
                ln2 = d[j + 2]; j += 3 + ln2
                continue
            if st & 0x80:
                rs = st; j += 1
            n = 1 if (rs & 0xF0) in (0xC0, 0xD0) else 2
            events.append((dt, rs, tuple(d[j:j + n]))); j += n
    return events


def _vlq(n):
    out = [n & 0x7F]
    n >>= 7
    while n:
        out.insert(0, (n & 0x7F) | 0x80)
        n >>= 7
    return bytes(out)


def _write_track(path, events):
    trk = bytearray()
    for dt, st, data in events:
        trk += _vlq(dt)
        trk.append(st)                                # niente running status, come i file di Loris
        trk += bytes(data)
    trk += b"\x0a\xff\x2f\x00"                     # fine traccia dopo 10 tick
    head = b"MThd" + (6).to_bytes(4, "big") + (0).to_bytes(2, "big") + (1).to_bytes(2, "big") + TICKS_PER_QN.to_bytes(2, "big")
    open(path, "wb").write(head + b"MTrk" + len(trk).to_bytes(4, "big") + trk)


def _pairs_to_bytes(events):
    out = []
    for _, st, d in events:
        if 0xA8 <= st <= 0xAB:
            out += [d[0] | (0x80 if st & 2 else 0), d[1] | (0x80 if st & 1 else 0)]
    return bytes(out)


def _byte_pair_event(a, b):
    st = 0xA8 | (2 if a & 0x80 else 0) | (1 if b & 0x80 else 0)
    return st, (a & 0x7F, b & 0x7F)


def crc32(data):
    crc = CRC_SEED
    for k in range(0, len(data), 4):
        crc ^= int.from_bytes(data[k:k + 4], "big")
        crc = ((crc << 1) | (crc >> 31)) & 0xFFFFFFFF
    return crc


# ------------------------------------------------------------------ lettura
def read(path):
    """Restituisce un dizionario: slot, date, freq_hz, nn, amp, noise (array 512 x 64), raw."""
    p = _pairs_to_bytes(_read_track(path))
    hdr, data = p[:16], p[16:]
    assert len(data) == DATA_BYTES, len(data)
    stored = int.from_bytes(hdr[12:16], "big")
    if crc32(data) != stored:
        raise ValueError("CRC non valido")
    fr = np.frombuffer(data, dtype=np.uint8).reshape(N_FRAMES, FRAME_BYTES)
    amp_v = fr[:, 0:64].astype(int)
    noise_v = fr[:, 64:128].astype(int)
    freq_v = (fr[:, 128::2].astype(int) << 8) | fr[:, 129::2].astype(int)
    nn = freq_v * 0.002746582 - 43.234424
    amp = np.where(amp_v >= 0x80, 0.0, (np.exp(amp_v * 0.08122942468) - 1) / 65536)
    noise = (np.exp((noise_v & 0x7F) * 0.08122942468) - 1) / 65536
    return {"slot": int.from_bytes(hdr[0:4], "big"), "date": hdr[4:8].hex(), "nn": nn,
            "freq_hz": 440.0 * 2 ** ((nn - 69) / 12), "amp": amp, "noise": noise,
            "raw": {"amp": amp_v, "noise": noise_v, "freq": freq_v}}


# ------------------------------------------------------------------ scrittura
def encode_raw(amp_v, noise_v, freq_v):
    """Array interi 512 x 64 (ampiezza e rumorosità 0..255, frequenza 0..65535) -> 131072 byte."""
    fr = np.zeros((N_FRAMES, FRAME_BYTES), dtype=np.uint8)
    fr[:, 0:64] = amp_v
    fr[:, 64:128] = noise_v
    fr[:, 128::2] = (freq_v >> 8) & 0xFF
    fr[:, 129::2] = freq_v & 0xFF
    return fr.tobytes()


def write(path, slot, data, date=None):
    """Scrive un file di analisi per lo slot 1..40 con la temporizzazione dei file di Loris Synth."""
    assert 1 <= slot <= 40 and len(data) == DATA_BYTES
    date = date or datetime.date.today()
    hdr = (slot.to_bytes(4, "big")
           + bytes([0x40, date.year % 100 // 10 * 16 + date.year % 10,
                    date.month // 10 * 16 + date.month % 10, date.day // 10 * 16 + date.day % 10])
           + (DATA_BYTES + 16).to_bytes(4, "big") + crc32(data).to_bytes(4, "big"))
    # temporizzazione e messaggi come nei file di Loris Synth: delta alternati 1, 2 tick,
    # pausa di 3276 tick dopo l'intestazione, avanzamento cc110 1..99 (percentuale) a fine fetta
    body = [_byte_pair_event(hdr[k], hdr[k + 1]) for k in range(0, 16, 2)]
    body.append(None)                                 # segnaposto della pausa
    pct = 1
    for k in range(0, DATA_BYTES, 2):
        body.append(_byte_pair_event(data[k], data[k + 1]))
        if (k + 2) % FRAME_BYTES == 0:                # fine di una fetta
            f = (k + 2) // FRAME_BYTES                # fette inviate finora
            if pct <= 99 and f * 100 > pct * N_FRAMES:  # superata la percentuale (strettamente)
                body.append((0xBF, (110, pct))); pct += 1
    body.append((0xBF, (109, 20)))                    # endDataDownload
    ev, alt = [(2, 0xBF, (109, 18))], 1               # startData
    for item in body:
        if item is None:
            ev.append((3276, 0xB8, (8, 64)))
            continue
        ev.append((alt, item[0], item[1])); alt = 3 - alt
    ev.append((1000, 0xB8, (8, 64)))
    _write_track(path, ev)


if __name__ == "__main__":
    import sys, filecmp, os, tempfile
    for f in sys.argv[1:]:
        a = read(f)
        tmp = os.path.join(tempfile.gettempdir(), "rt_" + os.path.basename(f))
        r = a["raw"]
        dd = a["date"]                                # es. "40241222" = 22 dicembre 2024
        when = datetime.date(2000 + int(dd[2:4]), int(dd[4:6]), int(dd[6:8]))
        write(tmp, a["slot"], encode_raw(r["amp"], r["noise"], r["freq"]), when)
        same = filecmp.cmp(f, tmp, shallow=False)
        print(f"{os.path.basename(f):28s} slot {a['slot']:2d}  f0(fetta 100) {a['freq_hz'][100, 0]:7.1f} Hz  ricodifica identica: {same}")
