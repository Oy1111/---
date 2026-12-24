import librosa, numpy as np, json
y, sr = librosa.load('song.mp3', sr=22050, mono=True)
tempo, bt = librosa.beat.beat_track(y=y, sr=sr, units='time')
print('tempo', tempo, len(bt))
json.dump([round(float(b),4) for b in bt], open('beats_raw.json','w'))
d = np.diff(bt); print('median ibi', np.median(d))
print('beats 15-80:', [round(float(b),2) for b in bt if 15 < b < 80])
rms = librosa.feature.rms(y=y)[0]; t = librosa.times_like(rms, sr=sr)
for s in range(0, 192, 4):
    m = (t>=s)&(t<s+4); print(s, round(float(rms[m].mean()),3), end=' | ')
