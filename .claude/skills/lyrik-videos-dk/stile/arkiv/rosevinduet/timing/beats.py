import librosa, numpy as np, json
y, sr = librosa.load('song.mp3', sr=22050, mono=True)
tempo, bt = librosa.beat.beat_track(y=y, sr=sr, units='time')
print('tempo', tempo, len(bt))
json.dump([round(float(b),4) for b in bt], open('beats_raw.json','w'))
d = np.diff(bt); print('median ibi', np.median(d))
# onset strength for downbeat guess
oenv = librosa.onset.onset_strength(y=y, sr=sr)
rms = librosa.feature.rms(y=y)[0]; t = librosa.times_like(rms, sr=sr)
for s in range(0, 282, 6):
    m = (t>=s)&(t<s+6); print(s, round(float(rms[m].mean()),3))
