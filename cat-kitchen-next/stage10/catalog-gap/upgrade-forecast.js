// View-only installed-facility quote. Reuse the existing authoritative
// power-catalog hypothetical nextLevel API; do not recompute or alter Rules.
const KitchenUpgradeForecast=(()=>{
 'use strict';
 function quote(powerCatalog,room,slot,item,maxLevel){
  if(!item||!Number.isInteger(slot)||room?.slots?.[slot]!==item||!Number.isInteger(item.level)||item.level>=maxLevel)return null;
  const q=powerCatalog.visibleForecast(room,slot,item.type,item.level+1);
  if(!q)return null;
  return Object.freeze({flow:q.flow,ice:q.ice});
 }
 return Object.freeze({quote});
})();
if(typeof module==='object'&&module.exports)module.exports=KitchenUpgradeForecast;
