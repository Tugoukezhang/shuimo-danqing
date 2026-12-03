'use strict';const A=require('node:assert/strict'),M=require('./label-motion-v2.js'),m=M.create(),bounds=[4,62,352,550];
const session={},actor={},other={},origin={x:0,y:0};let sig=[1,'district',1.2],current=[100,200,27,17];
const l=(x,y,id='cat:0')=>({id,role:'rank',priority:3,root:{x,y},rect:[x-13,y-40,27,17]});const ctx=(s=session)=>({session:s,signature:sig,origin});
const base=labels=>labels.map((v,i)=>({label:v,rect:i? [260,200,27,17]:current}));
function run(label,identity=actor,obs=[],sessionArg=session){return m.place([label],obs,bounds,ctx(sessionArg),new Map([[label,[identity]]]),base)[0].rect;}
// Earlier feasible position, new independent base chooser has jumped 42 px.
A.deepEqual(run(l(100,240)),[100,200,27,17]);current=[143,201,27,17];A.deepEqual(run(l(101,241)),[101,201,27,17]);
// Prior anchor would overlap a newly occupied real gate. The exact base
// choice does not, so it must not be reused.
const gate={id:'gate:0',weight:21,rect:[99,198,30,24]};const kept=run(l(102,242),actor,[gate]);A.equal(M.overlap(kept,gate.rect),0);
// New actor with same index; no old history. New zoom signature and session
// similarly reset, rather than attaching a previous badge to another cat.
current=[135,202,27,17];A.deepEqual(run(l(102,242),other),current);current=[80,200,27,17];sig=[1,'district',2];A.deepEqual(run(l(102,242),other),current);current=[90,200,27,17];A.deepEqual(run(l(102,242),other,[],{}),current);
// New history, residual minor obstacle: test the bounded edge. No plate is
// removed, and no competing critical geometry can be newly overlapped.
m.reset();current=[100,200,27,17];const machine={id:'other-device',weight:7,rect:[100,200,12,17]},r=run(l(100,240),actor,[machine]);A.ok(M.overlap(r,machine.rect)<M.overlap(current,machine.rect));A.equal(r[2],27);A.equal(r[3],17);
// Explicit identity array includes aggregate membership; disappearance clears.
m.reset();current=[100,200,27,17];let v=l(100,240,'count:0:near');m.place([v],[],bounds,ctx(),new Map([[v,[actor,other]]]),base);current=[130,200,27,17];v=l(100,240,'count:0:near');A.deepEqual(m.place([v],[],bounds,ctx(),new Map([[v,[other,actor]]]),base)[0].rect,current);
m.place([],[],bounds,ctx(),new Map(),base);current=[120,200,27,17];v=l(100,240,'count:0:near');A.deepEqual(m.place([v],[],bounds,ctx(),new Map([[v,[other,actor]]]),base)[0].rect,current);
console.log('PASS stable relative anchor, danger legality, camera/session/identity reset, bounded minor edge, disappear and membership reset');
