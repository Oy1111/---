import librosa, numpy as np, json
y,sr=librosa.load('song48.wav',sr=22050,mono=True)
hop=128;fps=sr/hop
S=np.abs(librosa.stft(y,n_fft=2048,hop_length=hop));fr=librosa.fft_frequencies(sr=sr,n_fft=2048)
k=np.r_[0,np.maximum(0,np.diff(np.log1p(S[(fr>=30)&(fr<120)]).sum(0)))]
s=np.r_[0,np.maximum(0,np.diff(np.log1p(S[(fr>=150)&(fr<400)]).sum(0)))]
a=np.r_[0,np.maximum(0,np.diff(np.log1p(S).sum(0)))]
t=np.arange(len(a))/fps
def sc(env,P,ph,t0=0.2,t1=54):
    tt=np.arange(ph+np.ceil((t0-ph)/P)*P,t1,P);idx=(tt*fps).round().astype(int);return env[idx].mean()
best=[]
for P in np.arange(0.5640,0.5680,0.00005):
    for ph in np.arange(0,P,0.004): best.append((sc(a,P,ph),P,ph))
best.sort(reverse=True);print('beat',[(round(v,3),round(P,5),round(ph,3)) for v,P,ph in best[:5]])
P=best[0][1];ph=best[0][2]
for j in range(4):
    print('downbeat cand',j,round(ph+j*P,3),'kick',round(sc(k,4*P,ph+j*P),3),'snare',round(sc(s,4*P,ph+j*P),3),'all',round(sc(a,4*P,ph+j*P),3))
json.dump({'P':P,'ph':ph},open('grid.json','w'))
