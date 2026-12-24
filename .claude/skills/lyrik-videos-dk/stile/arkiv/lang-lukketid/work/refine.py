import json, numpy as np, librosa
OFF=13.0
y,sr=librosa.load('voc22.wav',sr=22050)
hop=128
oenv=librosa.onset.onset_strength(y=y,sr=sr,hop_length=hop)
ons=librosa.onset.onset_detect(onset_envelope=oenv,sr=sr,hop_length=hop,backtrack=True,units='time',delta=0.05)+OFF
rms=librosa.feature.rms(y=y,frame_length=1024,hop_length=hop)[0]
tt=np.arange(len(rms))*hop/sr+OFF
# hook repeat offset by envelope xcorr
def seg(a,b): 
    i0,i1=np.searchsorted(tt,[a,b]); return rms[i0:i1]
A=seg(44.0,53.4)
best=None
for off in np.arange(9.3,10.0,0.005):
    B=seg(44.0+off,53.4+off); n=min(len(A),len(B))
    c=np.corrcoef(A[:n],B[:n])[0,1]
    if best is None or c>best[0]: best=(c,off)
print('hook offset',best)
bt=librosa.beat.beat_track(y=librosa.load('song22.wav',sr=22050)[0],sr=22050,units='time')[1]
json.dump([float(b) for b in bt],open('beats_audio.json','w'))
W=json.load(open('words_raw.json'))
out=[]
for w,t,li in W:
    k=ons[np.argmin(abs(ons-t))]
    nt=float(k) if abs(k-t)<=0.12 else t
    out.append([w,round(nt,3),li,round(t,2)])
# monoton
for i in range(1,len(out)):
    if out[i][1]<out[i-1][1]+0.06: out[i][1]=round(out[i-1][1]+0.06,3)
json.dump(out,open('words_snap.json','w'),ensure_ascii=False)
for o in out: print(f"{o[1]:7.3f} ({o[3]:5.2f}) L{o[2]:<2} {o[0]}")
