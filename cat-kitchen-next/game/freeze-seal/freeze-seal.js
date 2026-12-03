// Independent facility contract: the host decides actual shot allocation,
// target survival, freeze timing, and the unchanged credit amount.
const KitchenFreezeSealV1 = (() => {
  'use strict';
  const VERSION = 1;
  function fullSupply(energy) {
    return !!energy && energy.need>0 && energy.ice===energy.need;
  }
  // null denotes the original unallocated/old-round comparison, while
  // false records a genuinely underpowered focused allocation.
  function qualifies({hp,iceOnTarget,totalIce,fullAtDispatch=null}) {
    return hp>0 && (fullAtDispatch===null?
      iceOnTarget===totalIce:iceOnTarget>0&&fullAtDispatch===true);
  }
  function dynamoText(n,focused=false,marked=false) {
    const amount=2*n;
    if(focused&&marked)return '全房冰喷满供，冻住每个存活来客返 '+amount+' 食材';
    if(focused)return '旧局：冰喷满供全投单猫，冻结存活返 '+amount+' 食材';
    return '满供电冻住存活来客，返 '+amount+' 食材';
  }
  function safeText(n) {
    if(n>=6)return '防盗上限 8 食材 · 锁汤锅（6级不增防盗）';
    if(n===5)return '防盗上限 8 食材 · 单台5级锁汤锅';
    return '每次最多保护 '+Math.min(8,2*n)+' 食材';
  }
  return Object.freeze({VERSION,fullSupply,qualifies,dynamoText,safeText});
})();
if(typeof module==='object'&&module.exports)module.exports=KitchenFreezeSealV1;
