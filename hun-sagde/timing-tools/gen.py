# Bygger ../timing.js ud fra tekst.txt (markup) + vokal-anslag.
# Markup pr. linje:  ord  |  = ny tekstbid  *ord = nøgleord  !ord = rødt  ord@37.25 = fast tid (anker)
# Linjens første ord SKAL have et anker. Ord imellem ankre fordeles efter stavelser over den aktive vokal-tid
# og snappes til nærmeste anslag (±0,09 s).
import re, json, sys, numpy as np
SCR='/tmp/claude-0/s/123556048734/scratchpad/hs/'
S0=float(sys.argv[1]) if len(sys.argv)>1 else 28.0
TOTAL=float(sys.argv[4]) if len(sys.argv)>4 else 55.0  # loop: helt antal slag (fx 120), afrundet til hele frames
import os
if os.path.exists(SCR+'syl.json'):
    syl=json.load(open(SCR+'syl.json'));ons=np.array(syl['ons']);env=np.array(syl['env']);edt=syl['envdt'];EOFF=5.0;thr=np.percentile(env,40)
# (alle ord har ankre fra CTC-alignment i "Hun sagde", så syl.json er valgfri)
def active(a,b):
    i0=int((a-EOFF)/edt);i1=int((b-EOFF)/edt);seg=env[i0:i1]>thr;return seg,i0
def nsyl(w):
    w=w.lower().replace("'",'')
    fix={'yeah':1,'life':1,'lifesupport':3,'reboot':2,'tyson':2,'fuck':1,'schlüter':2}
    k=re.sub(r'[^a-zæøåü]','',w)
    if k in fix: return fix[k]
    return max(1,len(re.findall(r'[aeiouyæøåü]+',k)))
lines=[]
for raw in open(sys.argv[2] if len(sys.argv)>2 else 'tekst.txt',encoding='utf8'):
    raw=raw.strip()
    if not raw or raw.startswith('#'): continue
    toks=raw.split();words=[]
    for tk in toks:
        if tk=='|':
            words[-1]['brk']=1;continue
        key=red=0;tm=None
        while tk[0] in '*!':
            if tk[0]=='*':key=1
            else:red=1
            tk=tk[1:]
        if '@' in tk: tk,tm=tk.split('@');tm=float(tm)
        words.append({'w':tk,'key':key,'red':red,'t':tm,'brk':0})
    lines.append(words)
ends=[]
for li,L in enumerate(lines):
    assert L[0]['t'] is not None, L[0]
for li,L in enumerate(lines):
    nxt=lines[li+1][0]['t'] if li+1<len(lines) else L[-1].get('t') or (L[0]['t']+3)
    # sidste ord kan have anker 'slut' via @; ellers slutter linjen 0,25 s før næste
    anc=[(i,w['t']) for i,w in enumerate(L) if w['t'] is not None]
    if anc[-1][0]!=len(L)-1: anc.append((len(L),nxt-.2))
    for (i0,a),(i1,b) in zip(anc,anc[1:]):
        ws=L[i0:i1]
        if all(w['t'] is not None for w in ws): continue
        S=np.array([nsyl(w['w']) for w in ws],float)
        seg,o=active(a,b)
        if seg.sum()<3: seg=np.ones_like(seg)
        cum=np.cumsum(seg);tot=cum[-1]
        starts=np.concatenate([[0],np.cumsum(S)[:-1]])/S.sum()*tot
        for w,s in zip(ws,starts):
            if w['t'] is not None: continue
            j=int(np.searchsorted(cum,s+.5));t=a+j*edt*1.0
            t=(o+j)*edt+EOFF
            k=ons[np.argmin(abs(ons-t))]
            if abs(k-t)<=.09: t=float(k)
            w['t']=round(t,3)
out=[]
for L in lines:
    ws=[]
    for w in L:
        fl=w['key']|(2 if w['brk'] else 0)|(4 if w['red'] else 0)
        ws.append([w['w'],round(w['t']-S0,3),fl])
    out.append({'w':ws})
beats=json.load(open(SCR+'beats.json'));beats=beats['beats'] if isinstance(beats,dict) else beats
B=[round(b-S0,3) for b in beats if S0-.01<=b<=S0+TOTAL]
BEAT=float(np.median(np.diff(beats)))
OUTRO=float(sys.argv[3]) if len(sys.argv)>3 else 52.6
js=f"// AUTO-GENERERET af timing-tools/gen.py – videotid i sekunder. Sang-offset S0={S0}s (mp3-tid = videotid + S0).\n"
js+=f"const S0={S0},TOTAL={TOTAL},OUTRO={OUTRO},BEAT={BEAT:.4f};\nconst BEATS={json.dumps(B)};\nconst LINES={json.dumps(out,ensure_ascii=False)};\n"
open('../timing.js','w').write(js)
for L in out: print(' '.join(f"{w[0]}@{w[1]+S0:.2f}" for w in L['w']))
