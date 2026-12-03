// Presentation only: mark the already-completed withdrawal caused by a
// confirmed projectile kill. No actor sprite, rule state, or independent clock.
const KitchenKillFeedback=(()=>{
 'use strict';
 const LIFE=260;
 const point=p=>p&&Number.isFinite(p.x)&&Number.isFinite(p.y);
 const arrival=f=>f.at+f.duration;
 function confirm(flights,state,records){
  if(state?.status!=='live')return 0;
  let count=0;
  const marked=new Set();
  for(const {actor,detail:d} of records){
   if(!actor||marked.has(actor)||!d||d.t!==state.t||!d.shotKilled||
      !d.actorDeadAfterRevive||!(d.hpAfterRevive<=0)||!(d.hpAfterPassive>0)||
      !(d.committedProjectileDamage>0)||d.revived||d.miss||
      state.cats.includes(actor)||!Array.isArray(d.actualFireSlots)||!d.actualFireSlots.length)continue;
   // Existing flight queue has a cap. If a genuine allocated source was
   // truncated, do not guess the final arrival; unknown legacy slots likewise.
   const slots=new Set(d.actualFireSlots);
   if(slots.size!==d.actualFireSlots.length)continue;
   const group=flights.filter(f=>f.actor===actor&&f.receipt===d&&f.room===d.room&&f.actualSource===true);
   if(group.length!==slots.size||new Set(group.map(f=>f.slot)).size!==slots.size||
      group.some(f=>!slots.has(f.slot)||f.miss||!point(f.target)||
          !Number.isFinite(f.at)||!Number.isFinite(f.duration)||f.duration<=0))continue;
   // Ties use the lower slot, independent of iteration order; exactly one
   // marked flight per actor/beat even with multiple firing sources.
   const final=group.reduce((a,b)=>arrival(b)>arrival(a)||arrival(b)===arrival(a)&&b.slot<a.slot?b:a);
   if(group.some(f=>f.killCue))continue;
   final.killCue=true;marked.add(actor);count++;
  }
  return count;
 }
 function active(f,now){
  const age=now-arrival(f);
  return !!f.killCue&&Number.isFinite(age)&&age>=0&&age<LIFE;
 }
 function paint(ctx,f,now,x,y,size){
  if(!active(f,now)||![x,y,size].every(Number.isFinite)||size<=0)return false;
  const age=now-arrival(f),u=age/LIFE;
  const rx=Math.max(4,Math.min(12,size*.16))*(1-u*.33),ry=rx*.38;
  ctx.save();ctx.globalAlpha*=.58*(1-u)*(1-u);ctx.strokeStyle='#6e654e';
  ctx.lineCap='round';ctx.lineWidth=Math.min(1.25,Math.max(.8,size*.018));
  // A quiet shrinking, incomplete ground contour, not an enemy silhouette,
  // another splash, a shield, a hit box, or another gameplay action.
  ctx.beginPath();ctx.ellipse(x,y,rx,ry,0,.34,Math.PI*2-.34);
  ctx.stroke();ctx.restore();
  return true;
 }
 return Object.freeze({confirm,active,paint});
})();
if(typeof module==='object'&&module.exports)module.exports=KitchenKillFeedback;
