/* Legal pressure saves; no HP/food/cats/marker injection. Stage6 legacy/new
 * sources are selected by the external exact composer. Rule-model setup only;
 * actual browser resume + native manual shield interaction tested separately. */
'use strict';const fs=require('node:fs'),vm=require('node:vm'),ctx=vm.createContext({console});vm.runInContext(fs.readFileSync(0,'utf8')+'\n;globalThis.R=Rules;',ctx);const R=ctx.R,copy=x=>JSON.parse(JSON.stringify(x));
const cases=[{map:0,room:3,seed:123456},{map:18,room:1,seed:123474}],fixtures=[],runs=[];
for(const spec of cases){
 const {map,room,seed}=spec,s=R.create(map,false,{wins:0,rounds:0,firstGuide:'done'});if(!R.trailCalibrate(s,'advanced',seed))throw Error('tier');R.seat(s,room);s.workshop=true;s.sceneUIVersion=42;s.rooms.forEach((r,i)=>{r.worldRoom=i;r.worldMap=map;r.layoutVersion=2});
 const ordered=['repair','power','aegis','valve','garden','medicine','brace','pouch','blanket'];let next=0;const actions=[],receipts=[],summary=[];
 const snap=()=>{const r=s.rooms[room],cats=s.cats.filter(c=>!c.delay&&c.hp>0&&c.room===room);return {t:s.t,status:s.status,count:cats.length,food:r.food,door:r.door,hp:r.hp,shield:r.shield,barrier:r.barrier||0,valveReady:!!r.valveReady,jam:r.wardJammedUntil||0,ward:R.levels(r,'aegis'),valve:R.levels(r,'valve'),slots:r.slots.map(v=>v?.type||null)}};
 function act(name,fn){const b=snap();if(!fn())return false;actions.push({t:s.t,name,before:b,after:snap()});return true;}
 const visual=()=>{};visual.contactResultMeta=(actor,mark,detail)=>{if(detail.room===room&&(detail.activeShield||detail.valveReduction>0||detail.barrierAbsorbed>0||detail.barrierJammedOff>0))receipts.push(copy(detail));};
 while(s.status==='live'&&s.t<=120){
  const r=s.rooms[room];if(s.t===0&&r.food>=R.stoveCost(r))act('stove',()=>R.action(s,room,'stove'));
  if(!r.door&&r.food>=R.doorCost(r))act('door',()=>R.action(s,room,'door'));
  if(r.hp<50&&R.guardianReady(s,room,'heal'))act('heal',()=>R.invokeGuardian(s,room,'heal'));
  if(r.door<55&&r.door>0&&R.guardianReady(s,room,'mend'))act('mend',()=>R.invokeGuardian(s,room,'mend'));
  if(r.hp<40&&!r.shield&&r.food>=R.shieldCost(r))act('shield',()=>R.action(s,room,'shield'));
  if(next<r.slots.length&&act('build '+ordered[next],()=>R.build(s,room,next,ordered[next])))next++;
  const q=snap();summary.push(q);
  // Capture actual fixed expected pressure counts with both facilities. Keep
  // first eligible snapshot rather than modify it or train a success policy.
  if([6,12].includes(q.count)&&q.ward&&q.valve&&!q.shield&&q.food>=R.shieldCost(r)&&q.hp>0&&!fixtures.some(f=>f.spec.count===q.count&&f.spec.map===map))fixtures.push({spec:{...spec,count:q.count,id:(q.count===6?'six':'twelve')+'-map'+map,t:q.t},state:copy(s),summary:q,actions:copy(actions)});
  if(q.jam>q.t&&!fixtures.some(f=>f.spec.id==='jam-map'+map)&&q.ward&&q.valve)fixtures.push({spec:{...spec,count:q.count,id:'jam-map'+map,t:q.t},state:copy(s),summary:q,actions:copy(actions)});
  R.second(s,visual);
 }
 runs.push({spec,summary,receipts});
}
console.log(JSON.stringify({fixtures,runs}));
