'use strict';
/* Pure actual-log geometry replay, not a browser/device performance claim. */
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),{performance}=require('node:perf_hooks');
const V1=require('./label-interval-v1'),V2=require('./label-interval');
const dir=__dirname,baseSource=fs.readFileSync(path.join(dir,'../../restore-git-ui-8f2ad82/ui/combat-labels/combat-labels.js'),'utf8'),base=vm.runInNewContext(baseSource+'\nKitchenCombatLabels.layout');
const log=JSON.parse(fs.readFileSync(path.join(dir,'stage8-label6-baseline-v1.jsonl'),'utf8').trim().split('\n')[1]);
const beat=log.frames.filter(f=>f.stage.startsWith('district')&&f.t===63),prior=log.frames.find(f=>f.stage.startsWith('district')&&f.t===62&&f.clock===980),target='cat:4';
assert.equal(beat.length,50);const bounds=beat[0].layout.bounds,ids=new Map();
const raw=f=>{const l=f.layout,labels=l.inputs.map(v=>({...v})),by=new Map(labels.map(v=>[v.id,v]));const identities=new Map(labels.map(v=>{const key=v.id+':'+v.ref;if(!ids.has(key))ids.set(key,{});return [v,[ids.get(key)]]}));return {labels,obstacles:l.obstacles,identities,placed:l.placed.map(v=>({label:by.get(v.id),rect:v.rect}))};};
const near=t=>beat.reduce((a,b)=>Math.abs(a.clock-t)<=Math.abs(b.clock-t)?a:b),samples=Array.from({length:9},(_,i)=>raw(near(i*125))).map(q=>V2.snap(q,base,bounds));
assert(samples.every(s=>V2.compatible(samples[0],s)));const q=raw(prior),v=q.labels.find(v=>v.id===target),r=q.placed.find(p=>p.label.id===target).rect,previous=[r[0]-v.root.x,r[1]-v.root.y];
const work=()=>({checks:0,edges:0,slots:0,maxSafe:0,samples:9});
const w1=work(),w2=work(),a=V1.choose(samples,target,previous,bounds,w1),b=V2.choose(samples,target,previous,bounds,w2);assert(a&&b);assert.deepEqual(b,a);assert.deepEqual(w2,w1);assert(b.planned.max<=b.baseline.max&&b.planned.count<=b.baseline.count);assert(b.planned.max<b.baseline.max||b.planned.count<b.baseline.count);
for(let i=0;i<8;i++)assert(V2.safeInterval(samples[i],samples[i+1],target,b.schedule[i],bounds,work()));const end=samples[8].by.get(target),endRect=samples[8].rects.get(target);assert.deepEqual(b.schedule[7],[endRect[0]-end.rect[0],endRect[1]-end.rect[1]]);
// Actual presentation fallback and view/session reset have no rule state.
const clock={session:{},view:'map0:district',beat:62,f:.98,eligible:false},p=V2.create();let calls=0;const sample=f=>{calls++;return raw(near(f*1000))};
const out=p.place(q.labels,q.obstacles,bounds,q.identities,clock,base,sample);assert.deepEqual(out,base(q.labels,q.obstacles,bounds));
const current=raw(beat[0]);p.place(current.labels,current.obstacles,bounds,current.identities,{...clock,beat:63,f:0,view:'changed',eligible:true},base,sample);assert.equal(calls,0);assert.equal(p.stats().solved,0);
const n=V2.create();n.place(q.labels,q.obstacles,bounds,q.identities,clock,base,sample);let out2=n.place(current.labels,current.obstacles,bounds,current.identities,{...clock,beat:63,f:0,eligible:true},base,sample);assert.equal(n.stats().solved,1);
const extra=[...current.obstacles,{id:'newActualObstacle',weight:21,rect:out2.find(p=>p.label.id===target).rect.slice()}];n.place(current.labels,extra,bounds,current.identities,{...clock,beat:63,f:.04,eligible:true},base,sample);assert.equal(n.stats().aborted,1);assert.equal(n.stats().solved,1);assert(n.stats().sampleCalls<=9);
// Short isolated Node replay of identical sampled graph; report v1/v2 and
// exact baseline layout time separately, not game FPS or native device.
const time=(fn)=>{const t=performance.now();fn();return performance.now()-t},timings={v1:[],v2:[],baseline9:[]};for(let i=0;i<2;i++){V1.choose(samples,target,previous,bounds,work());V2.choose(samples,target,previous,bounds,work());}
for(let i=0;i<7;i++){const order=i%2?[['v2',V2],['v1',V1]]:[['v1',V1],['v2',V2]];for(const [k,m] of order)timings[k].push(time(()=>assert.deepEqual(m.choose(samples,target,previous,bounds,work()),a)));timings.baseline9.push(time(()=>{for(const s of samples)base(s.labels,s.obstacles,bounds)}));}
const summary=Object.fromEntries(Object.entries(timings).map(([k,v])=>[k,{samples:v,median:[...v].sort((a,b)=>a-b)[3],max:Math.max(...v)}]));console.log(JSON.stringify({assertions:'PASS, same graph/schedule/work, safe intervals, exact closure, camera reset/no sampling, real conflict abort',work:w2,plan:b,isolatedNodeMilliseconds:summary,notFrameRate:true}));
