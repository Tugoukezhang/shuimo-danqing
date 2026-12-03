const assert=require('node:assert/strict');
const {compact}=require('./finance-link');
assert.equal(compact(0,0),'可借30粮 · 还清再借');
assert.equal(compact(30,6),'应还30粮 · 缺24粮');
assert.equal(compact(30,30),'应还30粮 · 足额可还');
assert.equal(compact(30,100),'应还30粮 · 足额可还');
console.log('Compact existing rail keeps real principal/shortfall and no new state.');
