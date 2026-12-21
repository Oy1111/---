# markup.txt + ctc_voc.json + ctc_mix.json (+ ctcC_* for linje 11–16) -> ../timing.js
# CTC (omnilingual 1B) på vokal (spleeter) og mix: gennemsnit hvis de er enige inden for 0,15 s, ellers vokal.
# Linje 11–16 er kørt igen med chunk-start 28,05 (ctcC_*), fordi "er" i linje 11 blev trukket ind i "mig" fra linjen før.
# Håndrettet: linje 11 "er du" = 28,30 / 28,42 (energien starter 28,30 efter en pause 28,15–28,25).
# Tempo 186 BPM (dobbelt-tid) = 93 BPM halvtakt; slag i fase 0,235 s; stortromme-nedslag 2,171 + n·2,581 s.
# Udsnit: S0=0 (mp3'en starter på "Er du dum") og 168 dobbelt-slag = 54,2 s = 1626 frames (21 takter); slutter før "Nu vil de" (54,64).
import json, os
D=os.path.dirname(os.path.abspath(__file__))+'/'
v=json.load(open(D+'ctc_voc.json'));m=json.load(open(D+'ctc_mix.json'))
cv=json.load(open(D+'ctcC_voc.json'));cm=json.load(open(D+'ctcC_mix.json'))
for i in range(6):v[11+i]=cv[i];m[11+i]=cm[i]
FIX={(11,0):28.30,(11,1):28.42}
S0=0.0;TOTAL=54.2;OUTRO=50.55;NB=168;DB=TOTAL/NB;BEAT=2*DB;PH=0.235
lines=[];li=0
for raw in open(D+'markup.txt',encoding='utf8'):
    if not raw.strip() or raw.startswith('#'):continue
    ws=[];wi=0
    for tk in raw.split():
        if tk=='|':ws[-1][2]|=2;continue
        f=0
        while tk and tk[0] in '*!':f|=1 if tk[0]=='*' else 4;tk=tk[1:]
        a,b=v[li][wi][1],m[li][wi][1]
        t=FIX.get((li,wi),(a+b)/2 if abs(a-b)<=.15 else a)
        wi+=1;ws.append([tk,round(t-S0,3),f])
    assert wi==len(v[li]),(li,wi,len(v[li]),raw);li+=1
    lines.append({'w':ws})
B=[round(PH+k*BEAT,3) for k in range(0,200) if PH+k*BEAT<TOTAL]
DOWN=[round(PH+(3+4*k)*BEAT,3) for k in range(-1,30) if -1<PH+(3+4*k)*BEAT<TOTAL+1]
js=f"// AUTO-GENERERET af timing-tools/mk.py – videotid i sekunder = mp3-tid (S0={S0}). {NB} dobbelt-slag à {DB:.5f} s (186 BPM) = 21 takter à 93 BPM.\n"
js+=f"const S0={S0},TOTAL={TOTAL},OUTRO={OUTRO},BEAT={BEAT:.5f},DBEAT={DB:.5f},PH={PH};\nconst BEATS={json.dumps(B)};\nconst DOWN={json.dumps(DOWN)};\nconst LINES={json.dumps(lines,ensure_ascii=False)};\n"
open(D+'../timing.js','w').write(js)
print('TOTAL',TOTAL,'DB',round(DB,5),'beats',len(B))
for L in lines:print(f"{L['w'][0][1]:6.2f} "+' '.join(f"{w[0]}@{w[1]:.2f}{'*' if w[2]&1 else ''}{'!' if w[2]&4 else ''}{'/' if w[2]&2 else ''}" for w in L['w']))
