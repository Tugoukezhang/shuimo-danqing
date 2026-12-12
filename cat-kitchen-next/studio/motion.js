/* All calls are downstream of the game's existing receipts and clocks.
   None of these drawers issue a shot, identify a target or maintain a timer. */
const HearthMotion=(()=>{
 const clamp=(a)=>Math.max(0,Math.min(1,a)),tau=Math.PI*2;
 function stride(t,period,offset){
  const p=(Math.max(0,t)/period+offset)%1;
  // Flat stance -> toe off -> short swing -> heel plant. Zero derivative at support.
  const a=clamp((p-.17)/.66);
  return a<=0||a>=1?0:Math.sin(Math.PI*a)**2
 }
 function bolt(g,x,y,dx,dy,ice,z){
  const {shape:S,pen:L,oval:O}=HearthIllustration.tools(g);
  g.save();g.translate(x,y);g.rotate(Math.atan2(dy,dx));g.scale(z,z);
  g.lineCap='round';g.lineJoin='round';
  if(ice){
   L('#5278a7',2,-12,0,[-6,0]);L('#cff6ff',1,-14,-1,[-5,-1]);
   S('#85c6f2',[-6,0,[-1,-4.2],[5,0],[-1,4.2]],'#394e85',1.1);
   S('#f5fdff',[-5,0,[-1,-3.6],[4,0],[-.7,-.6]]);L('#c0fcff',.8,-1,-3.5,[-1,3])
  }else{
   S('#238aa5',[-14,0,[-9,-1,-4,-3,.8,-3.2],[6,-3.3,6,3.5,.8,3.4],[-3,3.4,-9,.4,-14,0]],'#164e68',1);
   S('#8ddbda',[-10,.1,[-5,-1,-2,2.9,3.5,1],[-1,5,-5,.7,-10,.1]]);
   O(.5,-1.4,2.1,.96,'#ffffeb',-.13);L('#c7faff',1,-12,-.5,[-7,-1.4])
  }
  g.restore()
 }
 function touch(g,kind,x,y,size,u){
  if(![0,1,2,6].includes(kind))return false;
  if(!(u>=0&&u<1&&size>0))return true;
  const {shape:S,pen:L,oval:O}=HearthIllustration.tools(g),t=1-(1-u)**3;
  g.save();g.translate(x,y);g.scale(size/40,size/40);g.lineCap='round';g.lineJoin='round';
  g.globalAlpha*=clamp((1-u)*1.5)*.96;
  // Distinct silhouettes, small open interiors and no full-frame flashes.
  if(kind===0){
   const r=4+11*t;
   L('#226f80',2.6,-r,1,[-r*.67,6, r*.46,7, r,0]);
   L('#d7ffff',1.4,-r,0,[-r*.67,5, r*.46,6, r,-1]);
   for(const j of [-1,0,1]){
    const a=j?j*(4+9*t):2*t,b=-(j?5:8)*Math.sin(u*Math.PI)-2-t*3+u*u*9;
    O(a,b,1.8-u,3.3-u*1.8,'#237e94',j*.72);O(a-.4,b-.7,1.1-u*.6,2-u,'#c4ffff',j*.72)
   }
  }else if(kind===1){
   for(let k=0;k<6;k++){
    const r=6+10*t;
    S('#a3dcff',[-2,-r*.58,[0,-r],[2,-r*.58],[0,-r*.31]],'#415c92',1);
    L('#fffdf2',1,0,-r*.47,[0,-r*.92]);g.rotate(tau/6)
   }
  }else if(kind===2){
   const a=9+5*t;
   S('rgba(255,214,98,.15)',[-a,-a*.53,[0,-a],[a,-a*.53],[a*.9,a*.48,0,a],[-a*.9,a*.48,-a,-a*.53]],'#9e5b29',3);
   L('#fff0a1',1.7,-a,-a*.53,[0,-a],[a,-a*.53],[a*.9,a*.48,0,a],[-a*.9,a*.48,-a,-a*.53])
  }else{
   for(const angle of [-1.15,-.38,.48,1.19]){
    g.save();g.rotate(angle);
    const r=8+8*t;
    S('#ffd367',[0,-r,[-1.7,-r*.68],[0,-r*.53],[1.7,-r*.68]],'#913b28',1);g.restore()
   }
  }
  g.restore();return true
 }
 return {bolt,touch,stride}
})();
