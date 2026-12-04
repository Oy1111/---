import librosa,numpy as np
y,sr=librosa.load('vocals.wav',sr=16000)
hop=80;e=librosa.feature.rms(y=y,frame_length=640,hop_length=hop)[0];dt=hop/sr
a0,a1=int(13.3/dt),int(26.9/dt);ref=e[a0:a1];ref=(ref-ref.mean())/ref.std()
best=[]
for s in range(int(24/dt),int(32/dt)):
    seg=e[s:s+len(ref)];seg=(seg-seg.mean())/seg.std();best.append((float(np.mean(ref*seg)),s*dt-13.3))
best.sort(reverse=True);print(best[:5])
