// Presentation-only committed-shot plumbing. The two semantic anchors are
// renderer points (old .38 body-height and .19/.16 gun offset), not anatomically
// labelled or alpha-derived pixels. Exact allocation and effect truth come
// from the existing post-commit Rules receipt, never from guessed damage.
const KitchenShotContact=(()=>{
 'use strict';
 const point=(x,y)=>({x,y});
 const finite=p=>p&&Number.isFinite(p.x)&&Number.isFinite(p.y);
 function bodyGeometry(x,y,size,sx,sy){
  const hit=point(x,y-size*.38*sy);
  return {hit,x,y,size,sx,sy,halfWidth:Math.abs(sx)*size*.5};
 }
 function missGeometry(b,sign){
  return point(b.x+(sign<0?-1:1)*(b.halfWidth+Math.max(5,b.size*.13)),b.y-b.size*.08*b.sy);
 }
 function emitter(x,y,size,face,native,angle){
  const a=native*size*.19,b=-size*.16,c=Math.cos(angle),s=Math.sin(angle);
  return point(x+face*native*(a*c-b*s),y+a*s+b*c);
 }
 function create(){
  const bodies=new Map(),guns=new Map();
  function beginFrame(){bodies.clear();guns.clear();}
  function body(actor,x,y,size,sx,sy){if(actor&&[x,y,size,sx,sy].every(Number.isFinite)&&size>0)bodies.set(actor,bodyGeometry(x,y,size,sx,sy));}
  function gun(key,type,x,y,size,face,native,angle){if(typeof key==='string'&&key.startsWith('def')&&[x,y,size,face,native,angle].every(Number.isFinite))guns.set(key,{type,point:emitter(x,y,size,face,native,angle)});}
  function target(actor,miss,sign){const b=bodies.get(actor);return b?(miss?missGeometry(b,sign):b.hit):null;}
  function source(key,type){const g=guns.get(key);return g?.type===type?g.point:null;}
  function bind(flights,actor,event,detail){
   if(!detail||!actor||!event)return;
   for(const f of flights){
    if(f.shotEvent!==event||f.actor!==actor||f.room!==detail.room)continue;
    const allocated=Array.isArray(detail.actualFireSlots);
    f.actualSource=allocated?detail.actualFireSlots.includes(f.slot):null;
    if(f.actualSource===false)continue;
    f.receipt=detail;f.miss=!!detail.miss;f.frozen=!!detail.freezeApplied;
   }
  }
  // A projectile can have been scheduled by the rule after passive damage
  // already removed all living HP. Show no body-impact effect in that case.
  function effect(f){return !!f.receipt&&!(f.receipt.hpAfterPassive<=0&&!f.receipt.shotKilled&&!f.receipt.freezeApplied);}
  return {beginFrame,body,gun,target,source,bind,effect};
 }
 return Object.freeze({bodyGeometry,missGeometry,emitter,create});
})();
if(typeof module==='object'&&module.exports)module.exports=KitchenShotContact;
