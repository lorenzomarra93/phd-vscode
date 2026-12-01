"""Quartetto I3DA, bozza 3: 72 battute, 4/4, semiminima = 72, circa 4'.
Token: 'D3+A3:4' doppia corda; 'r:2' pausa; 'x8' ripete; '~' lega; flag '!h' armonico, '!t' tremolo,
'!a' accento, '!p' tenuto; '@ff' dinamica sulla nota; '^' corona. Durate anche '1/3'."""
import sys, re
from fractions import Fraction as F
from music21 import (stream, note, chord, meter, tempo, instrument, tie, dynamics,
                     expressions, articulations, metadata, clef)
OUT = sys.argv[1]
V = ['vn1', 'vn2', 'va', 'vc']

# --- materiali ---------------------------------------------------------------
A_mid = dict(vc='D3+A3', va='A3+E4', vn2='F#4', vn1='E5')       # colori alla Crane
B_mid = dict(vc='B2+F#3', va='F#3+C#4', vn2='D4', vn1='F#5')
C_mid = dict(vc='G2+D3', va='D4+A4', vn2='B4', vn1='A5')
D_mid = dict(vc='E2+B2', va='B3+F#4', vn2='G4', vn1='F#5')
def octv(pc, o):  # blocco in ottave: tensione 0, tutto il quartetto nel punto della nota
    return dict(vc=f'{pc}{o}', va=f'{pc}{o+1}', vn2=f'{pc}{o+2}', vn1=f'{pc}{o+3}')
def hi(pc):  # blocco compatto in alto (altezza massima)
    return dict(vc=f'{pc}4', va=f'{pc}5', vn2=f'{pc}6', vn1=f'{pc}6')
def lo(pc):  # blocco compatto in basso
    return dict(vc=f'{pc}2', va=f'{pc}3', vn2=f'{pc}4', vn1=f'{pc}4')
PAT = {  # divisioni diverse per strumento (pulsazione alla Crane)
 'w': '{p}:4{f}', 'hh': '{p}:2{f} {p}:2{f}', 'hqq': '{p}:2{f} {p}:1{f} {p}:1{f}',
 'q4': '{p}:1x4{f}', 'e8': '{p}:0.5x8{f}', 't12': '{p}:1/3x12{f}',
 'stop': '{p}:0.5{f} r:3.5', 'cl': '{p}:0.5{f} r:0.5 {p}:0.5{f} {p}:0.5{f} r:1 {p}:0.5{f} r:0.5',
 'h_r': '{p}:2{f} r:2', 'q_r': '{p}:1{f} r:3', '3_1': '{p}:3{f} r:1'}
PULSE = dict(vn1='hqq', vn2='q4', va='e8', vc='t12')
def bar(ch, pat=None, flags='', **kw):
    d = {}
    for v in V:
        pv = pat if isinstance(pat, str) else (pat or PULSE)[v]
        d[v] = PAT[pv].format(p=ch[v], f=flags)
    d.update(kw); return d
def raw(**kw): return kw

B = []
# ===== I. Risveglio (1-16): armonici, sul tasto, due accordi che si alternano, poi blocchi =====
B += [raw(vc='D3+A3:4~', va='r:4', vn2='r:4', vn1='r:4', dyn='pp', txt='sul tasto, non vib.'),
      raw(vc='D3+A3:4~', va='A3+E4:4~', vn2='r:4', vn1='r:4'),
      raw(vc='D3+A3:4~', va='A3+E4:4~', vn2='F#5:4~!h', vn1='r:4'),
      raw(vc='D3+A3:4', va='A3+E4:4', vn2='F#5:4!h', vn1='E6:4!h', dyn='p'),
      raw(vc='B2+F#3:4~', va='A3+E4:2 F#3+C#4:2~', vn2='F#5:4~!h', vn1='E6:4~!h'),
      raw(vc='B2+F#3:4', va='F#3+C#4:4', vn2='F#5:2!h D5:2~', vn1='E6:2!h F#6:2~!h'),
      raw(vc='D3+A3:4~', va='F#3+C#4:2 A3+E4:2~', vn2='D5:2 F#5:2~!h', vn1='F#6:4!h'),
      raw(vc='D3+A3:4', va='A3+E4:4', vn2='F#5:4!h', vn1='F#6:2!h E6:2!h', hp='>'),
      raw(vc='G2+D3:4~', va='D4+A4:4~', vn2='B4:4~', vn1='A5:4~!h', dyn='p'),
      raw(vc='G2+D3:4', va='D4+A4:4', vn2='B4:2 C#5:2', vn1='A5:4!h'),
      raw(vc='E2+B2:4~', va='B3+F#4:4~', vn2='G4:4~', vn1='F#5:4~'),
      raw(vc='E2+B2:4', va='B3+F#4:4', vn2='G4:2 A4:2', vn1='F#5:2 E5:2', hp='<'),
      raw(vc='D4+A4:4', va='A4+E5:4', vn2='F#6:4!h', vn1='E7:4!h', dyn='mp', txt='ord.', hp='<>'),
      bar(octv('D', 2), 'w', dyn='mf'),
      bar(octv('A#', 2), 'h_r', '!a', dyn='f'),
      bar(octv('C', 3), 'q_r', '!a', dyn='ff')]
