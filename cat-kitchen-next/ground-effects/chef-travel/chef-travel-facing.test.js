'use strict';const A=require('node:assert/strict'),M=require('./chef-travel-facing.js');
const original={trace:[{t:0,x:0,y:0},{t:.2,x:10,y:0},{t:.4,x:10,y:10},{t:.6,x:0,y:10},{t:1,x:0,y:10}],at:5,next:5,goal:5};
const saved=JSON.stringify(original),m=M.create();A.deepEqual(m.sample(original,0),{face:undefined,moving:false});
A.deepEqual(m.sample(original,.1),{face:1,moving:true});A.deepEqual(m.sample(original,.2),{face:1,moving:true});
A.deepEqual(m.sample(original,.3),{face:1,moving:true});A.deepEqual(m.sample(original,.5),{face:-1,moving:true});
A.deepEqual(m.sample(original,.8),{face:-1,moving:false});A.deepEqual(m.sample(original,1),{face:-1,moving:false});
A.equal(JSON.stringify(original),saved); // no rule or saved state writes
// Same real actor/new held tick: preserve direction, not net delta or future route.
original.trace=[{t:0,x:0,y:10},{t:1,x:0,y:10}];original.next=7;A.deepEqual(m.sample(original,.5),{face:-1,moving:false});
// A vertical-only trace retains the last observed own heading. A reloaded
// actor without prior evidence remains undefined (existing neutral fallback).
original.trace=[{t:0,x:0,y:10},{t:1,x:0,y:20}];A.deepEqual(m.sample(original,.5),{face:-1,moving:true});A.deepEqual(m.sample({...original},.5),{face:undefined,moving:true});
A.deepEqual(m.sample({trace:[{t:0,x:4,y:4},{t:.5,x:1,y:4},{t:1,x:1,y:4}]},.75),{face:-1,moving:false});
A.deepEqual(m.sample({trace:[],at:0,next:1,goal:2},.5),{face:undefined,moving:false});
A.deepEqual(m.sample({trace:[{t:0,x:0,y:0},{t:1,x:NaN,y:1}]},.5),{face:undefined,moving:false});
console.log('PASS exact current interval, both directions, vertical/hold, no future/whole-trace guess, independent per-actor history, reload unknown, no mutation');
