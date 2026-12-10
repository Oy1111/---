# python3 tools/sheet.py mappe ud.jpg [kolonner] [bredde]
import sys, glob
from PIL import Image, ImageDraw
fs=sorted(glob.glob(sys.argv[1]+'/*.png')); cols=int(sys.argv[3]) if len(sys.argv)>3 else 5; w=int(sys.argv[4]) if len(sys.argv)>4 else 270
ims=[Image.open(f).convert('RGB') for f in fs]; h=int(w*ims[0].height/ims[0].width)
rows=(len(ims)+cols-1)//cols; S=Image.new('RGB',(cols*w,rows*(h+24)),(20,20,20)); d=ImageDraw.Draw(S)
for i,(f,im) in enumerate(zip(fs,ims)):
    x,y=(i%cols)*w,(i//cols)*(h+24); S.paste(im.resize((w,h)),(x,y+24)); d.text((x+4,y+5),f.split('/')[-1][2:-4],fill=(255,220,120))
S.save(sys.argv[2],quality=88); print(S.size)
