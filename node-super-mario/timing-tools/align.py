import numpy as np, librosa, re, json
y,sr=librosa.load('vocals.wav',sr=22050); hop=110; dt=hop/sr
e=librosa.feature.rms(y=y,frame_length=1024,hop_length=hop)[0]
on=e>max(np.percentile(e,30)*2,e.max()*.05)
ons=librosa.onset.onset_detect(y=y,sr=sr,hop_length=128,backtrack=True,units='time',delta=.04)
SYL={'19':3,'25':4}
def syl(w):
    k=re.sub(r"[^\wæøå]","",w.lower())
    if k in SYL: return SYL[k]
    return max(1,len(re.findall(r'[aeiouyæøå]+',k)))
out=[]
for ln in open('lines.txt',encoding='utf8'):
    tm,txt=ln.split('|'); a,b=map(float,tm.split())
    words=txt.split()
    i0,i1=int(a/dt),int(b/dt); m=on[i0:i1]
    # voiced time-map
    idx=np.where(m)[0]; T=len(idx)
    S=np.array([syl(w) for w in words],float); cum=np.concatenate([[0],np.cumsum(S)])[:-1]/S.sum()
    res=[]
    for w,c in zip(words,cum):
        t=a+idx[min(T-1,int(c*T))]*dt if T else a+c*(b-a)
        k=ons[np.argmin(abs(ons-t))]
        if abs(k-t)<.09: t=float(k)
        res.append([w,round(t,2)])
    res[0][1]=round(max(a, res[0][1]),2)
    out.append(res); print(' '.join(f"{w}@{t}" for w,t in res))
json.dump(out,open('aligned.json','w'),ensure_ascii=False)
