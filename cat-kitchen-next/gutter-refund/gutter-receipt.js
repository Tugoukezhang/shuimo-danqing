/* Optional immutable receipt for the existing missed-water refund only. */
const KitchenGutterReceipt=(()=>{
 'use strict';
 function collect(s,r,c,before,refund,bonus){
  if(!(refund>0))return null;
  const sources=r.slots.flatMap((v,slot)=>v?.type==='gutter'?
   [Object.freeze({slot,level:v.level,amount:2*v.level})]:[]);
  if(!sources.length||sources.reduce((n,v)=>n+v.amount,0)!==refund||r.food-before!==refund+bonus)return null;
  return Object.freeze({t:s.t,room:c.room,targetRoom:c.room,kind:'gutter',actorKind:c.kind,
   miss:true,water:true,paidFood:0,before,after:r.food,amount:refund,perkBonus:bonus,sources:Object.freeze(sources)});
 }
 function dispatch(visual,receipt,event){if(receipt)try{visual.gutterResultMeta(receipt,event)}catch{}}
 return Object.freeze({collect,dispatch});
})();
