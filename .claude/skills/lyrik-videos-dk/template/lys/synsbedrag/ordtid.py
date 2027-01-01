import plan
from syn import *
import syn
for q in plan.S_:plan.f(q[1],q[2])
R=[]
for l in syn.TXT:
    for o,t in l.ord:R.append((round(l.til-t,2),o,t))
R.sort();print('korteste ord:',R[:14]);print('linjer',len(syn.TXT),'ord',len(R))
y=[(round(l.y),l.ord[0][0],round(l.st)) for l in syn.TXT if l.y>700];print('lavt:',y)
# to linjer samme sted paa samme tid?
for i,a in enumerate(syn.TXT):
    for b in syn.TXT[i+1:]:
        if a.fra<b.til-.12 and b.fra+.12<a.til and a.y-.87*a.st<b.y and b.y-.87*b.st<a.y:print('OVERLAP',a.ord[0],a.fra,a.til,b.ord[0],b.fra,b.til)

# passer hvert ord med sangteksten, i raekkefoelge?
import re,difflib
T=open(ROD+'/st/tekst.txt').read().replace('′',"'");T=T[T.index('Penge før'):T.index('verse\n')].replace('chorus','').replace('-','');A=re.findall(r"[\wÆØÅæøåé'0-9]+",T.upper())
G=sorted([(t,o) for l in syn.TXT for o,t in l.ord]);B=[z for _,o in G for z in re.sub(r"[^\wÆØÅÉ' ]",'',o).split()]
for op in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
    if op[0]!='equal':print(op[0],'sang:',A[op[1]:op[2]],'video:',B[op[3]:op[4]])
