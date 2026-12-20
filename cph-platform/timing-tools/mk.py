# markup.txt + ctc_voc.json + ctc_mix.json -> ../timing.js  (ord ankret af CTC; gennemsnit hvis vokal og mix er enige inden for 0,15 s, ellers vokal)
# Tempo 101,99 BPM (slag 0,5883 s): båndvis autokorrelation gav takt 2,356 s; 136 BPM-toppen er punkterede hihats (3-3-2).
# Udsnit: 96 slag = 24 takter fra slag 15 (9,3885 s, nedslaget lige før "Har set"): linje 1–25 til og med "de bli'r fucked".
# Linje 13–14 ("fuck dig op oh ho ho" / "Hvis mig hvis") er ankret med en snæver CTC (ctc_*2.json, 34,8–39,68 s).
import json, os
D=os.path.dirname(os.path.abspath(__file__))+'/'
v=json.load(open(D+'ctc_voc.json'));m=json.load(open(D+'ctc_mix.json'))
v2=json.load(open(D+'ctc_voc2.json'));m2=json.load(open(D+'ctc_mix2.json'))
v[12]=v2[0]+v2[1];m[12]=m2[0]+m2[1];v[13]=v2[2];m[13]=m2[2]
P=0.5883;PH=0.564;K0=15;NB=96;S0=round(PH+K0*P,4);TOTAL=round(NB*P*30)/30;OUTRO=53.4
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
js=f"// AUTO-GENERERET af timing-tools/mk.py – videotid i sekunder. Mowgli – CPH Platform Freestyle, sang-offset S0={S0}s (mp3-tid = videotid + S0). {NB} slag à {P} s (102 BPM), nedslag hvert 4. slag fra 0.\n"
js+=f"const S0={S0},TOTAL={TOTAL},OUTRO={OUTRO},BEAT={P};\nconst BEATS={json.dumps(B)};\nconst LINES={json.dumps(lines,ensure_ascii=False)};\n"
open(D+'../timing.js','w').write(js)
print('S0',S0,'TOTAL',TOTAL,'OUTRO',OUTRO,'B0',B[0],'Bn',B[-1])
for L in lines:print(f"{L['w'][0][1]:6.2f} "+' '.join(f"{w[0]}{'*' if w[2]&1 else ''}{'!' if w[2]&4 else ''}{'/' if w[2]&2 else ''}" for w in L['w']))
