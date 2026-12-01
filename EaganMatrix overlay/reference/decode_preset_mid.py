import sys
b=open(sys.argv[1],'rb').read()
# minimal SMF parse
assert b[:4]==b'MThd'
i=14; evs=[]
while i<len(b):
    tag=b[i:i+4]; ln=int.from_bytes(b[i+4:i+8],'big'); d=b[i+8:i+8+ln]; i+=8+ln
    if tag!=b'MTrk': continue
    j=0; rs=None
    def vlq():
        global j
        v=0
        while True:
            c=d[j]; j+=1; v=(v<<7)|(c&0x7f)
            if c<0x80: return v
    while j<len(d):
        dt=vlq(); st=d[j]
        if st==0xff:
            t=d[j+1]; j+=2; l=vlq(); evs.append(('meta',t,d[j:j+l])); j+=l; continue
        if st in (0xf0,0xf7):
            j+=1; l=vlq(); evs.append(('sysex',d[j:j+l])); j+=l; continue
        if st&0x80: rs=st; j+=1
        n=1 if (rs&0xf0) in (0xc0,0xd0) else 2
        evs.append(('m',rs,tuple(d[j:j+n]))); j+=n
stream=None; buf=[]; out=[]
names={0:'Name',1:'ConText',19:'Form_Poke',20:'Mat_Poke',2:'Graph',11:'Kinet',12:'BiqSin',14:'Conv',16:'MacroH',17:'MacroL',21:'Graph_Poke'}
for e in evs:
    if e[0]!='m': print(e); continue
    st,dd=e[1],e[2]; ch=(st&15)+1; ty=st&0xf0
    if ty==0xB0 and ch==16 and dd[0]==56:
        if buf and stream in (0,1,7):
            print(f'STREAM {names.get(stream,stream)}:', bytes(x for x in buf if x).decode(errors="replace"))
        elif buf: print(f'STREAM {names.get(stream,stream)}:', buf)
        stream=dd[1]; buf=[]; continue
    if ty==0xA0 and ch==16: buf+=list(dd); continue
    print(f'ch{ch} {hex(ty)} {dd}')
if buf: print('STREAM',stream,buf)
