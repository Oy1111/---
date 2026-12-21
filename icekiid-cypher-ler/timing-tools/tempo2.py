import librosa,numpy as np
y,sr=librosa.load('song48.wav',sr=22050,mono=True)
H=librosa.effects.percussive(y,margin=3)
hop=128;env=librosa.onset.onset_strength(y=H,sr=sr,hop_length=hop);fps=sr/hop
N=len(env);t=np.arange(N)/fps
def sc(P,ph,a=0,b=1e9):
    k0=max(0,int(np.ceil((a-ph)/P)));k1=int((min(b,t[-1])-ph)/P)
    tt=ph+np.arange(k0,k1+1)*P;idx=(tt*fps).round().astype(int);idx=idx[(idx>=1)&(idx<N-1)]
    return np.maximum(np.maximum(env[idx],env[idx-1]),env[idx+1]).mean()
res=[]
for bpm in np.arange(182.0,190.0,0.01):
    P=60/bpm
    for ph in np.arange(0,P,0.004): res.append((sc(P,ph),bpm,ph))
res.sort(reverse=True);print([(round(s,3),round(b,2),round(p,3)) for s,b,p in res[:6]])
s,b,p=res[0];P=60/b
for a in range(0,56,8):
    best=max((sc(P,ph,a,a+8),ph) for ph in np.arange(0,P,0.004));print('seg',a,'phase',round(best[1],3),'(global',round(p,3),')')
S=np.abs(librosa.stft(y,n_fft=2048,hop_length=hop));lo=S[:12].sum(0);lo=np.diff(lo,prepend=lo[0]).clip(0)
for off in range(4):
    v=[lo[i] for k in range(60) for i in [int(round((p+(4*k+off)*P)*fps))] if i<len(lo)]
    print('dbl-beat mod4 off',off,round(float(np.mean(v)),1))
