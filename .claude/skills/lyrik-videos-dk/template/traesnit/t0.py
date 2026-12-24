import time;from ts import *
g=G();t0=time.time();g.clear();full=path([(0,0),(W,0),(W,H),(0,H)])
g.fill(full,sh=grad(0,0,0,H,[(0,'nat'),(.35,'plum'),(.62,'rose'),(.8,'sand'),(1,'ochre')]))
g.shape([(540+260*math.cos(a),620+260*math.sin(a)) for a in np.linspace(0,2*math.pi,24,endpoint=False)],'pers',7)
for i,(n,a,b) in enumerate((('seigaiha','cream','ind'),('asanoha','cream','beng'),('ichimatsu','sumi','sand'),('uroko','cream','plum'),('yagasuri','cream','ind'),('kanoko','cream','pers'),('shippo','cream','moss'),('shima','cream','umber'),('kikko','ochre','sumi'))):
    x=60+(i%3)*330;y=1000+(i//3)*230;g.rect(x,y,300,200,sh=pat(n,a,b,70,x,y),lw=6,seed=i*10)
for i in range(30): x=h1(i,1)*W;y=h1(i,2)*700;g.ln([(x,y),(x-40,y+300)],4,.5,.5,i)
q,w=tpath('DRØMME','potta',210);g.save();g.tr(540,900);g.fill(outl(q,26),'cream');g.ink(q);g.restore()
g.save();g.tr(540,250);q,w=tpath('jagter store','reggae',110);g.fill(outl(q,16),'sumi');g.fill(q,'cream');g.restore()
t1=time.time();o=press(g,0);t2=time.time();o=press(g,.2);t3=time.time();print('tegn',t1-t0,'tryk1',t2-t1,'tryk2',t3-t2);cv2.imwrite('t0.png',o[...,::-1])
