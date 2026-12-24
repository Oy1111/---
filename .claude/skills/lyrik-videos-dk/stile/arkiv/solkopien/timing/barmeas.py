import librosa, numpy as np
y, sr = librosa.load('song.mp3', sr=22050, mono=True)
hop=256; o = librosa.onset.onset_strength(y=y, sr=sr, hop_length=hop); fr = sr/hop
o = (o - o.mean())/o.std()
def seg(a,b): return o[int(a*fr):int(b*fr)]
# autokorrelation for taktlængde
a = seg(20, 160); ac = np.correlate(a, a, 'full')[len(a)-1:]
for lo,hi in [(0.5,0.8),(1.0,1.6),(2.0,3.2),(5.5,6.2)]:
    L = np.arange(int(lo*fr), int(hi*fr)); k = L[np.argmax(ac[L])]; print(f'ac peak {lo}-{hi}: {k/fr:.4f}')
# krydskorrelation vers1-region mod vers2/hook2-region (offset nær 71.2)
ref = seg(23, 75)
best=[]
for off in np.arange(69.5, 72.5, 1/fr):
    s = int((23+off)*fr); c = seg(23+off, 23+off+52)[:len(ref)]
    if len(c) < len(ref): continue
    best.append((float(np.dot(ref,c)/len(ref)), off))
best.sort(reverse=True); print('offset', [(round(c,3), round(o_,3)) for c,o_ in best[:5]])
# chroma krydskorrelation (mere robust)
C = librosa.feature.chroma_cqt(y=y, sr=sr, hop_length=hop)
def cs(a,b): return C[:, int(a*fr):int(b*fr)]
r = cs(23,75); r=(r-r.mean())/r.std(); bb=[]
for off in np.arange(69.5, 72.5, 2/fr):
    c = cs(23+off, 75+off)[:, :r.shape[1]]
    if c.shape[1] < r.shape[1]: continue
    c=(c-c.mean())/c.std(); bb.append((float((r*c).mean()), off))
bb.sort(reverse=True); print('chroma offset', [(round(c,3), round(o_,3)) for c,o_ in bb[:5]])
