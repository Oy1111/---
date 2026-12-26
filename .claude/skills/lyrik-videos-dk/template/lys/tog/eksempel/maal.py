"""måler, om kameraet lander blødt: ROD=mappe python3 maal.py  ->  hvor mange px et punkt flytter sig pr. billede omkring fire landinger"""
import sys
sys.argv=['x']; import os; __file__ = os.path.abspath(sys.path[0] + '/film.py')
exec(open(__file__).read().split("if __name__ == '__main__':")[0])
def sk(t,Xw):       # skærmens x for et punkt i verden
    k,s,v=kamera(t%T); return k.p(Xw-(LT if t>=T else 0) if t>=T else Xw,300,0)[0], v, s
for navn,a,Xw in (('loop',T,LT+X0['venner']+860),('3.40',3.4,X0['sove']+700),('13.0',12.88,X0['doer']+1200),('38.6',38.6,X0['signal']+1060)):
    print(navn); P_=[sk(a+j/30,Xw) for j in range(-10,6)]; print('  x    ',[int(p[0]) for p in P_]); print('  skridt',[int(q[0]-p[0]) for p,q in zip(P_,P_[1:])]); print('  fart ',[int(p[1]) for p in P_])
