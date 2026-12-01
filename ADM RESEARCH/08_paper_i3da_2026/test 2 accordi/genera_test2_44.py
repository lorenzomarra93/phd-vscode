"""genera_test2_44.py -- i dodici accordi del test 2 in 4/4: scrive MusicXML e MIDI.

Versione del 9-10 nov 2026 (richiesta di Lorenzo): stessi accordi del test 2, ma 4/4 con un
accordo (semibreve) per battuta a semiminima = 60, quindi un attacco ogni 4 s come nel test 1;
meno indicazioni di dinamica (6 invece di 12) e tre forcelle.

Forcelle: la pipeline (rule_engine._add_hairpin_events) interpola dalla dinamica precedente e
finisce sempre su ff (crescendo) o su p (diminuendo). Per questo ogni forcella termina su
un ff o un p scritto. Una forcella su due battute dà all'accordo intermedio un valore
interpolato (0,56 e 0,63); quella su una sola battuta cambia solo la partitura.

Uso:  python genera_test2_44.py      (scrive accanto a questo file)
"""
from pathlib import Path
import mido

HERE = Path(__file__).resolve().parent
NAME = "test2_44_12_accordi"

# (violoncello, viola, violino II, violino I, dinamica). Do4 = Do centrale = MIDI 60.
CHORDS = [
    ("D2",  "D3",  "A3",  "D4",  "pp"),  # 1  Re-La vuoto
    ("D2",  "F3",  "A3",  "D4",  None),  # 2  Re minore
    ("D2",  "E3",  "A3",  "F4",  None),  # 3  Re minore con nona
    ("F2",  "C3",  "B3",  "F#4", "ff"),  # 4  due quinte a distanza di tritono
    ("Bb2", "F3",  "D4",  "Bb4", "p"),   # 5  Sib maggiore aperto
    ("G2",  "Bb3", "F4",  "D5",  None),  # 6  Sol minore settima
    ("G3",  "C4",  "A4",  "Bb5", None),  # 7  Sol-La-Sib-Do, cluster diatonico aperto
    ("A3",  "A4",  "E5",  "C#6", "ff"),  # 8  La maggiore
    ("Bb4", "F5",  "D6",  "Bb6", None),  # 9  = accordo 5 due ottave sopra
    ("Bb4", "G#5", "B5",  "A6",  None),  # 10 cluster cromatico Sol#-La-Sib-Si
    ("D4",  "E5",  "A5",  "F6",  "p"),   # 11 = accordo 3 due ottave sopra
    ("D5",  "D6",  "A6",  "D7",  "pp"),  # 12 = accordo 1 tre ottave sopra, armonici
]
PARTS = [  # nome come nel test 1, colonna in CHORDS, suono, chiave di partenza
    ("Violin 1", 3, "Violin", "strings.violin", ("G", 2)),
    ("Violin 2", 2, "Violin", "strings.violin", ("G", 2)),
    ("Viola", 1, "Viola", "strings.viola", ("C", 3)),
    ("Violoncello", 0, "Violoncello", "strings.cello", ("F", 4)),
]
# forcelle: (tipo, prima battuta, ultima battuta); finiscono sulla dinamica della battuta dopo
HAIRPINS = [("crescendo", 2, 3), ("diminuendo", 4, 4), ("crescendo", 6, 7), ("diminuendo", 9, 10)]
# cambi di chiave: {parte: {battuta: chiave}}
CLEFS = {"Viola": {8: ("G", 2)}, "Violoncello": {7: ("C", 4), 9: ("G", 2), 11: ("C", 4), 12: ("G", 2)}}
SEMITONE = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
ALTER = {"#": 1, "b": -1, "": 0}
# velocity del test 1 (Dorico): pp 45, p 63, mp 81, ff 127; mf interpolato
VELOCITY = {"pp": 45, "p": 63, "mp": 81, "mf": 99, "ff": 127}


def split(name):
    return name[0], name[1:-1], int(name[-1])


def midi(name):
    step, acc, octave = split(name)
    return 12 * (octave + 1) + SEMITONE[step] + ALTER[acc]


def note_xml(name):
    step, acc, octave = split(name)
    # Sib è in armatura: <alter> serve comunque, l'alterazione scritta la decide il programma
    alter = f"<alter>{ALTER[acc]}</alter>" if acc else ""
    return (f"      <note>\n        <pitch><step>{step}</step>{alter}<octave>{octave}</octave></pitch>\n"
            f"        <duration>16</duration>\n        <voice>1</voice>\n        <type>whole</type>\n      </note>\n")


def clef_xml(sign_line):
    return f"<clef><sign>{sign_line[0]}</sign><line>{sign_line[1]}</line></clef>"


