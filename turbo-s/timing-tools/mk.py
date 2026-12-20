# markup.txt + ctc_voc.json + ctc_mix.json -> ../timing.js  (alle ord ankret af CTC; gennemsnit hvis vokal og mix er enige inden for 0,15 s, ellers vokal)
# Tempo 96,0 BPM (kam-filter over onset-envelopen), slag-fase 0,145 s i mp3'en. 88 slag = 55,0 s.
import json, os
D=os.path.dirname(os.path.abspath(__file__))+'/'
v=json.load(open(D+'ctc_voc.json'));m=json.load(open(D+'ctc_mix.json'))
P=60/96;S0=19.30;NB=88;TOTAL=round(NB*P*30)/30;OUTRO=round(TOTAL-3.2,2)
PH=0.145;K0=31   # første slag i klippet = slag nr. 31 i mp3'en (19,52 s)
OVR={(17,1):72.37}  # "en" i "Der en i min": vokal-CTC trak det for sent; mix + energi siger 72,37
lines=[];li=0
for raw in open(D+'markup.txt',encoding='utf8'):
    if not raw.strip() or raw.startswith('#'):continue
    ws=[];wi=0
    for tk in raw.split():
        if tk=='|':ws[-1][2]|=2;continue
        if '@' in tk:w,tt=tk.split('@');ws.append([w,round(float(tt)-S0,3),0]);continue
        skip=tk.startswith('~');tk=tk.lstrip('~')
        f=0
        while tk[0] in '*!':f|=1 if tk[0]=='*' else 4;tk=tk[1:]
        a,b=v[li][wi][1],m[li][wi][1];t=(a+b)/2 if abs(a-b)<=.15 else a
        t=OVR.get((li,wi),t)
        wi+=1
        if skip:continue
        ws.append([tk,round(t-S0,3),f])
    assert wi==len(v[li]),(li,wi,len(v[li]))
    lines.append({'w':ws});li+=1
B=[round(PH+k*P-S0,3) for k in range(K0,K0+NB)]
js=f"// AUTO-GENERERET af timing-tools/mk.py – videotid i sekunder. Lady + vers 1 + hook + vers 2, sang-offset S0={S0}s (mp3-tid = videotid + S0). {NB} slag à {P:.4f} s (96 BPM).\n"
js+=f"const S0={S0},TOTAL={TOTAL},OUTRO={OUTRO},BEAT={P};\nconst BEATS={json.dumps(B)};\nconst LINES={json.dumps(lines,ensure_ascii=False)};\n"
open(D+'../timing.js','w').write(js)
print('TOTAL',TOTAL,'OUTRO',OUTRO,'B0',B[0],'Bn',B[-1])
for L in lines:print(' '.join(f"{w[0]}@{w[1]:.2f}/{w[2]}" for w in L['w']))
