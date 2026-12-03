/* Optional frozen, post-credit receipt for the existing dynamo food refund. */
const KitchenDynamoReceipt=(()=>{
 'use strict';
 function collect(s,r,c,before,amount,ice,fullAtDispatch){
  if(!(amount>0&&ice>0&&c.hp>0&&c.stun>0))return null;
  const sources=r.slots.flatMap((v,slot)=>v?.type==='dynamo'?
   [Object.freeze({slot,level:v.level,amount:2*v.level})]:[]);
  if(!sources.length||sources.reduce((n,v)=>n+v.amount,0)!==amount||r.food-before!==amount)return null;
  return Object.freeze({t:s.t,room:c.room,targetRoom:c.room,kind:'dynamo',actorKind:c.kind,
   frozen:true,iceLevels:ice,fullAtDispatch,paidFood:0,before,after:r.food,amount,sources:Object.freeze(sources)});
 }
 function dispatch(visual,receipt,event){if(receipt)try{visual.dynamoResultMeta(receipt,event)}catch{}}
 return Object.freeze({collect,dispatch});
})();
