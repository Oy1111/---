"""syr alt toejet een gang og gemmer det"""
import sys;from toej import *
D=K+'/toej';os.makedirs(D,exist_ok=True)
X=dict(barn=dict(haeng='klemmer',seed=8,w=.205,l=.50,ae=.15,ab=.078,hals=.070,vind=.6),tung=dict(haeng='bojle',tung=True,seed=5,ae=.53,ab=.088,vinkel=62,w=.31,l=.72,slap=.07,vind=.6,skra=.075),
 h0=dict(haeng='klemmer',seed=11,vind=.7),h1=dict(haeng='klemmer',seed=12,vind=.7),h2=dict(haeng='klemmer',seed=13,vind=.7),h3=dict(haeng='klemmer',seed=14,vind=.7),h4=dict(haeng='klemmer',seed=15,vind=.7),h5=dict(haeng='klemmer',seed=16,vind=.7),ny=dict(haeng='bojle',seed=21,vind=.5,w=.28,l=.70,ae=.24,ab=.10,slap=.055))
for n in sys.argv[1].split(','):
    reset();o,p=troeje(n,None,**X[n]);gem(o,f'{D}/{n}.blend');json.dump({k:list(v) for k,v in p.items()},open(f'{D}/{n}.json','w'))
