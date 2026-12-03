'use strict';
const assert = require('node:assert/strict');
const Depth = require('./lobby-depth.js');
const entity = (id, footY, log) => ({ id, footY, paint() { log.push(this.id); } });
const log = [];
const originals = [
  entity('mate-front', 200, log),
  entity('mate-tie', 120, log),
  entity('player', 120, log),
  entity('scout-back', 90, log)
];
const references = originals.slice();
assert.deepEqual(Depth.ordered(originals).map(x => x.id), ['scout-back','mate-tie','player','mate-front']);
assert.deepEqual(originals,references);
Depth.paint(originals);
assert.deepEqual(log,['scout-back','mate-tie','player','mate-front']);
log.length = 0;
const same = ['mate0','mate1','player','scout'].map(id=>entity(id,42,log));
Depth.paint(same);
assert.deepEqual(log,['mate0','mate1','player','scout']);
log.length=0;
const nonfinite=[entity('first',Infinity,log),entity('second',12,log),entity('third',NaN,log)];
Depth.paint(nonfinite);
assert.deepEqual(log,['first','second','third']);
assert.deepEqual(Depth.ordered([]),[]);
console.log('lobby depth: stable equal feet, true Y depth, no mutation, exactly-once painting, nonfinite fallback; pass');
