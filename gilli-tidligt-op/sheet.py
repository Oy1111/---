import sys,glob
from PIL import Image
d=sys.argv[1]; fs=sorted(glob.glob(d+'/s_*.png')); ims=[Image.open(f) for f in fs]
w,h=ims[0].size; n=len(ims); cols=min(n,int(sys.argv[2]) if len(sys.argv)>2 else 4); rows=(n+cols-1)//cols
s=Image.new('RGB',(w*cols,h*rows))
for i,im in enumerate(ims): s.paste(im,((i%cols)*w,(i//cols)*h))
s.save(d+'/sheet.png')
