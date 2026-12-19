# markup.txt + ctc_voc.json + ctc_mix.json -> ../timing.js  (alle ord ankret af CTC; gennemsnit hvis vokal og mix er enige inden for 0,15 s)
import json, os
D=os.path.dirname(os.path.abspath(__file__))+'/'
v=json.load(open(D+'ctc_voc.json'));m=json.load(open(D+'ctc_mix.json'))
P=0.5769;S0=75.027;NB=96;TOTAL=round(NB*P*30)/30;OUTRO=round(TOTAL-3.45,2)
FIX={(0,0):75.581,(0,1):75.941,(0,2):76.021,(4,3):85.431,(12,0):102.86,(23,2):128.55}
lines=[];li=0
for raw in open(D+'markup.txt',encoding='utf8'):
    if not raw.strip() or raw.startswith('#'):continue
    ws=[];wi=0
    for tk in raw.split():
        if tk=='|':ws[-1][2]|=2;continue
        f=0
        while tk[0] in '*!':f|=1 if tk[0]=='*' else 4;tk=tk[1:]
        a,b=v[li][wi][1],m[li][wi][1];t=FIX.get((li,wi),(a+b)/2 if abs(a-b)<=.15 else a)
        ws.append([tk,round(t-S0,3),f]);wi+=1
    assert wi==len(v[li]),(li,wi,len(v[li]))
    lines.append({'w':ws});li+=1
B=[round(k*P,3) for k in range(NB)]
js=f"// AUTO-GENERERET af timing-tools/mk.py – videotid i sekunder. Hook 1 + vers, Sang-offset S0={S0}s (mp3-tid = videotid + S0). 96 slag à {P} s (104 BPM).\n"
js+=f"const S0={S0},TOTAL={TOTAL},OUTRO={OUTRO},BEAT={P};\nconst BEATS={json.dumps(B)};\nconst LINES={json.dumps(lines,ensure_ascii=False)};\n"
open(D+'../timing.js','w').write(js)
print('TOTAL',TOTAL,'OUTRO',OUTRO)
for L in lines:print(' '.join(f"{w[0]}@{w[1]:.2f}/{w[2]}" for w in L['w']))
