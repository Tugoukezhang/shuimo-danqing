from pathlib import Path
import subprocess
p=Path('stage-rail-restored-00912cf/ground-effects/shot-contact/shot-contact.js');s=p.read_text()
for a,b in [["const bodies=new Map(),guns=new Map();\n  function beginFrame()","const bodies=new Map(),guns=new Map();let directHurt=new WeakMap();\n  function beginFrame()"],["if(!detail||!actor||!event)return;\n   for(const f of flights){","if(!detail||!actor||!event)return;\n   let single=null,count=0;\n   for(const f of flights){"],["f.receipt=detail;f.miss=!!detail.miss;f.frozen=!!detail.freezeApplied;\n   }\n  }\n  // A projectile","f.receipt=detail;f.miss=!!detail.miss;f.frozen=!!detail.freezeApplied;\n    if(f.actualSource===true){single=f;count++;}\n   }\n   // Only a uniquely allocated, non-passive, living, committed direct hit\n   // can identify which visual contact owns the hurt pose. All unknown/mixed\n   // receipt cases retain existing fallback timing.\n   if(count===1&&detail.actualFireSlots?.length===1&&detail.committedProjectileDamage>0&&detail.passiveDamage===0&&!detail.miss&&!detail.revived&&!detail.actorDeadAfterRevive&&Number.isFinite(single.at+single.duration))directHurt.set(actor,{t:detail.t,at:single.at+single.duration});\n  }\n  function hurtAge(actor,t,now){const hit=directHurt.get(actor);return hit&&hit.t===t&&Number.isFinite(now)?now-hit.at:null;}\n  function clearHurt(){directHurt=new WeakMap();}\n  // A projectile"],["return {beginFrame,body,gun,target,source,bind,effect};","return {beginFrame,body,gun,target,source,bind,effect,hurtAge,clearHurt};"]]:
 assert s.count(a)==1;s=s.replace(a,b,1)
job=r"""
const assert=require('node:assert/strict');
function run(overrides={},slots=[0],actual=[0]){
 const c=KitchenShotContact.create(),a={},event={};const flights=slots.map((slot,i)=>({actor:a,shotEvent:event,room:0,slot,at:75+i*55,duration:285}));
 c.bind(flights,a,event,{room:0,t:33,actualFireSlots:actual,committedProjectileDamage:5,passiveDamage:0,miss:false,revived:false,actorDeadAfterRevive:false,...overrides});
 return {c,a,flights};
}
let v=run();assert.equal(v.c.hurtAge(v.a,33,352),-8);assert.equal(v.c.hurtAge(v.a,33,360),0);assert.equal(v.c.hurtAge(v.a,33,800),440);assert.equal(v.c.hurtAge(v.a,34,360),null);v.c.beginFrame();assert.equal(v.c.hurtAge(v.a,33,360),0);v.c.clearHurt();assert.equal(v.c.hurtAge(v.a,33,360),null);
for(const p of [{passiveDamage:2},{miss:true},{revived:true},{actorDeadAfterRevive:true},{committedProjectileDamage:0},{actualFireSlots:null}]){
 let x=run(p);assert.equal(x.c.hurtAge(x.a,33,360),null);
}
for(const [slots,actual] of [[[0,1],[0,1]],[[0],[1]],[[0,0],[0]],[[0,1],[0,1,2]]]){
 const x=run({},slots,actual);assert.equal(x.c.hurtAge(x.a,33,360),null);
}
// Actual sole source remains valid when a separately planned source is not allocated.
v=run({},[0,1],[0]);assert.equal(v.c.hurtAge(v.a,33,360),0);assert.equal(v.flights[1].actualSource,false);
console.log('direct single onset, one actual allocated source, reset, tick mismatch, 10 mixed/unknown negative cases passed');
"""
print(subprocess.check_output(['node','-'],input=s+"\n"+job,text=True))
