# Bygger src/data/timing.ts ud fra words.txt (sangtid) -> videotid (OFF)
import json, re, numpy as np
OFF=float(open('off.txt').read()) if __import__('os').path.exists('off.txt') else 42.2
ons=np.array(json.load(open('onsets.json')))
lines=[];chunks=[]
for raw in open('words.txt',encoding='utf8'):
    raw=raw.rstrip('\n')
    if not raw.strip() or raw.startswith('#'): continue
    style='normal';m=re.match(r'^\{(\w+)\}',raw)
    if m: style=m.group(1);raw=raw[m.end():]
    li=[];cur=[]
    for part in raw.split('|'):
        part=part.strip()
        if part=='/':
            chunks.append({'li':len(lines),'style':style,'words':cur});cur=[];continue
        w,t=part.rsplit(' ',1);t=float(t);key=w.startswith('*');w=w.lstrip('*')
        k=ons[np.argmin(abs(ons-t))]
        if abs(k-t)<=.05: t=float(k)
        wd={'w':w,'t':round(t-OFF-0.04,3),'key':key};li.append(wd);cur.append(wd)
    if cur: chunks.append({'li':len(lines),'style':style,'words':cur})
    lines.append(li)
OUTRO=float(open('outro.txt').read())
for c in chunks: c['t0']=c['words'][0]['t']
for i,c in enumerate(chunks):
    nx=chunks[i+1] if i+1<len(chunks) else None
    last=c['words'][-1]['t']
    c['t1']=round(min(nx['t0']-0.02,last+1.6) if nx else last+1.0,3)
    c['t1']=min(c['t1'],OUTRO+0.25)
B=[round(b-OFF,3) for b in json.load(open('beats.json')) if b>=OFF]
norm=lambda s:re.sub(r"[^a-zæøå0-9-]",'',s.lower())
def wt(li,word,n=0): return [w['t'] for w in lines[li] if norm(w['w'])==word][n]
# [linje, ord, styrke, n | 'all']
HITS=[[0,'ben',.5],[1,'op',.4],[2,'bassen',.6],[2,'pumper',.7],[3,'munken',.4],[3,'balken',.4],[5,'banker',.7],[5,'nok',.8],[6,'trampe',.6],
      [8,'klasse',.4],[10,'kasse',.6],[12,'energi',.7],[14,'vandt',.6],[15,'kant',.8],[16,'hoved',.4],[17,'varmen',.5],[18,'solen',.9],[20,'sidste',.4],[21,'kiste',.8],
      [23,'kendt',.4],[24,'tændt',.6],[25,'glemt',.7]]
H=[]
for h in HITS:
    if len(h)>3 and h[3]=='all': H+=[[w['t'],h[2]] for w in lines[h[0]] if norm(w['w'])==h[1]]
    else: H.append([wt(h[0],h[1],h[3] if len(h)>3 else 0),h[2]])
# blitz: [linje, ord, n, styrke, henfald]
FL=[[5,'nok',0,.4,.35],[15,'kant',0,.5,.4],[18,'solen',0,.35,.5],[21,'kiste',0,.4,.4]]
F=[]
for li,w,n,s,d in FL:
    if li=='all': continue
    F.append([wt(li,w,'all' if n=='all' else n),s,d])
D=[[OUTRO,0.12]]
ts=f'''// AUTO-GENERERET af timing-tools/gen.py – ordtider i videotid (sek). Lyd-offset {OFF}s.
export type Word = {{ w: string; t: number; key: boolean }};
export type Chunk = {{ li: number; style: string; words: Word[]; t0: number; t1: number }};
export const OFFSET = {OFF};
export const OUTRO = {OUTRO};
export const LINES: Word[][] = {json.dumps(lines,ensure_ascii=False)};
export const CHUNKS: Chunk[] = {json.dumps(chunks,ensure_ascii=False)};
export const BEATS: number[] = {json.dumps(B)};
export const HITS: [number, number][] = {json.dumps(H)};
export const FLASHES: [number, number, number][] = {json.dumps(F)};
export const DIPS: [number, number][] = {json.dumps(D)};
const norm = (s: string) => s.toLowerCase().replace(/[^a-zæøå0-9-]/g, "");
/** ordtid (videotid) for ord nr. n i linje li */
export const T = (li: number, word: string, n = 0) => {{
  const a = LINES[li].filter((w) => norm(w.w) === word);
  return a.length ? a[Math.min(n, a.length - 1)].t : LINES[li][0].t;
}};
/** start af linje / slut (sidste ord) */
export const L0 = (li: number) => LINES[li][0].t;
export const L1 = (li: number) => LINES[li][LINES[li].length - 1].t;
'''
open('../src/data/timing.ts','w').write(ts)
print('lines',len(lines),'chunks',len(chunks),'OFF',OFF)
