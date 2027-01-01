"""findes der én klods, der er W, H og Y fra tre sider? proev alle maader at vende bogstaverne paa"""
import numpy as np,itertools
N=30
def g(rows):return np.kron(np.array([[c=='#' for c in r] for r in rows]),np.ones((N//len(rows),N//len(rows[0])),bool))
Ws={'w1':g(['#.#.#','#.#.#','#.#.#','#.#.#','#####']),'w2':g(['#.#.#','#.#.#','#.#.#','#####','#####'])}
Hs={'h1':g(['#...#','#...#','#####','#...#','#...#']),'h2':g(['##..##','##..##','######','######','##..##','##..##'])}
Ys={'y1':g(['#...#','#...#','#####','..#..','..#..']),'y2':g(['##..##','##..##','######','..##..','..##..','..##..']),'y3':g(['##..##','##..##','######','######','..##..','..##..'])}
def d8(a):
    for k in range(4):
        r=np.rot90(a,k);yield k,0,r;yield k,1,r[:,::-1]
R=[]
for (wn,w),(hn,h),(yn,y) in itertools.product(Ws.items(),Hs.items(),Ys.items()):
    for (a,b,A),(c,d,B),(e,f,C) in itertools.product(d8(w),d8(h),d8(y)):
        V=A[:,:,None]&B[:,None,:]&C[None,:,:]
        p=[V.any(2),V.any(1),V.any(0)];q=[(x&z).sum()/z.sum() for x,z in zip(p,(A,B,C))];R.append((min(q),q,wn,hn,yn,(a,b),(c,d),(e,f)))
R.sort(key=lambda r:-r[0]);[print(r) for r in R[:4]]
