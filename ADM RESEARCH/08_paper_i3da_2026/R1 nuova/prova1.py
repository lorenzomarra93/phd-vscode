import numpy as np, pandas as pd
from pathlib import Path
from r1_lib import *
OUT = Path(__file__).parents[2]/'03_parameter_space_mapping_pipeline'/'outputs'
d = pd.read_csv(OUT/'i3da_final_descriptors.csv')
alpha = ['cello','viola','violin_1','violin_2']         # ordine nei descrittori
score = ['violin_1','violin_2','viola','cello']         # ordine di partitura
PH = {'cello':0,'viola':1,'violin_1':2,'violin_2':3}
ev = []
for r in d.itertuples():
    m = dict(zip(alpha,[int(x) for x in r.pitches.split(',')]))
    ev.append(dict(bar=r.measure,time=r.time_s,p=[m[o] for o in score],v=r.mean_velocity))
# controllo: R1 attuale riprodotta contro il CSV
raw = pd.read_csv(OUT/'i3da_final_raw.csv')
err = 0
for e in ev:
    th,_ = r1_paper(e['p'],[PH[o] for o in score]); s = 1+.3*(.5-e['v'])
    g = raw[raw.measure==e['bar']].set_index('object_id')
    for i,o in enumerate(score): err = max(err,abs(s*np.cos(th[i])-g.x[o]),abs(s*np.sin(th[i])-g.y[o]))
print('controllo R1 attuale vs CSV, scarto',round(err,6))
names = {'attuale':r1_paper,'cromatico centrato':r1_chrom_centred,'quinte centrato':r1_fifths_centred,'ventaglio':r1_fan}
ph = [PH[o] for o in score]
def scene(f,tr=0):
    X=[];Y=[];T=[];PSI=[]
    for e in ev:
        p=[q+tr for q in e['p']]; th,_=f(p,phase=ph) if f is r1_paper else f(p)
        s=1+.3*(.5-e['v']); X.append(s*np.cos(th)); Y.append(s*np.sin(th)); T.append(tension(p))
        PSI.append(np.degrees(np.abs((th-np.pi/2+np.pi)%(2*np.pi)-np.pi)))
    return np.array(X),np.array(Y),np.array(T),np.array(PSI)
rows={}
for n,f in names.items():
    X,Y,T,PSI=scene(f)
    tr=[scene(f,k) for k in range(12)]
    mx=[a[0].mean() for a in tr]; rr=[int((a[1]<-1e-9).sum()) for a in tr]
    pm=PSI.mean(1)
    step=np.hypot(np.diff(X,axis=0),np.diff(Y,axis=0))
    dT=np.abs(np.diff(T))
    P=np.array([e['p'] for e in ev]); same=(np.diff(P,axis=0)==0)
    TH=np.arctan2(Y,X)
    close=0
    for i in range(len(ev)):
        a=np.sort(TH[i]); g=np.diff(np.r_[a,a[0]+2*np.pi]); close+= g.min()<np.radians(5)
    flips=int((np.sign(X[1:])!=np.sign(X[:-1])).sum())
    rear=Y<-1e-9
    rows[n]=dict(media_x=X.mean(),max_acc=np.abs(X.mean(1)).max(),tr_min=min(mx),tr_max=max(mx),rear_min=min(rr),rear_max=max(rr),
        rear=int(rear.sum()),rear_cons=int(rear[T<.2].sum()),corr_t=np.corrcoef(T,pm)[0,1],
        passo=step.mean(),passo_max=step.max(),corr_dt=np.corrcoef(dT,step.mean(1))[0,1],passo_fermo=step[same].mean() if same.any() else np.nan,
        acc_sovrapp=close,cambi_lato=flips)
pd.set_option('display.width',220,'display.max_columns',30)
print(pd.DataFrame(rows).T.round(2).to_string())
print('\nventaglio, accordo per accordo: gradi dal fronte (+ = destra) [vl I, vl II, vla, vc]')
for e in ev:
    th,z=r1_fan(e['p']); o=np.degrees((np.pi/2-th+np.pi)%(2*np.pi)-np.pi)
    print(e['bar'],round(tension(e['p']),3),np.round(voice_tension(e['p']),2),np.round(o).astype(int),'z',np.round(z,2))
