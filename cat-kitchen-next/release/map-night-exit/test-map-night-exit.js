'use strict';
const assert=require('node:assert/strict'),M=require('./map-night-exit');
for(const n of [null,{goal:1,food:3},{goal:0,food:0},{goal:0,food:1}]){
 const state=JSON.stringify(n),v={mode:'focus',manual:false,z:2,cx:11,cy:12};assert.equal(M.reveal(v,n,2),false);assert.equal(M.mapBottom(n,2,578),578);assert.equal(v.mode,'focus');assert.equal(JSON.stringify(n),state);
}
for(const quota of [1,2,3])for(const food of [quota,quota+1]){
 const n={goal:0,food,result:'live',at:7,next:3,hp:10},state=JSON.stringify(n),v={mode:'focus',manual:false,z:2,cx:11,cy:12};
 assert.equal(M.reveal(v,n,quota),true);assert.deepEqual(v,{mode:'fit',manual:true,z:2,cx:11,cy:12});assert.equal(M.mapBottom(n,quota,578),496);assert.equal(M.mapBottom(n,quota,717),635);assert.equal(JSON.stringify(n),state);
}
console.log('12 safe-retreat projection assertions passed; n unchanged');
