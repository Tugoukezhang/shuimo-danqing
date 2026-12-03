// Optional, values-only observer for six actual automatic positive effects.
// No state references, no allocation or numeric gameplay decisions, no save
// fields. A missing/throwing observer cannot abort or change rule order.
const KitchenRepairReceipt=(()=>{
 'use strict';
 const freeze=Object.freeze;
 function emit(visual,t,sourceRoom,targetRoom,target,mechanism,source,before,after,description){
  if(!(after>before))return;
  try{
   const publish=visual?.repairResultMeta;if(typeof publish!=='function')return;
   const d=typeof description==='function'?description():description;
   if(!d||!Array.isArray(d.types))return;
   const sourceSlots=freeze(source.slots.flatMap((v,slot)=>v&&v.level>0&&d.types.includes(v.type)?[freeze({slot,type:v.type,level:v.level})]:[]));
   if(!sourceSlots.length)return;
   const payload={t,sourceRoom,targetRoom,target,mechanism,before,after,gain:after-before,sourceSlots,stage:d.stage||'before-attack'};
   if(typeof d.powered==='boolean')payload.power=freeze({powered:d.powered,pumpActive:!!d.pumpActive});
   if(Number.isSafeInteger(d.paidFood))payload.paidFood=d.paidFood;
   if(d.stage==='kill')payload.shotIndex=Number.isSafeInteger(d.shotIndex)?d.shotIndex:null;
   publish.call(visual,freeze(payload));
  }catch{/* observer faults are presentation-only */}
 }
 return freeze({emit});
})();
if(typeof module==='object'&&module.exports)module.exports=KitchenRepairReceipt;
