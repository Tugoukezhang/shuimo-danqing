/* Preserve every rank/count plaque rectangle. Use available interior only,
 * without Canvas maxWidth compression when the measured ink fits. */
const KitchenRankInk=(()=>{
 'use strict';
 const caches=new WeakMap();
 const INK='#fff4d8';
 function choose(g,text,w){
  let cache=caches.get(g);if(!cache){cache=new Map();caches.set(g,cache);}
  const key=w+':'+text;
  if(cache.has(key))return cache.get(key);
  let chosen=null;
  for(const size of [12,11,10]){
   g.font='600 '+size+'px sans-serif';
   const m=g.measureText(text),h=m.actualBoundingBoxAscent+m.actualBoundingBoxDescent;
   if(![m.width,m.actualBoundingBoxLeft,m.actualBoundingBoxRight,m.actualBoundingBoxAscent,m.actualBoundingBoxDescent].every(Number.isFinite))break;
   if(m.width<=w-4&&m.actualBoundingBoxLeft<=w/2-2&&m.actualBoundingBoxRight<=w/2-2&&h<=12&&h>0){
    chosen={size,baseline:(14+m.actualBoundingBoxAscent-m.actualBoundingBoxDescent)/2};break;
   }
  }
  if(cache.size>=64)cache.clear();cache.set(key,chosen);return chosen;
 }
 function paint(g,x,y,w,t,fallback){
  const text=String(t);g.save();g.textAlign='center';g.textBaseline='alphabetic';
  const q=choose(g,text,w);
  if(q){
   g.fillStyle=INK;g.font='600 '+q.size+'px sans-serif';g.fillText(text,x+w/2,y+q.baseline);
  }
  g.restore();
  if(!q)fallback();
 }
 return Object.freeze({paint});
})();
