import numpy as np, librosa, json
y,sr=librosa.load('full22.wav',sr=22050); hop=128; fps=sr/hop
S=np.abs(librosa.stft(y,n_fft=2048,hop_length=hop)); f=librosa.fft_frequencies(sr=sr,n_fft=2048)
def band(lo,hi):
    b=S[(f>=lo)&(f<hi)].sum(0); return np.maximum(0,np.diff(np.log1p(b),prepend=0))
kick=band(30,120); snare=band(150,400); allo=librosa.onset.onset_strength(y=y,sr=sr,hop_length=hop)
o=allo[:len(kick)]
# refine period: comb over whole song
best=None
for P in np.arange(.540,.552,.0001):
    for ph in np.arange(0,P,.005):
        ts=np.arange(ph,len(o)/fps,P); idx=(ts*fps).astype(int); idx=idx[idx<len(o)]
        sc=o[idx].sum()
        if best is None or sc>best[0]: best=(sc,P,ph)
_,P,ph=best; print('period',P,'bpm',60/P,'phase',ph)
beats=np.arange(ph,len(o)/fps,P)
# downbeat: which of 4 phases has strongest kick
for k in range(4):
    idx=(beats[k::4]*fps).astype(int); idx=idx[idx<len(kick)]
    print('phase',k,'kick',round(kick[idx].sum(),1),'snare',round(snare[idx].sum(),1),'all',round(o[idx].sum(),1))
json.dump({'P':P,'beats':beats.round(4).tolist()},open('beats_raw.json','w'))
