/* Targeted bounded lawful jam observation. No direct game-state injection.
 * Fixed seed/strategy from the prior legal pressure replay. At the announced
 * t=80 pressure threshold buy a ward in place of the existing pouch. */
'use strict';const fs=require('node:fs'),vm=require('node:vm'),ctx=vm.createContext({console});vm.runInContext(fs.readFileSync(0,'utf8')+';globalThis.R=Rules',ctx);const R=ctx.R;
const out=[];
for(const [map,room] of [[0,3],[18,1]]){
 const s=R.create(map,false,{wins:0,rounds:0,firstGuide:'done'});R.trailCalibrate(s,'advanced',123456+map);R.seat(s,room);
 let next=0;const order=['repair','brace','safe','garden','pouch','bench','power','medicine','rivets'],acts=[],events=[],states=[];
 const r=s.rooms[room],snap=()=>({t:s.t,hp:r.hp,door:r.door,food:r.food,shield:r.shield,barrier:r.barrier||0,jam:r.wardJammedUntil||0,ward:R.levels(r,'aegis'),status:s.status});
 function act(name,fn){const b=snap();if(!fn())return false;acts.push({name,before:b,after:snap()});return true;}
 const flow=()=>{};flow.contactResultMeta=(actor,mark,detail)=>{if(detail.room===room&&(detail.barrierJammedOff||detail.barrierAbsorbed||actor.trait==='破盾'))events.push({trait:actor.trait,kind:actor.kind,...detail});};
 while(s.status==='live'&&s.t<116){
  if(s.t===0&&r.food>=R.stoveCost(r))act('stove',()=>R.action(s,room,'stove'));
  if(!r.door&&r.food>=R.doorCost(r))act('door',()=>R.action(s,room,'door'));
  if(r.hp<50&&R.guardianReady(s,room,'heal'))act('heal',()=>R.invokeGuardian(s,room,'heal'));
  if(r.door<55&&r.door>0&&R.guardianReady(s,room,'mend'))act('mend',()=>R.invokeGuardian(s,room,'mend'));
  if(r.hp<40&&!r.shield&&r.food>=R.shieldCost(r))act('shield',()=>R.action(s,room,'shield'));
  if(next<r.slots.length&&act('build '+order[next],()=>R.build(s,room,next,order[next])))next++;
  if(s.t===80&&r.slots[4]?.type==='pouch'){if(act('sell pouch',()=>R.sell(s,room,4)))act('build aegis',()=>R.build(s,room,4,'aegis'));}
  states.push(snap());R.second(s,flow);
 }
 states.push(snap());out.push({map,room,acts,events,states});
}
console.log(JSON.stringify(out));
