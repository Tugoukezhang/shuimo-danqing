'use strict';
// Pure replay of the actual baseline geometry log; not a phone/frame-rate test.
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),A=require('node:assert/strict'),{performance}=require('node:perf_hooks'),M=require('./label-slot');
const read=n=>JSON.parse(fs.readFileSync(path.join(__dirname,n),'utf8').trim().split('\n')[1]),baseLog=read('stage9-label6-baseline-v1.jsonl'),after=read('stage10-label6-pilot-v1.jsonl');
const baseSource=fs.readFileSync(path.join(__dirname,'../../restore-git-ui-8f2ad82/ui/combat-labels/combat-labels.js'),'utf8'),baseLayout=vm.runInNewContext(baseSource+'\nKitchenCombatLabels.layout');
const actorRefs=Array.from({length:64},(_,i)=>({i})),groupRefs=new Map(),session={};
function q(f,actors=actorRefs){const l=f.layout,labels=l.inputs.map(v=>({...v})),map=new Map(labels.map(v=>[v.id,v])),identities=new Map(labels.map(v=>{
 if(v.role==='rank')return [v,[actors[Number(v.id.split(':')[1])]]];const key=v.id+':'+JSON.stringify([v.count,v.ranks,v.level]);if(!groupRefs.has(key))groupRefs.set(key,{});return [v,[groupRefs.get(key)]];
}));return {labels,observed:l.placed.map(p=>({label:map.get(p.id),rect:p.rect})),obstacles:l.obstacles,bounds:l.bounds,identities};}
function ctx(f,actors=actorRefs,override={}){return {session,view:f.page+':'+f.room,actors,allowed:true,eligible:f.t===63,...override};}
const f0=baseLog.frames.findIndex(f=>f.stage.startsWith('district')&&f.t===62&&f.clock===900),f1=baseLog.frames.length;const p=M.create();let calls=0,changed=0;
for(let i=f0;i<f1;i++){
 const f=baseLog.frames[i],v=q(f),out=p.place(v.labels,v.obstacles,v.bounds,v.identities,ctx(f),()=>{calls++;return v.observed;});
 A.equal(out.length,v.observed.length);A(out.every((r,j)=>r.label===v.observed[j].label));
 const got=out.map(r=>({id:r.label.id,rect:r.rect}));A.deepEqual(got,after.frames[i].layout.placed,`${f.t}/${f.clock}`);if(JSON.stringify(got)!==JSON.stringify(f.layout.placed))changed++;
}
A.equal(calls,f1-f0);A.equal(changed,47);A.equal(p.stats().activated,1);A.equal(p.stats().smallSteps,4);A.equal(p.stats().expired,0);A(p.stats().maxTests<=M.limits.maxTests&&p.stats().maxAlternatives<=4);
// Keep the real prior sequence until a rail is active; then test context reset,
// same-numeric-index actor replacement, and a real blocking rectangle. No state
// objects are mutated by the module.
const start=baseLog.frames.findIndex(f=>f.stage.startsWith('district')&&f.t===63&&f.clock===60);
function active(){const p=M.create();for(let i=f0;i<=start;i++){const f=baseLog.frames[i],v=q(f);p.place(v.labels,v.obstacles,v.bounds,v.identities,ctx(f),()=>v.observed);}A.equal(p.stats().retained,1);return p;}
let z=active(),f=baseLog.frames[start+1],v=q(f),out=z.place(v.labels,v.obstacles,v.bounds,v.identities,ctx(f,actorRefs,{view:'changed'}),()=>v.observed);A.deepEqual(out,v.observed);
z=active();const replaced=actorRefs.slice();for(const i of [0,1,2,3,5])replaced[i]={i};v=q(f,replaced);out=z.place(v.labels,v.obstacles,v.bounds,v.identities,ctx(f,replaced),()=>v.observed);A.deepEqual(out,v.observed);
z=active();v=q(f);const extra=[...v.obstacles,{id:'actual-new-body',weight:21,rect:[0,500,40,100]}];out=z.place(v.labels,extra,v.bounds,v.identities,ctx(f),()=>v.observed);A.deepEqual(out,v.observed);A(z.stats().maxAlternatives<=4);A(z.stats().expired===1);
// Short isolated Node comparison on the recorded inputs, including the
// original layout and the additional cheap slot/identity bookkeeping.
const snapshots=baseLog.frames.map(f=>({f,q:q(f)})),runs={base:[],slot:[]};const time=fn=>{const a=performance.now();fn();return performance.now()-a;};
function plain(){for(const {q:v} of snapshots)baseLayout(v.labels,v.obstacles,v.bounds);}
function slot(){const planner=M.create();for(const {f,q:v} of snapshots)planner.place(v.labels,v.obstacles,v.bounds,v.identities,ctx(f),baseLayout);}
plain();slot();for(let i=0;i<5;i++){if(i%2){runs.slot.push(time(slot));runs.base.push(time(plain));}else{runs.base.push(time(plain));runs.slot.push(time(slot));}}
const stats=Object.fromEntries(Object.entries(runs).map(([k,a])=>[k,{milliseconds106:a,medianPerFrame:[...a].sort((a,b)=>a-b)[2]/106,maxSequence:Math.max(...a)}]));console.log(JSON.stringify({status:'PASS',recordedRectReplay:changed,oneLayoutEachFrame:calls,identityViewAndConflictFallback:true,budget:p.stats(),isolatedNode:stats,notFrameRate:true}));
