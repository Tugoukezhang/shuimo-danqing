// Night-only high-frequency controls. Physical CSS geometry, not DPR/game
// state; bounded reflow retains the real map projection and Stage6 retreat reserve.
const KitchenNightControls=(()=>{
 'use strict';
 function createMetrics(canvas){
  let width=-1,height=-1,hit=68,cssScale=null;
  function read(){
   if(width===canvas.width&&height===canvas.height)return {hit,cssScale};
   width=canvas.width;height=canvas.height;hit=68;cssScale=null;
   try{
    const r=canvas.getBoundingClientRect?.(),k=r&&Math.min(r.width/360,r.height/640);
    if(Number.isFinite(k)&&k>0){
     cssScale=k;hit=Math.min(68,Math.max(50,Math.ceil(44/k)+1));
    }
   }catch{}
   return {hit,cssScale};
  }
  return Object.freeze({read});
 }
 function layout(height,hit){
  hit=Math.min(68,Math.max(50,Math.ceil(hit)||68));
  const top=Math.max(54,hit+2),footer=height-Math.max(62,hit+2);
  const pw=hit,fw=Math.max(65,hit),px=355-pw,fx=px-4-fw,hy=(top-hit)/2;
  const fy=footer+(height-footer-hit)/2;
  const statusW=fx-10,group=(statusW-8)/3;
  return Object.freeze({top,footer,hit,focus:{x:fx,y:hy,w:fw,h:hit},pause:{x:px,y:hy,w:pw,h:hit},
   actions:[8,124,240].map(x=>({x,y:fy,w:111,h:hit})),statusW,group,dy:(top-54)/2});
 }
 return Object.freeze({createMetrics,layout});
})();
if(typeof module==='object'&&module.exports)module.exports=KitchenNightControls;
