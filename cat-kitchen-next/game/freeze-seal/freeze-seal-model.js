'use strict';
// Actual rule APIs and versioned/old raw comparisons. Dense arrivals are
// explicitly controlled copies of actual spawned visitors; enemy HP is
// never assigned or adjusted by the harness.
const fs=require('node:fs'),path=require('node:path'),Module=require('node:module'),A=require('node:assert/strict'),{createHash}=require('node:crypto');
const root=path.resolve(process.argv[2]||'.'),C=path.join(root,'kitchen-next-20261203/restore-git-ui-8f2ad82'),host=path.join(root,'R50-restored-clean/wechat/rules.js'),aid=require(path.join(C,'aid/r50-aid-adapter')),receipt=require(path.join(C,'combat/receipt/r50-receipt-adapter'));
let old=aid.applyR50(fs.readFileSync(host,'utf8'),fs.readFileSync(path.join(C,'aid/aid-priority.js'),'utf8'));old=receipt.applyReceipts(old,fs.readFileSync(path.join(C,'combat/receipt/battle-receipt.js'),'utf8'));
const P=require('./r50-freeze-seal-adapter'),mod=fs.readFileSync(path.join(__dirname,'freeze-seal.js'),'utf8'),updated=P.applyFreezeSeal(old,mod);
const cp=x=>JSON.parse(JSON.stringify(x)),sha=x=>createHash('sha256').update(typeof x==='string'?x:JSON.stringify(x)).digest('hex'),equal=(a,b)=>A.deepEqual(cp(a),cp(b));
A.equal(P.revertFreezeSeal(updated,mod),old);A.throws(()=>P.applyFreezeSeal(updated,mod),/hash/);
function load(text){const m=new Module(host,module);m.filename=host;m.paths=Module._nodeModulePaths(path.dirname(host));m._compile(text,host);return m.exports;}
const B=load(old),N=load(updated);equal(Object.keys(B),Object.keys(N));
function start(R,{map=0,tier='standard',seed=101,room=0,classic=false}={}){
 const s=R.create(map,false,{wins:0,rounds:0});
 if(classic)R.seat(s,room);else{
  A(R.trailCalibrate(s,tier,seed));R.trailLobbyInit(s);A(R.trailLobbyAim(s,3+room));for(let j=0;j<100&&s.status==='seat';j++)R.trailLobbyStep(s,.08);
 }
 A.equal(s.status,'live');A.equal(s.player,room);
 s.rooms.forEach((r,i)=>{r.worldRoom=i;});s.workshop=true;s.sceneUIVersion=42;delete s.foyer;return s;
}
const spawned={};
function template(kind){
 if(!spawned[kind]){
  let s=start(B);s.openingCat=kind;while(s.t<30)B.second(s);
  const c=s.cats.find(c=>c.kind===kind&&c.room===s.player);A(c,kind);
  spawned[kind]={t:s.t,actor:cp(c),source:'actual natural spawn at t30 from legitimate opening choice'};
 }
 return {...cp(spawned[kind].actor),room:0,walk:0,delay:0,stun:0,inside:false};
}
function advance(R,s,t){while(s.t<t&&s.status==='live')R.second(s);A.equal(s.t,t);A.equal(s.status,'live');}
function setup(R,{clock=19,types=['ice','ice','power','dynamo'],kinds=['橘猫','纸鸢猫'],classic=false}={}){
 const s=start(R,{classic});A(R.finance(s,false));advance(R,s,clock);
 for(const [j,t] of types.entries())A(R.build(s,0,j,t),t);
 s.cats=kinds.map(template);return s;
}
// Wounded HP emerges from actual repeated ice hits on a genuine spawned actor,
// never assigned in the fixture. Keep the real wounded actor reference clone.
const woundState=start(B);A(B.build(woundState,0,0,'ice'));woundState.cats=[template('橘猫')];
for(let i=0;i<20&&woundState.cats[0]?.hp>2&&woundState.status==='live';i++)B.second(woundState);
A.equal(woundState.cats[0]?.hp,2);const wounded=cp(woundState.cats[0]);
function latePower(R){
 const s=start(R);A(R.finance(s,false));advance(R,s,16);s.cats=[template('橘猫')];advance(R,s,23);A.equal(s.rooms[0].door,6);
 for(const [j,type]of ['ice','ice','crank','dynamo'].entries())A(R.build(s,0,j,type));
 s.cats.push(template('长舌猫'));A.equal(R.energy(s.rooms[0]).ice,1);return s;
}
function step(R,s){
 const before={t:s.t,room:cp(s.rooms[0]),supply:R.energy(s.rooms[0]),cats:s.cats.map(c=>cp(c))},shots=[],contacts=[];
 const cb=()=>{};cb.actorMeta=true;cb.shotResultMeta=(c,e,d)=>shots.push({kind:c.kind,detail:cp(d)});cb.contactResultMeta=(c,e,d)=>contacts.push({kind:c.kind,detail:cp(d)});
 R.second(s,cb);
 // Receipt records are the real events, not assumptions from cat kind.
 return {before,after:{t:s.t,room:cp(s.rooms[0]),supply:R.energy(s.rooms[0]),cats:s.cats.map(c=>cp(c)),status:s.status},shots,contacts,stateSHA:sha(s)};
}
function stripped(s,delta=0){const q=cp(s);delete q.freezeRuleVersion;q.rooms[0].food-=delta;return q;}
const cases=[];
function pair(tag,make,delta,expected){
 const raw=make(B),a=B.restore(cp(raw)),legacy=N.restore(cp(raw)),fresh=make(N);
 A(!Object.hasOwn(legacy,'freezeRuleVersion'));A.equal(fresh.freezeRuleVersion,1);equal(raw,stripped(fresh));
 equal(a,legacy);const x=step(B,a),z=step(N,legacy),y=step(N,fresh);
 equal(a,legacy);equal(x,z);A.equal(fresh.rooms[0].food-a.rooms[0].food,delta,tag);equal(a,stripped(fresh,delta));
 // Before/after receipts and non-food mechanics must remain the same.
 // Food fields in contact receipt may reflect preceding real rebate.
 const clean=(v)=>v.map(q=>{const d=cp(q);if(d.detail.before)delete d.detail.before.food;if(d.detail.after)delete d.detail.after.food;return d});
 equal(x.shots,y.shots);equal(clean(x.contacts),clean(y.contacts));expected?.(x,y);
 cases.push({tag,controlledActualTemplateArrivals:true,oldRawSHA:sha(raw),newRawSHA:sha(make(N)),oldRestoreExact:true,onlyFoodDelta:delta,old:x,new:y});
}
const freezeCount=x=>x.shots.filter(q=>q.detail.freezeApplied&&q.detail.hpAfterRevive>0).length;
pair('full-two-split',R=>setup(R),4,(a,b)=>{A.deepEqual(a.before.supply,{made:3,need:2,ice:2});A.equal(freezeCount(a),2);A.equal(a.after.room.food-a.before.room.food-2,0);A.equal(b.after.room.food-b.before.room.food-2,4);});
pair('full-single-target-two-assigned',R=>setup(R,{kinds:['橘猫']}),0,(a,b)=>{A.equal(a.shots[0].detail.iceLevels,2);A.equal(a.after.room.food-a.before.room.food-2,2);});
pair('partial-supply-two-targets',R=>setup(R,{types:['ice','ice','dynamo']}),0,(a,b)=>{A.equal(a.before.supply.ice,1);A.equal(freezeCount(a),1);A.equal(b.after.room.food-b.before.room.food-2,0);});
pair('immune-pot-lid',R=>setup(R,{kinds:['锅盖猫','橘猫']}),2,(a,b)=>{A.equal(freezeCount(a),1);A(a.shots.some(x=>x.kind==='锅盖猫'&&!x.detail.freezeApplied));});
pair('actual-dodge-at-24',R=>setup(R,{clock:23,kinds:['灵巧猫','橘猫']}),2,(a,b)=>{A.equal(freezeCount(a),1);A(a.shots.some(x=>x.kind==='灵巧猫'&&x.detail.miss&&!x.detail.freezeApplied));});
pair('actual-fatally-wounded-target',R=>{const s=setup(R);s.cats=[cp(wounded),template('纸鸢猫')];return s},2,(a,b)=>{A(a.shots.some(x=>x.detail.shotKilled&&x.detail.hpBefore===2&&!x.detail.freezeApplied));A.equal(freezeCount(b),1);});
pair('non-freeze-beat',R=>setup(R,{clock:20}),0,(a,b)=>{A.equal(freezeCount(a),0);A.equal(b.after.room.food-b.before.room.food-2,0);});
pair('partial-dispatch-then-door-break-enables-crank',latePower,0,(a,b)=>{A.equal(a.before.supply.ice,1);A.equal(a.after.supply.ice,2);A(a.contacts.some(x=>x.detail.doorBroken));A.equal(freezeCount(a),1);A.equal(b.after.room.food-b.before.room.food-2,0);});
pair('classic-unallocated-equivalent',R=>setup(R,{classic:true}),0,(a,b)=>{A.equal(freezeCount(a),2);A(a.shots.every(x=>x.detail.actualFireSlots===null));A.equal(a.after.room.food-a.before.room.food-2,4);});

