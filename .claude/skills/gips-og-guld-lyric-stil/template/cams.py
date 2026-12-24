"""cams.py SCENE a b UD.npz – kameraets matrix + projektion for hver frame (bruges af warp.py)"""
import sys
from film import *
scn,a,b,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
if scn=='block': ctx=scene_block(0,36.3)
elif scn=='stage':
    from stage import scene_stage; ctx=scene_stage(36.1,48.15)
else:
    from finale import scene_final; ctx=scene_final(47.95,55.05)
sc=ctx.sc; sc.render.resolution_x=720; sc.render.resolution_y=1280; sc.render.resolution_percentage=100; o=sc.camera; F=[];MM=[];PP=[]
for f in range(a,b):
    sc.frame_set(f+1); dg=bpy.context.evaluated_depsgraph_get(); e=o.evaluated_get(dg); F.append(f); MM.append(np.array(e.matrix_world)); PP.append(np.array(e.calc_matrix_camera(dg,x=720,y=1280)))
np.savez(out,f=np.array(F),M=np.array(MM),P=np.array(PP)); print('CAMS',scn,len(F),flush=True)
