import torch,torchaudio,json,soundfile as sf,re,sys
from transformers import Wav2Vec2ForCTC
torch.set_num_threads(2)
m=Wav2Vec2ForCTC.from_pretrained('mdl/w2v').eval()
V=json.load(open('mdl/w2v/vocab.json'));
blank=m.config.pad_token_id;bar=V.get('|')
import os
a,sr=sf.read(os.environ.get('WAV','v16k.wav'),dtype='float32')
OFF=0
SEGS=[(211.2,229.2,"min ven siden nitten hundrede og otteogfirs men hvor er du nu ville ønske jeg ku se dig igen men du så langt væk fra mig"),
(228.6,247.0,"hele byen brænder hele byen står i flammer og når askeregnen rammer mig så brænder mine rammer mens jeg leder efter sandheden prøver ikk at falde ned gik fra deltid til halvtid fra fuldtid til altid det vanvid ja det vanvid men jeg står her stadig overfladisk mig"),
(245.0,270.0,"nej de kan ikk se den stol jeg sad i hvis det en dag regner med guld så det det som jeg tar bad i men de regner med min vrede skriver rim med had i selv de fjender du kender drømmer om guld og grøn skove og hvis du gerne vil med dem så burd du begynd at sove festen den tar over jeg får lov at bar tag hjem hvis dit eneste mål her i livet er at blive kendt så sir jeg glem"),
(267.5,284.0,"så sir jeg glem hva du hedder glem glem hvor du kommer fra glem dine venner glem glem dem der står over dig glem din familie alle dem som du har kær glem glem alle dem der står dig nær")]
if len(sys.argv)>1: SEGS=eval(open(sys.argv[1]).read())
for s0,s1,txt in SEGS:
    x=torch.tensor(a[int((s0-OFF)*sr):int((s1-OFF)*sr)]);x=(x-x.mean())/(x.std()+1e-5)
    with torch.no_grad(): lp=torch.log_softmax(m(x[None]).logits[0],-1)
    fr=(s1-s0)/lp.shape[0]
    words=txt.split();ids=[];wi=[]
    for k,w in enumerate(words):
        for c in w: ids.append(V[c]);wi.append(k)
        if k<len(words)-1: ids.append(bar);wi.append(-1)
    al,sc=torchaudio.functional.forced_align(lp[None],torch.tensor([ids]),blank=blank)
    sp=torchaudio.functional.merge_tokens(al[0],sc[0].exp(),blank=blank)
    out={}
    for t,k in zip(sp,wi):
        if k<0: continue
        o=out.setdefault(k,[t.start*fr+s0,0,[]]);o[1]=t.end*fr+s0;o[2].append(float(t.score))
    print('---',s0,s1)
    print('  '.join(f"{words[k]} {v[0]:.2f}-{v[1]:.2f}({sum(v[2])/len(v[2]):.1f})" for k,v in out.items()))
    g=lp.argmax(-1);inv={v:k for k,v in V.items()};s='';p=None
    for i in g.tolist():
        if i!=p and i!=blank: s+=inv[i] if i!=bar else ' '
        p=i
    
