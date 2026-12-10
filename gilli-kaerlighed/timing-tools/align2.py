import json, re, difflib, numpy as np, sys
scan=json.load(open('scan.json')); T=np.array([s[0] for s in scan]); TXT=[s[1] for s in scan]
def norm(s):
    s=s.lower().replace("aa","å").replace("’","'").replace("′","'")
    s=re.sub(r"[^a-zæøå0-9 ]","",s); return re.sub(r"\s+"," ",s).strip()
lines=[l.strip() for l in open('lyrics.txt',encoding='utf8') if l.strip()]
ANCH=[10.6,13.2,16.1,19.2,21.8,24.7,27.2,30.2,33.85,34.9,36.3,37.85,39.5,40.7,42.35,43.75,45.6,47.85,50.5,53.3]
END=[None]*len(lines); END[-1]=55.8
words=[]
for li,l in enumerate(lines):
    for k,w in enumerate(l.split()): words.append((w,li,k))
N,M=len(words),len(T)
nw=[norm(w) for w,_,_ in words]; ntx=[norm(t).replace(' ','') for t in TXT]
syl=lambda w:max(1,len(re.findall(r"[aeiouyæøå]+",w)))
S=np.zeros((N,M))
for i in range(N):
    tgt=(nw[i]+(nw[i+1] if i+1<N else '')).replace(' ','')
    for j in range(M):
        tx=ntx[j]
        if not tx: continue
        a=difflib.SequenceMatcher(None,tgt,tx[:len(tgt)+1]).ratio()
        b=difflib.SequenceMatcher(None,nw[i].replace(' ',''),tx[:len(nw[i])+1]).ratio()
        S[i,j]=max(a,b*0.9)
allow=np.ones((N,M),bool)
for i,(w,li,k) in enumerate(words):
    lo=ANCH[li]-0.25 if k==0 else ANCH[li]
    hi=ANCH[li]+0.25 if k==0 else (ANCH[li+1]-0.12 if li+1<len(ANCH) else END[-1])
    allow[i]=(T>=lo-1e-6)&(T<=hi+1e-6)
lam=0.5; NEG=-1e9
dp=np.full((N,M),NEG); bk=np.zeros((N,M),int)
dp[0]=np.where(allow[0],S[0],NEG)
for i in range(1,N):
    exp=syl(nw[i-1])*0.14
    for j in range(M):
        if not allow[i,j]: continue
        best,arg=NEG,0
        for jp in range(max(0,j-40),j):
            if dp[i-1,jp]<=NEG/2: continue
            gap=T[j]-T[jp]; pen=lam*abs(gap-exp)/max(exp,0.15)
            if gap<0.08: pen+=5
            v=dp[i-1,jp]-pen
            if v>best: best,arg=v,jp
        dp[i,j]=best+S[i,j]; bk[i,j]=arg
j=int(np.argmax(dp[N-1])); path=[0]*N
for i in range(N-1,-1,-1): path[i]=j; j=bk[i,j]
out=[]
for i,(w,li,k) in enumerate(words):
    out.append([w,round(float(T[path[i]]),2),li])
    if li>=8: print(f'{T[path[i]]:6.2f} {S[i,path[i]]:.2f} L{li:<2} {w:<14}| {TXT[path[i]]}')
json.dump(out,open('words_raw.json','w'),ensure_ascii=False)
