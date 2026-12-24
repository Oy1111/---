#!/usr/bin/env python3
"""LOOK-TJEK (brugeren 2026-12-24: "jeg føler lige nu, du laver bare 3D hele tiden"). Køres, når de første 3 færdige prøvebilleder er lavet, og FØR resten bygges.

  python3 stile/look_tjek.py a.png b.png c.png            eller en færdig video: look_tjek.py film.mp4
  UD=ark.jpg python3 stile/look_tjek.py ...               hvor arket skal ligge (ellers look_tjek.jpg i mappen med prøvebilledet)

1. Måler ro, farve og detaljer mod de 15 referencer (målt 2026-12-24 på 24 billeder pr. video).
2. Lægger prøvebillederne på et ark oven over de seneste seks videoer. SE på arket, og svar på de tre spørgsmål nederst.
"""
import cv2,numpy as np,sys,os,json,signal
signal.signal(signal.SIGPIPE,signal.SIG_DFL)          # så "| head" ikke giver en fejl
D=os.path.dirname(os.path.realpath(__file__));ROD=os.path.abspath(os.path.join(D,'..','..','..','..'))
# referencerne: gennemsnit. graense = der, hvor vores egne videoer blev for urolige
REF=dict(flad=.42,farve=.093,kant=.075,kuloerer=1.5);GR=dict(flad=.25,farve=.17,kant=.12,kuloerer=3)
def maal(I):
    I=cv2.resize(I,(288,512),interpolation=cv2.INTER_AREA);h=cv2.cvtColor(I,cv2.COLOR_BGR2HSV);g=cv2.cvtColor(I,cv2.COLOR_BGR2GRAY).astype(np.float32)
    s=h[...,1]/255.*(h[...,2]/255.);q=s>.18;hist=np.bincount((h[...,0][q]//10).ravel(),minlength=18).astype(float);k=0
    if hist.sum()>.02*s.size: k=int((hist/hist.sum()>.06).sum())
    b=g.reshape(64,8,36,8).transpose(0,2,1,3).reshape(-1,64)
    return dict(flad=float((b.std(1)<2.2).mean()),farve=float(s.mean()),kant=float((cv2.Canny(g.astype(np.uint8),60,140)>0).mean()),kuloerer=k)
def billeder(F):
    o=[]
    for f in F:
        if f.lower().endswith(('.mp4','.mov','.webm','.mkv')):
            v=cv2.VideoCapture(f);n=int(v.get(7))
            for t in np.linspace(.03,.86,12):
                v.set(1,int(n*t));ok,I=v.read();ok and o.append((f'{os.path.basename(f)[:18]} {t*100:.0f} %',I))
        else:
            I=cv2.imread(f);assert I is not None,'kan ikke læse '+f;o.append((os.path.basename(f),I))
    return o
def tekst(I,s,y=20,f=(255,255,255)):                       # omrids = samme tynde tekst forskudt (en tyk streg er bredere end en tynd i opencv 5)
    s=s.translate(str.maketrans({'æ':'ae','ø':'oe','å':'aa','Æ':'Ae','Ø':'Oe','Å':'Aa','ñ':'n','–':'-'}))
    for dx in (-1,0,1,2):
        for dy in (-1,0,1,2): cv2.putText(I,s,(6+dx,y+dy),cv2.FONT_HERSHEY_SIMPLEX,.45,(0,0,0),1,cv2.LINE_AA)
    cv2.putText(I,s,(6,y),cv2.FONT_HERSHEY_SIMPLEX,.45,f,1,cv2.LINE_AA)
def main(F):
    B=billeder(F);M=[maal(I) for _,I in B];m={k:float(np.mean([q[k] for q in M])) for k in REF}
    navn=dict(flad='rolige, ensfarvede flader',farve='farve (mætning x lys)',kant='kanter og detaljer',kuloerer='kulører på én gang');galt=[]
    for k in REF:
        slemt=m[k]<GR[k] if k=='flad' else m[k]>GR[k];slemt and galt.append(k);print(f"{navn[k]:28s} {m[k]:.3f}   referencerne {REF[k]:.3f}   {'<-- '+('for lidt ro' if k=='flad' else 'for meget') if slemt else 'ok'}")
    if 'flad' in galt or 'kant' in galt: print('Gør: færre ting (1-3 ad gangen), en ensfarvet bund, større motiv, væk med småting og struktur.')
    if galt==['farve'] and m['kuloerer']<=1.6 and m['flad']>=.40: print('Det er ÉN ren farve på en rolig flade (som Én farve, Kæmpeprikker og Blækfilm i template/look/). Den er god i starten og på nøgleordene, men en hel video skal have sort, hvid eller creme bund det meste af tiden.')
    elif 'farve' in galt or 'kuloerer' in galt: print('Gør: sort, hvid eller creme og ÉN accentfarve. Tag resten af farven ud.')
    # arket: prøvebillederne øverst, de seneste seks videoer nedenunder (hver sin række på 8 billeder fra previewet)
    h=json.load(open(D+'/historik.json'));K={q['navn']:q for q in json.load(open(D+'/kartotek.json'))};b,hh=216,384;top=[]
    for (n,I) in B[:6]: q=cv2.resize(I,(b,hh),interpolation=cv2.INTER_AREA);tekst(q,n[:26],20,(0,255,255));top.append(q)
    W=max(6*b,len(top)*b);ark=[np.hstack(top+[np.full((hh,W-len(top)*b,3),30,np.uint8)]) if len(top)*b<W else np.hstack(top)]
    for q in h[::-1][:6]:
        p=K.get(q['stil'],{}).get('preview');I=cv2.imread(os.path.join(ROD,p)) if p and os.path.exists(os.path.join(ROD,p)) else np.full((90,W,3),50,np.uint8)
        r=cv2.resize(I,(W,int(I.shape[0]*W/I.shape[1])),interpolation=cv2.INTER_AREA)
        if r.shape[0]>190: y=(r.shape[0]-190)//3;r=r[y:y+190].copy()
        tekst(r,f"{q['stil']} ({q.get('ud','?')})");ark.append(r)
    ud=os.environ.get('UD') or os.path.join(os.path.dirname(os.path.abspath(F[0])),'look_tjek.jpg');cv2.imwrite(ud,np.vstack(ark),[cv2.IMWRITE_JPEG_QUALITY,88]);print('\nark:',ud)
    print('''SE på arket, og svar ærligt, som en fremmed ville:
 1. Ligner det noget fra et 3D-program (rundt lys, bløde skygger, blanke ting, et rum)? Så er det 3D, også selv om det er lavet i 2D. Lav udseendet om, medmindre brugeren selv bad om 3D.
 2. Ligner det en af rækkerne nedenunder (samme farver, samme bund, samme måde at se ned på ting)? Så lav materialet eller vinklen om.
 3. Kan man på ét sekund uden lyd se, hvad idéen er? Ellers er der for meget i billedet.
De sidste fire så ud som: '''+', '.join(f"{q['stil']} ({q.get('ud','?')})" for q in h[-4:]))
    return len(galt)
if __name__=='__main__':
    if len(sys.argv)<2: print(__doc__);sys.exit(2)
    main(sys.argv[1:])
