import sys,glob
from PIL import Image
d=sys.argv[1];o=sys.argv[2];cols=int(sys.argv[3]) if len(sys.argv)>3 else 6
fs=sorted(glob.glob(d+'/s_*.png'));ims=[Image.open(f) for f in fs];w,h=ims[0].size
s=0.4;W=int(w*s);H=int(h*s);sh=Image.new('RGB',(W*cols,H*((len(ims)+cols-1)//cols)))
for i,im in enumerate(ims): sh.paste(im.resize((W,H)),((i%cols)*W,(i//cols)*H))
sh.save(o,quality=85);print(len(fs))
