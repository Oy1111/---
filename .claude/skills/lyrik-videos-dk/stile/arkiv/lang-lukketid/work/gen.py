import json, re
OFF=14.4; HOOK=9.605
W=json.load(open('words_snap.json'))
W=[w for w in W if w[0]!='–']
lines={}
for w,t,li,_ in W: lines.setdefault(li,[]).append([w,t])
fix={(1,'Du'):17.48,(1,'ved,'):17.66,(9,'lagde'):37.38,(12,'Tryk'):44.30,(12,'kobling,'):44.50,(14,'dagen'):48.0}
for (li,w),t in fix.items():
    for x in lines[li]:
        if x[0]==w: x[1]=t; break
# ekko (Har ikk' hel' dagen) efter "dagen"
def echo(li):
    d=[x for x in lines[li] if x[0]=='dagen'][0][1]
    ws=[x for x in lines[li] if x[0].startswith('(') or x[0] in ("ikk'","hel'","dagen)")]
    ws=lines[li][-4:]
    for i,x in enumerate(ws): x[1]=round(d+0.22+i*0.14,3)
echo(14); echo(17)
# hook 1 (L12-17) og hook 2 (L18-23) låses sammen
for a in range(12,18):
    b=a+6
    for x,y in zip(lines[a],lines[b]):
        t1=x[1]; t2=y[1]-HOOK
        t=(t1+t2)/2 if abs(t1-t2)<0.15 else t1
        x[1]=round(t,3); y[1]=round(t+HOOK,3)
# monoton
flat=[x for li in sorted(lines) for x in lines[li]]
for i in range(1,len(flat)):
    if flat[i][1]<flat[i-1][1]+0.06: flat[i][1]=round(flat[i-1][1]+0.06,3)
spec=[l.rstrip('\n') for l in open('chunks.txt',encoding='utf8') if l.strip() and not l.startswith('#')]
chunks=[]; words_out=[]
for li,row in enumerate(spec):
    lw=lines[li]; k=0
    for part in row.split('/'):
        toks=part.split(); cw=[]
        for tok in toks:
            kind='n'; w=tok
            if re.match(r'^\*.*\*$',tok): kind='key'; w=tok.strip('*')
            elif re.match(r'^!.*!$',tok): kind='red'; w=tok.strip('!')
            elif re.match(r'^\^.*\^$',tok): kind='gold'; w=tok.strip('^')
            elif re.match(r'^_.*_$',tok): kind='it'; w=tok.strip('_')
            src=lw[k][0]; t=lw[k][1]; k+=1
            assert src.strip('(),;:') .lower()==w.strip('(),;:').lower(), (li,src,w)
            cw.append({'w':w,'t':round(t-OFF,3),'kind':kind,'line':li})
        chunks.append({'words':cw,'line':li})
    assert k==len(lw),(li,k,len(lw))
    words_out+= [[x[0],round(x[1]-OFF,3),li] for x in lw]
for i,c in enumerate(chunks):
    c['t0']=c['words'][0]['t']
    nx=chunks[i+1]['words'][0]['t'] if i+1<len(chunks) else None
    last=c['words'][-1]['t']
    c['t1']=round(min(nx-0.12,last+1.3) if nx else last+1.0,3)
beats=[round(b-OFF,3) for b in json.load(open('beats_audio.json')) if 0<=b-OFF<=55.2]
ls=[round(lines[li][0][1]-OFF,3) for li in sorted(lines)]
ts='// genereret af work/gen.py – ret tider i work/ og kør igen\n'
ts+='import type { Chunk } from "../engine/Lyrics";\n'
ts+='export const WORDS: [string, number, number][] = '+json.dumps(words_out,ensure_ascii=False)+';\n'
ts+='export const CHUNKS: Chunk[] = '+json.dumps([{'words':[{'w':w['w'],'t':w['t'],'kind':w['kind']} for w in c['words']],'t0':c['t0'],'t1':c['t1']} for c in chunks],ensure_ascii=False)+';\n'
ts+='export const BEATS: number[] = '+json.dumps(beats)+';\n'
ts+='export const LINE_T: number[] = '+json.dumps(ls)+';\n'
ts+='''/** tid for et ord i en given linje (første forekomst; n = forekomst nr.) */
export const at = (word: string, line: number, n = 0): number => {
  const norm = (s: string) => s.toLowerCase().replace(/[(),;:.'!?]/g, "");
  const hits = WORDS.filter((w) => w[2] === line && norm(w[0]) === norm(word));
  if (!hits[n]) throw new Error(`ord ikke fundet: ${word} i linje ${line}`);
  return hits[n][1];
};
'''
open('../src/data/timing.ts','w').write(ts)
json.dump(words_out,open('words.json','w'),ensure_ascii=False)
for c in chunks: print(f"{c['t0']:6.2f}-{c['t1']:6.2f} L{c['line']:<2} "+' '.join(f"{w['w']}@{w['t']:.2f}" for w in c['words']))
print('beats',len(beats),beats[:6]); print('lines',ls)
