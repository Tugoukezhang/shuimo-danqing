/* Chef hurt facing, based solely on committed actual attack source receipts.
 * The rendered face is toward the source (opposite incoming attack x).
 * No shift, knockback, rule, timing or damage changes. */
const KitchenChefHurtV1=(()=>{
 'use strict';
 const finitePoint=p=>p&&Number.isFinite(p.x)&&Number.isFinite(p.y);
 function sourceFace(source,target){
  if(!finitePoint(source)||!finitePoint(target))return 0;
  const dx=source.x-target.x,dy=source.y-target.y;
  // No invented horizontal direction on a coincident/near-vertical hit.
  return Math.abs(dx)>=1&&Math.abs(dx)>=Math.abs(dy)*.25?Math.sign(dx):0;
 }
 function create(){
  const sessions=new WeakMap();
  function record(session,detail,target){
   if(!session||typeof session!=='object'||!detail||detail.nominalTarget!=='chef'||
      detail.actualTarget!=='chef'||!Number.isFinite(detail.appliedDamage)||!(detail.appliedDamage>0)||
      !Number.isInteger(detail.t)||!Number.isInteger(detail.room)||detail.room<0||detail.room>=4)return false;
   const sign=sourceFace(detail.worldPoint,target);
   if(!sign)return false;
   let state=sessions.get(session);
   if(!state||state.t!==detail.t){state={t:detail.t,rooms:new Map()};sessions.set(session,state);}
   const existing=state.rooms.get(detail.room);
   if(!existing)state.rooms.set(detail.room,{sign,conflict:false});
   else if(existing.sign!==sign)existing.conflict=true;
   return true;
  }
  function face(session,t,room,fallback=1){
   const state=session&&sessions.get(session),entry=state?.t===t?state.rooms.get(room):null;
   return entry&&!entry.conflict?entry.sign:fallback;
  }
  return Object.freeze({record,face});
 }
 return Object.freeze({sourceFace,create});
})();
if(typeof module==='object'&&module.exports)module.exports=KitchenChefHurtV1;
