/* Byte-equal rule-state differential and controlled fixture construction.
 * stdin JSON {trail,baseline,rules}. No gameplay instrumentation state writes
 * except explicitly labelled dead-recipient boundary fixture. */
'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const source=JSON.parse(fs.readFileSync(0,'utf8')),sha=s=>crypto.createHash('sha256').update(s).digest('hex');
function getRules(text){const ctx=vm.createContext({console});vm.runInContext(source.trail+'\n'+text+'\n;globalThis.R=Rules;',ctx);return ctx.R;}
const B=getRules(source.baseline),C=getRules(source.rules);
const routes=[
 {id:'economy',time:19,kind:'classic',plan:['garden','relay','basket']},
 {id:'reserve',time:3,kind:'classic',plan:['garden','relay','basket']},
 {id:'reserveRelease',time:30,kind:'classic',plan:['garden','relay','basket','flask']},
 {id:'short',time:35,kind:'focused',plan:['ice','ice','spray']},
 {id:'full',time:35,kind:'focused',plan:['ice','ice','power']},
 {id:'legacy',time:35,kind:'classic',plan:['ice','ice','power'],legacy:true},
 {id:'noActivation',time:29,kind:'focused',plan:['ice','ice','power']},
 {id:'dead',time:19,kind:'classic',plan:['garden','relay','basket'],deadBoundary:true},
];
function run(R,spec,observer){
 const s=R.create(0,false,{wins:0,rounds:0,firstGuide:'done'}),room=3;
 if(spec.kind==='focused')assert(R.trailCalibrate(s,'advanced',123456));
 R.seat(s,room);s.workshop=true;s.sceneUIVersion=42;s.rooms.forEach((r,i)=>r.worldRoom=i);
 if(spec.legacy)delete s.freezeRuleVersion;
 const r=s.rooms[room],order=r.floor.map((_,j)=>j).sort((a,b)=>Number(R.nearDoor(r,b))-Number(R.nearDoor(r,a))),plan=spec.plan.slice();
 let idx=0,history=[],trace=[],pre=null,post=null,lastReceipts=[],lastShots=[],lastEvents=[],count=0;
 for(let k=0;k<=spec.time&&s.status==='live';k++){
  if(k===0){assert(R.action(s,room,'stove'));history.push({t:s.t,action:'stove',food:r.food});}
  if(plan.length){const p=plan[0],old=r.slots.findIndex(v=>v?.type===p),j=old<0?order[idx]:old;
   if(R.build(s,room,j,p)){history.push({t:s.t,type:p,j,food:r.food});plan.shift();if(old<0)idx++;}}
  if(k===spec.time){
   // Explicit controlled schema-valid boundary, not a claim natural enemy killed neighbor.
   if(spec.deadBoundary)s.rooms[0].hp=0;
   pre=JSON.parse(JSON.stringify(s));
  }
  const receipts=[],shots=[],events=[];const cb=e=>events.push({room:e.room,ice:e.ice,slots:e.slots??null,miss:e.miss,frozen:e.frozen});cb.actorMeta=true;
  cb.shotResultMeta=(a,e,d)=>shots.push(JSON.parse(JSON.stringify(d)));
  if(observer)cb.productionResultMeta=d=>{assert(Object.isFrozen(d));assert(d.slots===null||Object.isFrozen(d.slots));receipts.push(JSON.parse(JSON.stringify(d)));count++;
   if(observer==='throw'){try{d.amount=999}catch(e){}throw new Error('controlled observer throw');}
  };
  R.second(s,cb);
  trace.push({state:sha(JSON.stringify(s)),events,shots});
  if(k===spec.time){post=JSON.parse(JSON.stringify(s));lastReceipts=receipts;lastShots=shots;lastEvents=events;}
 }
 assert(pre&&post&&post.status==='live',spec.id+' state');return {spec,pre,post,history,trace,lastReceipts,lastShots,lastEvents,count};
}
const results=[];
for(const spec of routes){
 const b=run(B,spec,null),c=run(C,spec,'capture'),n=run(C,spec,null),t=run(C,spec,'throw');
 assert.equal(JSON.stringify(b.trace),JSON.stringify(c.trace),spec.id+' observer parity');assert.equal(JSON.stringify(b.trace),JSON.stringify(n.trace),spec.id+' unused observer parity');assert.equal(JSON.stringify(b.trace),JSON.stringify(t.trace),spec.id+' throw observer parity');
 assert.deepEqual(c.lastReceipts,t.lastReceipts,spec.id+' throw receipts');
 for(const d of c.lastReceipts){
  if(d.kind==='relay'){assert(d.amount>0);assert.equal(d.before-d.after,d.amount);assert.equal(d.recipientAfter-d.recipientBefore,d.amount+d.bonus);assert(d.target!==d.room);assert(d.slots.length>0);}
  else if(d.kind==='power'){
   assert(d.supply>=0&&d.demand>0&&d.available===Math.min(d.supply,d.demand));assert(d.levels>=0&&d.levels<=d.available);
   if(d.levels>0){const shots=c.lastShots.filter(v=>v.room===d.room&&v.iceLevels===d.levels&&v.freezeApplied===d.frozen&&v.miss===d.miss);assert(shots.length>0);
    if(d.mode==='allocated'){assert(d.slots.length>0);assert(shots.some(v=>d.slots.every(j=>v.actualFireSlots.includes(j))));}else assert.equal(d.slots,null);
   }
  }else{assert(d.amount>0);assert.equal(d.after-d.before,d.amount);}
 }
 const local=c.lastReceipts.filter(d=>d.room===3);const pick=k=>local.find(d=>d.kind===k);
 if(spec.id==='economy'){assert(pick('stove')&&pick('garden')&&pick('relay'));assert.equal(pick('relay').target,0);assert.equal(pick('relay').bonus,1);}
 if(spec.id==='reserve'){assert(pick('stove'));assert(!pick('relay'));assert(c.post.rooms[3].food<20);}
 if(spec.id==='dead'){assert(!pick('relay'));assert.equal(c.pre.rooms[0].hp,0);assert(c.post.rooms[3].food>20);}
 if(spec.id==='short'){const d=pick('power');assert(d&&d.mode==='allocated'&&d.available===1&&d.demand===2&&d.levels===1&&d.frozen);}
 if(spec.id==='full'){const d=pick('power');assert(d&&d.mode==='allocated'&&d.available===2&&d.demand===2&&d.levels===2&&d.frozen);}
 if(spec.id==='legacy'){const d=pick('power');assert(d&&d.mode==='aggregate'&&d.slots===null&&!Object.prototype.hasOwnProperty.call(c.post,'freezeRuleVersion'));}
 if(spec.id==='noActivation'){assert(!pick('power'));}
 if(spec.id==='reserveRelease'){assert(pick('reserve')&&pick('reserve').amount>0);}
 results.push({...c,trace:undefined,parityChecks:{baselineObserver:true,baselineWithout:true,baselineThrow:true,beats:b.trace.length},preSHA:sha(JSON.stringify(c.pre)),postSHA:sha(JSON.stringify(c.post))});
}
console.log(JSON.stringify({results,count:results.reduce((n,r)=>n+r.count,0),pairedBeats:results.reduce((n,r)=>n+r.parityChecks.beats,0)*3}));
