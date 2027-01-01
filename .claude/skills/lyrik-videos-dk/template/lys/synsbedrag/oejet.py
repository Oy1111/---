"""hvad ser oejet i BEDRAG? for hver plet: hvilken retning passer bevaegelsen i? Og hvad kan man se paa et stillbillede?"""
import os,sys,numpy as np,cv2
sys.path.insert(0,os.environ['ROD']+'/b')
import plan
from syn import *
F=[cv2.cvtColor((np.clip(plan.film(S0+n/30,n/30),0,1)*255).astype('u1'),cv2.COLOR_RGB2GRAY).astype('f4') for n in range(int(sys.argv[1]),int(sys.argv[1])+8)]
op=ned=0
for a,b in zip(F,F[1:]):op=op+cv2.GaussianBlur(np.abs(a[5:]-b[:-5]),(0,0),14);ned=ned+cv2.GaussianBlur(np.abs(a[:-5]-b[5:]),(0,0),14)
m=op-ned;m=(m-m.min())/(m.max()-m.min())*255;G=cv2.GaussianBlur(F[0],(0,0),14);G=(G-G.min())/(G.max()-G.min())*255
cv2.imwrite(ROD+'/st/oejet%s.jpg'%sys.argv[1],cv2.resize(np.hstack([F[0][:1915],G[:1915],m]),None,fx=.33,fy=.33,interpolation=cv2.INTER_AREA))
