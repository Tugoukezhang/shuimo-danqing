// Reuse the existing active-clock repair feedback and actual world anchors.
// This additional manual receipt is not a purchase flash or invented transfer.
const KitchenManualAidPresentation=(()=>{
 function create(forward){
  return Object.freeze({manualAidResultMeta:d=>{
   if(d?.mechanism==='trowel'&&d.stage==='manual-aid'&&d.target==='door'&&d.gain>0&&d.sourceSlots?.length)forward(d);
  }});
 }
 return Object.freeze({create});
})();
if(typeof module==='object'&&module.exports)module.exports=KitchenManualAidPresentation;
