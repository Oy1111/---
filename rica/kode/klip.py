import sys; from film import *; hent()
# klip.py liste            : alle scener med overgang og varighed
# klip.py ud.jpg fra til   : fire billeder hen over hvert klip fra..til (scenenumre fra 1), et klip pr. raekke
if sys.argv[1]=='liste':
    f=None
    for i,(s,g,ind,d,kw) in enumerate(SCENER,1): n=getattr(ind,'__name__','-'); print('%2d %6.2f %-6s %-9s %.2f %s%s'%(i,s,g.__name__,n,d,{a:b for a,b in kw.items() if not callable(b)},'   <-- SAMME' if n==f else '')); f=n
else:
    a,b=int(sys.argv[2]),int(sys.argv[3]); L=[]
    for i in range(a,b+1):
        s,g,ind,d,kw=SCENER[i-1]; m=kw.get('m',.5); L+=[(s-d*m+d*u)%TOT for u in (.12,.38,.62,.88)]
    R=tider(L); gem(sys.argv[1],R,4,300)
