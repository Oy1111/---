// spr.js – figurer (pixel-rig med omrids) og ting (tekst-kort) til Arkade.
const SPR=(()=>{const{R,P,line,disc,ell,poly,dith,spr,draw,outlined,txt}=PX;
const INK='#120d1c';
const KINDS={
 hero:{sk:['#d9a27e','#b07a5c','#f0c29c'],top:['#efe6d2','#c4b79a'],sh:'#1a1722',leg:['#6a7080','#4c5164'],shoe:'#ece9f4',head:'hero',hb:3},
 doc:{sk:['#eab894','#c48c68','#f8d4b4'],top:['#f6f8fc','#bfc7dc'],sh:'#7cb0e0',leg:['#3b4a6a','#2c3852'],shoe:'#2a2430',head:'doc',coat:1},
 surg:{sk:['#e2b08e','#bb8662','#f4cfae'],top:['#41b28d','#2d8a6c'],sh:'#41b28d',leg:['#41b28d','#2d8a6c'],shoe:'#e6e6ee',head:'surg'},
 psy:{sk:['#efc6a4','#c99c78','#fbe0c6'],top:['#9a6e48','#735032'],sh:'#e6dcc2',leg:['#4a4a5a','#363644'],shoe:'#3a2a1a',head:'psy'},
 rival:{sk:['#c78b66','#9e6646','#dfa682'],top:['#e02a3c','#a81c2c'],sh:'#e02a3c',leg:['#2c2c3c','#1e1e2a'],shoe:'#f4f4f4',head:'rival'},
 girl:{sk:['#f0c2a0','#cc9a78','#fcdcc0'],top:['#ff4fa3','#c4387c'],sh:'#ff4fa3',leg:['#2a2440','#1c182e'],shoe:'#ff4fa3',head:'girl',skirt:1},
 bf:{sk:['#e8b590','#c08a66','#f8d2b0'],top:['#3e8ed8','#2c68a6'],sh:'#3e8ed8',leg:['#3a3a4a','#2a2a36'],shoe:'#f0f0f0',head:'bf'},
 gang:{sk:['#b57e5c','#8e5c40','#cf9a76'],top:['#2a2838','#1c1a28'],sh:'#2a2838',leg:['#22202e','#18161f'],shoe:'#e8e8e8',head:'mask'},
};
// hoveder: 10 bredde, ansigt mod højre. s/S/h hud, b/B hår, g/G glas, e øje, w/W hvid, m mund, c/C hue/hætte, x grå/metal, o stel
const HEADS={
 hero:["...hhhh...",".hhhssss..","hhssssssS.","hssssssssS","sssssssssS","oGgooGggoS","sgggsgggsS","ssssSsssSS","bsssssssbb","bbbbbbbbbb","bbbmmmmbbb","bbbbbbbbbb",".bbbbbbbB.",".bbbbbbbb.","..bbbbbb..","...bbbB..."],
 doc:["..BBBBBB..",".BBBBBBBBB","BBBxxxBBBB","BsxwwxssBB","ssxwWxsssS","sssxxssssS","sssesssesS","sssssSsssS","ssssmmmssS",".sssssssS.","..ssssss.."],
 surg:["..cccccc..",".cccccccc.","cccccccccc","cCCCCCCCCC","sssssssssS","sssesssesS","wwwwwwwwwW","wwwwwwwwwW","WwwwwwwwwW",".wwwwwwwW.","..ssssss.."],
 psy:["..xxxxxx..",".xxxxxxxxx","xxxxxxxxxx","xxsssssxxx","xsssssssxS","soooosoooS","soesosoeoS","soooosoooS","ssssSssssS","ssxxxxxxsS",".sxmmmmxS.","..sxxxxs.."],
 rival:["..cccccc..",".cccccccc.","cccCCCCCcc","ccCbbbbbbc","cCssssssSc","cCsessesSc","cCssssssSc","cCsssmmsSc","ccCssssSCc",".ccCCCCCc.","..cc..cc.."],
 girl:["..bbbbbb..",".bbbbbbbbb","bbbbbbbbbb","bbbbsssssb","bbbsssssSb","bbbssesseb","bbbsssssSb","bbbsssmmSb","bbbbssssbb","bbbb.ss.bb","bbb.....b.","bb........"],
 bf:["..cccccc..",".cccccccc.","CCcccccccc","CbbbbbbbbS","bbsssssssS","bssesssesS","bssssssssS","bsssssSssS","sssssmmmsS",".sssssssS.","..ssssss.."],
 mask:["..cccccc..",".cccccccc.","cccccccccc","ccccccccCc","cccwwcwwcc","cccwecwecc","cccccccccc","ccccccccCc","cccccccccc",".cccccccc.","..cccccc.."],
};
function hpal(k,o){const s=k.sk;return{s:s[0],S:s[1],h:s[2],b:o.hair||'#1b1517',B:o.hair2||'#3a2c2c',g:'#5a2f4f',G:'#c88ab8',o:'#14101a',e:'#120d1c',w:o.mask||'#f2efe6',W:'#bdb8cc',m:'#9c4f44',
 c:k.head==='surg'?'#41b28d':k.head==='mask'?'#22202c':k.top[0],C:k.head==='surg'?'#2d8a6c':k.head==='mask'?'#16141e':k.top[1],x:k.head==='psy'?'#b8b4c4':'#c9cfdc'}}
const POSE={
 idle:p=>({lt:[-.1,-.1],rt:[.12,.12],la:[-.12,-.05],ra:[.12,.3],hy:0}),
 run:p=>{const f=Math.floor(p*4)&3;return[{lt:[-.55,-1.3],rt:[.85,.05],la:[.9,1.8],ra:[-.8,-.3],hy:-1},{lt:[-.1,-1.1],rt:[.25,-.3],la:[.3,1.2],ra:[-.2,.4],hy:0},{lt:[.85,.05],rt:[-.55,-1.3],la:[-.8,-.3],ra:[.9,1.8],hy:-1},{lt:[.25,-.3],rt:[-.1,-1.1],la:[-.2,.4],ra:[.3,1.2],hy:0}][f]},
 walk:p=>{const s=Math.sin(Math.floor(p*6)/6*Math.PI*2);return{lt:[-.35*s,-.35*s-.25*Math.max(0,s)],rt:[.35*s,.35*s-.25*Math.max(0,-s)],la:[.35*s,.6*s+.2],ra:[-.35*s,-.6*s+.2],hy:Math.abs(s)>.7?-1:0}},
 jump:p=>({lt:[.3,-.7],rt:[1,.15],la:[2.3,2.7],ra:[2.6,2.9],hy:-1}),
 fall:p=>({lt:[-.2,-.4],rt:[.3,.1],la:[2.2,2.9],ra:[2.4,3.1],hy:0}),
 punch:p=>({lt:[-.5,-.35],rt:[.55,.2],la:[.7,2.4],ra:[1.57,1.57],hy:1}),
 upper:p=>({lt:[-.5,-.3],rt:[.45,.1],la:[.6,2.2],ra:[2.75,3.05],hy:-1}),
 guard:p=>({lt:[-.45,-.3],rt:[.5,.25],la:[.8,2.5],ra:[1,2.7],hy:1}),
 sit:p=>({lt:[1.45,-.05],rt:[1.6,.05],la:[.5,1.4],ra:[.7,1.5],hy:7}),
 mic:p=>({lt:[-.12,-.12],rt:[.15,.15],la:[-.1,.1],ra:[.35,2.95],hy:0}),
 cheer:p=>({lt:[-.2,-.2],rt:[.2,.2],la:[2.5,2.9],ra:[2.7,3.0],hy:-1}),
 point:p=>({lt:[-.1,-.1],rt:[.15,.15],la:[-.1,0],ra:[1.45,1.55],hy:0}),
 hold:p=>({lt:[-.1,-.1],rt:[.12,.12],la:[-.1,.05],ra:[.55,1.6],hy:0}),
 hold2:p=>({lt:[-.1,-.1],rt:[.12,.12],la:[.5,1.55],ra:[.6,1.65],hy:0}),
 shrug:p=>({lt:[-.1,-.1],rt:[.12,.12],la:[-.9,-2.3],ra:[.9,2.3],hy:0}),
 crouch:p=>({lt:[1.1,-.9],rt:[1.3,-.6],la:[.7,1.6],ra:[.9,1.8],hy:5}),
 ko:p=>({lt:[.4,.9],rt:[.9,1.2],la:[2.2,2.6],ra:[1.8,2.2],hy:0}),
 lie:p=>({lt:[0,0],rt:[.05,.05],la:[.1,.2],ra:[-.1,.1],hy:0}),
 throw:p=>{const k=p%1;return k<.5?{lt:[-.3,-.2],rt:[.4,.2],la:[.3,.8],ra:[-1.8,-2.6],hy:0}:{lt:[-.4,-.3],rt:[.5,.25],la:[-.3,.2],ra:[1.8,1.6],hy:0}},
 stomp:p=>({lt:[-.1,-.1],rt:[1.4,.4],la:[-.6,-.3],ra:[.8,1.2],hy:-2}),
 dance:p=>{const f=Math.floor(p*4)&3;return[{lt:[-.3,-.1],rt:[.3,.6],la:[2.4,2.9],ra:[1.2,2.4],hy:0},{lt:[-.2,-.2],rt:[.2,.2],la:[1.6,2.6],ra:[2.6,3],hy:-1},{lt:[-.5,-.2],rt:[.2,.1],la:[1.2,2.4],ra:[2.4,2.9],hy:0},{lt:[-.2,-.2],rt:[.2,.2],la:[2.6,3],ra:[1.6,2.6],hy:-1}][f]},
};
const S=Math.sin,C=Math.cos;
function limb(g,x,y,a1,a2,l1,l2,w1,w2,col){const kx=x+S(a1)*l1,ky=y+C(a1)*l1,ex=kx+S(a2)*l2,ey=ky+C(a2)*l2;line(g,x,y,kx,ky,col,w1);line(g,kx,ky,ex,ey,col,w2);return[ex,ey]}
// figur: o={k:'hero',x,y(fødder),f:±1,pose:'run',ph,face,item(g,hx,hy),rot,flash}
function dude(g,o){const k=KINDS[o.k]||KINDS.hero,p=(typeof o.pose==='object'?o.pose:POSE[o.pose||'idle'](o.ph||0));const hy=-15+(p.hy||0)+(o.dy||0),sy=hy-12;
 outlined(g,o.x,o.y,c=>{
  const top=o.top||k.top,leg=o.leg||k.leg;
  // bag-arm, bag-ben
  let h=limb(c,-2,sy+2,p.la[0],p.la[1],5,5,3,3,top[1]);R(c,h[0]-1,h[1]-1,2,2,k.sk[1]);
  h=limb(c,-1,hy,p.lt[0],p.lt[1],7,7,4,3,leg[1]);R(c,h[0]-1,h[1]-1,4,2,k.shoe==='#ece9f4'?'#c9c5d6':k.shoe);
  // krop
  if(k.coat){R(c,-5,sy,10,hy-sy+6,top[0]);R(c,-5,sy,2,hy-sy+6,top[1]);R(c,0,sy+1,2,hy-sy-3,k.sh);R(c,-5,hy+5,10,1,top[1])}
  else{R(c,-5,sy,10,hy-sy+1,top[0]);R(c,-5,sy,2,hy-sy+1,top[1]);if(o.k==='hero'){R(c,0,sy+1,3,hy-sy,k.sh);R(c,-3,sy+4,2,1,top[1]);R(c,3,sy+4,2,1,top[1]);R(c,-5,hy-1,10,1,top[1])}
   else if(k.sh!==top[0])R(c,-1,sy+1,3,4,k.sh);if(k.skirt){R(c,-6,hy-1,12,4,top[0]);R(c,-6,hy+2,12,1,top[1])}}
  // forreste ben
  h=limb(c,1,hy,p.rt[0],p.rt[1],7,7,4,3,leg[0]);R(c,h[0]-1,h[1]-1,4,2,k.shoe);
  // hoved
  const hm=HEADS[o.head||k.head],hb=k.hb||1;draw(c,spr(hm,hpal(k,o),'h_'+o.k+(o.head||'')+(o.hair||'')),-4,sy+hb-hm.length);
  if(o.face)face(c,o,-4,sy+hb-hm.length,k);
  // forreste arm (+ ting i hånden)
  h=limb(c,2,sy+2,p.ra[0],p.ra[1],5,5,3,3,top[0]);R(c,h[0]-1,h[1]-1,3,3,k.sk[0]);if(o.k==='hero'&&p.ra[0]<1)R(c,h[0]-2,h[1]-3,3,1,'#9fb3b8');
  if(o.item)o.item(c,Math.round(h[0]),Math.round(h[1]));
  if(o.flash){c.globalCompositeOperation='source-atop';c.fillStyle=o.flash;c.fillRect(-40,-80,80,90);c.globalCompositeOperation='source-over'}
 },o.ol||INK,o.f||1,o.rot||0,80,120,o.pv||0)}
function face(c,o,x,y,k){const f=o.face;if(o.k==='hero'){if(f==='ko'){R(c,x,y+5,10,2,k.sk[0]);for(const ex of[1,6]){P(c,x+ex,y+5,INK);P(c,x+ex+2,y+5,INK);P(c,x+ex+1,y+6,INK)}}
  if(f==='crazy'){R(c,x+1,y+5,3,2,'#ff4fa3');R(c,x+6,y+5,3,2,'#3ee8ff')}if(f==='sleep'){R(c,x,y+5,10,2,k.sk[0]);R(c,x+1,y+6,3,1,INK);R(c,x+6,y+6,3,1,INK)}if(f==='shock'){R(c,x+4,y+9,2,3,INK)}if(f==='grin')R(c,x+3,y+10,5,1,'#f2efe6');return}
 const ey=k.head==='psy'?6:5;if(f==='ko'){for(const ex of[4,7]){P(c,x+ex-1,y+ey-1,INK);P(c,x+ex+1,y+ey-1,INK);P(c,x+ex,y+ey,INK);P(c,x+ex-1,y+ey+1,INK);P(c,x+ex+1,y+ey+1,INK)}}
 if(f==='shock'){R(c,x+5,y+ey+2,2,2,INK);R(c,x+4,y+ey-2,1,1,INK);R(c,x+7,y+ey-2,1,1,INK)}if(f==='sad'){R(c,x+5,y+ey+3,3,1,INK);P(c,x+4,y+ey+4,INK)}if(f==='angry'){R(c,x+3,y+ey-1,2,1,INK);R(c,x+7,y+ey-1,2,1,INK)}if(f==='love'){R(c,x+3,y+ey,2,1,'#ff4a5a');R(c,x+7,y+ey,2,1,'#ff4a5a')}if(f==='sleep'){R(c,x+3,y+ey,3,1,INK);R(c,x+7,y+ey,2,1,INK)}}
// ---------- ting som tekst-kort ----------
const PAL={y:'#ffd23f',Y:'#d88a1c',r:'#ff3b4a',R:'#a8182a',w:'#f2efe6',W:'#b9b4cc',k:'#120d1c',b:'#3e8ed8',B:'#24569a',g:'#56e07a',G:'#2c9c4c',p:'#ff4fa3',P:'#a8307a',c:'#3ee8ff',C:'#1c98b8',x:'#8c88a6',X:'#55516e',o:'#ff9a3c',n:'#8a5a34',N:'#5a3820',s:'#f0c29c',v:'#9a6af0',V:'#5e3ab0',l:'#cfe8ff',L:'#8ab0d8',a:'#ffe9a8'};
const MAPS={
 crown:["y....y....y","yy..yry..yy","yyy.yyy.yyy","yayyyyyyyay","yyyyyyyyyyy","YyrYybYyrYy","yyyyyyyyyyy","YYYYYYYYYYY"],
 eye:["...wwwww...",".wwwbbbwww.","wwwbbkbbwww",".wwwbbbwww.","...wwwww..."],
 heart:[".rr.rr.","rwrrrrr","rrrrrrr",".rrrrr.","..rrr..","...r..."],
 heartS:[".rr.rr.","rrrrrrr",".rrrrr.","..rrr..","...r..."],
 heartE:[".XX.XX.","X..X..X","X.....X",".X...X.","..X.X..","...X..."],
 clock:["kk.......kk","kkk.....kkk",".kkrrrrrkk.",".rrwwwwwrr.","rrwwwkwwwrr","rwwwwkwwwwr","rwwwwkkkwwr","rwwwwwwwwwr","rrwwwwwwwrr",".rrwwwwwrr.","..rrrrrrr..",".k.......k."],
 tube:["lwwwl","l...l","l...l","l...l","l...l","lgggl","lgGgl","lgggl","lggGl","lgggl",".ggg.","..g.."],
 glass:["l......l","l......l","laaaaaal","lowwooal","looowool","looooool","looooool","looooool",".oooooo.",".llllll."],
 pill:[".rrww.","rrrwww",".rrww."],
 mic:[".xwx.","xwxwx","wxwxw","xwxwx",".xxx.","..k..",".kkk.",".kkk.",".kkk.",".kkk.",".kkk.","..k.."],
 gift:[".....y.y....","....y.yy....","rrrrrryrrrrr","rrrrrryrrrrr","yyyyyyyyyyyy","RrrrrryrrrrR","RrrrrryrrrrR","RrrrrryrrrrR","RrrrrryrrrrR","RrrrrryrrrrR","RRRRRRYRRRRR"],
 giftLid:[".....y.y....","....y.yy....","rrrrrryrrrrr","RRRRRRYRRRRR"],
 hour:["nnnnnnnnn",".lllllll.",".lyyyyyl.","..lyyyl..","...lyl...","....y....","...lyl...","..l.y.l..",".l..y..l.",".lyyyyyl.","nnnnnnnnn"],
 hourE:["nnnnnnnnn",".lllllll.",".l.....l.","..l...l..","...l.l...","....l....","...lyl...","..lyyyl..",".lyyyyyl.",".lyyyyyl.","nnnnnnnnn"],
 toilet:["ww..........","ww..........","ww..........","ww..........","ww..........","wwwwwwwwwww.","WwwwwwwwwwwW",".WwwwwwwwwW.","..WwwwwwwW..","...wwwwww...","...wwwwww...","..wwwwwwww.."],
 lolli:["..rrw..",".rwwrr.","rwrrwwr","rwrrwrr","rrwwrwr",".rrwwr.","..rrr..","...w...","...w...","...w...","...w...","...w..."],
 sut:["..bbbbb..",".bbbbbbb.","bbbwwwbbb","bbwwwwwbb",".bbbbbbb.","...www...","..ww.ww..","..w...w..","..ww.ww..","...www..."],
 card:["xxxxxxxx..","xwwwwwwxx.","xwrrrrwxxx","xwrrrrwxxx","xwwwwwwxxx","xxxxxxxxxx","xXXXXXXXXx","xyxyxyxyxx","xyxyxyxyxx","xxxxxxxxxx"],
 potion:["..nn..","..ww..",".wggw.","wggggw","wgGggw","wggggw",".wwww."],
 coin:[".yyyy.","yyaYyy","yyaYyy","yyaYyy","yyYYyy",".yyyy."],
 skull:[".wwwww.","wwwwwww","wkkwkkw","wkkwkkw","wwwkwww",".wwwww.",".w.w.w."],
 note:["..kkkk","..kkkk","..k..k","..k..k","..k..k","kkk.kk","kkkkkk",".k..kk"],
 bolt:["...yy","..yy.",".yyyy","...yy","..yy.",".yy..","yy..."],
 swirl:[".pp.",".ppp","pp.p","p..p",".pp."],
 phone:["kkkkk","kcccck","kcwcck","kcccck","kcccck","kkkkk"],
};
const S_=(n,pal)=>spr(MAPS[n],pal?{...PAL,...pal}:PAL,n+(pal?JSON.stringify(pal):''));
function item(g,n,x,y,o={}){const c=S_(n,o.pal);if(o.out===false){draw(g,c,x-(o.c?c.width>>1:0),y-(o.c?c.height>>1:0),o.f||1,o.rot||0);return c}outlined(g,x,y,cc=>draw(cc,c,o.c?-(c.width>>1):0,o.c?-(c.height>>1):0),o.ol||INK,o.f||1,o.rot||0,80,80);return c}
return{KINDS,HEADS,POSE,dude,item,MAPS,PAL,INK}})();
