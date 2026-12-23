"""rendl.py k n [spp] – renderer frames fra plan.json (andel k af n), scene for scene. Springer færdige over."""
import sys,json
from film import *
k,n=int(sys.argv[1]),int(sys.argv[2]); spp=int(sys.argv[3]) if len(sys.argv)>3 else 5; X=json.load(open(os.environ.get('PLAN','plan.json'))); only=sys.argv[4].split(',') if len(sys.argv)>4 else ['stage','final','block']
def scene_of(f): return 'block' if f<868 else 'stage' if f<1154 else 'final'
for s in only:
    F=[f for f in X if scene_of(f)==s and not os.path.exists(f'fr/{s}/{f:05d}.jpg')][k::n]
    if not F: continue
    import importlib; bpy.ops.wm.read_factory_settings(use_empty=True)
    if s=='block': ctx=scene_block(0,36.3)
    elif s=='stage':
        from stage import scene_stage; ctx=scene_stage(36.1,48.15)
    else:
        from finale import scene_final; ctx=scene_final(47.95,55.05)
    print('SCENE',s,len(F),flush=True); render(ctx,F,f'fr/{s}',spp=spp)
print('FÆRDIG',flush=True)
