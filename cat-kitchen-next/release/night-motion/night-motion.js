/* Night presentation only: actual movement, session-local initial facing
 * and actual pantry pickup progress/receipt. No rule or world mutation. */
const KitchenNightMotion=(()=>{
 'use strict';
 const targetSkills=new Set(['bash','dig','reach']);
 function initialFace(n,layout){
  if(!n||!layout||!Array.isArray(layout.nodes))return 1;
  const next=n.at===n.next&&n.at!==n.goal?layout.nextStep(n.at,n.goal):n.next;
  const a=layout.nodes[n.at],b=layout.nodes[next],dx=a&&b?b.x-a.x:0;
  // A fresh/loaded session has no trusted previous horizontal direction.
  // Actual current horizontal edge wins; otherwise neutral native right.
  return Number.isFinite(dx)&&dx!==0?Math.sign(dx):1;
 }
 function appearance(n,key,original){
  if(!n||!original||original.pose!==2||!(n.skillUntil>n.time))return original;
  // Retain actual hurt pose and ordinary paw from the existing presenter.
  // Dash is itself a moving skill; other static skill art should not slide
  // along the actual route while the actor is already walking.
  if(n.at!==n.next&&key!=='dash')return {pose:1,actionAge:undefined};
  if(n.at===n.next&&targetSkills.has(key)&&(n.at<3||n.at>6))
   return {pose:0,actionAge:undefined};
  return original;
 }
 function pickup(n){
  if(!n||n.result!=='live'||n.at!==n.next||n.at!==n.goal||n.at<7||n.at>10)return null;
  const room=n.at-7,r=n.rooms?.[room];
  if(!r||r.looted||!Number.isFinite(r.pickProgress)||!(r.pickProgress>0)||
     !Number.isFinite(r.nightPickup)||!(r.nightPickup>0))return null;
  return {room,ratio:Math.min(1,Math.max(0,r.pickProgress/r.nightPickup))};
 }
 function lootedMask(n){
  let mask=0;
  for(let i=0;i<4;i++)if(n?.rooms?.[i]?.looted)mask|=1<<i;
  return mask;
 }
 function pantryReceipts(beforeFood,beforeMask,n){
  if(!n||!(n.food>beforeFood)||n.at!==n.next||n.at<7||n.at>10)return [];
  const i=n.at-7,r=n.rooms?.[i];
  // Ordinary completion only: actual food increase + newly looted pantry
  // on today's exact rule time + actor still at that actual pantry. Skill
  // reach is a distinct action outside this tick; never replay old saves.
  return r?.looted&&!(beforeMask&(1<<i))&&r.mealTakenAt===n.time?[i]:[];
 }
 return Object.freeze({initialFace,appearance,pickup,lootedMask,pantryReceipts});
})();
if(typeof module==='object'&&module.exports)module.exports=KitchenNightMotion;
