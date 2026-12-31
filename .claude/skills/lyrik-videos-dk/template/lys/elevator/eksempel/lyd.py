"""AMG: udsnit på 22 takter (98 BPM) = 1616 billeder. takt 0-4 + 6 af omkvæd 1, hele vers 1, hele omkvæd 2"""
import numpy as np, soundfile as sf, json, scipy.signal as ss
B=4*60/98; x,sr=sf.read('sang.wav')
# nedslag: gennemsnittet af de fire takter i halen (kun beat)
m=x.mean(1); lo=ss.sosfiltfilt(ss.butter(4,[35,160],'band',fs=sr,output='sos'),m)
best=[]
for k in range(12,15):
    a=2.30+k*B-.03; s=np.abs(lo[int(a*sr):int((a+.25)*sr)]); e=np.convolve(s,np.ones(90)/90,'same'); i=np.argmax(e>.35*e.max()); best.append(a+i/sr-(2.30+k*B))
print('kick starter efter gitteret 2,30:',np.round(best,4))
D0=2.30+float(np.median(best))-.012            # 12 ms luft før anslaget
t=lambda k:D0+k*B
def bid(a,b,fade=.010):
    i,j=int(round(t(a)*sr)),int(round(t(b)*sr)); f=int(fade*sr); q=x[i-f:j].copy(); return q,f
segs=[(7,12),(13,14),(15,31)]; ud=None
for a,b in segs:
    q,f=bid(a,b); w=np.linspace(0,1,f)[:,None]
    if ud is None: foerste=q[:f]*w; ud=q[f:]
    else: ud[-f:]=ud[-f:]*np.sqrt(1-w)+q[:f]*np.sqrt(w); ud=np.vstack([ud,q[f:]])
f=int(.010*sr); w=np.linspace(0,1,f)[:,None]; pre=x[int(round(t(7)*sr))-f:int(round(t(7)*sr))]; ud[-f:]=ud[-f:]*np.sqrt(1-w)+pre*np.sqrt(w)
N=1616; L=int(round(N/30*sr)); print('laengde',len(ud)/sr,'->',N/30); idx=np.linspace(0,len(ud)-1,L); ud=np.stack([np.interp(idx,np.arange(len(ud)),ud[:,c]) for c in(0,1)],1); K=(N/30)/(22*B)
sf.write('amg.wav',ud.astype(np.float32),sr,subtype='PCM_16')
def om(o):
    """original tid -> filmtid"""
    n=0
    for a,b in segs:
        if t(a)-.05<=o<t(b)-.05: return round((n*B+o-t(a))*K,3)
        n+=b-a
    return None
voc=[w for l in json.load(open('voc.json')) for w in l]; mix=[w for l in json.load(open('mix.json')) for w in l]
O=[]
for v,m_ in zip(voc,mix):
    a=v[1] if abs(v[1]-m_[1])<=.12 else m_[1]
    if v[0]=='sahbe': a=v[1]
    q=om(a); e=om(max(v[2],m_[2] if abs(v[2]-m_[2])<.3 else v[2]))
    if q is not None and a<78.3: O.append([v[0],q,e])
# "maserati sound" i halen er kun rigtig i mixet
json.dump(dict(N=N,B=B*K,ord=O),open('ord.json','w'),ensure_ascii=False)
print(' '.join(f"{w}@{a}" for w,a,e in O)); print('slag',B/4*K,'takt',B*K)
