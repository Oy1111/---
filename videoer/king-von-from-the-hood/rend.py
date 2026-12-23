"""rend.py SCENE a b trin start ud  – renderer frames a..b (nummer) med trin; hele scenen bygges, så intet popper mellem bidder"""
import sys,time
from film import *
scn,a,b,st,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]; spp=int(sys.argv[6]) if len(sys.argv)>6 else 5
q=time.time()
if scn=='block': ctx=scene_block(0,36.3)
elif scn=='stage':
    from stage import scene_stage; ctx=scene_stage(36.1,48.15)
elif scn=='final':
    from finale import scene_final; ctx=scene_final(47.95,55.05)
import resource; print('BUILD',round(time.time()-q,1),'MB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024,flush=True)
render(ctx,range(a,b,st),out,spp=spp); print('FÆRDIG',a,b,flush=True)
