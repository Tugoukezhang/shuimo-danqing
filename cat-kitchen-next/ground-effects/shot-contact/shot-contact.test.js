'use strict';
const A=require('node:assert/strict'),Q=require('./shot-contact.js');
const close=(a,b)=>A(Math.abs(a-b)<1e-9,`${a} != ${b}`);
// Exact affine transforms for the existing semantic anchors, including both
// art mirror orientations and arbitrary recoil rotation.
for(const type of ['spray','ice'])for(const face of [-1,1])for(const ang of [-.14,-.04,0,.07,.14]){
 const native=type==='ice'?-1:1,x=121,y=213,z=58,p=Q.emitter(x,y,z,face,native,ang),a=native*z*.19,b=-z*.16;
 close(p.x,x+face*native*(Math.cos(ang)*a-Math.sin(ang)*b));close(p.y,y+Math.sin(ang)*a+Math.cos(ang)*b);
}
for(const sx of [-1,-1.032,1,1.032])for(const sy of [.93,1])for(const sign of [-1,1]){
 const t=Q.bodyGeometry(71,211,50,sx,sy),m=Q.missGeometry(t,sign);close(t.hit.x,71);close(t.hit.y,211-50*.38*sy);A(Math.abs(m.x-t.x)>Math.abs(sx)*25);
}
const cache=Q.create(),a={},b={},event={},otherEvent={};cache.body(a,25,41,10,-1,.95);cache.body(b,25,41,12,1,1);A.notDeepEqual(cache.target(a,false,1),cache.target(b,false,1));cache.gun('def0/0','spray',12,22,50,1,1,.08);A(cache.source('def0/0','spray'));A.equal(cache.source('def0/0','ice'),null);cache.gun('night0/0','ice',12,22,50,1,-1,.08);A.equal(cache.source('night0/0','ice'),null);cache.beginFrame();A.equal(cache.target(a,false,1),null);A.equal(cache.source('def0/0','spray'),null);
const make=(actor,shotEvent,room,slot)=>({actor,shotEvent,room,slot,miss:false,frozen:true});let fs=[make(a,event,0,0),make(a,event,0,1),make(a,event,0,2),make(a,otherEvent,0,0),make(b,event,0,0),make(a,event,1,0)];
const detail=Object.freeze({room:0,actualFireSlots:Object.freeze([0,2]),miss:true,freezeApplied:false,hpAfterPassive:20,shotKilled:false});cache.bind(fs,a,event,detail);
A.equal(fs[0].receipt,detail);A.equal(fs[0].actualSource,true);A.equal(fs[2].receipt,detail);A.equal(fs[0].miss,true);A.equal(fs[0].frozen,false);A.equal(fs[1].actualSource,false);A(!fs[1].receipt);for(const i of [3,4,5])A(!fs[i].receipt);A(cache.effect(fs[0]));A(!cache.effect(fs[1]));
let legacy=make(a,event,0,1);cache.bind([legacy],a,event,Object.freeze({room:0,actualFireSlots:null,miss:false,freezeApplied:true,hpAfterPassive:3,shotKilled:false}));A.equal(legacy.actualSource,null);A(legacy.receipt&&legacy.frozen&&cache.effect(legacy));
let dead=make(a,event,0,1);cache.bind([dead],a,event,{room:0,actualFireSlots:[1],hpAfterPassive:-2,shotKilled:false,freezeApplied:false});A(!cache.effect(dead));let killed=make(a,event,0,1);cache.bind([killed],a,event,{room:0,actualFireSlots:[1],hpAfterPassive:3,shotKilled:true,freezeApplied:false});A(cache.effect(killed));
console.log('20 gun affine combinations; 16 body/miss mirror combinations; frame-local reset; exact receipt actor/event/room/slots, null legacy allocation, committed freeze and passive-only suppression: PASS');
