// View-only quote for the committed Stage4 condition contract. Never invokes an
// ability, changes a save, spends a turn, alters cooldown, or predicts hit HP.
const KitchenNightSkillReason=(()=>{
 'use strict';
 function realtime(n,key,ability,R,p,worlds){
  if(n.cd>0)return {label:'技能冷却',note:Math.ceil(n.cd)+'秒',disabled:true};
  let reason='';
  if(n.result!=='live')reason='本局已结束';
  else if(['bash','dig','reach'].includes(key)){
   const i=n.at-3,gate=i>=0&&i<4&&n.at===n.next,r=gate?n.rooms[i]:null;
   if(!r)reason='靠近门口';
   else if(key==='reach'){
    if(r.looted)reason='本房已取';
    else if(n.balanceVersion===47&&R.nightRoomInfo(n,i).locked)reason='食柜上锁';
   }else if(r.door<=0)reason='门已开';
   else if(key==='dig'&&n.balanceVersion===47&&n.closureVersion===49&&r.tunnel)reason='地道已通';
  }else if(key==='heal'&&n.hp===n.maxHp)reason='体力已满';
  else if(key==='jam'&&!worlds.some(w=>{
   const distance=Math.hypot(w.gate.x-p.x,w.gate.y-p.y);
   return n.balanceVersion===47?distance<=85:distance<85;
  }))reason='附近无厨房';
  return {label:ability,note:reason||'技能',disabled:!!reason};
 }
 function quick(a,label){
  if(a.cooldown)return '技能冷却 '+a.cooldown+'步';
  if(a.kind==='尝汤猫')return a.food>0&&a.hp<5?'耗1份 · 回'+Math.min(3,5-a.hp)+'体力':'舀汤 · +1份';
  return label;
 }
 return Object.freeze({realtime,quick});
})();
if(typeof module==='object'&&module.exports)module.exports=KitchenNightSkillReason;
