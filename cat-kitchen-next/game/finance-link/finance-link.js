/* Shared compact finance rail after independent energy and economy changes. */
const KitchenFinanceLink=(()=>{
 function compact(debt,wallet){
  return debt>0?'应还'+debt+'粮 · '+(wallet<debt?'缺'+(debt-wallet)+'粮':'足额可还'):'可借30粮 · 还清再借';
 }
 return Object.freeze({compact});
})();
if(typeof module==='object'&&module.exports)module.exports=KitchenFinanceLink;