def write_musicxml(path):
    out = ['<?xml version="1.0" encoding="UTF-8" standalone="no"?>\n'
           '<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 4.0 Partwise//EN" '
           '"http://www.musicxml.org/dtds/partwise.dtd">\n<score-partwise version="4.0">\n'
           '  <work><work-title>Test 2: dodici accordi</work-title></work>\n  <part-list>\n']
    for i, (name, _, instrument, sound, _) in enumerate(PARTS, 1):
        out.append(f'    <score-part id="P{i}">\n      <part-name>{name}</part-name>\n'
                   f'      <score-instrument id="P{i}-I1"><instrument-name>{instrument}</instrument-name>'
                   f'<instrument-sound>{sound}</instrument-sound></score-instrument>\n    </score-part>\n')
    out.append("  </part-list>\n")
    for i, (name, column, _, _, clef) in enumerate(PARTS, 1):
        out.append(f'  <part id="P{i}">\n')
        last_dynamic = None
        for bar, chord in enumerate(CHORDS, 1):
            out.append(f'    <measure number="{bar}">\n')
            if bar == 1:
                out.append('      <attributes><divisions>4</divisions><key><fifths>-1</fifths><mode>minor</mode></key>'
                           f'<time><beats>4</beats><beat-type>4</beat-type></time>{clef_xml(clef)}</attributes>\n')
                if i == 1:
                    out.append('      <direction placement="above"><direction-type><metronome><beat-unit>quarter</beat-unit>'
                               '<per-minute>60</per-minute></metronome></direction-type><sound tempo="60"/></direction>\n')
            elif bar in CLEFS.get(name, {}):
                out.append(f'      <attributes>{clef_xml(CLEFS[name][bar])}</attributes>\n')
            dynamic = chord[4]
            for kind, b0, _ in HAIRPINS:
                if bar == b0:
                    out.append(f'      <direction placement="below"><direction-type><wedge type="{kind}"/>'
                               '</direction-type></direction>\n')
            if dynamic and dynamic != last_dynamic:
                out.append(f'      <direction placement="below"><direction-type><dynamics><{dynamic}/></dynamics>'
                           '</direction-type></direction>\n')
                last_dynamic = dynamic
            if bar == len(CHORDS):
                out.append('      <direction placement="above"><direction-type><words>arm.</words></direction-type></direction>\n')
            out.append(note_xml(chord[column]))
            for _, _, b1 in HAIRPINS:
                if bar == b1:
                    out.append('      <direction placement="below"><direction-type><wedge type="stop"/>'
                               '</direction-type></direction>\n')
            out.append("    </measure>\n")
        out.append("  </part>\n")
    out.append("</score-partwise>\n")
    path.write_text("".join(out), encoding="utf-8")


def chord_velocities():
    """Velocity MIDI per accordo: la dinamica scritta, oppure il punto della forcella
    all'attacco (interpolazione lineare verso la dinamica della battuta dopo la forcella)."""
    marks, cur = [], None
    for c in CHORDS:
        cur = c[4] or cur
        marks.append(VELOCITY[cur])
    vels = list(marks)
    for _, b0, b1 in HAIRPINS:
        v0, v1, n = marks[b0 - 1], marks[b1], b1 - b0 + 1
        for k in range(n):
            vels[b0 - 1 + k] = round(v0 + (v1 - v0) * k / n)
    return vels


def dynamic_labels():
    """Etichetta per accordo nel video: dinamica scritta, cresc./dim. dentro una forcella,
    altrimenti la dinamica che vale."""
    labels, cur = [], None
    for bar, c in enumerate(CHORDS, 1):
        cur = c[4] or cur
        lab = c[4] or cur
        for kind, b0, b1 in HAIRPINS:
            if b0 < bar <= b1:
                lab = "cresc." if kind == "crescendo" else "dim."
        labels.append(lab)
    return labels


def write_midi(path):
    tpb = 480
    bar = 4 * tpb                                   # 4 semiminime a 60 = 4 s
    mid = mido.MidiFile(type=1, ticks_per_beat=tpb)
    conductor = mido.MidiTrack([
        mido.MetaMessage("set_tempo", tempo=1_000_000, time=0),
        mido.MetaMessage("key_signature", key="Dm", time=0),
        mido.MetaMessage("time_signature", numerator=4, denominator=4, time=0),
    ])
    mid.tracks.append(conductor)
    for name, column, *_ in PARTS:
        track = mido.MidiTrack([mido.MetaMessage("track_name", name=name, time=0)])
        for chord, vel in zip(CHORDS, chord_velocities()):
            note = midi(chord[column])
            track.append(mido.Message("note_on", note=note, velocity=vel, time=0))
            track.append(mido.Message("note_off", note=note, velocity=0, time=bar))
        mid.tracks.append(track)
    mid.save(path)


if __name__ == "__main__":
    write_musicxml(HERE / f"{NAME}.musicxml")
    write_midi(HERE / f"{NAME}.mid")
    print("scritti", NAME)
