# alle ord i film.py mod sangteksten, i raekkefoelge, og hvor langt de ligger fra de maalte tider
import re,json
src=open('film.py').read(); src=src[src.index('def tx_A'):src.index('TX = dict')]
U=[(float(b),a) for a,b in re.findall(r"""\(["']([^"']*'?[^"']*)["'], (\d+\.\d+)\)""",src)]
U+=[(float(b),a) for a,b in re.findall(r"""stort\(T, ["](.+?)["], \d+, t, (\d+\.\d+)""",src)]+[(float(b),a) for a,b in re.findall(r"""stort\(T, '([^']+)', \d+, t, (\d+\.\d+)""",src)]+[(.926,'DEJLIG'),(4.369,'DEJLIG'),(14.756,'DEJLIG'),(18.199,'DEJLIG')]
for l in re.findall(r"fuck\(T, t, ([\d., ]+)",src):
    v=[float(x) for x in l.split(',') if x.strip()][:5]; U+=list(zip(v,('FUCKED','OP','LIGESOM','JEG','ER')))
for m in re.findall(r"\((\d+\.\d+), (\d+\.\d+)\), -?\d",src): U+=[(float(m[0]),'HUN'),(float(m[1]),'ER')]
U+=[(t,'RIGTIG') for t in (38.879,39.099,39.309,39.519)]
U=sorted(set(U)); O=[(a,w.upper()) for l in json.load(open('ord.json')) for w,a,b in l]; print(len(U),len(O))
import difflib
a=[w for _,w in U]; b=[w for _,w in O]
for op in difflib.SequenceMatcher(None,a,b,False).get_opcodes():
    if op[0]!='equal': print(op,U[op[1]:op[2]],O[op[3]:op[4]])
if a==b: print('ALLE ORD PASSER. Stoerste afvigelse:',max(abs(x[0]-y[0]) for x,y in zip(U,O)))
