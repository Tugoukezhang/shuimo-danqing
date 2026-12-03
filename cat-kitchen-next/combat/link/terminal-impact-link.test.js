"use strict";
const {test}=require("node:test"),assert=require("node:assert/strict"),link=require("./terminal-impact-link.js");
test("the current actual settlement frame stays authoritative until the tail ends",()=>{
  assert.equal(link.worldImpact("workshop","live",false,false),true);
  assert.equal(link.worldImpact("workshop","lost",true,false),true);
  assert.equal(link.worldImpact("ending","lost",true,true),true);
  assert.equal(link.worldImpact("ending","lost",true,false),false);
  assert.equal(link.worldImpact("ending","lost",false,true),false);
  assert.equal(link.worldImpact("title","lost",true,true),false);
});
test("terminal projectile witnesses require actual current volley effects",()=>{
  const a={},b={},c={};
  const f=[{actor:a},{actor:b},{actor:c},{actor:a,miss:true}];
  const shots=[{actor:a,detail:{t:8,committedProjectileDamage:8}},
    {actor:b,detail:{t:8,committedProjectileDamage:0,passiveDamage:7}},
    {actor:c,detail:{t:7,committedProjectileDamage:9}}];
  assert.deepEqual(link.actualFlights(f,shots,8),[f[0]]);
  assert.equal(f.length,4);
  shots[1].detail.freezeApplied=true;
  assert.deepEqual(link.actualFlights(f,shots,8),[f[0],f[1]]);
});
test("fatal presentation keeps the pre-contact silhouette only before the same actual hit",()=>{
  const g={hit:true,target:"chef",firstHit:{before:{hp:9}},lastHit:{after:{hp:0}}};
  assert.equal(link.presentedHealth(g,0,239,240),9);
  assert.equal(link.presentedHealth(g,0,240,240),0);
  assert.equal(link.presentedHealth(g,4,0,240),4);
  assert.equal(link.presentedHealth(null,0,0,240),0);
});
test("a pruned actor uses its captured actual stage point without changing its root",()=>{
  const actor=Object.freeze({id:"a"}),other={},p=Object.freeze({x:4,y:9});
  const map=new Map([[actor,p]]);
  assert.strictEqual(link.capturedPoint(map,actor,()=>null),p);
  assert.deepEqual(link.capturedPoint(map,other,()=>({x:0,y:1})),{x:0,y:1});
});
