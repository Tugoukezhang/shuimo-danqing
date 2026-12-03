'use strict';
const assert=require('node:assert/strict'),M=require('./defense-clock');
const a={},b={},c=M.create(a);
assert(c.bound(a));assert(!c.bound(b));assert.equal(c.now(),0);
c.advance(100);c.advance(900);c.advance(-10);c.advance(NaN);assert.equal(c.now(),350);
const fly={actor:{hp:0},at:425,duration:205},same=JSON.stringify(fly);
const wall=c.wallFlight(fly,123456);assert.equal(wall.at,123531);assert.equal(wall.at-123456+wall.duration,280);assert.strictEqual(wall.actor,fly.actor);assert.equal(JSON.stringify(fly),same);
// Pause is absence of active-step calls; wall time is deliberately irrelevant.
for(let i=0;i<100;i++)assert.equal(c.now(),350);
c.advance(16);assert.equal(c.now(),366);c.beginTail();c.tail(240);assert.equal(c.now(),606);c.advance(200);assert.equal(c.now(),606);
c.tail(728);assert.equal(c.now(),1094);c.reset(b);assert.equal(c.now(),0);assert(c.bound(b));assert(!c.bound(a));c.tail(300);assert.equal(c.now(),0);c.advance(30);assert.equal(c.now(),30);
console.log('PASS defense active step, stable pause, immutable wall flight translation, exact terminal tail, reset/session');