# ===== II. Pulsazione (17-36): divisioni diverse, due accordi, blocchi che saltano =====
for ch, kw in [(A_mid, dict(dyn='mp', txt='pulsato', hp='<>')), (A_mid, dict(hp='<>')),
               (B_mid, dict(hp='<>')), (B_mid, dict(hp='<>')),
               (octv('C', 2), dict(dyn='f')), (octv('A#', 2), {}), (hi('F'), dict(dyn='mf')), (lo('F'), {}),
               (C_mid, dict(dyn='p', hp='<>')), (C_mid, dict(hp='<>')), (D_mid, dict(hp='<>')), (D_mid, dict(hp='<>')),
               (hi('D'), dict(dyn='f')), (lo('A'), {}), (octv('C#', 3), dict(dyn='mf')), (octv('B', 2), {})]:
    B.append(bar(ch, None, '!a' if 'dyn' in kw and kw['dyn'] in ('f',) else '', **kw))
B += [raw(vc='D3+A3:1/3x12', va='C#4:0.5x2 D4:0.5x2 D#4:0.5x2 E4:0.5x2', vn2='F4:1x4', vn1='D5:2 D5:1 D5:1', dyn='pp', hp='<'),
      raw(vc='D3+A3:1/3x12', va='F4+A4:0.5x8', vn2='E4:1x4', vn1='C#5:2 C#5:1 C#5:1', dyn='p', hp='<'),
      bar(A_mid, 'stop', '!a', dyn='f'),
      bar(A_mid, '3_1', '!a', dyn='ff')]
