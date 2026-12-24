import librosa, numpy as np
y, sr = librosa.load('song.mp3', sr=22050, mono=True)
BAR = 70.68/24
hop=128; fr=sr/hop
# lavfrekvent onset (kick) og bred onset
S = np.abs(librosa.stft(y, n_fft=2048, hop_length=hop))
f = librosa.fft_frequencies(sr=sr, n_fft=2048)
low = librosa.onset.onset_strength(S=librosa.amplitude_to_db(S[f<150]), sr=sr, hop_length=hop)
full = librosa.onset.onset_strength(y=y, sr=sr, hop_length=hop)
t = np.arange(len(low))/fr
for name, o in [('kick', low), ('full', full)]:
    m = (t>24)&(t<160)
    ph = (t[m] % BAR)/BAR
    h, e = np.histogram(ph, bins=32, weights=o[m])
    print(name, 'BAR', round(BAR,4))
    order = np.argsort(h)[::-1][:6]
    print('  top faser (s):', [round(e[i]*BAR,3) for i in order], [round(float(h[i]/h.mean()),2) for i in order])
    # 16-del-profil
    print('  profil:', ' '.join(f'{v/h.mean():.1f}' for v in h))
