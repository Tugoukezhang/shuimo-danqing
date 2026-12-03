/* Predeclared chapter strategies; rule-model evidence only, no forged unlocks,
 * wallets, cat HP, outcomes or retries tuned by observed results. Input: exact
 * stage3 trail+rules source from the in-memory composer. */
'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const ctx=vm.createContext({console});vm.runInContext(fs.readFileSync(0,'utf8')+'\n;globalThis.R=Rules;',ctx);const R=ctx.R;
const copy=v=>JSON.parse(JSON.stringify(v)),digest=v=>crypto.createHash('sha256').update(JSON.stringify(v)).digest('hex');
const policies=Object.freeze([{name:'objective-first',room:0,objective:true,stove:false,aid:true},{name:'economy-blind',room:1,objective:false,stove:true,aid:true},{name:'defense-blind',room:2,objective:false,stove:false,aid:true},{name:'no-input',room:3,objective:false,stove:false,aid:false},{name:'historic-r32-reference',room:0,objective:true,reference:true,aid:true}]);
function cause(s){if(s.status==='won')return 'won';const own=s.rooms[s.player],ally=s.escort?s.rooms[(s.player+1)%4]:null;return own.hp<=0?(ally&&ally.hp<=0?'both-defeated':'self-defeated'):ally&&ally.hp<=0?'escort-defeated':s.t>=120?'deadline':'unknown';}
function createChapter(previous,id,p){const s=R.startChapter(copy(previous),id);assert(s,'chapter locked');assert.equal(s.map,R.campaign[id].map);assert.equal(s.player,-1);R.seat(s,p.room);s.workshop=true;s.sceneUIVersion=42;s.rooms.forEach((r,i)=>{r.worldRoom=i});return s;}
function simulate(previous,id,p,keep){
 let s=createChapter(previous,id,p),d=R.campaign[id],stats={name:p.name,chapter:id+1,map:d.map,room:p.room,task:d.task,min:d.min,target:d.target,firstTarget:null,firstDanger:null,recovery:0,failedCost:0,successful:0,netSuccess:0,actions:[],waves:[],path:[],minChef:65,minDoor:90,restore:false};
 const slotFor=(r,type,n)=>{const upgrade=r.slots.findIndex(v=>v?.type===type&&v.level<n);return upgrade>=0?upgrade:r.slots.indexOf(null);};
 const record=(name,fn,price=0)=>{const before=s.rooms[s.player].food,ok=fn();if(ok){stats.successful++;if(name.startsWith('net'))stats.netSuccess++;if(stats.actions.length<120)stats.actions.push({t:s.t,name,foodBefore:before,foodAfter:s.rooms[s.player].food,price});}else if(price>before)stats.failedCost++;return ok;};
 function ensure(i,type,n){const r=s.rooms[i];if(!r.hp||R.levels(r,type)>=n)return true;const j=slotFor(r,type,n);if(j<0)return false;const targetLevel=r.slots[j]?r.slots[j].level+1:1;const price=R.constructionCost(r,j,type,targetLevel);record('build '+i+'/'+j+' '+type+' L'+targetLevel,()=>R.build(s,i,j,type),price);return R.levels(r,type)>=n;}
 const action=(i,key)=>record(key+' '+i,()=>R.action(s,i,key),key==='door'?R.doorCost(s.rooms[i]):key==='shield'?R.shieldCost(s.rooms[i]):key==='stove'?R.stoveCost(s.rooms[i]):0);
 const guardian=(i,key)=>record('guardian '+key+' '+i,()=>R.invokeGuardian(s,i,key));
 function step(){const i=s.player,r=s.rooms[i],a=(i+1)%4,ally=s.rooms[a];
  if(p.name==='no-input')return;
  if(p.reference){ // Existing historical strategy as declared comparison (not blind).
   const buy=(j,k,type)=>record('ref build '+j+'/'+k+' '+type,()=>R.build(s,j,k,type),k>=0?R.constructionCost(s.rooms[j],k,type,(s.rooms[j].slots[k]?.level||0)+1):0);
   if(d.task==='harvest'&&!R.levels(r,'garden'))buy(i,1,'garden');if(d.task==='net')action(i,'net');if(!R.levels(r,'spray'))buy(i,0,'spray');
   if(d.task==='ice'){if(!R.levels(r,'power'))buy(i,1,'power');if(R.levels(r,'ice')<2)buy(i,2,'ice');}
   if(d.task==='aid'&&s.chapterRun.aid<2){let j=ally.slots.indexOf(null);if(j>=0)buy(a,j,'spray');}
   if(d.task==='vent'&&!R.levels(r,'fan'))buy(i,1,'fan');if(R.levels(r,'spray')<(d.task==='turret'?3:2))buy(i,0,'spray');
   if(!['food','feast','ice','vent'].includes(d.task)&&!R.levels(r,'repair')){let j=r.slots.indexOf(null);if(j>=0)buy(i,j,'repair');}
   if(!r.door)action(i,'door');guardian(i,'heal');if(s.escort){if(!R.levels(ally,'spray'))buy(a,ally.slots.indexOf(null),'spray');guardian(a,'heal');}return;
  }
  // The policies are fixed before testing, choose only normal rule actions.
  const care=s.escort&&p.aid?[i,a]:[i];
  for(const j of care){const q=s.rooms[j];if(!q.hp)continue;if(!q.door)action(j,'door');if(q.hp<40&&R.guardianReady(s,j,'heal'))guardian(j,'heal');if(q.hp<27&&!q.shield)action(j,'shield');if(q.door>0&&q.door<35&&R.guardianReady(s,j,'mend'))guardian(j,'mend');}
  for(const j of d.task==='net'&&p.objective?[i,(i+1)%4,(i+2)%4,(i+3)%4]:care){if(s.cats.some(c=>c.room===j&&c.dig>0&&!c.walk&&!c.stun&&!c.immune))action(j,'net');}
  if(p.stove&&r.stove<2&&s.t<22&&!action(i,'stove'))return;
  if(p.stove&&s.t<25&&!R.levels(r,'garden')){ensure(i,'garden',1);return;}
  if(!ensure(i,'spray',1))return;
  if(p.objective){
   if(d.task==='harvest'&&!ensure(i,'garden',1))return;
   if(d.task==='ice'&&(!ensure(i,'power',1)||!ensure(i,'ice',2)))return;
   if(d.task==='aid'&&s.chapterRun.aid<2){const type=s.chapterRun.aid===0?'repair':'spray',j=ally.slots.indexOf(null);if(j>=0)record('aid build '+a+'/'+j+' '+type,()=>R.build(s,a,j,type),R.constructionCost(ally,j,type,1));if(s.chapterRun.aid<2)return;}
   if(d.task==='vent'&&!ensure(i,'fan',1))return;
   if(d.task==='turret'&&!ensure(i,'spray',3))return;
  }
  if(s.escort&&p.aid&&!ensure(a,'spray',1))return;
  if(!ensure(i,'spray',2))return;
  if(!['food','feast'].includes(d.task)||!p.objective){if(!ensure(i,'repair',1))return;if(!ensure(i,'power',1))return;}
  if(!p.objective&&p.name==='defense-blind'&&r.stove<2&&s.t<45)action(i,'stove');
 }
 let firstLiveAfter=null,lastWave=0,prevHP=65;const snaps={};
 function observe(){const r=s.rooms[s.player],v=R.missionValue(s);if(v>=d.target&&stats.firstTarget===null){stats.firstTarget=s.t;snaps.early=copy(s);}if((r.hp<35||r.door<25)&&stats.firstDanger===null){stats.firstDanger=s.t;}if(prevHP<35&&r.hp>=35)stats.recovery++;prevHP=r.hp;stats.minChef=Math.min(stats.minChef,r.hp);stats.minDoor=Math.min(stats.minDoor,r.door);
  if(s.wave!==lastWave){stats.waves.push({t:s.t,wave:s.wave,kind:s.lastCat,active:s.cats.length});lastWave=s.wave;}
  if(s.t%10===0||s.status!=='live'||s.t===d.min-1)stats.path.push({t:s.t,mission:v,food:r.food,door:r.door,hp:r.hp,ally:s.escort?s.rooms[(s.player+1)%4].hp:null,cats:s.cats.length,status:s.status});
  if(s.status==='live'&&v>=d.target&&s.t<d.min&&firstLiveAfter===null)firstLiveAfter=s.t;
 }
 observe();
 while(s.status==='live'){
  assert.ok(s.t<121);step();if(s.t===d.min-1&&R.missionValue(s)>=d.target)snaps.beforeMin=copy(s);observe();
  if(s.t===119)snaps.beforeEnd=copy(s); // exact lawful prior-state for UI terminal tick, if reached
  R.second(s);
  if(s.t===35&&s.status==='live'){const old=copy(s),restored=R.restore(copy(s));const nextA=copy(old),nextB=copy(restored);R.second(nextA);R.second(nextB);const obs=z=>({t:z.t,status:z.status,rooms:z.rooms,cats:z.cats,chapterRun:z.chapterRun,pantry:z.pantry,chapterWins:z.chapterWins});assert.deepEqual(obs(nextA),obs(nextB),'legacy JSON restore changes progression');s=restored;stats.restore=true;}
  observe();
 }
 const terminal=copy(s),score=R.missionValue(s),why=cause(s),beforeCredit=digest(s);R.second(s);assert.equal(digest(s),beforeCredit,'double settlement on extra tick');
 stats.firstLiveAfter=firstLiveAfter;stats.status=s.status;stats.reason=why;stats.t=s.t;stats.value=score;stats.ownHP=s.rooms[s.player].hp;stats.allyHP=s.escort?s.rooms[(s.player+1)%4].hp:null;stats.food=s.rooms[s.player].food;stats.record=copy(s.record);stats.chapterWins=copy(s.chapterWins||[]);stats.points=s.pantry?.points||0;
 if(s.status==='won'){assert.ok(s.t>=d.min&&score>=d.target);assert.ok(s.rooms[s.player].hp>0);if(s.escort)assert.ok(s.rooms[(s.player+1)%4].hp>0);assert.equal(s.chapterWins.length,id+1);assert.equal(stats.points,(previous.pantry?.points||0)+1);}else{assert.equal(stats.points,previous.pantry?.points||0);assert.equal(s.chapterWins?.length||0,id);}
 if(why==='deadline')assert.ok(s.t===120&&score<d.target);
 return {stats,terminal,snaps,keep};
}
const report={rules:'stage3 exact',policies:copy(policies),chapters:[],maps:[],selectedFixtures:{}};let prev=R.create();
assert.equal(R.startChapter(prev,1),null);
for(let id=0;id<R.campaign.length;id++){
 const row={id:id+1,definition:copy(R.campaign[id]),before:digest(prev),runs:[]};report.chapters.push(row);
 if(id>(prev.chapterWins||[]).length){row.locked=true;break;}
 const results=policies.map(p=>simulate(prev,id,p));for(const result of results){row.runs.push(result.stats);const {stats,terminal,snaps}=result;
  if(id===0&&stats.status==='won'&&!report.selectedFixtures.firstWin)report.selectedFixtures.firstWin=copy(terminal);
  if(id===1&&stats.reason==='deadline'&&!report.selectedFixtures.deadline)report.selectedFixtures.deadline={terminal,before:snaps.beforeEnd};
  if(id===1&&stats.firstLiveAfter!==null&&snaps.beforeMin&&!report.selectedFixtures.minWait)report.selectedFixtures.minWait={before:snaps.beforeMin,early:snaps.early,terminal};
  if(stats.reason==='escort-defeated'&&!report.selectedFixtures.escortFail)report.selectedFixtures.escortFail={terminal};
  if(stats.reason==='self-defeated'&&!report.selectedFixtures.selfFail)report.selectedFixtures.selfFail={terminal};
 }
 const chosen=results.find(x=>x.stats.status==='won');if(!chosen){row.locked=true;break;}
 row.advanceUsing=chosen.stats.name;prev=chosen.terminal;
}
for(let map=0;map<27;map++){
 const s=R.create(map),m=R.mapLayout(map,2);let info={map,topology:m.label,chapter: R.campaign.findIndex(d=>d.map===map)+1,rooms:[]};
 for(let i=0;i<4;i++){const r=s.rooms[i],dist=m.distance(0,3+i),route=m.route(0,3+i);assert.ok(Number.isFinite(dist)&&dist>0&&route.length>=2);assert.equal(r.floor.length,new Set(r.floor).size);assert.ok(!r.floor.some(x=>r.aisle.includes(x)));info.rooms.push({room:i,buildSlots:r.floor.length,aisle:r.aisle,route,distance:dist});}
 report.maps.push(info);
}
report.unlocked=(prev.chapterWins||[]).length;console.log(JSON.stringify(report));