# ===== III. Tensione (37-56): re minore alla Shaw, canone a semitoni, cluster che avvolgono =====
B += [raw(vc='D3+A3:1/3x12!p', va='F4:1/3x12!p', vn2='A4:1/3x12!p', vn1='D5+F5:1/3x12!p', dyn='pp', txt='portato', hp='<'),
      raw(vc='A#2+F3:1/3x12!p', va='D4:1/3x12!p', vn2='F4:1/3x12!p', vn1='D5+A#5:1/3x12!p', hp='<'),
      raw(vc='G2+D3:1/3x12!p', va='E4:1/3x12!p', vn2='A#4:1/3x12!p', vn1='D5+G5:1/3x12!p', dyn='mp', hp='<'),
      raw(vc='A2+E3:1/3x12!p', va='C#4:1/3x12!p', vn2='G4:1/3x12!p', vn1='A#4+E5:1/3x12!p', dyn='f', hp='<'),
      raw(vn1='A5:2!t A#5:2!t', vn2='G#5:2!t A5:2!t', va='r:1 G3:2!t G#3:1~!t', vc='r:1 F#2:2!t G2:1~!t', dyn='mp', txt='sul pont., trem.'),
      raw(vn1='B5:2!t C6:2!t', vn2='A#5:2!t B5:2!t', va='G#3:1!t A3:2!t A#3:1~!t', vc='G2:1!t G#2:2!t A2:1~!t', dyn='mf'),
      raw(vn1='C#6:2!t D6:2!t', vn2='C6:2!t C#6:2!t', va='A#3:1!t B3:2!t C4:1~!t', vc='A2:1!t A#2:2!t B2:1~!t', dyn='f'),
      raw(vn1='D#6:2!t E6:2!t', vn2='D6:2!t D#6:2!t', va='C4:1!t C#4:2!t D4:1!t', vc='B2:1!t C3:2!t C#3:1!t', dyn='ff'),
      raw(vc='F#2+G2:4!t', va='G#3+A3:4!t', vn2='A#4+B4:4!t', vn1='F#6+G6:4!t', dyn='ff'),
      raw(vc=PAT['cl'].format(p='F#2+G2', f=''), va=PAT['cl'].format(p='G#3+A3', f=''),
          vn2=PAT['cl'].format(p='A#4+B4', f=''), vn1=PAT['cl'].format(p='F#6+G6', f=''), dyn='f', txt='col legno batt.'),
      raw(vc='C3:2!a B2:2!a', va='C4:2!a B3:2!a', vn2='C5:2!a B4:2!a', vn1='C6:2!a B5:2!a', dyn='ff', txt='ord.'),
      raw(vc='F4:2!a F2:2!a', va='F5:2!a F3:2!a', vn2='F6:2!a F4:2!a', vn1='F6:2!a F4:2!a'),
      raw(vc='G2+G#2:4!t', va='A3+A#3:4!t', vn2='A4+A#4:4!t', vn1='G#5+A5:4!t', dyn='f', txt='sul pont., trem.', hp='<'),
      raw(vc='A2+A#2:4!t', va='A#3+B3:4!t', vn2='A#4+B4:4!t', vn1='A5+A#5:4!t', dyn='ff', hp='<'),
      raw(vc='F#2+G2:4~!t', va='G#3+A3:4~!t', vn2='A#5+B5:4~!t', vn1='G6+G#6:4~!t', dyn='fff'),
      raw(vc='F#2+G2:4!t', va='G#3+A3:4!t', vn2='A#5+B5:4!t', vn1='G6+G#6:4!t'),
      raw(vc='F#2+G2:0.5!a@sfz r:3.5', va='G#3+A3:0.5!a r:3.5', vn2='A#5+B5:0.5!a r:3.5', vn1='G6+G#6:0.5!a r:3.5'),
      raw(vc='r:4^', va='r:4^', vn2='r:4^', vn1='r:4^'),
      raw(vc='r:4', va='r:4', vn2='r:4', vn1='E7:4!h', dyn='pppp', txt='arm.'),
      raw(vc='D2:4^', va='r:4^', vn2='r:4^', vn1='r:4^', dyn='ppp', txt='ord.')]
# ===== IV. Coda (57-72): hoquetus pizzicato di ottave, alternanza di armonici, re minore, accordo finale =====
B += [raw(vc='C3+C4:1 r:3', vn1='r:1 A#5+A#6:1 r:2', va='r:2 F4+F5:1 r:1', vn2='r:3 B4+B5:1', dyn='p', txt='pizz.'),
      raw(vn2='D5+D6:1 r:3', vc='r:1 A2+A3:1 r:2', vn1='r:2 C#6+C#7:1 r:1', va='r:3 G3+G4:1'),
      raw(va='E4+E5:1 r:3', vn1='r:1 C6+C7:1 r:2', vc='r:2 A#2+A#3:1 r:1', vn2='r:3 F#5+F#6:1'),
      bar(A_mid, 'q_r', '!a', dyn='mf')]
A_hi = dict(vc='D4+A4', va='A4+E5', vn2='F#6', vn1='E7')
B_hi = dict(vc='B3+F#4', va='F#4+C#5', vn2='D6', vn1='F#6')
for i, ch in enumerate([A_hi, B_hi, A_hi, B_hi]):
    d = {v: f'{ch[v]}:4' + ('!h' if v in ('vn1', 'vn2') else '') for v in V}
    d['vn1'] = f'{ch["vn1"]}:2!h {ch["vn1"]}:1!h {ch["vn1"]}:1!h'
    if i == 0: d.update(dyn='pp', txt='arco, sul tasto')
    B.append(d)
