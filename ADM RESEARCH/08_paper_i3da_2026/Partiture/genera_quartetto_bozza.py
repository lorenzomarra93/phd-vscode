from music21 import stream, note, meter, tempo, instrument, tie, dynamics, expressions, articulations, metadata, clef
import sys
OUT = sys.argv[1]
R = None  # pausa
# (vc, va, vn2, vn1), dinamica, testo, tie_vc ('start','continue','stop'|None), armonici vn
bars = [
 # Intro: quinta vuota grave
 ((38,57,R,R),'ppp','non vib.',None,False),
 ((38,57,R,R),'mp',None,None,False),
 ((38,57,74,81),'pp',None,None,False),
 # A: triadi, registro medio
 ((50,53,69,74),'p',None,None,False),
 ((46,53,74,77),'mp',None,None,False),
 ((41,60,69,77),'p',None,None,False),
 ((43,62,70,79),'mp',None,None,False),
 ((45,64,72,81),'p',None,None,False),
 ((38,57,65,74),'pp',None,None,False),
 # B: violini acuti, seconde aggiunte, pedale Re2
 ((38,57,76,89),'p',None,'start',False),
 ((38,55,81,95),'p',None,'continue',False),
 ((38,58,84,98),'mp',None,'continue',False),
 ((38,57,88,89),'mp',None,'continue',False),
 ((38,61,79,88),'mf',None,'continue',False),
 ((38,63,80,85),'mf',None,'stop',False),
 # Build: il cluster sale cromaticamente e gira intorno all'ascoltatore
 ((37,50,75,86),'p','ord.',None,False),
 ((40,53,78,91),'mp',None,None,False),
 ((43,56,81,94),'mf',None,None,False),
 ((44,57,82,95),'f',None,None,False),
 # Climax: cluster su Sol-Si#, il piu' avvolgente
 ((45,58,83,92),'ff','sul pont.',None,False),
 ((43,56,93,94),'fff',None,None,False),
 # Silenzio
 ((R,R,R,R),None,None,None,False),
 # Release
 ((43,56,81,82),'pp','ord., non vib.',None,False),
 ((38,57,76,81),'pp',None,None,False),
 ((43,62,71,79),'pp',None,None,False),
 ((41,57,72,84),'p',None,None,False),
 ((38,57,74,81),'pp',None,None,False),
 # Outro: armonici sopra la quinta vuota
 ((38,57,81,86),'ppp','arm.',None,True),
 ((38,57,81,86),'pppp',None,None,True),
]
names = [('Violin 1',instrument.Violin,3),('Violin 2',instrument.Violin,2),('Viola',instrument.Viola,1),('Violoncello',instrument.Violoncello,0)]
sc = stream.Score()
sc.metadata = metadata.Metadata(title='Quartetto I3DA – bozza', composer='Lorenzo Marra (bozza generata)')
for pname, Inst, idx in names:
    p = stream.Part(); p.partName = pname
    ins = Inst(); ins.partName = pname; p.insert(0, ins)
    prev_tied = None
    for b,(chord,dyn,txt,tvc,harm) in enumerate(bars):
        m = stream.Measure(number=b+1)
        if b == 0:
            m.append(meter.TimeSignature('4/4'))
            m.insert(0, tempo.MetronomeMark(number=54))
            if pname == 'Viola': m.insert(0, clef.AltoClef())
            if pname == 'Violoncello': m.insert(0, clef.BassClef())
        pitch = chord[idx]
        if pitch is None:
            r = note.Rest(quarterLength=4)
            if all(c is None for c in chord): r.expressions.append(expressions.Fermata())
            m.append(r)
        else:
            n = note.Note(pitch, quarterLength=4)
            if pname == 'Violoncello' and tvc: n.tie = tie.Tie(tvc)
            if harm and pname.startswith('Violin'):
                n.articulations.append(articulations.StringHarmonic())
            if dyn and not (pname=='Violoncello' and tvc in ('continue','stop')):
                m.insert(0, dynamics.Dynamic(dyn))
            if txt and pname == 'Violin 1':
                m.insert(0, expressions.TextExpression(txt))
            m.append(n)
        p.append(m)
    sc.insert(0, p)
sc.write('musicxml', OUT)
print('scritto', OUT)
