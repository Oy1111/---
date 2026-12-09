import json, re, difflib, sys
import numpy as np, soundfile as sf
exec(open('tb.py').read().split("if __name__")[0].replace("sys.argv[1]","'full16.wav'"))
W=json.load(open('words_raw.json'))  # [w,t,line]
ons=np.array(json.load(open('onsets.json')))
# manuelle rettelser ud fra scan-teksten (linje, ordindeks i linjen) -> tid
OV={(5,1):29.75,(5,2):30.25,(5,3):30.45,(5,4):30.7,(5,5):30.9,(5,6):31.15,
    (6,3):32.4,(6,4):32.75,(6,5):33.05,(6,6):33.4,
    (7,0):34.05,(7,1):34.6,(7,2):35.55,(7,3):35.85,
    (12,1):46.05,(12,2):46.3,(12,3):46.85,(12,4):47.05,
    (13,2):48.2,(13,3):48.65,(13,4):49.35,(13,5):49.55,
    (16,0):54.9,(16,1):55.7,(16,2):56.15,(17,0):56.9,(17,1):57.05,(17,2):57.2,(0,0):18.32}
byl={}
for w,t,l in W: byl.setdefault(l,[]).append([w,t])
for (l,i),t in OV.items(): byl[l][i][1]=t
norm=lambda s: re.sub(r"[^a-zæøå]","",s.lower())
def score(word,nxt,txt):
    a=norm(word); b=norm(txt)
    s1=difflib.SequenceMatcher(None,a,b[:len(a)+1]).ratio()
    s2=difflib.SequenceMatcher(None,a+norm(nxt),b[:len(a+norm(nxt))+1]).ratio()
    return max(s1,s2)
targets=[(int(a),int(b)) for a,b in (x.split(':') for x in sys.argv[1:])]
res={}
for l,i in targets:
    w,t=byl[l][i]; nxt=byl[l][i+1][0] if i+1<len(byl[l]) else ''
    cands=[o for o in ons if t-0.3<=o<=t+0.3] or [t]
    best=(-1,t,'')
    for o in cands:
        txt=run(o-0.02,o+0.7); s=score(w,nxt,txt)
        if s>best[0]+0.05 or (abs(s-best[0])<=0.05 and False): best=(s,o,txt)
    print(f'L{l:<2} {i:<2} {w:<14} rough {t:6.2f} -> {best[1]:6.2f}  s={best[0]:.2f} | {best[2]}',flush=True)
    res[f'{l}:{i}']=round(float(best[1]),3)
json.dump(res,open('refined_'+str(abs(hash(tuple(targets)))%9999)+'.json','w'))
