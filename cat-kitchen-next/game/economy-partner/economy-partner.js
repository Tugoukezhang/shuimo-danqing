/* Presentation only: quote the committed Stage3 economy and quick-night
 * turn semantics. Never mutate rules, saves, wallets, turn counts or HP. */
const KitchenEconomyPartner=(()=>{
 'use strict';
 const dailyDescriptions=Object.freeze({
  2:'首暖汤需1灵，成功不扣灵力',
  9:'末格一级滑轨：4秒最多转2，保20',
  11:'末格一级汤台：伤厨有粮，6秒耗3回4',
  13:'同级合成额外返最多8，有投入记录限额'
 });
 function dailyText(id,original){return dailyDescriptions[id]??original;}
 function freeHeal(s,kind){return kind==='heal'&&s.chapterRun?.perk===2&&!s.chapterRun.teaUsed;}
 function readyCost(s,kind){return freeHeal(s,kind)?'0灵':'1灵';}
 function noChargeReason(s,kind){return freeHeal(s,kind)?'需1灵':'无灵';}
 function financeText(debt,wallet){
  return debt>0?'应还 '+debt+' 食材 · '+(wallet<debt?'还差 '+(debt-wallet)+' 食材':'足额归还，无额外费用'):'可借30食材 · 清偿后才可再借';
 }
 function partnerPicker(partner){
  if(partner==='拆闩')return '拆闩最多减2闩 · 每局一次 · 占1步';
  if(partner==='照料')return '照料最多回2体力 · 每局一次 · 占1步';
  return '十二步内取得三份点心';
 }
 function quickNote(kind){
  if(kind==='尝汤猫')return '伤且有点心时耗1份最多回3体力，否则取1份。';
  if(kind==='灵巧猫')return '侧跳避水，拆1闩或取1份；冷却2步。';
  return '技能占1步 · 冷却2步；先看喷水预告。';
 }
 function partnerQuote(a){
  if(!a?.partner)return null;
  if(a.partnerUsed)return {label:'搭档已行动 · 每局一次',allowed:false};
  if(a.partner==='拆闩'){
   if(!a.door)return {label:'拆闩搭档 · 门已开',allowed:false};
   return {label:'拆闩搭档 -'+Math.min(2,a.door)+'闩 · 占1步 · 不耗点心',allowed:true};
  }
  if(a.hp>=5)return {label:'照料搭档 · 体力已满',allowed:false};
  return {label:'照料搭档 +'+Math.min(2,5-a.hp)+'体力 · 占1步 · 不耗点心',allowed:true};
 }
 function imminentSpray(a){
  if(a.kind==='灵巧猫'&&!a.cooldown)return '下步喷水！躲藏或侧跳可避';
  return a.partner&&!a.partnerUsed?'下步喷水！可躲藏；搭档不挡水':'下步喷水！贴墙躲藏可避弹';
 }
 return Object.freeze({dailyText,freeHeal,readyCost,noChargeReason,financeText,partnerPicker,quickNote,partnerQuote,imminentSpray});
})();
if(typeof module==='object'&&module.exports)module.exports=KitchenEconomyPartner;
