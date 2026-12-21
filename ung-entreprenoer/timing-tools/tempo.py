import librosa, numpy as np, json
y,sr=librosa.load('song48.wav',sr=22050,mono=True)
H=librosa.effects.percussive(y)
hop=256;env=librosa.onset.onset_strength(y=H,sr=sr,hop_length=hop)
fps=sr/hop;a,b=int(40*fps),int(125*fps);e=env[a:b]-env[a:b].mean()
ac=np.correlate(e,e,'full')[len(e)-1:]
best=[]
for bpm in np.arange(60,190,0.05):
    lag=fps*60/bpm;i=int(lag);f=lag-i
    v=(1-f)*ac[i]+f*ac[i+1];best.append((v,bpm))
best.sort(reverse=True);print('ac top',[(round(b,2)) for v,b in best[:8]])
# comb refine over whole song
t=np.arange(len(env))/fps
def score(P,ph):
    k=np.arange(int((t[-1]-ph)/P));tt=ph+k*P;idx=(tt*fps).round().astype(int);idx=idx[(idx>=0)&(idx<len(env))]
    return env[idx].mean()
for bpm0 in sorted(set(round(b,1) for v,b in best[:4])):
    res=[]
    for bpm in np.arange(bpm0-0.6,bpm0+0.6,0.01):
        P=60/bpm
        for ph in np.arange(0,P,0.005): res.append((score(P,ph),bpm,ph))
    res.sort(reverse=True);print(bpm0,'->',[ (round(s,3),round(b,2),round(p,3)) for s,b,p in res[:3]])
