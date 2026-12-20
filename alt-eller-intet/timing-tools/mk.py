# markup.txt + ctc_voc.json + ctc_mix.json -> ../timing.js  (ord ankret af CTC; gennemsnit hvis vokal og mix er enige inden for 0,15 s, ellers vokal)
# Tempo 120,00 BPM (autokorrelation af perkussiv onset-envelope + kam-finjustering), slag-fase 0,184 s. Hook 2 = hook 1 + 224 slag (112,00 s).
# Udsnit: 112 slag = 28 takter = 56,0 s fra slag 58 (29,184 s): hele vers 1 + hook + omkvædets første linje. Omkvædet er sat i hånden (@-tider fra snæver CTC, ctc_*4.json).
import json, os
D=os.path.dirname(os.path.abspath(__file__))+'/'
v=json.load(open(D+'ctc_voc.json'));m=json.load(open(D+'ctc_mix.json'))
P=0.5;S0=29.184;NB=112;TOTAL=round(NB*P*30)/30;OUTRO=52.6
PH=0.184;K0=58   # første slag i klippet = slag nr. 58 i mp3-gitteret
OVR={(3,0):41.39}   # "drengene": vokal-CTC trak ordet 0,8 s for tidligt (mix + linjerytme: 41,39)
def flags(tk):
    f=0
    while tk and tk[0] in '*!':f|=1 if tk[0]=='*' else 4;tk=tk[1:]
    return tk,f
lines=[];li=0
for raw in open(D+'markup.txt',encoding='utf8'):
    if not raw.strip() or raw.startswith('#'):continue
    ws=[];wi=0;manual=all(('@' in t or t=='|') for t in raw.split())
    for tk in raw.split():
        if tk=='|':ws[-1][2]|=2;continue
        if '@' in tk:
            w,tt=tk.split('@');w,f=flags(w);ws.append([w,round(float(tt)-S0,3),f]);continue
        skip=tk.startswith('~');tk=tk.lstrip('~');tk,f=flags(tk)
        a,b=v[li][wi][1],m[li][wi][1];t=(a+b)/2 if abs(a-b)<=.15 else a
        t=OVR.get((li,wi),t);wi+=1
        if skip:continue
        ws.append([tk,round(t-S0,3),f])
    if not manual:assert wi==len(v[li]),(li,wi,len(v[li]));li+=1
    lines.append({'w':ws})
B=[round(PH+k*P-S0,3) for k in range(K0,K0+NB)]
js=f"// AUTO-GENERERET af timing-tools/mk.py – videotid i sekunder. Vers 1 + hook + omkvæd, sang-offset S0={S0}s (mp3-tid = videotid + S0). {NB} slag à {P:.4f} s (120 BPM).\n"
js+=f"const S0={S0},TOTAL={TOTAL},OUTRO={OUTRO},BEAT={P};\nconst BEATS={json.dumps(B)};\nconst LINES={json.dumps(lines,ensure_ascii=False)};\n"
open(D+'../timing.js','w').write(js)
print('TOTAL',TOTAL,'OUTRO',OUTRO,'B0',B[0],'Bn',B[-1])
for L in lines:print(' '.join(f"{w[0]}@{w[1]:.2f}/{w[2]}" for w in L['w']))
