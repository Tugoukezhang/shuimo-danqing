'use strict';
const assert=require('node:assert/strict'),M=require('./safe-controls');
for(const [w,h,expect] of [[319.5,568,51],[275.625,490,59],[250.875,446,65],[390,844,50],[382,766,50],[366,722,50]]){
 let reads=0,c={width:Math.round(w*2),height:h*2,getBoundingClientRect(){reads++;return {width:w,height:h}}},read=M.createMetrics(),v=read(c);
 assert.equal(v.hit,expect);assert.equal(read(c),v);assert.equal(reads,1);c.width++;read(c);assert.equal(reads,2);
 const q=M.row(v.hit);assert(q.w>=v.hit&&q.x[4]+q.w<=356.00001&&q.gap>=3);
 assert.equal(M.header('workshop',false,v.hit),q.bottom);assert(M.header('mapSelect',false,v.hit)>=v.hit+4);
 const r=M.rail(v.hit,612);assert(r.xs[2]+r.w<=352);assert(M.inRail(r.xs[0]+r.w+r.gap*.5,r.y+r.h*.5,612,v.hit));assert(!M.inRail(3,500,612,v.hit));
 const modal=M.modal(640,v.hit);assert(modal.third+modal.buttonH<modal.y+modal.h&&modal.y>=0&&modal.y+modal.h<=640);
}
assert.equal(M.createMetrics()({width:960,height:1704}).hit,68);assert(M.row(68).w>=68);
console.log('PASS safe CSS cached responsive target, exact nonoverlap row/rail, protected gaps, modal bounds, native fallback');
