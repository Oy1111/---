# markup.txt + ctc_voc.json + ctc_mix.json -> ../timing.js
# CTC (omnilingual 1B) på vokal (spleeter) og på mix: gennemsnit hvis de er enige inden for 0,15 s, ellers vokal.
# Undtagelse: ctc-linje 20–21 ("for det sus …", "til at fylde …") – vokalsporet lagde dem forkert, så mix bruges.
# Tempo 120 BPM (slag 0,5 s), slag i fase 0,02 s (x.02 / x.52); stærke nedslag på lige sekunder (62.02, 66.02 …).
# Udsnit: S0=61,52 s (lige før sidste hook-linje) og 112 slag = 56,0 s (slutter 117,52 lige før "de satser" 117,80).
import json, os
D=os.path.dirname(os.path.abspath(__file__))+'/'
v=json.load(open(D+'ctc_voc.json'));m=json.load(open(D+'ctc_mix.json'))
P=0.5;PH=0.02;NB=112;S0=61.52;TOTAL=round(1680/30,4);OUTRO=50.0;L0=4;MIX={20,21}
def flags(tk):
    f=0
    while tk and tk[0] in '*!':f|=1 if tk[0]=='*' else 4;tk=tk[1:]
    return tk,f
lines=[];li=L0
for raw in open(D+'markup.txt',encoding='utf8'):
    if not raw.strip() or raw.startswith('#'):continue
    ws=[];wi=0
    for tk in raw.split():
        if tk=='|':ws[-1][2]|=2;continue
        n=1
        if '^' in tk:tk,n=tk.split('^');n=int(n)
        tk,f=flags(tk)
        a,b=v[li][wi][1],m[li][wi][1]
        t=b if li in MIX else ((a+b)/2 if abs(a-b)<=.15 else a)
        wi+=n
        ws.append([tk,round(t-S0,3),f])
    assert wi==len(v[li]),(li,wi,len(v[li]));li+=1
    lines.append({'w':ws})
B=[round(k*P,3) for k in range(0,NB+1)]  # S0 ligger på et slag, så slag k er k·0,5 s
js=f"// AUTO-GENERERET af timing-tools/mk.py – videotid i sekunder. Gilli – Ung Entreprenør, sang-offset S0={S0}s (mp3-tid = videotid + S0). {NB} slag à {P} s (120 BPM); stærke nedslag på 0,5 s + n·4 s (mp3 62,02, 66,02 …).\n"
js+=f"const S0={S0},TOTAL={TOTAL},OUTRO={OUTRO},BEAT={P};\nconst BEATS={json.dumps(B)};\nconst LINES={json.dumps(lines,ensure_ascii=False)};\n"
open(D+'../timing.js','w').write(js)
print('S0',S0,'TOTAL',TOTAL,'OUTRO',OUTRO,'B0',B[0],'Bn',B[-1])
for L in lines:print(f"{L['w'][0][1]:6.2f} "+' '.join(f"{w[0]}@{w[1]:.2f}{'*' if w[2]&1 else ''}{'!' if w[2]&4 else ''}{'/' if w[2]&2 else ''}" for w in L['w']))
