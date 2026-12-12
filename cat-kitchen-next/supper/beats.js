/* Only existing event data reaches this module. Times come from the renderer.
   No simulation mutation, particle persistence, timers, image copying or timers on pause. */
const SupperBeats=(()=>{
 'use strict';
 const sat=x=>Math.min(1,Math.max(0,x)),ease=t=>t*t*(3-2*t);
 // Same contact at 240ms and same extent at impact. The pose no longer enters
 // or leaves rest at full velocity. Unrelated skills keep their original timing.
 function attack(t){
  t=sat(t);
  if(t<.25)return .14*ease(t*4);
  if(t<.5)return .14+.86*ease(t*4-1);
  return 1-ease((t-.5)*2)
 }
 function flinch(t){
  t=sat(t);
  return t<.25?ease(4*t):1-ease((t-.25)/.75)
 }
 function heat(g,x,foot,size,age){
  if(!(size>=53&&age>=0))return;
  const {pen:L,oval:O}=HearthIllustration.tools(g);
  // Draw behind the cook and leave the face, hands and actual stove untouched.
  g.save();g.translate(x,foot);g.scale(size/100,size/100);g.lineCap='round';
  const u=age/1200;
  O(-12,-3,32,5,'rgba(94,52,29,.18)');
  for(let j=0;j<2;j++){
   const p=(u+j*.5)%1,swing=Math.sin(6.28318*p+j)*4,dx=-27-j*4+swing,dy=-53-p*27;
   g.save();g.globalAlpha*=.62*Math.sin(p*Math.PI);
   L('#fff9dc',3.3-1.6*p,dx,dy,[dx-9,dy-6,dx+8,dy-9,dx-1,dy-15]);
   g.restore()
  }
  g.restore()
 }
 function fx(g,id,x,y,size,u){
  if(![0,1,3,4,6,7].includes(id))return false;
  if(!(u>=0&&u<1&&size>0&&Number.isFinite(x+y)))return true;
  const {shape:S,pen:L,oval:O,group:G}=HearthIllustration.tools(g);
  const t=1-(1-u)**3,fade=1-ease(sat((u-.3)/.7));
  g.save();g.translate(x,y);g.scale(size/40,size/40);
  g.globalAlpha*=fade;g.lineJoin='round';g.lineCap='round';
  if(id===0){
   // A single basin opens into two outward lobes. All coordinates are
   // relative to the committed contact, including the last return arc.
   const r=3+12*t,lift=3+6*Math.sin(Math.PI*sat(u*1.4));
   for(const rev of [false,true])G(0,0,0,rev,()=>{
    S('#51b8c4',[0,3,[r*.46,2,r*.6,-2,r,-lift*.61],[r-1,-2,r+2,2,r+3,2],[r*.48,6,0,5]],'#175b74',1.15);
    L('#deffff',1.4,0,3,[r*.66,2,r*.62,1,r-.3,-lift*.52]);
    const a=r*.8,b=-(3+lift)+8*u*u;
    O(a,b,2-u,3.1-u,'#21677e',.63);O(a-.25,b-.6,1.25-u*.5,2-u*.65,'#d8fcff',.63)
   });
   if(u<.42)O(0,-2,2.3-u,4.6-u*5,'#e7ffff');
  }else if(id===1){
   const r=7+9*t;
   for(let j=0;j<6;j++){
    const a=j%2?r*.82:r;
    S('#8ed7fa',[0,-a,[-2.2,-a*.63],[0,-a*.28],[2.2,-a*.63]],'#2e5683',1.2);
    L('#f2ffff',1.25,0,-a*.49,[0,-a+.9]);g.rotate(Math.PI/3)
   }
  }else if(id===3){
   // Two timbers lock into place only on a real restoration receipt.
   const k=1-ease(sat(u*3));
   for(let d of [-1,1]){
    const y=d*(3.1+3*k);
    S('#e8b471',[-9,y-2.5,[9,y-2.5],[9,y+2.5],[-9,y+2.5]],'#77442e',1.25);
    O(5*d,y,1.2,1.2,'#604431')
   }
   L('#fff7bb',1.9,7,-10,[12,-14]);L('#fff7bb',1.5,11,-7,[16,-7]);
  }else if(id===4){
   g.translate(0,2-8*t);
   S('#9ad688',[-3,-8,[3,-8],[3,-3],[8,-3],[8,3],[3,3],[3,8],[-3,8],[-3,3],[-8,3],[-8,-3],[-3,-3]],'#235744',1.6);
   L('#fffcc6',1.7,0,-5,[0,5]);L('#fffcc6',1.7,-5,0,[5,0])
  }else if(id===6){
   // Short leading strike followed by separated splinters. No opaque centre.
   const r=6+10*t;
   if(u<.34){L('#a44123',3.8,-r*.48,3,[-1,-4],[2,0],[r*.6,-6]);L('#fff0b4',1.8,-r*.48,3,[-1,-4],[2,0],[r*.6,-6])}
   for(const a of [-1.18,-.41,.51,1.22])G(0,0,a,false,()=>{
    S('#ffd373',[0,-r,[-1.6,-r*.65],[0,-r*.48],[1.6,-r*.65]],'#8c3c2a',1);L('#fff7c9',1,0,-r*.84,[0,-r*.58])
   })
  }else{
   const yy=-7-8*t;
   for(const d of [-1,1]){
    L('#7c311c',3.4,6*d,yy+1,[10*d,yy-4]);L('#ffd986',1.7,6*d,yy+1,[10*d,yy-4])
   }
   L('#753529',4.8,0,yy-4,[0,yy+1]);L('#fff0b3',2.3,0,yy-4,[0,yy+1]);
   O(0,yy+5,2.3,2.3,'#873c26');O(0,yy+5,1.3,1.3,'#ffe8a2')
  }
  g.restore();return true
 }
 return Object.freeze({heat,attack,flinch,fx})
})();
