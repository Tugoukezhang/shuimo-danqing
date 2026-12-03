/* Optional immutable production/transfer/power receipts. No state/actor refs,
 * no gameplay-affecting return value, no observer exception escapes. */
const KitchenProductionReceipt = (() => {
  function slots(r,type){return r.slots.flatMap((v,i)=>v?.type===type?[i]:[]);}
  function paired(r,type,neighbor){return slots(r,type).filter(i=>slots(r,neighbor).some(j=>Math.abs(r.floor[i]%3-r.floor[j]%3)+Math.abs(Math.floor(r.floor[i]/3)-Math.floor(r.floor[j]/3))===1));}
  function emit(visual,detail){
    const receipt=Object.freeze({...detail,slots:Array.isArray(detail.slots)?Object.freeze([...detail.slots]):null});
    try{visual.productionResultMeta(receipt);}catch{}
  }
  function credit(visual,t,room,kind,before,after,sourceSlots=null){
    if(Number.isFinite(before)&&Number.isFinite(after)&&after>before)emit(visual,{t,kind,room,before,after,amount:after-before,slots:sourceSlots});
  }
  return {slots,paired,emit,credit};
})();
if(typeof module!=='undefined')module.exports=KitchenProductionReceipt;
