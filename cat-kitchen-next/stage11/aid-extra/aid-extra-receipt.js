// Optional post-transaction receipt of the actual pre-upgrade trowel repair.
// Nothing leaves the rule except frozen copied primitive values.
const KitchenManualAidReceipt=(()=>{
 'use strict';
 function begin(visual,s,room,slot,item,price){
  try{
   const publish=visual?.manualAidResultMeta,r=s.rooms[room];
   if(typeof publish!=='function'||room===s.player||!(r.door>0)||r.door>=90)return null;
   const sourceSlots=Object.freeze(r.slots.flatMap((v,j)=>v?.type==='trowel'&&v.level>0?[Object.freeze({slot:j,type:'trowel',level:v.level})]:[]));
   if(!sourceSlots.length)return null;
   return {publish,visual,t:s.t,sourceRoom:room,targetRoom:room,target:'door',mechanism:'trowel',stage:'manual-aid',before:r.door,sourceSlots,constructionSlot:slot,fromLevel:item?.level??0,toLevel:(item?.level??0)+1,paidFood:price};
  }catch{return null;}
 }
 function complete(pending,after){
  if(!pending||!(after>pending.before))return;
  try{
   const {publish,visual,...values}=pending;
   publish.call(visual,Object.freeze({...values,after,gain:after-values.before}));
  }catch{/* presentation failure never affects the committed transaction */}
 }
 return Object.freeze({begin,complete});
})();
if(typeof module==='object'&&module.exports)module.exports=KitchenManualAidReceipt;
