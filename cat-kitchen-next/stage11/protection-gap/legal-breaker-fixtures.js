/* Lawful model setup for a real breaker contact, not natural native full
 * play. Fixed strategy/map/ward targets declared before evaluation.
 * Only real player mode configuration and legal R actions; no HP, wallet,
 * cat/trait, door, jam, result or spawn injection. */
'use strict';const fs=require('node:fs'),vm=require('node:vm'),ctx=vm.createContext({console});
vm.runInContext(fs.readFileSync(0,'utf8')+';globalThis.R=Rules;',ctx);
const R=ctx.R,copy=x=>JSON.parse(JSON.stringify(x));
const specs=[];
for(const [map,player,target] of [[0,0,2],[0,0,3],[9,1,3],[18,1,3],[0,0,0]])for(const wardGoal of [1,2,3])specs.push({mode:'classic',challenge:'突袭',map,player,target,wardGoal});
for(const [map,player] of [[0,3],[18,1]])for(const wardGoal of [2,3])specs.push({mode:'trail',map,player,target:player,seed:123456+map,wardGoal});
const summaries=[],fixtures=[];
function resultSnapshot(s,i){
 const r=s.rooms[i];return {t:s.t,status:s.status,hp:r.hp,door:r.door,food:r.food,shield:r.shield||0,barrier:r.barrier||0,ready:!!r.valveReady,jam:r.wardJammedUntil||0,ward:R.levels(r,'aegis'),valve:R.levels(r,'valve'),catCount:s.cats.filter(c=>c.room===i&&c.hp>0&&!c.delay).length};
}
for(const spec of specs){
 const {map,player,target,wardGoal}=spec,s=R.create(map,false,{wins:0,rounds:0,firstGuide:'done'});
 // Match actual commitPrepare46 classic challenge metadata. Trail calibrates
 // using the same legal public R call. This is not a forged actor trait.
 if(spec.mode==='classic')s.challenge=spec.challenge;
 else if(!R.trailCalibrate(s,'advanced',spec.seed))throw Error('legal tier');
 R.seat(s,player);s.workshop=true;s.sceneUIVersion=42;
 s.rooms.forEach((r,i)=>{r.worldRoom=i;r.worldMap=map;r.layoutVersion=2});
 const actions=[],events=[],roll=[],r=s.rooms[target],own=s.rooms[player];
 function act(name,fn){const b=resultSnapshot(s,target),wallet=own.food;if(!fn())return false;actions.push({t:s.t,name,walletBefore:wallet,walletAfter:own.food,before:b,after:resultSnapshot(s,target)});return true;}
 function ensure(i,type,level=1){
  const r=s.rooms[i];if(!r.hp)return false;
  const j=r.slots.findIndex(v=>v?.type===type);
  if(j>=0){if(r.slots[j].level>=level)return false;return act('upgrade '+i+'/'+j+' '+type,()=>R.build(s,i,j,type));}
  const free=r.slots.indexOf(null);if(free<0)return false;
  return act('build '+i+'/'+free+' '+type,()=>R.build(s,i,free,type));
 }
 let jamCount=0,zeroJamCount=0,contactCount=0;
 while(s.status==='live'&&s.t<120){
  if(s.t===0)act('own stove',()=>R.action(s,player,'stove'));
  if(!own.door)act('own rebuild',()=>R.action(s,player,'door'));
  if(own.hp<40&&R.guardianReady(s,player,'heal'))act('own heal',()=>R.invokeGuardian(s,player,'heal'));
  if(r.hp>0&&r.door>0&&r.door<40&&R.guardianReady(s,target,'mend'))act('target mend',()=>R.invokeGuardian(s,target,'mend'));
  if(own.hp<20&&!own.shield)act('own emergency shield',()=>R.action(s,player,'shield'));
  // fixed order; one successful purchase per tick. Ward and valve first
  // to study actual mitigation, then own defense and target brace.
  const plan=[[target,'aegis',1],[target,'valve',1],[target,'aegis',wardGoal],[player,'repair',1],[player,'spray',1],[target,'brace',1],[player,'garden',1],[player,'medicine',1],[player,'brace',1],[player,'power',1],[player,'ice',1],[target,'aegis',wardGoal]];
  for(const [i,type,level] of plan)if(ensure(i,type,level))break;
  const pre=copy(s),before=resultSnapshot(s,target),beat=[];
  const visual=()=>{};visual.contactResultMeta=(actor,mark,d)=>{
   if(d.room===target&&(actor.trait==='破盾'||d.activeShield||d.valveReduction||d.barrierAbsorbed||d.barrierJammedOff)){
    beat.push({actor:{kind:actor.kind,trait:actor.trait||null,room:actor.room,rank:actor.trailRank||null},receipt:copy(d)});
   }
  };
  R.second(s,visual);const after=resultSnapshot(s,target);
  events.push(...beat);contactCount+=beat.length;roll.push(after);
  const genuine=after.jam>after.t&&after.jam!==before.jam&&beat.some(v=>v.actor.trait==='破盾'&&v.receipt.barrierJammedOff>0);
  if(genuine){
   jamCount++;if(!after.barrier)zeroJamCount++;
   if(!fixtures.some(f=>f.spec.map===map&&f.spec.mode===spec.mode&&f.spec.player===player&&f.spec.target===target&&f.summary.after.barrier===after.barrier)){
    fixtures.push({id:spec.mode+'-'+map+'-'+player+'-'+target+'-ward'+wardGoal+'-t'+after.t,spec,summary:{before,after},pre,post:copy(s),events:beat,actions:copy(actions),natural:true});
   }
  }
 }
 summaries.push({spec,actions:actions.length,contactCount,jamCount,zeroJamCount,end:resultSnapshot(s,target),events:events.filter(v=>v.actor.trait==='破盾'||v.receipt.barrierJammedOff>0).map(v=>({actor:v.actor,t:v.receipt.t,before:v.receipt.before,after:v.receipt.after,jam:v.receipt.barrierJammedOff,absorbed:v.receipt.barrierAbsorbed,valve:v.receipt.valveReduction})),jamStates:roll.filter(v=>v.jam>v.t)});
}
console.log(JSON.stringify({specs,summaries,fixtures}));
