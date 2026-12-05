import torch, torchaudio, re, json, soundfile as sf, numpy as np
from torchaudio.pipelines import MMS_FA as bundle
OFF=10.0
a,sr=sf.read('vocals.wav',dtype='float32'); a=a.mean(1) if a.ndim>1 else a
wav=torchaudio.functional.resample(torch.tensor(a)[None],sr,16000)[0]
model=bundle.get_model(with_star=False); model.eval(); D=bundle.get_dict(star=None)
def norm(w): return re.sub(r"[^a-z]","",w.lower().replace('æ','ae').replace('ø','o').replace('å','aa'))
lines=[l.split() for l in open('lyrics.txt',encoding='utf8').read().strip().split('\n')]
SEG=[(15.9,21.45,0,3),(21.45,24.35,3,5),(24.35,26.7,5,6),(26.7,31.0,6,8),(31.0,36.6,8,11),(36.6,38.65,11,12),(38.65,40.85,12,14),(40.85,45.0,14,16),(45.0,51.5,16,18),(53.5,59.4,18,19),(59.4,66.0,19,21),(66.0,72.2,21,23)]
res={}
for s0,s1,l0,l1 in SEG:
    seg=wav[int((s0-OFF)*16000):int((s1-OFF)*16000)][None]
    words=[w for l in lines[l0:l1] for w in l]; toks=[norm(w) for w in words]
    with torch.inference_mode(): em,_=model(seg); em=torch.log_softmax(em,-1)
    tgt=torch.tensor([[D[c] for t in toks for c in t]],dtype=torch.int32)
    al,sc=torchaudio.functional.forced_align(em,tgt,blank=0)
    sp=torchaudio.functional.merge_tokens(al[0],sc[0].exp())
    ratio=seg.shape[1]/em.shape[1]/16000
    i=0;out=[]
    for w,t in zip(words,toks):
        s=sp[i:i+len(t)];i+=len(t)
        out.append([w,round(s[0].start*ratio+s0,2),round(s[-1].end*ratio+s0,2),round(float(np.mean([x.score for x in s])),2)])
    k=0
    for li in range(l0,l1):
        n=len(lines[li]); res[li]=out[k:k+n]; k+=n
        print(li,' '.join(f'{w}@{a:.2f}' for w,a,b,c in res[li]))
json.dump(res,open('align2.json','w'),ensure_ascii=False)
