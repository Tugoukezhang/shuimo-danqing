// Actual post-commit door-counter receipt. Primitive/copied/frozen values only.
const KitchenCounterReceipt11=(()=>{
 const emit=(visual,s,c,r,before,after)=>{
  try{
   if(typeof visual?.counterContactResultMeta!=='function'||!(before>after))return;
   const slots=r.slots.flatMap((v,i)=>v?.type==='thimble'?[Object.freeze({slot:i,level:v.level,type:'thimble'})]:[]);
   const actorIndex=s.cats.indexOf(c);if(actorIndex<0||!slots.length)return;
   const d=Object.freeze({t:s.t,actorIndex,room:c.room,kind:c.kind,target:'door',source:'thimble',before,after,damage:before-after,sourceSlots:Object.freeze(slots)});
   visual.counterContactResultMeta(d);
  }catch{}
 };
 return Object.freeze({emit});
})();
if(typeof module==='object'&&module.exports)module.exports=KitchenCounterReceipt11;
