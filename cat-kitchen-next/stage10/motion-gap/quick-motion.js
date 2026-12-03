// Quick-night presentation only. The existing row 1 sheet is ordinary orange
// paw attack, not the distinct authored skill pose or a partner action.
const KitchenQuickRaidMotion=(()=>{
 'use strict';
 function ordinarySheet(raid,drawPose,age){
  // Rules.raidTurn sets pose 1 for actual ordinary door paw; pose 2 belongs
  // to skill/partner. Preserve the existing true same-turn hurt precedence.
  return raid?.kind==='橘猫'&&raid.pose===1&&drawPose!==3&&age>=0&&age<480;
 }
 return Object.freeze({ordinarySheet});
})();
if(typeof module==='object'&&module.exports)module.exports=KitchenQuickRaidMotion;