// Legal player economy buys the actual six upgrades; no field edits to money,
// HP or level. Exact pair for old numeric behaviour and truthful text.
function safeHistory(R){
 const s=start(R,{classic:true}),r=s.rooms[0],history=[],snapshots={0:cp(s)};A(R.finance(s,false));
 while(s.status==='live'&&s.t<120){
  if(!r.door)R.action(s,0,'door');if(r.hp<42)R.invokeGuardian(s,0,'heal');
  if(r.stove<5&&R.action(s,0,'stove'))history.push({t:s.t,action:'stove',level:r.stove,food:r.food});
  if(s.t>=20&&(!r.slots[0]||r.slots[0].level<2)&&R.build(s,0,0,'spray'))history.push({t:s.t,action:'spray',level:r.slots[0].level,food:r.food});
  if(s.t>=25&&!r.slots[1]&&R.build(s,0,1,'repair'))history.push({t:s.t,action:'repair',level:1,food:r.food});
  if(r.stove>=5&&s.t>=25&&(!r.slots[2]||r.slots[2].level<6)&&R.build(s,0,2,'safe')){
   const lv=r.slots[2].level;history.push({t:s.t,action:'safe',level:lv,food:r.food});snapshots[lv]=cp(s);
   if(lv===6)break;
  }
  R.second(s);
 }
 A.equal(r.slots[2].level,6);return {history,snapshots,final:s};
}
const h0=safeHistory(B),h1=safeHistory(N);equal(h0.history,h1.history);equal(h0.final,stripped(h1.final));
const safe=[];
for(let level=0;level<=6;level++){
 let a=B.restore(cp(h0.snapshots[level])),b=N.restore(cp(h0.snapshots[level]));while(a.t%3!==2){B.second(a);N.second(b)}equal(a,b);a.cats=[template('口袋猫')];b.cats=[template('口袋猫')];
 const x=step(B,a),y=step(N,b);equal(a,b);A(a.cats.length>0);
 const loot=a.cats.find(c=>c.kind==='口袋猫')?.loot||0;const expected=Math.max(0,8-level*2);
 A.equal(loot,expected,'safe level '+level);safe.push({level,t:a.t,actualLoot:loot,oldText:level?B.effectText('safe',level,a.rooms[0]):null,newText:level?N.effectText('safe',level,b.rooms[0]):null,exactState:true});
}
// Separate real history and actual soup cat wound/meal, no direct HP edits.
for(const lv of [4,5,6]){
 let a=B.restore(cp(h0.snapshots[lv])),b=N.restore(cp(h0.snapshots[lv]));while(a.t%4!==3){B.second(a);N.second(b)}equal(a,b);a.cats=[template('尝汤猫')];b.cats=[template('尝汤猫')];
 // At high levels player has real spray, so this same shot creates wound.
 const x=step(B,a),y=step(N,b);equal(a,b);
 safe[lv].soup={t:a.t,actualHp:a.cats.find(c=>c.kind==='尝汤猫')?.hp,actualWound:a.cats.find(c=>c.kind==='尝汤猫')?.wound,afterShot:x.shots.find(q=>q.kind==='尝汤猫')?.detail.hpAfterVolley};
 if(lv===4)A(safe[lv].soup.actualHp>safe[lv].soup.afterShot);
 if(lv>=5)A.equal(safe[lv].soup.actualHp,safe[lv].soup.afterShot);
}
function policy(R,s){
 const r=s.rooms[s.player],i=s.player;
 if(!r.door)R.action(s,i,'door');if(r.hp<42)R.invokeGuardian(s,i,'heal');if(r.door<45)R.invokeGuardian(s,i,'mend');
 if(r.hp<36&&!r.shield)R.action(s,i,'shield');R.action(s,i,'net');
 const build=type=>{let j=r.slots.indexOf(null);return j>=0&&R.build(s,i,j,type);};
 if(!R.levels(r,'spray')){build('spray');return;}
 if(s.t<25&&r.stove<3&&R.action(s,i,'stove'))return;
 if(!R.levels(r,'power')){build('power');return;}
 if(r.slots.filter(x=>x?.type==='ice').length<2){build('ice');return;}
 if(!R.levels(r,'dynamo')){build('dynamo');return;}
 if(r.slots.indexOf(null)>=0&&!R.levels(r,'repair')){build('repair');return;}
 const j=r.slots.findIndex(v=>v?.type==='spray'&&v.level<4);if(j>=0)R.build(s,i,j,'spray');
}
const natural=[];
for(const map of [0,9,18])for(const tier of ['standard','advanced'])for(const seed of [101,758329]){
 const a=start(B,{map,tier,seed}),legacy=N.restore(cp(a)),fresh=start(N,{map,tier,seed});let n=0,eligible=0;
 while(a.status==='live'&&a.t<120){policy(B,a);policy(N,legacy);equal(a,legacy);B.second(a);N.second(legacy);equal(a,legacy);A(!Object.hasOwn(legacy,'freezeRuleVersion'));n++;}
 while(fresh.status==='live'&&fresh.t<120){policy(N,fresh);const i=fresh.player,r=fresh.rooms[i],supply=N.energy(r),records=[];const cb=()=>{};cb.shotResultMeta=(c,e,d)=>{if(c.room===i)records.push(d);};N.second(fresh,cb);if(supply.need>0&&supply.need===supply.ice&&N.levels(r,'dynamo'))eligible+=records.filter(d=>d.freezeApplied&&d.hpAfterRevive>0).length;}
 natural.push({map,tier,seed,oldReplayExactStates:n,oldOutcome:a.status,oldTime:a.t,newOutcome:fresh.status,newTime:fresh.t,realNewEligibleFreezeEvents:eligible,newStateSHA:sha(fresh)});
}
const previous=load(old).create();A(!Object.hasOwn(N.restore(cp(previous)),'freezeRuleVersion'));A.equal(N.newKitchen(N.restore(cp(previous)),0,false).freezeRuleVersion,1);
const marked=N.create();A.equal(N.restore(cp(marked)).freezeRuleVersion,1);const unknown={...cp(previous),freezeRuleVersion:2};A.equal(N.restore(unknown).freezeRuleVersion,2);
console.log(JSON.stringify({scope:'Exact stage3 rules model, new versioned only, actual legal APIs and controlled real spawn arrivals; no enemy HP assignment, no forced outcome',hostSHA:sha(old),composedSHA:sha(updated),moduleSHA:sha(mod),oldRestoreMarkerAbsent:true,newCreateMarker:1,markedRestore:true,newKitchenMarker:1,unknownMarkerPreserved:2,reversibleExact:true,spawnEvidence:spawned,woundedEvidence:{t:woundState.t,actor:wounded,source:'real repeated ice damage, not assigned'},controlled:cases,safe:{legalUpgradeHistory:h0.history,acquiredLv6At:h0.final.t,cases:safe},natural,fixtureForBrowser:{old:setup(B),marked:setup(N),safe6:h1.final}},null,2));
