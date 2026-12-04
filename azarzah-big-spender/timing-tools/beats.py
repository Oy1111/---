import librosa,json,numpy as np
y,sr=librosa.load('/home/user/---/azarzah-big-spender/public/bigspender.mp3',sr=22050,duration=70)
tempo,b=librosa.beat.beat_track(y=y,sr=sr,units='time')
print(tempo,len(b),b[:12])
json.dump([round(float(x),3) for x in b],open('beats.json','w'))
e=librosa.feature.rms(y=y,hop_length=11025)[0]
print(' '.join(f'{i*.5:.0f}:{v:.2f}' for i,v in enumerate(e) if i%2==0))
