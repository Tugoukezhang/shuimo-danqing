/* Optional, values-only observations at real successful supplementary guardian
 * mutations. No rule state, gameplay feedback, or save fields are introduced. */
const KitchenGuardianExtraReceipt=(()=>{
 'use strict';
 const freeze=Object.freeze;
 function emit(visual,t,sourceRoom,targetRoom,target,mechanism,source,before,after,castKind){
  if(!(Number.isFinite(before)&&Number.isFinite(after)&&after>before))return;
  try{
   const publish=visual?.guardianExtraMeta;if(typeof publish!=='function')return;
   const sourceSlots=freeze(mechanism==='perk17'?[]:source.slots.flatMap((v,slot)=>v?.type===mechanism&&v.level>0?[freeze({slot,type:v.type,level:v.level})]:[]));
   if(mechanism!=='perk17'&&!sourceSlots.length)return;
   publish.call(visual,freeze({t,stage:'guardian-extra',castKind,sourceRoom,targetRoom,target,mechanism,before,after,gain:after-before,sourceSlots}));
  }catch{/* presentation observer cannot change the guardian rule */}
 }
 return freeze({emit});
})();
