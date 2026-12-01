import numpy as np, pandas as pd
from pathlib import Path
from r1_lib import *
REF = [('solo ottave',[72,60,60,48]),('quinta vuota',[79,72,67,48]),('Do maggiore',[72,67,64,48]),('Do minore',[72,67,63,48]),
 ('Do sus4',[72,67,65,48]),('Do maj7',[71,67,64,48]),('Sol7',[77,71,62,55]),('Sol7 quinta su',[74,71,65,55]),('La m7',[79,72,64,57]),('semidim',[77,71,62,57]),
 ('dim7',[80,77,71,62]),('aumentata',[80,76,72,48]),('Do add9',[74,67,64,48]),('cluster diatonico',[65,64,62,60]),('cluster cromatico',[63,62,61,60]),('tritono + semitono',[66,61,60,48])]
print('riferimenti: gradi dal fronte (- sinistra), [vl I, vl II, vla, vc]')
for n,p in REF:
    a=[np.degrees((np.pi/2-fan(p,push=f)[0]+np.pi)%(2*np.pi)-np.pi) for f in (push_lin,push_s)]
    print(f'{n:20s} t {tension(p):.2f} d {np.round(voice_tension(p),2)}  lin {np.round(a[0]).astype(int)}  S {np.round(a[1]).astype(int)}')
OUT = Path(__file__).parents[2]/'03_parameter_space_mapping_pipeline'/'outputs'
d = pd.read_csv(OUT/'i3da_final_descriptors.csv')
alpha=['cello','viola','violin_1','violin_2']; score=['violin_1','violin_2','viola','cello']
ev=[]
for r in d.itertuples():
    m=dict(zip(alpha,[int(x) for x in r.pitches.split(',')])); ev.append((r.measure,[m[o] for o in score],r.mean_velocity))
def test(name,push,half=np.radians(30)):
    X=[];Y=[];TH=[];T=[]
    for b,p,v in ev:
        th,_=fan(p,push=push,half=half); s=1+.3*(.5-v); X.append(s*np.cos(th));Y.append(s*np.sin(th));TH.append(th);T.append(tension(p))
    X,Y,TH,T=map(np.array,(X,Y,TH,T))
    mins=[]; cross=[]
    for th in TH:
        a=np.sort(th); mins.append(np.degrees(np.diff(np.r_[a,a[0]+2*np.pi]).min()))
        o=np.degrees((np.pi/2-th+np.pi)%(2*np.pi)-np.pi); cross.append(int((np.diff(o)<0).sum()))
    psi=np.degrees(np.abs((TH-np.pi/2+np.pi)%(2*np.pi)-np.pi))
    print(f'{name:22s} media x {X.mean():+.3f} max accordo {np.abs(X.mean(1)).max():.2f} dietro {int((Y<-1e-9).sum())} cons {int((Y[T<.2]<-1e-9).sum())} sep min mediana {np.median(mins):.0f} min {min(mins):.0f}  <10 gradi {sum(m<10 for m in mins)} incroci {sum(cross)} (cons {sum(c for c,t in zip(cross,T) if t<.2)}) arco cons max {psi[T<.2].max():.0f} passo {np.hypot(np.diff(X,axis=0),np.diff(Y,axis=0)).mean():.2f} corr t {np.corrcoef(T,psi.mean(1))[0,1]:.2f}')
test('lineare +-30',push_lin); test('S +-30',push_s); test('lineare +-45',push_lin,np.radians(45)); test('S +-45',push_s,np.radians(45)); test('S +-20',push_s,np.radians(20))
print('\nS +-30 sul quartetto')
for b,p,v in ev:
    th,z=fan(p); o=np.degrees((np.pi/2-th+np.pi)%(2*np.pi)-np.pi)
    print(b,f'{tension(p):.3f}',np.round(voice_tension(p),2),np.round(o).astype(int))
P=np.array([e[1] for e in ev]); same=np.diff(P,axis=0)==0
print('note ferme fra accordi consecutivi:',int(same.sum()),'su',same.size,[ (ev[i][0],score[j]) for i,j in zip(*np.nonzero(same))])
