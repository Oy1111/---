import json,re,difflib,numpy as np,librosa
fw=json.load(open('fw_medium.json'))
norm=lambda s:re.sub(r"[^a-zæøå0-9]","",s.lower())
L=[l.rstrip('\n') for l in open('lyrics.txt',encoding='utf8') if l.strip()]
W=[];
for li,l in enumerate(L):
  for w in l.split():
    if w in('–','-'): continue
    W.append({'li':li,'w':w.lstrip('*'),'key':w.startswith('*')})
a=[norm(w['w']) for w in W]; b=[norm(x[0]) for x in fw]
sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
T=[None]*len(W)
for blk in sm.get_matching_blocks():
  for k in range(blk.size): T[blk.a+k]=fw[blk.b+k][1]
# fuzzy for remaining: replace ops of equal length
for op,i1,i2,j1,j2 in sm.get_opcodes():
  if op=='replace':
    for k in range(i2-i1):
      j=j1+round(k*(j2-j1)/(i2-i1))
      if j<j2 and T[i1+k] is None and difflib.SequenceMatcher(None,a[i1+k],b[j]).ratio()>.5: T[i1+k]=fw[j][1]
# manual line anchors (song time)
AN=json.load(open('anchors.json'))
for li,t in AN.items():
  idx=[i for i,w in enumerate(W) if w['li']==int(li)][0]; T[idx]=t
syl=lambda w:max(1,len(re.findall(r'[aeiouyæøå]+',w.lower())))+(1 if re.search(r'\d',w) else 0)
# enforce monotonic, interpolate
known=[i for i,t in enumerate(T) if t is not None]
for i in known[:]:
  pass
prev=-1
for i in known:
  if T[i]<=prev+0.05: T[i]=None
  else: prev=T[i]
known=[i for i,t in enumerate(T) if t is not None]
for n in range(len(known)-1):
  i,j=known[n],known[n+1]
  if j-i>1:
    s=np.cumsum([syl(W[k]['w']) for k in range(i,j)]);tot=s[-1]
    for k in range(i+1,j): T[k]=T[i]+(T[j]-T[i])*s[k-i-1]/tot
last=known[-1]
for k in range(last+1,len(W)): T[k]=T[k-1]+.22*syl(W[k-1]['w'])
OV={(5,'den'):25.05,(21,'La\''):62.45}
for i,w in enumerate(W):
  if (w['li'],w['w']) in OV: T[i]=OV[(w['li'],w['w'])]
y,sr=librosa.load('../../noah-kgs-til-frb-work/vocals.wav',sr=22050,duration=66)
ons=librosa.onset.onset_detect(y=y,sr=sr,hop_length=128,backtrack=True,units='time',delta=.04)
for i in range(len(W)):
  k=ons[np.argmin(abs(ons-T[i]))]
  if abs(k-T[i])<=.08: T[i]=float(k)
  W[i]['t']=round(T[i],2)
for li in range(len(L)):
  print(li,' '.join(f"{w['w']}@{w['t']}" for w in W if w['li']==li))
json.dump(W,open('words.json','w'),ensure_ascii=False)
