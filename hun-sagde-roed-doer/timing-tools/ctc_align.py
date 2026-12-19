# CTC forced alignment af kendt tekst (omnilingual-asr 1B CTC, sherpa-onnx-eksport) -> ordtider
# brug: python3 ctc_align.py lyd.wav lydoffset chunks.json ud.json
import sys, json, re, numpy as np, onnxruntime as ort, soundfile as sf, librosa
M='/tmp/claude-0/s/123556048734/scratchpad/models/sherpa-onnx-omnilingual-asr-1600-languages-1B-ctc-int8-2025-11-12/'
tok={};[tok.__setitem__(l.rstrip('\n').rsplit(' ',1)[0] if not l.startswith('  ') else ' ',int(l.rstrip('\n').rsplit(' ',1)[1])) for l in open(M+'tokens.txt',encoding='utf8')]
sess=ort.InferenceSession(M+'model.int8.onnx',providers=['CPUExecutionProvider'])
wav,off,chunks,outp=sys.argv[1],float(sys.argv[2]),json.load(open(sys.argv[3])),sys.argv[4]
y,sr=librosa.load(wav,sr=16000,mono=True)
NUM={'6':'seks','16':'seksten','s1':'es en'}
def ids_for(word):
    w=NUM.get(word.lower(),word.lower());w=re.sub(r"[^a-zæøåüéö ]","",w)
    return [tok[c] if c in tok else tok[' '] for c in w]
def logp(a,b):
    x=y[int((a-off)*16000):int((b-off)*16000)].astype(np.float32);x=(x-x.mean())/(x.std()+1e-7)
    lg=sess.run(None,{'x':x[None]})[0][0];lg=lg-lg.max(1,keepdims=True);return lg-np.log(np.exp(lg).sum(1,keepdims=True))
def align(lp,tgt,blank):
    T,S=len(lp),len(tgt);L=2*S+1;ext=[blank if i%2==0 else tgt[i//2] for i in range(L)]
    NEG=-1e30;dp=np.full((T,L),NEG);bp=np.zeros((T,L),int)
    dp[0,0]=lp[0,blank];dp[0,1]=lp[0,ext[1]]
    for t in range(1,T):
        for s in range(L):
            c=[(dp[t-1,s],s)]
            if s>0:c.append((dp[t-1,s-1],s-1))
            if s>1 and ext[s]!=blank and ext[s]!=ext[s-2]:c.append((dp[t-1,s-2],s-2))
            v,p=max(c);dp[t,s]=v+lp[t,ext[s]];bp[t,s]=p
    s=L-1 if dp[T-1,L-1]>dp[T-1,L-2] else L-2;path=[0]*T
    for t in range(T-1,-1,-1):path[t]=s;s=bp[t,s]
    return path,ext
res=[]
for ch in chunks:
    a,b,lines=ch['a'],ch['b'],ch['lines'];lp=logp(a,b);fd=(b-a)/len(lp)
    blank=int(np.bincount(lp.argmax(1)).argmax())
    tgt=[];wmap=[]
    for li,line in enumerate(lines):
        for wi,w in enumerate(line.split()):
            ii=ids_for(w)
            if tgt and tgt[-1]!=tok[' ']:tgt.append(tok[' ']);wmap.append(None)
            for c in ii:tgt.append(c);wmap.append((li,wi))
    path,ext=align(lp,tgt,blank)
    span={}
    for t,s in enumerate(path):
        if s%2==1:
            k=wmap[s//2]
            if k is None:continue
            st=span.setdefault(k,[t,t,lp[t,ext[s]],0]);st[1]=t;st[2]=max(st[2],lp[t,ext[s]]);st[3]+=lp[t,ext[s]]
    for li,line in enumerate(lines):
        ws=[]
        for wi,w in enumerate(line.split()):
            sp=span.get((li,wi))
            ws.append([w,round(a+sp[0]*fd,3),round(a+(sp[1]+1)*fd,3),round(float(sp[3]/(sp[1]-sp[0]+1)),2)] if sp else [w,None,None,None])
        res.append(ws)
    print('chunk',a,b,'frames',len(lp),'blank',blank,flush=True)
json.dump(res,open(outp,'w'),ensure_ascii=False,indent=0)
for ws in res:print(' '.join(f"{w}@{s}" for w,s,e,c in ws))
