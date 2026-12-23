"""frisk.py – sletter færdige billeder i cf/, hvis kilden (rigtig eller beregnet) er nyere. Kør derefter SPRING=1 python comp.py video cf 0 1320, så laves kun de ændrede om"""
import os
def src(f):
    d='block' if f<868 else 'stage' if f<1154 else 'final'
    for p in(f'fr/{d}/{f:05d}.jpg',f'fr/{d}/w{f:05d}.jpg'):
        if os.path.exists(p): return p
n=0
for f in range(1320):
    c=f'cf/{f:05d}.jpg'; s=src(f)
    if s and os.path.exists(c) and os.path.getmtime(s)>os.path.getmtime(c): os.remove(c); n+=1
print('laves om:',n,'mangler nu:',sum(not os.path.exists(f'cf/{f:05d}.jpg') for f in range(1320)))
