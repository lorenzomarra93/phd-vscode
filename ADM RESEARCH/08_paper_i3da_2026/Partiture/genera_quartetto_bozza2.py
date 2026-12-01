"""Quartetto I3DA, bozza 2: 32 battute, 4/4, semiminima = 60.
Sintassi delle righe: 'D3:2' nota (durata in semiminime); 'r:2' pausa; '~' lega alla successiva;
'x8' ripete (es. 'D3:0.5x8'); '!h' armonico; '@ff' dinamica su quella nota; '^' corona."""
import sys, re
from music21 import stream, note, meter, tempo, instrument, tie, dynamics, expressions, articulations, metadata, clef
OUT = sys.argv[1]

P = {
'Violin 1': [
 # I. Entrate (1-8)
 'r:4','r:4','r:4','A5:2 B5:2','E6:2 D6:2','C6:4','B5:2 A5:2','A5:4',
 # II. Pulsazione (9-16)
 'E5:0.5x8','E5:0.5x8','E5:0.5x8','E5:0.5x8','A#5:0.5x8','E5:0.5x8','D5:0.5x8','E5:0.5x4 r:2',
 # III. Tensione (17-24)
 'G5:2 A5:2','A#5:2 B5:2','C6:2 C#6:2','D#6:2 E6:2','F6:2 F#6:2','G6:4','G#6:2@sfz r:2','r:4^',
 # IV. Hoquetus e coda (25-32)
 'A5:1 r:2 F#5:1','r:2 B5:1 r:1','r:2 B5:1 r:1','E6:4~','E6:4~','E6:4','A5:4~!h','A5:4!h^'],
'Violin 2': [
 'r:4','r:4','r:2 D5:2','E5:4','F#5:4','E5:2 D5:2','C#5:4','D5:4',
 'F#4:0.5x8','G4:0.5x8','G4:0.5x8','G4:0.5x8','A4:0.5x8','G4:0.5x8','G4:0.5x8','F#4:0.5x4 r:2',
 'r:1 F#5:2 G#5:1~','G#5:1 A5:2 A#5:1~','A#5:1 B5:2 C6:1~','C6:1 D6:2 D#6:1~','D#6:1 E6:2 F6:1~','F6:1 F#6:2 G6:1~','G6:1 r:3','r:4^',
 'r:2 E5:1 r:1','E5:1 r:3','r:1 A4:1 r:1 D5:1','r:4','r:2 B4:2','A4:4','E5:4~!h','E5:4!h^'],
'Viola': [
 'r:4','A3:2 B3:2','E4:2 D4:2','C4:4','B3:2 A3:2','G3:4','A3:4~','A3:4',
 'A3:0.5x8','A3:0.5x8','B3:0.5x8','B3:0.5x8','G#3:0.5x8','B3:0.5x8','A3:0.5x8','A3:0.5x4 r:2',
 'r:2 G#3:2~','G#3:2 A3:2~','A3:2 A#3:2~','A#3:2 B3:2~','B3:2 C4:2~','C4:2 C#4:2~','C#4:2 r:2','r:4^',
 'r:1 D4:1 r:2','r:1 D4:1 r:1 A3:1','G3:1 r:3','r:4','r:2 G3:2','F#3:4','A3:4~','A3:4^'],
'Violoncello': [
 'D3:2 E3:2','A3:2 G3:2','F3:4','E3:2 D3:2','D2:4~','D2:4~','D2:4~','D2:4',
 'D3:0.5x8','D3:0.5x8','D3:0.5x8','C3:0.5x8','G2:0.5x8','C3:0.5x8','C3:0.5x8','D3:0.5x4 r:2',
 'G2:4','G#2:4','A2:4','A#2:4','B2:4','C3:4','C#3:2 r:2','r:4^',
 'D3:4~','D3:4~','D3:4~','D3:4~','D3:4~','D3:4','D2:4~','D2:4^'],
}
# dinamiche a inizio battuta (tutte le parti) e indicazioni di tecnica
DYN = {1:'pp',3:'p',5:'mp',7:'p',8:'pp', 9:'mp',11:'mf',13:'ff',14:'p',16:'pp',
       17:'p',18:'mp',19:'mf',20:'f',21:'ff',22:'fff', 25:'pp',28:'p',29:'pp',31:'ppp',32:'pppp'}
TXT = {1:'non vib., quasi niente', 9:'ord., pulsato', 13:'sul pont.', 14:'subito ord.',
       17:'non vib.', 21:'sul pont.', 25:'pizz.', 28:'arco', 31:'arm., niente'}
CELLO_TXT = {25:'arco, sul tasto'}

def parse(tok):
    m = re.match(r'^(r|[A-G][#-]?\d):([\d.]+)(?:x(\d+))?(~)?(!h)?(?:@(\w+))?(\^)?$', tok)
    assert m, tok
    p, d, rep, tied, harm, dyn, ferm = m.groups()
    return p, float(d), int(rep or 1), bool(tied), bool(harm), dyn, bool(ferm)

sc = stream.Score()
sc.metadata = metadata.Metadata(title='Quartetto I3DA – bozza 2', composer='bozza generata per Lorenzo Marra')
for pname, Inst in [('Violin 1',instrument.Violin),('Violin 2',instrument.Violin),('Viola',instrument.Viola),('Violoncello',instrument.Violoncello)]:
    part = stream.Part(); part.partName = pname
    ins = Inst(); ins.partName = pname; part.insert(0, ins)
    prev_tied = False
    for b, bar in enumerate(P[pname], start=1):
        m = stream.Measure(number=b)
        if b == 1:
            m.append(meter.TimeSignature('4/4')); m.insert(0, tempo.MetronomeMark(number=60))
            if pname == 'Viola': m.insert(0, clef.AltoClef())
            if pname == 'Violoncello': m.insert(0, clef.BassClef())
        if b in DYN: m.insert(0, dynamics.Dynamic(DYN[b]))
        txt = CELLO_TXT.get(b) if pname == 'Violoncello' and b in CELLO_TXT else TXT.get(b)
        if txt: m.insert(0, expressions.TextExpression(txt))
        total = 0.0
        for tok in bar.split():
            p, d, rep, tied, harm, dyn, ferm = parse(tok)
            for i in range(rep):
                if p == 'r':
                    el = note.Rest(quarterLength=d); prev_tied = False
                else:
                    el = note.Note(p, quarterLength=d)
                    if tied and prev_tied: el.tie = tie.Tie('continue')
                    elif tied: el.tie = tie.Tie('start')
                    elif prev_tied: el.tie = tie.Tie('stop')
                    prev_tied = tied
                    if harm: el.articulations.append(articulations.StringHarmonic())
                if dyn and i == 0: m.insert(total, dynamics.Dynamic(dyn))
                if ferm: el.expressions.append(expressions.Fermata())
                m.insert(total, el); total += d
        assert abs(total-4) < 1e-6, (pname, b, total)
        part.append(m)
    assert len(P[pname]) == 32, (pname, len(P[pname]))
    sc.insert(0, part)
sc.write('musicxml', OUT)
print('scritto', OUT)
