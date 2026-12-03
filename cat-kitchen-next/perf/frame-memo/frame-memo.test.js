'use strict';
const A=require('node:assert/strict'),M=require('./frame-memo'),memo=M.create();
const actor={x:10,y:20,rank:1},other={...actor},p=(v)=>v,q=v=>({x:v.x*2,y:v.y*2});
let fc=0,sc=0;
const rawFoot=(a,f)=>{fc++;return {x:a.x+f,y:a.y-f};};
const rawSize=(a,project)=>{sc++;return project({x:a.rank,y:0}).x;};
A(!memo.active());
A.deepEqual(memo.foot(actor,.2,rawFoot),memo.foot(actor,.2,rawFoot));A.equal(fc,2);
A.equal(memo.size(actor,p,rawSize),memo.size(actor,p,rawSize));A.equal(sc,2);
// No frame cache at the sequential rule callback or after a rule mutation.
actor.x=11;A.equal(memo.foot(actor,.2,rawFoot).x,11.2);A.equal(fc,3);
memo.begin();try{
 A(memo.active());
 const first=memo.foot(actor,.2,rawFoot);A.equal(memo.foot(actor,.2,rawFoot),first);
 A.equal(fc,4);
 A.notEqual(memo.foot(actor,.24,rawFoot),first);A.equal(fc,5);
 A.notEqual(memo.foot(other,.2,rawFoot),first);A.equal(fc,6);
 // Same projected geometry key: exact same actor and function identity.
 A.equal(memo.size(actor,p,rawSize),1);A.equal(memo.size(actor,p,rawSize),1);A.equal(sc,3);
 A.equal(memo.size(actor,q,rawSize),2);A.equal(sc,4);
 A.equal(memo.size(other,p,rawSize),1);A.equal(sc,5);
}finally{memo.end();}
A(!memo.active());
actor.x=22;actor.rank=9;
A.equal(memo.foot(actor,.2,rawFoot).x,22.2);A.equal(fc,7);
A.equal(memo.size(actor,p,rawSize),9);A.equal(sc,6);
memo.begin();try{A.equal(memo.foot(actor,.2,rawFoot).x,22.2);A.equal(fc,8);throw Error('paint');}
catch(e){A.equal(e.message,'paint');}finally{memo.end();}
A(!memo.active());actor.x=33;A.equal(memo.foot(actor,.2,rawFoot).x,33.2);A.equal(fc,9);
console.log('PASS exact actor/fraction/project identity, no reuse outside frame, next frame refresh, exception cleanup');
