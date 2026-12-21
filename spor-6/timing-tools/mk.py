# markup.txt + ctc_voc.json + ctc_mix.json -> ../timing.js  (CTC på vokal og mix; gennemsnit hvis de er enige inden for 0,15 s, ellers vokal)
# Tempo 106 BPM (slag 0,566 s; takt 2,264 s fra kick/snare-båndautokorrelation), slag i fase -0,010 s, nedslag på 1,688 s (+ n·2,264).
# Udsnit: sangens start (S0=0) og 96 slag = 24 takter (54,333 s). Verset slutter 45,3 s; resten er beat til outro.
# Sangen fader ud fra 49,5 s; loopaudio.py løfter halen med den omvendte kurve (se dér).
import json, os
D=os.path.dirname(os.path.abspath(__file__))+'/'
v=json.load(open(D+'ctc_voc.json'));m=json.load(open(D+'ctc_mix.json'))
P=0.566;PH=-0.010;NB=96;S0=0.0;TOTAL=round(1630/30,4);OUTRO=46.0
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
B=[round(max(0,PH+k*P-S0),3) for k in range(0,NB+1)]
js=f"// AUTO-GENERERET af timing-tools/mk.py – videotid i sekunder. Ukendt Kunstner – Spor 6, sang-offset S0={S0}s (mp3-tid = videotid + S0). {NB} slag à {P} s (106 BPM); nedslag på slag 3, 7, 11 … (1,688 s + n·2,264 s), frase-start (crash) på slag 15, 31, 47 ….\n"
js+=f"const S0={S0},TOTAL={TOTAL},OUTRO={OUTRO},BEAT={P};\nconst BEATS={json.dumps(B)};\nconst LINES={json.dumps(lines,ensure_ascii=False)};\n"
open(D+'../timing.js','w').write(js)
print('S0',S0,'TOTAL',TOTAL,'OUTRO',OUTRO,'B0',B[0],'Bn',B[-1])
for L in lines:print(f"{L['w'][0][1]:6.2f} "+' '.join(f"{w[0]}@{w[1]:.2f}{'*' if w[2]&1 else ''}{'!' if w[2]&4 else ''}{'/' if w[2]&2 else ''}" for w in L['w']))
