// world.js – København om natten som sidescroller: himmel, måne, stjerner, fjern skyline (tårne), Nyhavn-huse, gade og metro under gaden.
const WORLD=(()=>{const{R,P,line,disc,ell,ring,poly,dith,txt,rnd}=PX;
const GY=252;let SKY,FAR,MID,UND;const STARS=[];
const FARW=1100,MIDW=2200,FP=.2,MP=.5;
function build(){
 SKY=FIN.mk(180,320);const s=SKY.getContext('2d');
 const B=[['#090a22',0],['#0e1036',36],['#15164a',80],['#20185a',120],['#311d64',152],['#4a226a',180],['#6a2a70',206],['#8c3474',228],['#a8407a',246]];
 for(let i=0;i<B.length;i++){const[c,y]=B[i],y2=i+1<B.length?B[i+1][1]:320;R(s,0,y,180,y2-y,c);if(i+1<B.length){dith(s,0,y2-8,180,4,B[i+1][0],.25);dith(s,0,y2-4,180,4,B[i+1][0],.6)}}
 for(let i=0;i<70;i++)STARS.push([Math.floor(rnd(i*3.3)*180),Math.floor(rnd(i*7.1)*190),rnd(i*1.7)]);
 // ---- fjern skyline (parallakse 0,2) ----
 FAR=FIN.mk(FARW,150);const f=FAR.getContext('2d');const fy=150,sil='#1c1642',edge='#2c2462',win=['#f4c95d','#ffb36b','#ffe9a8'];
 const block=(x,w,h)=>{R(f,x,fy-h,w,h,sil);R(f,x,fy-h,w,1,edge);for(let yy=fy-h+3;yy<fy-2;yy+=3)for(let xx=x+2;xx<x+w-1;xx+=3)if(rnd(xx*1.3+yy*7.7)>.84)P(f,xx,yy,win[Math.floor(rnd(xx+yy)*3)])};
 let x=0;while(x<FARW){const w=10+Math.floor(rnd(x)*16),h=14+Math.floor(rnd(x*2.1)*30);block(x,w,h);x+=w+Math.floor(rnd(x*5)*3)}
 const spiral=(x)=>{R(f,x-4,fy-62,9,62,sil);R(f,x-4,fy-62,9,1,edge);R(f,x-5,fy-62,11,2,edge);poly(f,[[x-4,fy-62],[x+5,fy-62],[x+1,fy-100],[x,fy-100]],sil);for(let k=0;k<9;k++){const yy=fy-64-k*4,ww=Math.round(4-k*.42);P(f,x+((k&1)?ww:-ww),yy,'#c9a040');P(f,x+((k&1)?ww-1:-ww+1),yy-1,'#c9a040')}R(f,x,fy-104,1,4,'#e8c860');P(f,x,fy-105,'#ffe08a')};
 const radhus=(x)=>{R(f,x-3,fy-92,7,92,sil);R(f,x-3,fy-92,1,92,edge);poly(f,[[x-3,fy-92],[x+4,fy-92],[x+1,fy-112],[x,fy-112]],sil);disc(f,x,fy-80,2,'#f4e2a0');P(f,x,fy-80,'#5a3a1a');R(f,x-12,fy-40,25,40,sil);R(f,x-12,fy-40,25,1,edge)};
 const dome=(x)=>{R(f,x-16,fy-34,33,34,sil);ell(f,x,fy-40,12,10,'#22384a');R(f,x-12,fy-40,25,6,'#22384a');R(f,x-1,fy-54,3,6,'#22384a');P(f,x,fy-56,'#c9a040');for(let k=-9;k<=9;k+=3)R(f,x+k,fy-46,1,6,'#2e4c60')};
 const dragon=(x)=>{R(f,x-22,fy-26,45,26,sil);R(f,x-22,fy-26,45,1,edge);R(f,x-2,fy-40,5,14,sil);for(let k=0;k<14;k++)P(f,x+((k%4<2)?0:1),fy-41-k,'#2e7a6a');P(f,x,fy-56,'#c9a040')};
 const crane=(x,ph)=>{R(f,x,fy-80,2,80,'#2a2050');R(f,x-30,fy-80,48,2,'#2a2050');for(let k=-30;k<18;k+=4)P(f,x+k,fy-79,'#3a2e6a');line(f,x+1,fy-90,x-30,fy-80,'#2a2050');line(f,x+1,fy-90,x+17,fy-80,'#2a2050');R(f,x-26,fy-78,1,20,'#3a2e6a');R(f,x-28,fy-58,5,3,'#2a2050')};
 const mill=(x)=>{R(f,x,fy-52,1,52,'#3a3070');line(f,x,fy-52,x+10,fy-58,'#3a3070');line(f,x,fy-52,x-9,fy-59,'#3a3070');line(f,x,fy-52,x,fy-42,'#3a3070')};
 for(const[k,X]of[[0,60],[1,175],[2,250],[3,330],[4,420],[5,470],[0,560],[2,640],[1,705],[3,790],[4,860],[5,930],[0,1000],[2,1060]])[spiral,radhus,dome,dragon,crane,mill][k](X);
 // ---- Nyhavn-huse (parallakse 0,5) ----
 MID=FIN.mk(MIDW,120);const m=MID.getContext('2d');const my=120,cols=['#6e2e3a','#8a6a2e','#2e4e6e','#3e6a4e','#6a4e7e','#7a4a2e','#2e5e66','#8a3a4a'];
 x=0;let i=0;while(x<MIDW){const w=18+Math.floor(rnd(i*2.7)*9),h=54+Math.floor(rnd(i*4.1)*26),c=cols[i%cols.length],sh=shade(c,.7),top=my-h;
  R(m,x,top,w,h,c);R(m,x,top,1,h,sh);const gt=Math.floor(rnd(i*9.1)*3);
  if(gt===0){for(let k=0;k<4;k++)R(m,x+1+k*2,top-3-k*3,w-2-k*4,3+k*3,c);R(m,x+Math.floor(w/2)-1,top-15,2,3,c)}
  else if(gt===1)poly(m,[[x,top],[x+w,top],[x+w/2+.5,top-12],[x+w/2-.5,top-12]],c);
  else{R(m,x,top-2,w,2,'#2a2040');R(m,x+2,top-5,3,3,'#3a2a3a')}
  for(let yy=top+5;yy<my-12;yy+=9)for(let xx=x+3;xx<x+w-4;xx+=6){const r=rnd(xx*.7+yy*3.1+i);const wc=r>.55?'#ffd36e':r>.47?'#7ad8ff':r>.4?'#ff9e5e':'#1a1530';R(m,xx,yy,3,5,'#2a2040');R(m,xx,yy,3,4,wc);if(wc!=='#1a1530')P(m,xx,yy,'#fff4c0')}
  R(m,x+Math.floor(w/2)-2,my-9,4,9,'#22182e');x+=w;i++}
 // ---- under gaden: metro ----
 UND=FIN.mk(360,68);const u=UND.getContext('2d');R(u,0,0,360,68,'#120e22');R(u,0,10,360,46,'#26233a');for(let k=0;k<360;k+=4)R(u,k,10,2,1,'#34304e');
 for(let k=6;k<360;k+=24){R(u,k,13,6,1,'#f4f0d0');dith(u,k-3,14,12,6,'#3a3658',.5)}R(u,0,44,360,12,'#46405e');R(u,0,44,360,1,'#ffd23f');for(let k=0;k<360;k+=6)R(u,k,45,3,1,'#2a263c');
 for(let k=20;k<360;k+=180){R(u,k,21,106,12,'#2456b8');R(u,k,21,106,1,'#4a7ae0');txt(u,'CPH PLATFORM',k+5,23,'#f2efe6',8,'left',null)}
}
function shade(h,k){const n=parseInt(h.slice(1),16);const r=(n>>16)&255,g=(n>>8)&255,b=n&255;return'#'+[r,g,b].map(v=>Math.round(v*k).toString(16).padStart(2,'0')).join('')}
// tegn baggrund: cx = kamera-x i verden (venstre kant), beat = slag-indeks (stjerner blinker på slag)
function bg(g,cx,o={}){g.drawImage(SKY,0,0);const bi=o.beat||0;
 for(const[x,y,r]of STARS){const tw=((Math.floor(r*8)+bi)%8);if(tw===0)continue;const c=r>.8?'#ffffff':r>.5?'#c9c4ff':'#7a76c0';P(g,x,y,c);if(r>.93&&tw>5){P(g,x-1,y,'#7a76c0');P(g,x+1,y,'#7a76c0');P(g,x,y-1,'#7a76c0');P(g,x,y+1,'#7a76c0')}}
 // måne
 const mx=150,my=112;dith(g,mx-13,my-13,27,27,'#3a2e7a',.35);disc(g,mx,my,8,'#f4ecd0');disc(g,mx+3,my-2,6,'#f4ecd0');R(g,mx-3,my-3,2,2,'#d8cca8');R(g,mx+2,my+3,3,2,'#d8cca8');R(g,mx-5,my+2,1,1,'#d8cca8');
 const tt=o.t||0;for(let k=0;k<5;k++){const w=26+k*7,y=104+(k*23)%54,x=((k*97-cx*.06+tt*(2+k*.6))%260+260)%260-50;dith(g,x,y,w,6,'#4a3a8a',.55);dith(g,x+5,y-3,w-12,3,'#4a3a8a',.4);dith(g,x+3,y+6,w-8,2,'#2a2060',.5)}
 const fx=-Math.round(cx*FP)%FARW;g.drawImage(FAR,fx,GY-150);if(fx+FARW<180)g.drawImage(FAR,fx+FARW,GY-150);
 const mx2=-Math.round(cx*MP)%MIDW;g.drawImage(MID,mx2,GY-120);if(mx2+MIDW<180)g.drawImage(MID,mx2+MIDW,GY-120);
}
// gade + fortov + metro (parallakse 1); tog: tx = togets forkant i skærm-x (null = intet tog)
function street(g,cx,o={}){const ox=-Math.round(cx);R(g,0,GY,180,8,'#3a3456');for(let k=(ox%10+10)%10-10;k<180;k+=10)R(g,k,GY,1,8,'#4a4470');R(g,0,GY,180,1,'#5e5688');
 R(g,0,GY+8,180,2,'#6a6290');R(g,0,GY+10,180,14,'#1d1832');for(let k=(ox%24+24)%24-24;k<180;k+=24)R(g,k,GY+16,10,1,'#4a4470');
 const ux=((ox%360)+360)%360-360;g.drawImage(UND,ux,GY+24);g.drawImage(UND,ux+360,GY+24);
 if(o.tx!=null){const tx=Math.round(o.tx);for(let c=0;c<3;c++){const x0=tx-c*62;R(g,x0-60,GY+31,60,13,'#c8c8d8');R(g,x0-60,GY+31,60,1,'#ececf6');R(g,x0-60,GY+42,60,2,'#8a8aa0');for(let w=x0-56;w<x0-4;w+=8)R(g,w,GY+34,5,4,'#3ee8ff');R(g,x0-60,GY+39,60,1,'#e02a3c')}R(g,tx-2,GY+33,2,3,'#ffe9a8')}
 // lygtepæle hver 100 px
 for(let wx=Math.floor(cx/100)*100+40;wx<cx+200;wx+=100){const x=Math.round(wx-cx);R(g,x,GY-50,2,50,'#2a2440');R(g,x-1,GY-2,4,2,'#2a2440');R(g,x-3,GY-52,8,2,'#2a2440');R(g,x-2,GY-50,6,1,'#ffe9a8');dith(g,x-9,GY-49,20,48,'#ffe9a8',.06);dith(g,x-6,GY-1,14,2,'#ffe9a8',.4)}}
// rum i snit (indendørs set ude fra): væg, vindue med nat, gulv. x = skærm-x for venstre kant
function room(g,x,w,o={}){x=Math.round(x);const y=o.y||GY-78,h=GY-y,wall=o.wall||'#5a4a7a',wd=shade(wall,.78);
 R(g,x-3,y-5,w+6,5,o.roof||'#2a2040');R(g,x-3,y,3,h,'#2a2040');R(g,x+w,y,3,h,'#2a2040');R(g,x,y,w,h,wall);for(let k=x+4;k<x+w;k+=8)R(g,k,y,1,h-6,wd);
 R(g,x,GY-6,w,6,o.floor||'#6a4a3a');R(g,x,GY-6,w,1,shade(o.floor||'#6a4a3a',1.25));R(g,x,GY-8,w,2,wd);
 if(o.win!==false){const wx=x+(o.wx??Math.round(w/2)-11),wy=y+10;R(g,wx-1,wy-1,24,20,'#2a2040');R(g,wx,wy,22,18,'#101238');dith(g,wx,wy+9,22,9,'#2a1e5e',.5);P(g,wx+16,wy+4,'#f4ecd0');P(g,wx+5,wy+6,'#c9c4ff');R(g,wx+10,wy,1,18,'#2a2040');R(g,wx,wy+8,22,1,'#2a2040')}
 if(o.sign){const sw=PX.tw(g,o.sign)+8,sx=x+Math.round(w/2-sw/2);R(g,sx,y-17,sw,11,o.sc||'#e02a3c');R(g,sx,y-17,sw,1,'#ff8a96');txt(g,o.sign,sx+4,y-15,'#f2efe6',8,'left',null)}}
return{build,bg,street,room,GY,shade}})();
