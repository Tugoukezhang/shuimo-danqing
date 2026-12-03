'use strict';
const assert=require('node:assert/strict'),M=require('./defense-header');
const area=(a,b)=>Math.max(0,Math.min(a.x+a.w,b.x+b.w)-Math.max(a.x,b.x))*Math.max(0,Math.min(a.y+a.h,b.y+b.h)-Math.max(a.y,b.y));
for(const [group,height] of [[M.workshop,62],[M.district,54]]){
 const cells=Object.values(group);
 for(let i=0;i<cells.length;i++){
  const a=cells[i];assert(Object.isFrozen(a));assert(a.x>=0&&a.y>=0&&a.x+a.w<=360&&a.y+a.h<=height&&a.w>0&&a.h>0);
  for(let j=i+1;j<cells.length;j++)assert.equal(area(a,cells[j]),0);
 }
 assert.equal(group.pause.x+group.pause.w,360);assert.equal(group.pause.w,64);assert.equal(group.pause.h,height);
}
assert(M.workshop.finance.w>=55&&M.workshop.finance.h>32);assert(M.workshop.door.w>=63&&M.workshop.chef.w>=64);
assert(M.workshop.map.w>=53&&M.district.home.w>=53);
assert(M.workshop.pause.w*.696875>=44&&M.workshop.pause.h*.696875<44&&M.district.pause.h*.696875<44);
console.log('PASS disjoint real header cells, exact fixed stage bounds, pause edge, nonshrinking primary widths, honest residual');