B += [raw(vc='D3+A3:4', va='C#4:1 D4:1 D#4:1 E4:1', vn2='F4:4', vn1='A4+D5:4', dyn='pp', txt='ord.'),
      raw(vc='A#2+F3:4', va='F4:2 E4:2', vn2='D4:4', vn1='A#4+D5:4'),
      raw(vc='G2+D3:4', va='D4:2 C#4:2', vn2='E4:4', vn1='A#4+G5:4'),
      raw(vc='A2+E3:4', va='C#4:4', vn2='G4:4', vn1='E5:4', dyn='p', hp='>'),
      raw(vc='D3+A3:4~', va='A3+E4:4~', vn2='F#5:4~!h', vn1='E6:4~!h', dyn='ppp', txt='sul tasto'),
      raw(vc='D3+A3:4~', va='A3+E4:4~', vn2='F#5:4~!h', vn1='E6:4~!h'),
      raw(vc='D3+A3:4~', va='A3+E4:4~', vn2='F#5:4~!h', vn1='E6:4~!h', hp='>'),
      raw(vc='D3+A3:4^', va='A3+E4:4^', vn2='F#5:4!h^', vn1='E6:4!h^', dyn='pppp', txt='niente')]
assert len(B) == 72, len(B)

TOK = re.compile(r'^(?P<p>r|[A-G][#-]?\d(?:\+[A-G][#-]?\d)*):(?P<d>[\d./]+)(?:x(?P<rep>\d+))?'
                 r'(?P<tie>~)?(?P<flags>(?:![htap])*)(?:@(?P<dyn>\w+))?(?P<ferm>\^)?$')
NAMES = dict(vn1=('Violin 1', instrument.Violin), vn2=('Violin 2', instrument.Violin),
             va=('Viola', instrument.Viola), vc=('Violoncello', instrument.Violoncello))
sc = stream.Score()
sc.metadata = metadata.Metadata(title='Quartetto I3DA – bozza 3', composer='bozza generata per Lorenzo Marra')
for v in V:
    pname, Inst = NAMES[v]
    part = stream.Part(); part.partName = pname
    ins = Inst(); ins.partName = pname; part.insert(0, ins)
    prev_tied = False
    for b, spec in enumerate(B, start=1):
        m = stream.Measure(number=b)
        if b == 1:
            m.append(meter.TimeSignature('4/4')); m.insert(0, tempo.MetronomeMark(number=72))
            if v == 'va': m.insert(0, clef.AltoClef())
            if v == 'vc': m.insert(0, clef.BassClef())
        if spec.get('dyn'): m.insert(0, dynamics.Dynamic(spec['dyn']))
        if spec.get('txt'): m.insert(0, expressions.TextExpression(spec['txt']))
        total = F(0); notes = []
        for tok in spec[v].split():
            g = TOK.match(tok); assert g, (v, b, tok)
            d = F(g['d']); rep = int(g['rep'] or 1)
            for i in range(rep):
                if g['p'] == 'r':
                    el = note.Rest(quarterLength=d); prev_tied = False
                else:
                    ps = g['p'].split('+')
                    el = note.Note(ps[0], quarterLength=d) if len(ps) == 1 else chord.Chord(ps, quarterLength=d)
                    tied = bool(g['tie'])
                    if tied and prev_tied: el.tie = tie.Tie('continue')
                    elif tied: el.tie = tie.Tie('start')
                    elif prev_tied: el.tie = tie.Tie('stop')
                    prev_tied = tied
                    fl = g['flags']
                    if '!h' in fl and len(ps) == 1: el.articulations.append(articulations.StringHarmonic())
                    if '!t' in fl:
                        tr = expressions.Tremolo(); tr.numberOfMarks = 3; el.expressions.append(tr)
                    if '!a' in fl: el.articulations.append(articulations.Accent())
                    if '!p' in fl: el.articulations.append(articulations.Tenuto())
                    notes.append(el)
                if g['dyn'] and i == 0: m.insert(total, dynamics.Dynamic(g['dyn']))
                if g['ferm']: el.expressions.append(expressions.Fermata())
                m.insert(total, el); total += d
        assert total == 4, (v, b, total)
        hp = spec.get('hp')
        if hp and len(notes) >= 2:
            if hp == '<>':
                first = [n for n in notes if n.offset < 2]; second = [n for n in notes if n.offset >= 2]
                if len(first) >= 2: m.insert(0, dynamics.Crescendo(first[0], first[-1]))
                if len(second) >= 2: m.insert(0, dynamics.Diminuendo(second[0], second[-1]))
            else:
                m.insert(0, (dynamics.Crescendo if hp == '<' else dynamics.Diminuendo)(notes[0], notes[-1]))
        part.append(m)
    sc.insert(0, part)
sc.write('musicxml', OUT)
print('scritto', OUT)
