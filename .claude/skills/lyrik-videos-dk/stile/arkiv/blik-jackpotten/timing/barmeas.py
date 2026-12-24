import librosa, numpy as np
y, sr = librosa.load('song.mp3', sr=22050, mono=True)
hop=256; fr = sr/hop
o = librosa.onset.onset_strength(y=y, sr=sr, hop_length=hop); o=(o-o.mean())/o.std()
def seg(a,b): return o[int(a*fr):int(b*fr)]
a = seg(2, 100); ac = np.correlate(a, a, 'full')[len(a)-1:]
for lo,hi in [(0.45,0.6),(1.9,2.3),(4.0,4.4),(8.1,8.6)]:
    L = np.arange(int(lo*fr), int(hi*fr)); k = L[np.argmax(ac[L])]; print(f'ac peak {lo}-{hi}: {k/fr:.4f}')
C = librosa.feature.chroma_cqt(y=y, sr=sr, hop_length=hop)
def cs(a,b): return C[:, int(a*fr):int(b*fr)]
r = cs(2,18.5); r=(r-r.mean())/r.std(); bb=[]
for off in np.arange(65.5, 68.5, 1/fr):
    c = cs(2+off, 18.5+off)[:, :r.shape[1]]; c=(c-c.mean())/c.std(); bb.append((float((r*c).mean()), off))
bb.sort(reverse=True); print('hook1->hook2 chroma', [(round(c,3), round(o_,3)) for c,o_ in bb[:4]])
bb=[]
for off in np.arange(82, 85.5, 1/fr):
    c = cs(2+off, 18.5+off)[:, :r.shape[1]]; c=(c-c.mean())/c.std(); bb.append((float((r*c).mean()), off))
bb.sort(reverse=True); print('hook1->hook3 chroma', [(round(c,3), round(o_,3)) for c,o_ in bb[:4]])
