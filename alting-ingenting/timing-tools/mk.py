# markup.txt + ctc_voc.json + ctc_mix.json -> ../timing.js  (ord ankret af CTC; gennemsnit hvis vokal og mix er enige inden for 0,15 s, ellers vokal)
# Tempo 88 BPM (slag 0,6818 s), nedslag i fase 0,004 s (kick/snare-båndautokorrelation: takt 2,728 s).
# Udsnit: 80 slag = 20 takter fra slag 63 (42,957 s, lige før "Hun sagde hey") til 97,50 s (efter sidste "ingenting", før "Yeah træt" 98,5).
# Vokal-CTC fejlede på pre-hook/hook (linje 9-16), så der bruges mix-CTC. Rettet i hånden ud fra vokal-energi:
#   "blitzen" 60,68 (pause 60,1-60,6 i vokalen), "Yeah" 65,05 og "pige" 66,48 (= "Pige" i 2. gentagelse minus 4 takter).
import json, os
D=os.path.dirname(os.path.abspath(__file__))+'/'
v=json.load(open(D+'ctc_voc.json'))[1:17];m=json.load(open(D+'ctc_mix.json'))[1:17]
for i in range(8,16):v[i]=m[i]
for L in (v,m):
    L[6][1][1]=60.676;L[8][0][1]=65.05;L[8][1][1]=66.48
P=0.6818;PH=0.004;K0=63;NB=80;S0=round(PH+K0*P,4);TOTAL=round(NB*P*30)/30;OUTRO=50.4
def flags(tk):
    f=0
    while tk and tk[0] in '*!':f|=1 if tk[0]=='*' else 4;tk=tk[1:]
    return tk,f
lines=[];li=0
for raw in open(D+'markup.txt',encoding='utf8'):
    if not raw.strip() or raw.startswith('#'):continue
    ws=[];wi=0
    for tk in raw.split():
        if tk=='|':ws[-1][2]|=2;continue
        skip=tk.startswith('~');tk=tk.lstrip('~');tk,f=flags(tk)
        a,b=v[li][wi][1],m[li][wi][1];t=(a+b)/2 if abs(a-b)<=.15 else a;wi+=1
        if skip:continue
        ws.append([tk,round(t-S0,3),f])
    assert wi==len(v[li]),(li,wi,len(v[li]));li+=1
    lines.append({'w':ws})
B=[round(PH+k*P-S0,3) for k in range(K0,K0+NB+1)]
js=f"// AUTO-GENERERET af timing-tools/mk.py – videotid i sekunder. Ukendt Kunstner – Alting/ingenting, sang-offset S0={S0}s (mp3-tid = videotid + S0). {NB} slag à {P} s (88 BPM); slag 0 er sidste slag i en takt (nedslag på slag 1, 5, 9 …).\n"
js+=f"const S0={S0},TOTAL={TOTAL},OUTRO={OUTRO},BEAT={P};\nconst BEATS={json.dumps(B)};\nconst LINES={json.dumps(lines,ensure_ascii=False)};\n"
open(D+'../timing.js','w').write(js)
print('S0',S0,'TOTAL',TOTAL,'OUTRO',OUTRO,'B0',B[0],'Bn',B[-1])
for L in lines:print(f"{L['w'][0][1]:6.2f} "+' '.join(f"{w[0]}@{w[1]:.2f}{'*' if w[2]&1 else ''}{'!' if w[2]&4 else ''}{'/' if w[2]&2 else ''}" for w in L['w']))
