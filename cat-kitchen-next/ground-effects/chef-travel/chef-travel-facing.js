/* Independent migration-chef presentation heading; never changes Trail rules,
 * paths, state, speed, feet, or the scout's separate heading storage. */
const KitchenChefTravelFacingV1=(()=>{
 'use strict';
 const eps=1e-7,valid=q=>q&&Number.isFinite(q.t)&&Number.isFinite(q.x)&&Number.isFinite(q.y);
 function current(trace,f,prior){
  let face=prior===-1||prior===1?prior:undefined;
  if(!Array.isArray(trace)||trace.length<2||!Number.isFinite(f)||!trace.every(valid))return {face,moving:false};
  const t=Math.max(0,Math.min(1,f));if(t<=trace[0].t)return {face,moving:false};
  // Follow exactly the real Trail.position's first inclusive trace interval.
  // Only read visible/current or previously traversed horizontal portions;
  // never take the net whole-trace delta or the untravelled next/goal edge.
  for(let i=1;i<trace.length;i++){
   const a=trace[i-1],b=trace[i];if(b.t<a.t)return {face,moving:false};
   const dx=b.x-a.x,dy=b.y-a.y,moving=b.t>a.t&&Math.hypot(dx,dy)>eps;
   if(moving&&Math.abs(dx)>eps)face=dx<0?-1:1;
   if(t<=b.t)return {face,moving:t<1&&moving};
  }
  return {face,moving:false};
 }
 function create(){
  const histories=new WeakMap();
  function sample(actor,f){
   if(!actor||typeof actor!=='object')return {face:undefined,moving:false};
   const result=current(actor.trace,f,histories.get(actor));
   if(result.face!==undefined)histories.set(actor,result.face);
   return result;
  }
  return Object.freeze({sample});
 }
 return Object.freeze({create,current});
})();
if(typeof module==='object'&&module.exports)module.exports=KitchenChefTravelFacingV1;
