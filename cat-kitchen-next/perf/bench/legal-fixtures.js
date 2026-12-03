/* Real Stage4 rule-history fixtures based on the earlier legal-label fixture
 * route. No forced HP, wallet, visitor, victory, or render-state values. */
'use strict';
const fs=require('node:fs'),vm=require('node:vm'),ctx=vm.createContext({console});
vm.runInContext(fs.readFileSync(0,'utf8')+'\n;globalThis.R=Rules;',ctx);
const R=ctx.R,fixtures=[];
const requests=[{id:'six',map:0,room:3,t:62,count:6},{id:'twelve',map:0,room:3,t:110,count:12}];
const ordered=['repair','brace','safe','garden','pouch','bench','power','medicine','rivets'];
function summary(s,room){
 const cats=s.cats.filter(c=>!c.delay&&c.hp>0),local=cats.filter(c=>c.room===room),r=s.rooms[room];
 return {t:s.t,status:s.status,local:local.length,total:cats.length,near:local.filter(c=>!c.walk).length,
  cats:local.map(c=>({kind:c.kind,hp:c.hp,maxHp:c.maxHp,rank:c.trailRank,captain:!!c.trailCaptain,walk:c.walk,inside:!!c.inside})),
  door:r.door,hp:r.hp,food:r.food,slots:r.slots,shots:s.shots?.length??0,contacts:s.contacts?.length??0};
}
for(const spec of requests){
 const {map,room,t}=spec,seed=123456+map,s=R.create(map,false,{wins:0,rounds:0,firstGuide:'done'});
 if(!R.trailCalibrate(s,'advanced',seed))throw Error('tier');
 R.seat(s,room);s.workshop=true;s.sceneUIVersion=42;
 s.rooms.forEach((r,i)=>{r.worldRoom=i;r.worldMap=map;r.layoutVersion=2});
 const actions=[];let next=0;
 function act(name,run){
  const r=s.rooms[room],before={food:r.food,door:r.door,hp:r.hp};
  if(!run())return false;
  actions.push({t:s.t,name,before,after:{food:r.food,door:r.door,hp:r.hp}});return true;
 }
 for(let k=0;k<=t&&s.status==='live';k++){
  const r=s.rooms[room];
  if(k===0&&r.food>=R.stoveCost(r))act('stove',()=>R.action(s,room,'stove'));
  if(!r.door&&r.food>=R.doorCost(r))act('door',()=>R.action(s,room,'door'));
  if(r.hp<50&&R.guardianReady(s,room,'heal'))act('heal',()=>R.invokeGuardian(s,room,'heal'));
  if(r.door<55&&r.door>0&&R.guardianReady(s,room,'mend'))act('mend',()=>R.invokeGuardian(s,room,'mend'));
  if(r.hp<40&&!r.shield&&r.food>=R.shieldCost(r))act('shield',()=>R.action(s,room,'shield'));
  if(next<r.slots.length&&act('build '+ordered[next]+' slot '+next,()=>R.build(s,room,next,ordered[next])))next++;
  if(k===t)break;
  R.second(s);
 }
 const pre=summary(s,room);if(pre.t!==t||pre.status!=='live'||pre.local!==spec.count||s.freezeRuleVersion!==1)throw Error(JSON.stringify({spec,pre,marker:s.freezeRuleVersion}));
 const state=JSON.parse(JSON.stringify(s)),continuation=[];
 for(let k=0;k<6&&s.status==='live';k++){R.second(s);continuation.push(summary(s,room))}
 fixtures.push({spec,seed,summary:pre,actions,state,continuation});
}
console.log(JSON.stringify(fixtures));
