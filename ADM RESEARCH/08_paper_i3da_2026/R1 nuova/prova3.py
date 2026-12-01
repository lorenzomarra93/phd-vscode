import numpy as np, pandas as pd, itertools
from pathlib import Path
import r1_lib
from r1_lib import *
OUT = Path(__file__).parents[2]/'03_parameter_space_mapping_pipeline'/'outputs'
S = Path('/private/tmp/claude-501/-Users-lorenzomarra-Desktop-PHD---VScode/b99e99ad-5709-4d1a-a7b1-551e8d23a5e2/scratchpad/cal')
alpha=['cello','viola','violin_1','violin_2']; score=['violin_1','violin_2','viola','cello']; PH={o:i for i,o in enumerate(alpha)}
ph=[PH[o] for o in score]
def events(path):
    d=pd.read_csv(path); ev=[]
    for r in d.itertuples():
        m=dict(zip(alpha,[int(x) for x in r.pitches.split(',')])); ev.append((r.measure,[m[o] for o in score],r.mean_velocity,r.mean_pitch))
    return ev
q=events(OUT/'i3da_final_descriptors.csv')
def geo(ev,f):
    X=[];Y=[];TH=[];T=[]
    for b,p,v,_ in ev:
        th=f(p)[0]; s=1+.3*(.5-v); X.append(s*np.cos(th));Y.append(s*np.sin(th));TH.append(th);T.append(tension(p))
    return map(np.array,(X,Y,TH,T))
old=lambda p:r1_paper(p,ph); new=lambda p:fan(p)
print('--- distanza angolare fra due voci contro dissonanza del loro intervallo (coppie di classi diverse)')
for n,f in [('attuale',old),('cromatico centrato',r1_chrom_centred),('quinte centrato',r1_fifths_centred),('ventaglio S',new)]:
    w=[];g=[]
    for b,p,v,_ in q:
        th=f(p)[0]
        for i,j in itertools.combinations(range(4),2):
            if p[i]%12==p[j]%12: continue
            w.append(W[ic(p[i],p[j])]); g.append(np.degrees(abs((th[i]-th[j]+np.pi)%(2*np.pi)-np.pi)))
    w,g=np.array(w),np.array(g)
    print(f'{n:20s} corr {np.corrcoef(w,g)[0,1]:+.2f}  gradi medi: semitono/settima (w=1) {g[w==1].mean() if (w==1).any() else float("nan"):.0f}, seconda (w=.7) {g[w==.7].mean() if (w==.7).any() else float("nan"):.0f}, consonanze (w<=.2) {g[w<=.2].mean():.0f}  n={len(w)}')
print('--- A e Sib a b. 19: attuale')
b,p,v,_=q[9]; th=r1_paper(p,ph)[0]; print(p,np.round(np.degrees(th)),'nuova',np.round(np.degrees(fan(p)[0])))
print('--- quartetto, nuova: passo, note ferme, forme')
X,Y,TH,T=geo(q,new); X0,Y0,TH0,_=geo(q,old)
st=np.hypot(np.diff(X,axis=0),np.diff(Y,axis=0)); st0=np.hypot(np.diff(X0,axis=0),np.diff(Y0,axis=0))
P=np.array([e[1] for e in q]); same=np.diff(P,axis=0)==0
print('passo',st.mean().round(3),st0.mean().round(3),'max',st.max().round(2),st0.max().round(2),'note ferme',st[same].mean().round(2),st0[same].mean().round(2),'mediana',np.median(st[same]).round(2),np.median(st0[same]).round(2))
print('corr |dt| passo',np.corrcoef(np.abs(np.diff(T)),st.mean(1))[0,1].round(2),np.corrcoef(np.abs(np.diff(T)),st0.mean(1))[0,1].round(2))
print('forme distinte',len({tuple(np.round(np.degrees(t)).astype(int)) for t in TH}),'su',len(TH))
print('cambi di lato',int((np.sign(X[1:])!=np.sign(X[:-1])).sum()),int((np.sign(X0[1:])!=np.sign(X0[:-1])).sum()))
print('--- altezza dopo R2 e R3')
pm=[43,86]; mid=(pm[0]+pm[1])/2; rng=pm[1]-pm[0]
Z=[]
for b,p,v,mp in q:
    z=fan(p)[1]; s=1+.3*(.5-v); Z.append(s*z+2*(mp-mid)/rng)
Z=np.array(Z); print('z',Z.min().round(2),Z.max().round(2),'sotto il piano',int((Z<0).sum()),'su',Z.size)
print('--- altri brani (attuale -> nuova)')
for n,path in [('quartetto i3da',OUT/'i3da_final_descriptors.csv'),('Quartetto archi',S/'Quartetto_archi_desc.csv'),('quartet',S/'quartet_desc.csv'),('quartet2',S/'quartet2_desc.csv')]:
    e=events(path); x,y,th,t=geo(e,new); x0,y0,_,_=geo(e,old)
    print(f'{n:16s} eventi {len(e)} t {t.min():.2f}-{t.max():.2f} media x {x0.mean():+.3f} -> {x.mean():+.3f}; dietro {int((y0<-1e-9).sum())} (cons {int((y0[t<.2]<-1e-9).sum())}) -> {int((y<-1e-9).sum())} (cons {int((y[t<.2]<-1e-9).sum())})')
print('--- posti permutati: media x sul quartetto per le 24 assegnazioni')
vals=[]
for perm in itertools.permutations(range(4)):
    vals.append(np.mean([ (1+.3*(.5-v))*np.cos(fan(p,seat=list(perm),n_seats=4)[0]).mean() for b,p,v,_ in q]))
print(round(min(vals),3),round(max(vals),3))
print('--- pesi di Huron (riscalati 0-1)')
H={1:-1.428,2:-.582,3:.594,4:.386,5:1.240,6:-.453}
lo,hi=-1.428,1.240
r1_lib.W.update({k:(hi-v)/(hi-lo) for k,v in H.items()}); print({k:round(v,2) for k,v in r1_lib.W.items()})
X,Y,TH,T=geo(q,new); print('t',T.round(2)); print('media x',X.mean().round(3),'dietro',int((Y<-1e-9).sum()),'battute',[q[i][0] for i in range(13) if (Y[i]<-1e-9).any()],'cons',int((Y[T<.25]<-1e-9).sum()))
for (b,p,v,_),th in zip(q,TH):
    if b in (1,3,19,21): print(b,np.round(np.degrees((np.pi/2-th+np.pi)%(2*np.pi)-np.pi)).astype(int))
