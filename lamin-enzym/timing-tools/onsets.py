import librosa, numpy as np, json, sys
y,sr=librosa.load('vocals.wav',sr=22050,mono=True)
hop=256
ons=librosa.onset.onset_detect(y=y,sr=sr,hop_length=hop,backtrack=True,units='time',delta=0.04)
rms=librosa.feature.rms(y=y,hop_length=hop)[0]; tt=librosa.frames_to_time(np.arange(len(rms)),sr=sr,hop_length=hop)
json.dump([round(float(o),3) for o in ons],open('onsets.json','w'))
f0,vf,vp=librosa.pyin(y,fmin=70,fmax=700,sr=sr,hop_length=hop)
segs=[];st=None
for i,v in enumerate(vf):
    if v and st is None: st=i
    if not v and st is not None:
        if (i-st)*hop/sr>0.05: segs.append([round(st*hop/sr,2),round(i*hop/sr,2)])
        st=None
json.dump(segs,open('voiced.json','w'))
for a,b in [(8.4,28.2),(28,58),(56,66)]:
    print(f'--- {a}-{b}')
    print('ON', ' '.join(f'{o:.2f}' for o in ons if a<=o<b))
    print('VOI', ' '.join(f'{s[0]:.2f}-{s[1]:.2f}' for s in segs if a<=s[0]<b))
