# Laver linje-skærmene til gravure-filteret (public/screen1.png, screen2.png) + papirstøj.
import numpy as np
from PIL import Image, ImageFilter
H,W=1920,1080
y,x=np.mgrid[0:H,0:W].astype(float)
def tri(p): f=p-np.floor(p); return 1-abs(2*f-1)
s1=tri((y+6*np.sin(x/85)+2.5*np.sin(x/31+y/57))/7.0)   # bølgede vandrette linjer (periode 7 px)
s2=tri((x*np.cos(1.0)+y*np.sin(1.0))/6.0)              # skrå krydsskravering til mørke toner
for n,s in (('screen1.png',s1),('screen2.png',s2)):
    Image.fromarray((s*255).astype(np.uint8)).convert('RGB').save(n)
n=np.random.default_rng(3).normal(0,1,(H,W))
Image.fromarray(np.clip(128+n*40,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)).save('paperNoise.png')
