/* Sky, enamel and cherry wood. Coordinates within the foreground cat group
   follow its existing head and ear pivots, never the hit layers. */
const SupperHouse=(()=>{
 
 function herb(g,x,y,angle,k,berries=false){
  const {pen:L,group:G,shape:S,oval:O}=HearthIllustration.tools(g);
  G(x,y,angle,false,()=>{
   g.scale(k,k);
   L('#bf9c57',1.3,0,0,[2,-22,7,-36]);
   for(const [dx,dy,v,shade] of [[2,-6,-1.03,'#658963'],[2,-11,.96,'#92ab67'],[3,-16,-.83,'#8fa455'],[4,-22,.88,'#678f5a'],[6,-28,-.52,'#a6b563'],[7,-31,.52,'#73965b']])
    G(dx,dy,v,false,()=>{
     S(shade,[0,0,[-7,-6,-3,-12,0,-15],[5,-9,5,-5,0,0]]);
     L('rgba(250,220,127,.66)',.82,0,-1,[0,-8])
    });
   if(berries)for(const [a,b] of [[-3,-19],[-7,-24],[0,-26]]){O(a,b,3.4,3.1,'#d96539');O(a-1,b-1,1,1,'#ffd479')}
  });
 }
 function grove(g,base,T){
  const {group:G,shape:S,oval:O,pen:L}=HearthIllustration.tools(g);
  for(const mirror of [false,true])G(mirror?360:0,base,0,mirror,()=>{
   S('#386851',[30,62,[56,42,83,40,97,56],[114,46,128,63,132,72],[30,93]]);
   for(const [x,y,s] of [[47,44,1.12],[77,51,.84],[106,62,.52]])G(x,y,.012*Math.sin(T+x),false,()=>{
    g.scale(s,s);
    L('#58483a',2.8,0,34,[0,-11]);L('#58483a',1.1,0,16,[-7,9]);
    S('#31614c',[-12,10,[-20,-1,-10,-19,-6,-25],[-2,-44,8,-32,9,-18],[12,-9,22,4,10,12],[-1,17,-10,15,-12,10]]);
    S('#578556',[-11,0,[-8,-19,-3,-40,2,-29],[10,-16,4,-9,6,-4],[-3,-8,-2,6,-11,0]]);
    L('#9ba651',2,-8,-10,[-4,-22,0,-24]);
    O(8,5,5,3,'#406e4f',-.6)
   });
   L('#b58756',2.4,39,80,[101,70]);L('#f4c077',1.3,39,79,[100,69]);
   for(let j=0;j<5;j++)L('#e7b476',3,50+j*11,86-j*2,[50+j*11,70-j*2])
  })
 }
 function fur(g){
  const {shape:S,pen:L,group:G,oval:O}=HearthIllustration.tools(g);
  S('rgba(178,80,42,.19)',[-60,34,[-42,39,-26,47,4,45],[47,43,57,26,70,19],[64,42,29,51,0,51],[-27,52,-45,45,-60,34]]);
  S('rgba(255,240,162,.44)',[-61,-25,[-54,-43,-31,-50,-16,-50],[-34,-42,-44,-44,-61,-25]]);
  S('#f7af52',[-24,-48,[-16,-57,-10,-58,-4,-58],[-8,-54,-9,-52,-9,-51],[1,-57,8,-56,11,-54],[3,-49,4,-45,3,-39]]);
  L('#713c2d',2.4,-24,-49,[-16,-55,-10,-58,-4,-58],[-8,-53,-9,-52,-9,-52],[1,-57,8,-56,11,-54],[8,-52,7,-51,6,-50]);
  L('#ffd281',1.4,-17,-51,[-13,-54,-9,-54]);L('#d46839',1.9,-2,-49,[1,-52,4,-52]);
  for(const f of [false,true])G(0,0,0,f,()=>{
   L('rgba(255,223,156,.7)',1.4,49,-25,[56,-23,61,-15]);
   L('#ffd48a',1.3,49,-15,[56,-12,64,-12]);
   O(43,18,6,1.2,'#f6b082',-.18);
   for(const x of [21,25,29])O(x,23+(x%7)*.55,.8,.84,'#c48456')
  })
 }
 // The shoulder remains under the ruff. The elbow pivots towards the pastry,
 // then the wrist turns a few degrees independently of the toes.
 function paw(g,x,y,side,reaching){
  const {group:G,pen:L,shape:S,oval:O,wash:W}=HearthIllustration.tools(g);
  const sx=178+side*52,stretch=side>0?reaching:0;
  O(x+4,y+8,23.3-1.3*stretch,7.5,'rgba(73,38,26,.29)');
  S(W(-22,54,'#b25332','#e4873f','#ffb76b'),
   [sx-16,-6,[sx-15,-24,sx+12,-25,sx+16,-9],
   [sx+22,1,x+17,y+4,x+14,y+7],[x-16,y+5],[x-19,y-4,sx-15,1,sx-16,-6]],'#673731',2.5);
  S('#b8592d',[sx-15,-7,[sx-9,-7,sx-5,-5,sx-3,-2],[sx-11,-2,sx-14,-3]]);
  L('#ffbb6d',1.9,sx+10,-12,[sx+15,-9,x+15,y-6]);
  G(x,y,-.13*stretch,side<0,()=>{
   S('#ffefc8',[-20,0,[-20,-8,-12,-14,-3,-13],[13,-14,21,-8,21,3],[21,11,14,15,8,13],[3,16,-3,16,-7,13],[-15,15,-23,10,-20,0]],'#63342f',2.6);
   S('#f4c68d',[-18,6,[-10,11,9,12,19,5],[17,11,12,12,7,11],[2,15,-4,13,-7,11],[-13,12,-17,9,-18,6]]);
   L('#ad6743',1.5,-7,13,[-9,10,-9,6,-7,4]);L('#ad6743',1.5,8,13,[10,9,9,6,7,4]);
   L('#fff8dd',2.1,-13,-5,[-10,-9,-5,-9])
  })
 }
 function sign(g,H){
  const {group:G,shape:S,box:B,oval:O,wash:W,pen:L}=HearthIllustration.tools(g);
  // A slim sign hung from the arch. The entire touch row above it stays clear.
  g.save();g.lineCap='round';g.lineJoin='round';
  for(const flip of [false,true])G(flip?360:0,0,0,flip,()=>{
   herb(g,18,104,.16,1.06,true);herb(g,19,108,1.26,.74);
   L('#bf8550',1.7,55,108,[95,108]);
   O(50,108,2.3,2.3,'#e1b065')
  });
  g.textAlign='center';g.font='900 39px "STKaiti","Kaiti SC","Noto Serif CJK SC",serif';
  g.fillStyle='#0d2e2a';g.fillText('别让猫进厨房',181,98,273);
  g.fillStyle=W(56,39,'#fffee7','#ffeab9','#f2b463');g.fillText('别让猫进厨房',180,95,273);
  B(0,H-151,360,151,W(H-151,151,'#17443e','#153d38','#102f2f'));
  B(16,H-143,328,1,'rgba(225,176,111,.35)');
  for(const x of [94,180,266])B(x,H-108,1,30,'rgba(243,208,154,.18)');
  g.restore()
 }
 function top(g,H,ms,notice,quality,muted,persist){
  HearthIllustration.kitchen(g,H,ms);
  const {shape:S,pen:L,oval:O,group:G}=HearthIllustration.tools(g),{round:R,text:T}=HearthSurface;
  // A small breakfast emblem replaces redundant instructional copy.
  G(21,27,0,false,()=>{
   O(0,4,11,4,'#d19b53');S('#ffdd9b',[-10,3,[-9,-11,9,-11,10,3]]);
   L('#855130',1.55,-5,-3,[-3,1]);L('#855130',1.55,0,-4,[2,0]);
   L('#efd195',1,-12,11,[12,11])
  });
  T(g,'田园厨房',70,33,80,15,'#fce6b8',700);
  if(quality){
   R(g,149,9,115,36,18,'#2b554c');
   G(166,27,0,false,()=>{
    for(let j=0;j<3;j++)HearthSurface.round(g,-7+j*5,4-j*4,3.4,5+j*4,1,j===2&&quality==='low'?'#59796a':'#ffd78c')
   });
   T(g,(quality==='low'?'低分辨率':'清晰画质')+(persist===false?' · 临时':''),217,32,85,14,'#f8edd4',650)
  }
  R(g,275,9,76,36,18,'#2b554c');
  S('#ffdb94',[285,24,[289,24],[296,18],[296,36],[289,31],[285,31]]);
  if(muted){L('#ffdb94',2,300,24,[307,31]);L('#ffdb94',2,300,31,[307,24])}
  else{L('#ffdb94',1.8,300,23,[304,27,300,32]);L('#ffdb94',1.8,304,20,[311,27,304,35])}
  T(g,muted?'关':'开',328,33,32,15,'#ffedc8',650);
  T(g,notice||'守住今晚的晚餐',180,119,315,15,'#ffe8b3',650)
 }
 function choice(g,x,y,w,h,kind){
  const {round:R}=HearthSurface,{wash:W}=HearthIllustration.tools(g);
  const pool={
   heat:['#713f25','#ffdb85','#ffb552','#ed8c35','#43281e'],
   alert:['#622d26','#b25235','#a94230','#93352a','#fff5d3'],
   leaf:['#143a35','#387660','#246050','#1d5148','#fff9db'],
   quiet:['#0d2929','#345f57','#29554e','#204a46','#fff5dc'],
   back:['#bba278','#fffbe7','#fff2cf','#f7e4b8','#244238'],
   dim:['#b9ac91','#efe6cf','#e8e0cc','#e0d7c4','#645747']
  }[kind];
  const r=Math.min(kind==='heat'?19:11,h*.35);
  R(g,x+1,y+2,w-2,h-2,r,pool[0]);R(g,x+1,y,w-2,h-3,r,W(y,h,pool[1],pool[2],pool[3]));
  R(g,x+9,y+1,w-18,1.15,1,kind==='heat'?'#fff0ab':'rgba(255,255,221,.33)');
  return pool[4]
 }
 function wardrobe(g,y,hh,name,pose){
  const {round:R,text:T}=HearthSurface,{box:B,shape:S,pen:L,oval:O}=HearthIllustration.tools(g);
  const a=hh/2;
  g.save();g.translate(19,y);
  S('#163f39',[0,0,[143,0],[152,hh-11],[76,hh-1],[0,hh-10]]);
  L('#e7b775',1.2,6,2,[6,hh-15],[76,hh-6],[145,hh-15],[138,2]);
  O(13,8,2,2,'#edc080');O(131,8,2,2,'#edc080');
  T(g,'当前穿戴',74,a-31,121,14,'#ffdfa4',600);
  T(g,name,74,a-3,133,20,'#fff5db',750);
  B(31,a+8,86,1,'#8c915d');
  T(g,'动作 · '+pose,74,a+31,126,14,'#daefcf',600);g.restore()
 }
 function icon(g,index,x,y,k){
  if(![0,1,2,3,4,8,9].includes(index))return false;
  const {shape:S,pen:L,box:B,oval:O}=HearthIllustration.tools(g);
  g.save();g.translate(x+k/2,y+k/2);g.scale(k/20,k/20);g.lineCap='round';g.lineJoin='round';
  const c='#ffce78',d='#573931',a='#fff2c7';
  if(index===0){
   O(0,1,8,8,c);O(0,1,6.3,6.3,'#20544c');L(a,1.7,0,-3,[0,1],[3,3]);B(-2,-9,4,2,c)
  }else if(index===1){
   S('#ef7655',[0,8,[-15,-1,-7,-12,0,-5],[7,-12,15,-1,0,8]],d,1);
   L('#ffdab1',1.5,-6,-2,[-5,-5,-3,-4])
  }else if(index===2){
   S('#ce8049',[-7,8,[-7,-3],[-7,-10,7,-10,7,-3],[7,8]],d,1.1);
   L('#ffcb75',1.5,-6,7,[-6,-3],[-5,-9,5,-9,6,-3],[6,7]);
   B(-8,6,16,2,'#f0b461');B(-6,0,12,2,'#7b472d');O(3,3.5,1.35,1.35,a)
  }else if(index===3){
   S('#e8ac5d',[0,8,[-11,8,-7,-2,-3,-3],[-6,-8],[-1,-7],[4,-9],[6,-7],[3,-3],[10,2,8,8,0,8]],d,1.2);
   L('#7b482a',1.6,-4,-3,[4,-3]);O(-2,2,2.5,3.4,a,.5);L('#9a682e',1,1,5,[4,2])
  }else if(index===4){
   S(c,[0,-9,[7,-9],[3,-2],[8,-2],[-4,10],[-1,2],[-7,2]],d,1);L(a,1.3,2,-7,[-3,0])
  }else if(index===8){
   O(0,0,8.7,8.7,c);O(0,0,7.2,7.2,'#1f4a42');B(-3.6,-4,2.4,8,a);B(1.2,-4,2.4,8,a)
  }else{
   S(c,[-8,-6,[-3,-8],[3,-6],[8,-8],[8,6],[3,8],[-3,6],[-8,8]]);
   L(d,1,-3,-6,[-3,5]);L(d,1,3,-5,[3,6])
  }
  g.restore();return true
 }
 function status(g,x,y,w,h,iconId,value,ratio,warning,fitText){
  const r=HearthSurface.round,bar=ratio!==null,ty=bar?y+18:y+h/2+5;
  if(warning)r(g,x+1,y+1,w-2,h-2,6,'#7b3428');
  else if(bar)r(g,x+1,y+1,w-2,h-2,6,'#214b41');
  icon(g,iconId,x+1,y+(h-18)/2-(bar?2:0),18);
  fitText(x+20,ty,value,w-21,15,warning?'#fff1cf':iconId===3?'#ffda91':'#fff6dd',700);
  if(bar){
   r(g,x+19,y+h-7,w-23,3.5,1.8,'#102f2b');
   const v=(w-23)*Math.max(0,Math.min(1,ratio));
   if(v>0)r(g,x+19,y+h-7,v,3.5,1.7,warning?'#ffad75':iconId===2?'#e8b967':'#97d09a')
  }
 }
 return Object.freeze({grove,fur,paw,sign,top,choice,wardrobe,icon,status});
})();
