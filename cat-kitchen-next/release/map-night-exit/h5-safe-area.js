/* H5 safe-area host only; all existing drawing/target logic stays in the game.
 * Keep zero-inset geometry, native host, and drawing quality unchanged. */
const KitchenH5SafeArea=(()=>{
 'use strict';
 const css=`body{--safe-t:env(safe-area-inset-top,0px);--safe-r:env(safe-area-inset-right,0px);--safe-b:env(safe-area-inset-bottom,0px);--safe-l:env(safe-area-inset-left,0px);--safe-w:calc(100vw - var(--safe-l) - var(--safe-r));--safe-h:calc(100dvh - var(--safe-t) - var(--safe-b));padding:var(--safe-t) var(--safe-r) var(--safe-b) var(--safe-l);overflow:hidden}canvas{width:min(var(--safe-w),calc(var(--safe-h)*.5625));height:var(--safe-h)}`;
 function install(doc){
  const meta=doc.querySelector('meta[name=viewport]');
  if(meta&&!/(?:^|,)\s*viewport-fit\s*=/.test(meta.content))meta.content+=',viewport-fit=cover';
  const style=doc.createElement('style');style.textContent=css;doc.head.appendChild(style);
 }
 function box(board){const r=board.getBoundingClientRect();return [r.left,r.top,r.width,r.height];}
 const changed=(a,b)=>a.some((v,i)=>Math.abs(v-b[i])>.01);
 return Object.freeze({install,box,changed});
})();
if(typeof module==='object'&&module.exports)module.exports=KitchenH5SafeArea;
