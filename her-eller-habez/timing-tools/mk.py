# markup.txt + ctc_voc.json + ctc_mix.json -> ../timing.js  (alle ord ankret af CTC; gennemsnit hvis vokal og mix er enige inden for 0,15 s)
# Hook 2 er en kopi af hook 1 i sangen: hook 2 = hook 1 + 48 slag (41,143 s), målt og tjekket på 8 ord (afvigelse < 0,02 s).
import json, os
D=os.path.dirname(os.path.abspath(__file__))+'/'
v=json.load(open(D+'ctc_voc.json'));m=json.load(open(D+'ctc_mix.json'))
P=60/70;S0=13.56;NB=64;TOTAL=round(NB*P*30)/30;OUTRO=round(TOTAL-3.2,2)
PH=0.13  # slag-fase i mp3'en (kam-filter over onset-envelopen)
HOOK2=48*P
lines=[];li=0;hook1=[]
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
        if li>=17:t=hook1[li-17][wi]+HOOK2
        wi+=1
        if skip:continue
        ws.append([tk,round(t-S0,3),f])
    assert wi==len(v[li]),(li,wi,len(v[li]))
    if li<4:hook1.append([ (lambda a,b:(a+b)/2 if abs(a-b)<=.15 else a)(v[li][k][1],m[li][k][1]) for k in range(wi)])
    lines.append({'w':ws});li+=1
B=[round(PH+k*P-S0,3) for k in range(16,16+NB)]
js=f"// AUTO-GENERERET af timing-tools/mk.py – videotid i sekunder. Hook 1 + vers 1 + hook 2, sang-offset S0={S0}s (mp3-tid = videotid + S0). {NB} slag à {P:.4f} s (70 BPM).\n"
js+=f"const S0={S0},TOTAL={TOTAL},OUTRO={OUTRO},BEAT={P};\nconst BEATS={json.dumps(B)};\nconst LINES={json.dumps(lines,ensure_ascii=False)};\n"
open(D+'../timing.js','w').write(js)
print('TOTAL',TOTAL,'OUTRO',OUTRO,'B0',B[0])
for L in lines:print(' '.join(f"{w[0]}@{w[1]:.2f}/{w[2]}" for w in L['w']))
