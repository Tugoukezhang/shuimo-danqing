/* Art is rendered at the display scale. All limbs use local pivots, never a warped bitmap. */
const Cast=(()=>{
'use strict';
const {sin,cos,PI}=Math,tau=2*PI,ink='#482c26',snow='#fff1d2',nose='#b05150';
const tilt=[.2,-.8,.5,-.28,-.4,.14,.9,-.31,-.03,.73,.22,.29,.95,-.4,.21,.9,-.47,.32,0];
const tails=[1,0,1,2,0,1,2,1,3,1,0,2,3,2,2,1,3,0,1];
const bulk=[1,.95,1.12,.92,.97,1.1,1.03,1,.91,.94,1.16,1.12,1,.91,1.1,.99,.94,1.15,1];
function pawReach(z,p,tip){return 14.8*(1-p)+tip/z*p}
function cat(g,id,x,y,z=1,face=1,t=0,opt={}){
 const {shape:S,oval:O,pen:L,group:G}=HearthIllustration.tools(g),coat=Pantry.coats[id],a=opt.strike||0,ice=!!opt.ice;
 const shimmer=sin(t*.0037+id),dip=opt.wind||0,sting=opt.hit||0,moving=opt.walk!=null;
 const stride=opt.walk||0,phase=(stride/22)%1,sway=moving?sin(phase*2*tau)*1.4:shimmer*.65;
 const b=bulk[id],til=tilt[id],shade=['#a9562e','#644a40','#6f402d','#c97756','#bf896c','#654039','#693525'][id%7];
 g.save();g.translate(x,y);g.scale(face*z,z);g.lineJoin='round';g.lineCap='round';
 O(-1,0,23*b,4.5,'rgba(52,30,31,.27)');
 const leg=(front,far)=>{
  const p=(phase+(front?.22:0)+(far?.5:0))%1,u=p<.53?0:(p-.53)/.47;
  // Stance travels back through exactly the distance covered on the floor.
  let dx=moving?(p<.53?5.83-22*p:-5.83+11.66*(.5-.5*cos(PI*u))):0;
  let px=(front?11:-11)+(far?-3:0)+dx,py=-3-(far?2:0)-(moving?6*sin(PI*u):0);
  if(front&&!far&&opt.attack){
   px=pawReach(z,a,opt.tip||33*z)-3.8;py=-3-11*a-6*dip
  }
  const ax=front?9:-10,ay=-14+dip+sting;
  L(ink,8,ax,ay,[ax+(front?5:-5),ay+2,px,py]);L(far?shade:coat,5.3,ax,ay,[ax+(front?5:-5),ay+2,px,py]);
  O(px,py,3.8,2.7,ink);O(px,py-.1,3.3,2.1,far?coat:snow);
  if(front&&a>.62)L(nose,.7,px+1,py+.1,[px+1,py+1.5])
 };
 leg(false,true);leg(true,true);
 const tip=sin(t*.005+id)*4,trail=tails[id];
 let line=trail===0?[[-27,-14,-27,-23,-21,-23],[-14,-23,-16,-16,-21,-17]]:
  trail===1?[[-26,-9,-31,-18,-29,-25],[-28,-30+tip,-34,-34+tip,-36,-29+tip]]:
  trail===2?[[-27,-4,-35,-5,-37,-12+tip]]:[[-28,-12,-23,-30,-32,-36+tip],[-38,-40+tip,-39,-32+tip,-34,-33+tip]];
 for(let [w,c] of [[9.4,ink],[6.6,coat]])L(c,w,-13,-12,...line);
 if(trail===1||trail===3)L(shade,2.4,-31,-19,[-27,-20]);
 if(trail===2)O(-36,-12+tip,4,4,snow);
 const sy=-14+sway+dip*2+sting*1.4;
 O(-3,sy,16*b+1,10*b+1,ink);O(-3,sy,16*b,10*b,coat);
 O(3,sy+3,10,6.2,snow);
 if(id%3===1){O(-10,sy-2,6,5,shade);O(-4,sy-6,5,3,shade)}
 else for(let i=0;i<(id%4)+1;i++)L(shade,1.6,-13+i*4,sy-6,[-10+i*4,sy-3]);
 leg(false,false);leg(true,false);
 G(9+1.8*a-2*sting,sy-11-2*a+dip*3,-.09+.09*a-.18*sting,false,()=>{
  for(let d of [-1,1])G(d*9,-8,d*(til*.35+.08*sin(t*.005+id+2*d)+sting*.5),d<0,()=>{
   const e=id%4===1?-6:-10-(id%4)*.8;
   S(coat,[-6,1,[3,e],[6,e+5],[6,5]],ink,1.25);
   S('#e68e7d',[-2,0,[2,e+4],[4,1]])
  });
  O(0,0,15.7,12.5,ink);O(0,0,14.65,11.45,coat);
  if(id%3===1)O(-6,-4,6.4,6,shade);
  if(id%3!==1)for(let j of [-1,0,1])S(shade,[j*5-1.8,-10+Math.abs(j),[j*4,-5+Math.abs(j)],[j*5+1.8,-10+Math.abs(j)]]);
  S(snow,[-13,3,[-4,5,-1,-2,3,0],[9,4,11,4,14,3],[12,13,-9,14,-13,3]]);
  if(id%4===3||id===11)for(let d of [-1,1])S(coat,[12*d,-2,[17*d,3],[13*d,3],[15*d,6],[10*d,5]]);
  const close=sting>.38||ice||(t+id*213)%4110<116;
  for(const d of [-1,1]){
   const ex=2.8+6*d;
   if(close)L(ink,1.55,ex-2,-1,[ex,1,ex+2,-1]);
   else{O(ex,-1.3,2.95,3.82,ink);O(ex+.4,-1.1,1.85,2.75,id%2?'#9dd3ba':'#ecc66c');O(ex+1,-1.1,1.1,2.82,'#231d2a');O(ex-.38,-2.65,.86,.86,'white')}
   O(ex,3,2.1,1,'#ec9775');
   for(let k=0;k<2;k++)L(ink,.63,9*d+2,4+k,[16*d+1,2+4*k])
  }
  O(3,2.6,1.68,1.2,nose);L(ink,.9,-.5,5,[1,6.3,3,4],[5,6.3,6.5,5]);
  if(opt.boss){S('#efba4f',[-9,-10,[-10,-17],[-4,-14],[0,-20],[5,-14],[10,-17],[9,-10]],ink,1.1);O(0,-14,1.65,2.1,'#a54931')}
 });
 if(ice){O(0,-19,24,21,'rgba(104,187,251,.31)');for(let j=0;j<3;j++)G(-6+j*7,-3,0,false,()=>S('#b3e6ff',[-4,1,[0,-10],[4,1]],'#2675a0',.8))}
 g.restore()
}
function chef(g,id,x,y,z,t,dir=-1,walk=null,hurt=0){
 const {shape:S,oval:O,pen:L,group:G,box:B}=HearthIllustration.tools(g),tone=Pantry.hues[id],skin='#ffcf9e',hair='#563626';
 const stir=walk===null,q=stir?t*.006:walk*.27,lean=stir?sin(q)*.65:Math.abs(sin(q))*1.8;
 g.save();g.translate(x,y);g.scale(dir*z,z);g.lineCap='round';g.lineJoin='round';O(0,.5,21,4.6,'rgba(46,28,18,.29)');
 if(stir)SupperBeats.heat(g,36,2,71,t);
 for(const d of [-1,1]){
  const sw=stir?0:d*sin(q),px=d*5.5+6*sw,py=-3+(stir?0:Math.min(0,d*cos(q)*5.5));
  L('#473932',6,d*5,-16,[px,py]);O(px+1,py,5,2.7,ink);O(px+1,py-.55,4.1,1.7,'#a65937')
 }
 G(-1-hurt*3,-22-lean,.05*sin(q*.5)-.14*hurt,false,()=>{
  S(snow,[-9,-10,[-13,-4,-12,6,-8,11],[9,11],[12,-8],[4,-13]],ink,1.4);
  const hem=[12,9,10,12,14,10,9,11,15,14,13,10,15][id];
  const flare=[14,13,10,12,15,16,11,10,13,15,17,14,16][id];
  S(tone,[-5,-12,[-2,-6],[4,-6],[7,-12],[9,2],[flare,hem-3],[0,hem+1],[-flare,hem-3],[-8,1]],ink,1);
  if(id===1||id===5||id===10){
   S(id===5?'#7e3756':tone,[-5,-11,[-15,-10,-20,0,-17,6],[-8,2],[9,-5],[10,-11]],ink,1.05);
   L('#ffc782',1,-16,4,[-5,-1]);O(-12,-5,2.5,2.2,'#f7c260')
  }
  if(id===3||id===7||id===9){
   S('#ffe4b5',[-10,2,[5,4],[5,10],[-9,9]],ink,.76);L(tone,1.3,-7,5,[2,6])
  }
  if(id===4||id===8||id===12)for(let j=-2;j<=2;j++)L('#ffcd83',.9,j*3,4,[j*4,hem-3]);
  if(id%3===1)S('#f4d292',[-12,-10,[-4,-16],[11,-10],[6,-3],[-2,-6],[-10,-1]]);
  L('#ffde9d',1.65,-9,0,[2,2,9,0]);L('#f8e9cb',1,-10,8,[0,11,11,8]);
  if(id%3===2)for(let j=-1;j<=1;j++)O(j*5,6,1.5,1.5,snow);
  O(0,-23,13.8,14,ink);O(1.7,-21,11.6,11.75,skin);
  O(-11,-21,6.5,8.3,hair);O(-12,-28,6.3,5.8,ink);
  S(hair,[-12,-20,[-11,-32,-4,-37,5,-34],[11,-32,14,-25],[6,-28],[9,-23],[2,-28],[-6,-21],[-5,-26],[-10,-18]]);
  if(id%4===2||id===12||id===7){
   O(-3,-35,14,6.7,snow);O(-8,-38,7,6,snow);O(1,-39,8,6.3,snow);
   B(-12,-35,21,4,tone)
  }else{
   S(id%4===0?snow:tone,[-15,-26,[-16,-41,-3,-43,10,-33],[12,-29],[-5,-32,-15,-26]],ink,1.1);
   G(-14,-28,.12*cos(q-1),false,()=>S(snow,[0,0,[-8,-5],[-6,2],[-9,8],[1,4]],ink,.8))
  }
  if([1,4,9,11].includes(id))G(-9,-31,-.4,false,()=>{
   S(tone,[-4,0,[-9,-7],[0,-5],[6,-8],[5,1]],ink,.9);O(0,-3,2.4,2.1,'#ffd973')
  });
  for(const ex of [-2,8]){
   if(hurt>.3||t%3530<115)L(ink,1.2,ex-1.8,-20,[ex,-19,ex+1.6,-20]);
   else{O(ex,-20,1.8,2.6,ink);O(ex-.4,-21,.72,.72,'#fffbde')}
   O(ex,-16,2,1,'#ea9a76')
  }
  L(ink,.97,2,-15,[4,-13,6,-15]);
  const xx=stir?12+4.6*sin(q):4+swivel(q),yy=stir?-2+2*cos(q):3;
  L(ink,8.7,-7,-7,[-10,5,-4,4,xx,yy]);L(snow,6.4,-7,-7,[-10,5,-4,4,xx,yy]);
  if(stir){L(ink,3,xx-1,yy-4,[17+sin(q)*5,7]);L('#c1844c',1.5,xx-1,yy-4,[17+sin(q)*5,7])}
  O(xx,yy,3.4,3.1,ink);O(xx,yy,2.8,2.55,skin)
 });
 if(stir){
  B(5,-15,27,14,ink);B(7,-14,23,12,'#9b5232');B(11,-11,15,9,'#432c2c');
  for(let d of [-1,0,1])O(18+d*3,-6,2.9,3.6+sin(q*2+d),'#ffbe52');
  S('#2f796a',[4,-18,[4,-11,33,-11,33,-18],[32,-22],[4,-22]],ink,1.15);
  O(18.4,-22,14.5,3.5,ink);O(18.4,-22,13.4,2.7,'#ffdc8f');O(17,-22,9.5,2,'#e6943e');
  for(let j=-1;j<=1;j++)O(18+j*6+cos(q),-21.85,1.4,.88,'#417951');
  L('#a66b34',2.3,11+4.6*sin(q),-25+2*cos(q),[17+5*sin(q),-21])
 }
 g.restore()
}
function swivel(q){return 9*sin(q+.5)}
return {cat,chef,pawReach}
})();
